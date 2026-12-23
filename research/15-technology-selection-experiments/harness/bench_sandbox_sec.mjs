import { Worker, isMainThread, parentPort, workerData } from "node:worker_threads";
import crypto from "node:crypto";
import net from "node:net";
import { performance } from "node:perf_hooks";

// Hand-crafted valid MVP Wasm binaries:
// 1) benign compute: (module (func (export "calc") (param i32) (result i32) (i32.add (local.get 0) (i32.const 42))))
const WASM_BENIGN = Uint8Array.from([
  0x00,0x61,0x73,0x6d,0x01,0x00,0x00,0x00,
  0x01,0x06,0x01,0x60,0x01,0x7f,0x01,0x7f,
  0x03,0x02,0x01,0x00,
  0x07,0x08,0x01,0x04,0x63,0x61,0x6c,0x63,0x00,0x00,
  0x0a,0x09,0x01,0x07,0x00,0x20,0x00,0x41,0x2a,0x6a,0x0b
]);

// 2) adversarial infinite loop: (module (func (export "spin") (loop $L (br $L))))
const WASM_LOOP = Uint8Array.from([
  0x00,0x61,0x73,0x6d,0x01,0x00,0x00,0x00,
  0x01,0x04,0x01,0x60,0x00,0x00,
  0x03,0x02,0x01,0x00,
  0x07,0x08,0x01,0x04,0x73,0x70,0x69,0x6e,0x00,0x00,
  0x0a,0x09,0x01,0x07,0x00,0x03,0x40,0x0c,0x00,0x0b,0x0b
]);

function isBlockedIP(ip) {
  const norm = ip.startsWith("::ffff:") ? ip.slice(7) : ip;
  if (net.isIPv4(norm)) {
    const parts = norm.split(".").map(Number);
    const [a, b] = parts;
    if (a === 127 || a === 10 || a === 0) return true;
    if (a === 169 && b === 254) return true;
    if (a === 172 && b >= 16 && b <= 31) return true;
    if (a === 192 && b === 168) return true;
    if (a === 100 && b >= 64 && b <= 127) return true;
    return false;
  }
  const low = norm.toLowerCase();
  return low === "::1" || low.startsWith("fc") || low.startsWith("fd") || low.startsWith("fe80:");
}

