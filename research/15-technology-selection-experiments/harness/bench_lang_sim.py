import json
import resource
import sys
import time

MASK64 = (1 << 64) - 1

def lcg_next(state: int) -> int:
    return (state * 6364136223846793005 + 1442695040888963407) & MASK64

def fnv1a_mix(h: int, v: int) -> int:
    uv = v & MASK64
    for i in range(8):
        h ^= (uv >> (i * 8)) & 0xFF
        h = (h * 1099511628211) & MASK64
    return h

def main() -> None:
    rooms = int(sys.argv[1]) if len(sys.argv) > 1 else 300
    actors_per_room = int(sys.argv[2]) if len(sys.argv) > 2 else 10
    ticks = int(sys.argv[3]) if len(sys.argv) > 3 else 200
    crowd_actors = int(sys.argv[4]) if len(sys.argv) > 4 else 1000
    seed = int(sys.argv[5]) if len(sys.argv) > 5 else 20261223

    total_actors = rooms * actors_per_room
    xs = [0.0] * total_actors
    ys = [0.0] * total_actors
    vxs = [0.0] * total_actors
    vys = [0.0] * total_actors
    rng = seed
    for i in range(total_actors):
        rng = lcg_next(rng); xs[i] = ((rng >> 32) % 10000) / 10.0
        rng = lcg_next(rng); ys[i] = ((rng >> 32) % 10000) / 10.0
        rng = lcg_next(rng); vxs[i] = (((rng >> 32) % 200) - 100) / 10.0
        rng = lcg_next(rng); vys[i] = (((rng >> 32) % 200) - 100) / 10.0

    tick_ms = []
    ru0 = resource.getrusage(resource.RUSAGE_SELF)
    cpu0 = (ru0.ru_utime + ru0.ru_stime) * 1000.0
    wall0 = time.perf_counter()
    aoi_packets_total = 0

    for _t in range(ticks):
        t0 = time.perf_counter()
        grid: dict[int, list[int]] = {}
        for i in range(total_actors):
            x = xs[i] + vxs[i] * 0.05
            y = ys[i] + vys[i] * 0.05
            if x < 0.0: x = -x; vxs[i] = -vxs[i]
            if x >= 1000.0: x = 1999.9 - x; vxs[i] = -vxs[i]
            if y < 0.0: y = -y; vys[i] = -vys[i]
            if y >= 1000.0: y = 1999.9 - y; vys[i] = -vys[i]
            xs[i] = x; ys[i] = y
            room = i // actors_per_room
            cx = int(x) // 20
            cy = int(y) // 20
            key = room * 2500 + cy * 50 + cx
            cell = grid.get(key)
            if cell is None:
                grid[key] = [i]
            else:
                cell.append(i)
        for i in range(total_actors):
            room = i // actors_per_room
            cx = int(xs[i]) // 20
            cy = int(ys[i]) // 20
            base = room * 2500
            for dy in (-1, 0, 1):
                ny = cy + dy
                if ny < 0 or ny >= 50:
                    continue
                row_off = base + ny * 50
                for dx in (-1, 0, 1):
                    nx = cx + dx
                    if 0 <= nx < 50:
                        cell = grid.get(row_off + nx)
                        if cell is not None:
                            aoi_packets_total += len(cell)
        tick_ms.append((time.perf_counter() - t0) * 1000.0)

    wall_ms = (time.perf_counter() - wall0) * 1000.0
    ru1 = resource.getrusage(resource.RUSAGE_SELF)
    cpu_ms = (ru1.ru_utime + ru1.ru_stime) * 1000.0 - cpu0

    world_hash = 14695981039346656037
    for i in range(total_actors):
        world_hash = fnv1a_mix(world_hash, int(xs[i] * 1000.0))
        world_hash = fnv1a_mix(world_hash, int(ys[i] * 1000.0))

    cxs = [0.0] * crowd_actors
    cys = [0.0] * crowd_actors
    cvxs = [0.0] * crowd_actors
    cvys = [0.0] * crowd_actors
    rng = seed ^ 0x9E3779B97F4A7C15
    for i in range(crowd_actors):
        rng = lcg_next(rng); cxs[i] = ((rng >> 32) % 10000) / 10.0
        rng = lcg_next(rng); cys[i] = ((rng >> 32) % 10000) / 10.0
        rng = lcg_next(rng); cvxs[i] = (((rng >> 32) % 200) - 100) / 10.0
        rng = lcg_next(rng); cvys[i] = (((rng >> 32) % 200) - 100) / 10.0

    aoi_crowd_msgs = 0
    c0 = time.perf_counter()
    for _t in range(20):
        cgrid: list[list[int] | None] = [None] * 2500
        for i in range(crowd_actors):
            x = cxs[i] + cvxs[i] * 0.05
            y = cys[i] + cvys[i] * 0.05
            if x < 0.0: x = -x; cvxs[i] = -cvxs[i]
            if x >= 1000.0: x = 1999.9 - x; cvxs[i] = -cvxs[i]
            if y < 0.0: y = -y; cvys[i] = -cvys[i]
            if y >= 1000.0: y = 1999.9 - y; cvys[i] = -cvys[i]
            cxs[i] = x; cys[i] = y
            k = (int(y) // 20) * 50 + (int(x) // 20)
            if cgrid[k] is None:
                cgrid[k] = [i]
            else:
                cgrid[k].append(i)
        for i in range(crowd_actors):
            cx = int(cxs[i]) // 20
            cy = int(cys[i]) // 20
            for dy in (-1, 0, 1):
                ny = cy + dy
                if ny < 0 or ny >= 50:
                    continue
                for dx in (-1, 0, 1):
                    nx = cx + dx
                    if 0 <= nx < 50:
                        cell = cgrid[ny * 50 + nx]
                        if cell is not None:
                            aoi_crowd_msgs += len(cell)
    crowd_ms = (time.perf_counter() - c0) * 1000.0
    sorted_t = sorted(tick_ms)
    # macOS ru_maxrss is in bytes
    rss_divisor = (1024.0 * 1024.0) if sys.platform == "darwin" else 1024.0
    rss_mb = ru1.ru_maxrss / rss_divisor
    print(json.dumps({
        "lang": "python_3_15_cpython",
        "rooms": rooms,
        "actors_per_room": actors_per_room,
        "ticks": ticks,
        "wall_ms": round(wall_ms, 4),
        "cpu_ms": round(cpu_ms, 4),
        "tick_p50_ms": round(sorted_t[int(ticks * 0.5)], 4),
        "tick_p95_ms": round(sorted_t[int(ticks * 0.95)], 4),
        "tick_p99_ms": round(sorted_t[int(ticks * 0.99)], 4),
        "tick_max_ms": round(sorted_t[-1], 4),
        "peak_rss_mb": round(rss_mb, 3),
        "aoi_packets_total": aoi_packets_total,
        "naive_crowd_bytes_tick": crowd_actors * (crowd_actors - 1) * 12,
        "aoi_crowd_bytes_tick": (aoi_crowd_msgs // 20) * 12,
        "crowd_20ticks_ms": round(crowd_ms, 4),
        "world_hash": f"{world_hash:016x}",
    }))

if __name__ == "__main__":
    main()
