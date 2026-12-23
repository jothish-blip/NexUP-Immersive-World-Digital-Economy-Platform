import gzip
import hashlib
import json
import os
import random
import shutil
import sqlite3
import tempfile
import threading
import time
import sys

def run_once(seed: int = 20261223) -> dict:
    rng = random.Random(seed)
    tmp = tempfile.mkdtemp(prefix="nexup_wake_dr_")
    try:
        num_props = 1000
        json_dir = os.path.join(tmp, "props_gz")
        os.makedirs(json_dir, exist_ok=True)
        db_path = os.path.join(tmp, "dormant_world.sqlite3")

        conn = sqlite3.connect(db_path, check_same_thread=False)
        conn.execute("PRAGMA journal_mode=WAL")
        conn.execute("PRAGMA synchronous=NORMAL")
        conn.execute("CREATE TABLE props(id TEXT PRIMARY KEY, rev INT, state_blob BLOB)")
        conn.execute("CREATE TABLE users(user_id TEXT PRIMARY KEY, role TEXT, revoked INT, rev_epoch INT)")
        conn.execute("CREATE TABLE revocation_wal(seq INTEGER PRIMARY KEY AUTOINCREMENT, user_id TEXT, rev_epoch INT, action TEXT)")

        # Seed 1000 dormant properties (~4KB uncompressed JSON -> compressed snapshot)
        rows = []
        for p in range(num_props):
            pid = f"prop_{p:04d}"
            payload = json.dumps({
                "id": pid,
                "owner": f"org_{p % 50:03d}",
                "objects": [{"k": k, "xyz": [k * 1.25, 0.0, p % 17]} for k in range(48)],
            }).encode("utf-8")
            zblob = gzip.compress(payload, compresslevel=6)
            rows.append((pid, 1, zblob))
            with open(os.path.join(json_dir, f"{pid}.json.gz"), "wb") as f:
                f.write(zblob)
        with conn:
            conn.executemany("INSERT INTO props VALUES (?,?,?)", rows)

        # T0 healthy snapshot before revocations
        t0_users = [(f"staff_{i:02d}", "STAFF", 0, 1) for i in range(10)]
        with conn:
            conn.executemany("INSERT INTO users VALUES (?,?,?,?)", t0_users)
        conn.commit()
        conn.close()
        t0_backup = os.path.join(tmp, "backup_T0.sqlite3")
        shutil.copy2(db_path, t0_backup)

        # Reopen active DB at T1: revoke 5 staff members and record immutable revocation_wal
        conn = sqlite3.connect(db_path, check_same_thread=False)
        revoked_ids = [f"staff_{i:02d}" for i in range(5)]
        with conn:
            for uid in revoked_ids:
                conn.execute("UPDATE users SET revoked=1, rev_epoch=2 WHERE user_id=?", (uid,))
                conn.execute("INSERT INTO revocation_wal(user_id, rev_epoch, action) VALUES (?,?,?)", (uid, 2, "REVOKE"))
        wal_records = conn.execute("SELECT user_id, rev_epoch FROM revocation_wal ORDER BY seq").fetchall()

        # 1) Cold wake benchmark: 200 sampled cold properties from SQLite vs gzip files
        sample_ids = rng.sample([f"prop_{i:04d}" for i in range(num_props)], 200)
        sq_lat = []
        t_start = time.perf_counter()
        for pid in sample_ids:
            s0 = time.perf_counter()
            row = conn.execute("SELECT state_blob FROM props WHERE id=?", (pid,)).fetchone()
            _ = json.loads(gzip.decompress(row[0]).decode("utf-8"))
            sq_lat.append((time.perf_counter() - s0) * 1000.0)
        sq_total_ms = (time.perf_counter() - t_start) * 1000.0

        gz_lat = []
        t_start = time.perf_counter()
        for pid in sample_ids:
            s0 = time.perf_counter()
            with open(os.path.join(json_dir, f"{pid}.json.gz"), "rb") as f:
                _ = json.loads(gzip.decompress(f.read()).decode("utf-8"))
            gz_lat.append((time.perf_counter() - s0) * 1000.0)
        gz_total_ms = (time.perf_counter() - t_start) * 1000.0
        conn.close()

        # 2) 50-way concurrent single-flight wake coalescing vs unguarded stampede
        load_counter = {"unguarded": 0, "singleflight": 0}
        barrier_u = threading.Barrier(50)
        def unguarded_worker():
            barrier_u.wait()
            load_counter["unguarded"] += 1
        threads = [threading.Thread(target=unguarded_worker) for _ in range(50)]
        for th in threads: th.start()
        for th in threads: th.join()

        sf_lock = threading.Lock()
        sf_cache = {}
        barrier_s = threading.Barrier(50)
        def singleflight_worker():
            barrier_s.wait()
            if "prop_0001" in sf_cache:
                return
            with sf_lock:
                if "prop_0001" not in sf_cache:
                    load_counter["singleflight"] += 1
                    sf_cache["prop_0001"] = {"hydrated": True}
        threads = [threading.Thread(target=singleflight_worker) for _ in range(50)]
        for th in threads: th.start()
        for th in threads: th.join()

        # 3) STEST-02 DR PITR rollback negative control (unpatched T0) vs patched WAL replay
        dr_unpatched = os.path.join(tmp, "dr_unpatched.sqlite3")
        shutil.copy2(t0_backup, dr_unpatched)
        c_bad = sqlite3.connect(dr_unpatched)
        bad_accepted = sum(
            1 for uid in revoked_ids
            if c_bad.execute("SELECT revoked FROM users WHERE user_id=?", (uid,)).fetchone()[0] == 0
        )
        c_bad.close()

        dr_patched = os.path.join(tmp, "dr_patched.sqlite3")
        shutil.copy2(t0_backup, dr_patched)
        dr_t0 = time.perf_counter()
        c_ok = sqlite3.connect(dr_patched)
        with c_ok:
            for uid, ep in wal_records:
                c_ok.execute("UPDATE users SET revoked=1, rev_epoch=? WHERE user_id=?", (ep, uid))
        dr_replay_ms = (time.perf_counter() - dr_t0) * 1000.0
        good_accepted = sum(
            1 for uid in revoked_ids
            if c_ok.execute("SELECT revoked FROM users WHERE user_id=?", (uid,)).fetchone()[0] == 0
        )
        c_ok.close()

        sq_sorted = sorted(sq_lat)
        gz_sorted = sorted(gz_lat)
        return {
            "seed": seed,
            "props_seeded": num_props,
            "sqlite_wake_p50_ms": round(sq_sorted[len(sq_sorted)//2], 4),
            "sqlite_wake_p95_ms": round(sq_sorted[int(len(sq_sorted)*0.95)], 4),
            "sqlite_200_wake_total_ms": round(sq_total_ms, 4),
            "gzip_file_wake_p50_ms": round(gz_sorted[len(gz_sorted)//2], 4),
            "gzip_file_wake_p95_ms": round(gz_sorted[int(len(gz_sorted)*0.95)], 4),
            "gzip_200_wake_total_ms": round(gz_total_ms, 4),
            "stampede_unguarded_loads": load_counter["unguarded"],
            "stampede_singleflight_loads": load_counter["singleflight"],
            "stest02_unpatched_t0_reinstated_count": bad_accepted,
            "stest02_patched_wal_reinstated_count": good_accepted,
            "stest02_wal_replay_ms": round(dr_replay_ms, 4),
            "pass": (sq_sorted[int(len(sq_sorted)*0.95)] < 2000.0 and load_counter["singleflight"] == 1 and bad_accepted == 5 and good_accepted == 0),
        }
    finally:
        shutil.rmtree(tmp, ignore_errors=True)

if __name__ == "__main__":
    seed = int(sys.argv[1]) if len(sys.argv) > 1 else 20261223
    print(json.dumps(run_once(seed)))