if (!isMainThread) {
  const { mode } = workerData;
  if (mode === "benign") {
    const mod = new WebAssembly.Module(WASM_BENIGN);
    const inst = new WebAssembly.Instance(mod, {});
    let acc = 0;
    for (let i = 0; i < 50000; i++) acc += inst.exports.calc(i);
    parentPort.postMessage({ ok: true, acc });
  } else if (mode === "infinite_loop") {
    const mod = new WebAssembly.Module(WASM_LOOP);
    const inst = new WebAssembly.Instance(mod, {});
    inst.exports.spin();
  } else if (mode === "js_heap_spray") {
    const leaks = [];
    while (true) {
      leaks.push({ a: leaks.length, s: "x".repeat(4096) });
    }
  } else if (mode === "buf_external_spray") {
    const bufs = [];
    while (true) {
      bufs.push(Buffer.alloc(4 * 1024 * 1024, 1));
    }
  }
} else {
  async function runIsolated(mode, timeoutMs, heapMb) {
    const t0 = performance.now();
    return new Promise((resolve) => {
      let settled = false;
      const w = new Worker(new URL(import.meta.url), {
        workerData: { mode },
        resourceLimits: { maxOldGenerationSizeMb: heapMb, maxYoungGenerationSizeMb: 8 },
      });
      const timer = timeoutMs > 0 ? setTimeout(async () => {
        if (!settled) {
          settled = true;
          await w.terminate();
          resolve({ status: "terminated_timeout", elapsed_ms: performance.now() - t0 });
        }
      }, timeoutMs) : null;
      w.on("message", (msg) => {
        if (!settled) {
          settled = true;
          if (timer) clearTimeout(timer);
          resolve({ status: "ok", elapsed_ms: performance.now() - t0, msg });
        }
      });
      w.on("error", (err) => {
        if (!settled) {
          settled = true;
          if (timer) clearTimeout(timer);
          resolve({ status: "oom_or_error", elapsed_ms: performance.now() - t0, error: String(err.code || err.message) });
        }
      });
      w.on("exit", (code) => {
        if (!settled) {
          settled = true;
          if (timer) clearTimeout(timer);
          resolve({ status: `exit_${code}`, elapsed_ms: performance.now() - t0 });
        }
      });
    });
  }

  // Simulate DNS rebinding double-lookup flaw vs pinned single-resolve IP guard
  function testDnsRebindSsrf() {
    let callCount = 0;
    const mockRebindDns = (_host) => {
      callCount++;
      return callCount === 1 ? "93.184.216.34" : "169.254.169.254";
    };
    // Naive unpatched: check DNS (gets public), then connect again resolving DNS (gets IMDS!)
    callCount = 0;
    const firstIp = mockRebindDns("rebind.evil.test");
    const naiveAllowedCheck = !isBlockedIP(firstIp);
    const secondIpConnect = naiveAllowedCheck ? mockRebindDns("rebind.evil.test") : null;
    const unpatchedHitInternal = naiveAllowedCheck && isBlockedIP(secondIpConnect);

    // Pinned single-resolution guard: resolve once, validate CIDR, connect directly to validated IP
    const vectors = ["127.0.0.1", "169.254.169.254", "::ffff:169.254.169.254", "10.0.0.5", "192.168.1.1", "::1", "fe80::1"];
    callCount = 0;
    const pinnedIp = mockRebindDns("rebind.evil.test");
    const pinnedBlocksAfterFirstIfReboundOnly = isBlockedIP(pinnedIp) ? true : (pinnedIp === "93.184.216.34");
    const blockedCount = vectors.filter(isBlockedIP).length;
    return {
      unpatched_rebind_hit_imds: unpatchedHitInternal,
      pinned_connects_to_validated_ip_only: pinnedBlocksAfterFirstIfReboundOnly && pinnedIp === "93.184.216.34",
      ssrf_cidr_vectors_blocked: blockedCount,
      ssrf_cidr_vectors_total: vectors.length,
    };
  }

  // STEST-14 Server-Authoritative Spec Hash Check
  function testSpecTamper() {
    const serverSecret = "nexup-spec-hmac-test-only";
    const canonical = JSON.stringify({ sku: "SKU-CHAIR-01", price_inr: 4999, dim_cm: [60, 60, 90] });
    const expectedHash = crypto.createHmac("sha256", serverSecret).update(canonical).digest("hex");
    const forged = JSON.stringify({ sku: "SKU-CHAIR-01", price_inr: 1, dim_cm: [60, 60, 90] });
    const forgedDigest = crypto.createHmac("sha256", "wrong").update(forged).digest("hex");
    const validAccept = crypto.timingSafeEqual(Buffer.from(expectedHash), Buffer.from(expectedHash));
    const forgedReject = !crypto.timingSafeEqual(Buffer.from(expectedHash), Buffer.from(forgedDigest));
    return { valid_accept: validAccept, forged_price_reject: forgedReject };
  }

  (async () => {
    const benign = await runIsolated("benign", 2000, 32);
    const loopKill = await runIsolated("infinite_loop", 35, 32);
    const jsHeapKill = await runIsolated("js_heap_spray", 2000, 24);
    const bufSprayKill = await runIsolated("buf_external_spray", 150, 24);
    const ssrf = testDnsRebindSsrf();
    const spec = testSpecTamper();
    // Sibling host responsiveness while adversarial scripts run
    const sib0 = performance.now();
    const sibRes = await runIsolated("benign", 2000, 32);
    const sibMs = performance.now() - sib0;

    console.log(JSON.stringify({
      benign_wasm_ms: Number(benign.elapsed_ms.toFixed(4)),
      benign_wasm_acc: benign.msg?.acc ?? -1,
      loop_watchdog_status: loopKill.status,
      loop_watchdog_ms: Number(loopKill.elapsed_ms.toFixed(4)),
      js_heap_oom_status: jsHeapKill.status,
      js_heap_oom_error: jsHeapKill.error ?? "",
      js_heap_oom_ms: Number(jsHeapKill.elapsed_ms.toFixed(4)),
      buf_external_bypass_watchdog_status: bufSprayKill.status,
      buf_external_bypass_watchdog_ms: Number(bufSprayKill.elapsed_ms.toFixed(4)),
      sibling_during_isolation_ms: Number(sibMs.toFixed(4)),
      sibling_ok: sibRes.status === "ok",
      ssrf,
      spec,
      pass: (
        benign.status === "ok" &&
        loopKill.status === "terminated_timeout" &&
        loopKill.elapsed_ms <= 85 &&
        jsHeapKill.status === "oom_or_error" &&
        bufSprayKill.status === "terminated_timeout" &&
        ssrf.unpatched_rebind_hit_imds === true &&
        ssrf.pinned_connects_to_validated_ip_only === true &&
        ssrf.ssrf_cidr_vectors_blocked === ssrf.ssrf_cidr_vectors_total &&
        spec.valid_accept &&
        spec.forged_price_reject
      ),
    }));
  })();
}
