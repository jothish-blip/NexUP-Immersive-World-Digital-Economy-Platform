#include <chrono>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <sys/resource.h>
#include <unistd.h>
#include <unordered_map>
#include <vector>

struct Actor {
    double x, y, vx, vy;
};

static inline uint64_t lcg_next(uint64_t &state) {
    state = state * 6364136223846793005ULL + 1442695040888963407ULL;
    return state;
}

static inline uint64_t fnv1a_mix(uint64_t h, uint64_t v) {
    for (int i = 0; i < 8; ++i) {
        h ^= (v >> (i * 8)) & 0xFFULL;
        h *= 1099511628211ULL;
    }
    return h;
}

static long peak_rss_kb() {
    struct rusage ru {};
    getrusage(RUSAGE_SELF, &ru);
#ifdef __APPLE__
    return ru.ru_maxrss / 1024L;
#else
    return ru.ru_maxrss;
#endif
}

static double cpu_time_ms() {
    struct rusage ru {};
    getrusage(RUSAGE_SELF, &ru);
    double u = ru.ru_utime.tv_sec * 1000.0 + ru.ru_utime.tv_usec / 1000.0;
    double s = ru.ru_stime.tv_sec * 1000.0 + ru.ru_stime.tv_usec / 1000.0;
    return u + s;
}

int main(int argc, char **argv) {
    int rooms = (argc > 1) ? std::atoi(argv[1]) : 300;
    int actors_per_room = (argc > 2) ? std::atoi(argv[2]) : 10;
    int ticks = (argc > 3) ? std::atoi(argv[3]) : 200;
    int crowd_actors = (argc > 4) ? std::atoi(argv[4]) : 1000;
    uint64_t seed = (argc > 5) ? std::strtoull(argv[5], nullptr, 10) : 20261223ULL;

    int total_actors = rooms * actors_per_room;
    std::vector<Actor> actors(total_actors);
    uint64_t rng = seed;
    for (int i = 0; i < total_actors; ++i) {
        double rx = static_cast<double>((lcg_next(rng) >> 32) % 10000) / 10.0;
        double ry = static_cast<double>((lcg_next(rng) >> 32) % 10000) / 10.0;
        double vx = (static_cast<int64_t>((lcg_next(rng) >> 32) % 200) - 100) / 10.0;
        double vy = (static_cast<int64_t>((lcg_next(rng) >> 32) % 200) - 100) / 10.0;
        actors[i] = {rx, ry, vx, vy};
    }

    std::vector<double> tick_ms(ticks);
    double cpu_start = cpu_time_ms();
    auto wall_start = std::chrono::steady_clock::now();
    uint64_t aoi_packets_total = 0;

    // 50x50 cells of 20m across [0, 1000] per room
    std::unordered_map<int, std::vector<int>> grid;
    grid.reserve(total_actors);

    for (int t = 0; t < ticks; ++t) {
        auto t0 = std::chrono::steady_clock::now();
        grid.clear();
        for (int i = 0; i < total_actors; ++i) {
            Actor &a = actors[i];
            a.x += a.vx * 0.05;
            a.y += a.vy * 0.05;
            if (a.x < 0.0) { a.x = -a.x; a.vx = -a.vx; }
            if (a.x >= 1000.0) { a.x = 1999.9 - a.x; a.vx = -a.vx; }
            if (a.y < 0.0) { a.y = -a.y; a.vy = -a.vy; }
            if (a.y >= 1000.0) { a.y = 1999.9 - a.y; a.vy = -a.vy; }
            int room = i / actors_per_room;
            int cx = static_cast<int>(a.x) / 20;
            int cy = static_cast<int>(a.y) / 20;
            int cell_key = room * 2500 + cy * 50 + cx;
            grid[cell_key].push_back(i);
        }
        // Spatial grid AOI delta fanout (3x3 neighboring cells)
        for (int i = 0; i < total_actors; ++i) {
            int room = i / actors_per_room;
            int cx = static_cast<int>(actors[i].x) / 20;
            int cy = static_cast<int>(actors[i].y) / 20;
            for (int dy = -1; dy <= 1; ++dy) {
                int ny = cy + dy;
                if (ny < 0 || ny >= 50) continue;
                for (int dx = -1; dx <= 1; ++dx) {
                    int nx = cx + dx;
                    if (nx < 0 || nx >= 50) continue;
                    auto it = grid.find(room * 2500 + ny * 50 + nx);
                    if (it != grid.end()) {
                        aoi_packets_total += it->second.size();
                    }
                }
            }
        }
        auto t1 = std::chrono::steady_clock::now();
        tick_ms[t] = std::chrono::duration<double, std::milli>(t1 - t0).count();
    }

    auto wall_end = std::chrono::steady_clock::now();
    double wall_ms = std::chrono::duration<double, std::milli>(wall_end - wall_start).count();
    double cpu_used_ms = cpu_time_ms() - cpu_start;

    uint64_t world_hash = 14695981039346656037ULL;
    for (int i = 0; i < total_actors; ++i) {
        int64_t qx = static_cast<int64_t>(actors[i].x * 1000.0);
        int64_t qy = static_cast<int64_t>(actors[i].y * 1000.0);
        world_hash = fnv1a_mix(world_hash, static_cast<uint64_t>(qx));
        world_hash = fnv1a_mix(world_hash, static_cast<uint64_t>(qy));
    }

    // Crowd comparison in 1 dense 1,000-actor room: O(N^2) vs 3x3 grid over 20 ticks
    std::vector<Actor> crowd(crowd_actors);
    rng = seed ^ 0x9E3779B97F4A7C15ULL;
    for (int i = 0; i < crowd_actors; ++i) {
        double rx = static_cast<double>((lcg_next(rng) >> 32) % 10000) / 10.0;
        double ry = static_cast<double>((lcg_next(rng) >> 32) % 10000) / 10.0;
        double vx = (static_cast<int64_t>((lcg_next(rng) >> 32) % 200) - 100) / 10.0;
        double vy = (static_cast<int64_t>((lcg_next(rng) >> 32) % 200) - 100) / 10.0;
        crowd[i] = {rx, ry, vx, vy};
    }
    uint64_t naive_msgs_per_tick = static_cast<uint64_t>(crowd_actors) * static_cast<uint64_t>(crowd_actors - 1);
    uint64_t aoi_crowd_msgs = 0;
    auto c0 = std::chrono::steady_clock::now();
    std::vector<int> crowd_grid[2500];
    for (int t = 0; t < 20; ++t) {
        for (auto &v : crowd_grid) v.clear();
        for (int i = 0; i < crowd_actors; ++i) {
            Actor &a = crowd[i];
            a.x += a.vx * 0.05;
            a.y += a.vy * 0.05;
            if (a.x < 0.0) { a.x = -a.x; a.vx = -a.vx; }
            if (a.x >= 1000.0) { a.x = 1999.9 - a.x; a.vx = -a.vx; }
            if (a.y < 0.0) { a.y = -a.y; a.vy = -a.vy; }
            if (a.y >= 1000.0) { a.y = 1999.9 - a.y; a.vy = -a.vy; }
            int cx = static_cast<int>(a.x) / 20;
            int cy = static_cast<int>(a.y) / 20;
            crowd_grid[cy * 50 + cx].push_back(i);
        }
        for (int i = 0; i < crowd_actors; ++i) {
            int cx = static_cast<int>(crowd[i].x) / 20;
            int cy = static_cast<int>(crowd[i].y) / 20;
            for (int dy = -1; dy <= 1; ++dy) {
                int ny = cy + dy;
                if (ny < 0 || ny >= 50) continue;
                for (int dx = -1; dx <= 1; ++dx) {
                    int nx = cx + dx;
                    if (nx < 0 || nx >= 50) continue;
                    aoi_crowd_msgs += crowd_grid[ny * 50 + nx].size();
                }
            }
        }
    }
    auto c1 = std::chrono::steady_clock::now();
    double crowd_ms = std::chrono::duration<double, std::milli>(c1 - c0).count();

    std::vector<double> sorted = tick_ms;
    std::sort(sorted.begin(), sorted.end());
    double p50 = sorted[ticks / 2];
    double p95 = sorted[static_cast<int>(ticks * 0.95)];
    double p99 = sorted[static_cast<int>(ticks * 0.99)];
    double max_t = sorted.back();

    std::printf("{\"lang\":\"cpp20_clang_O3\",\"rooms\":%d,\"actors_per_room\":%d,\"ticks\":%d,"
                "\"wall_ms\":%.4f,\"cpu_ms\":%.4f,\"tick_p50_ms\":%.4f,\"tick_p95_ms\":%.4f,"
                "\"tick_p99_ms\":%.4f,\"tick_max_ms\":%.4f,\"peak_rss_mb\":%.3f,"
                "\"aoi_packets_total\":%llu,\"naive_crowd_bytes_tick\":%llu,\"aoi_crowd_bytes_tick\":%llu,"
                "\"crowd_20ticks_ms\":%.4f,\"world_hash\":\"%016llx\"}\n",
                rooms, actors_per_room, ticks, wall_ms, cpu_used_ms, p50, p95, p99, max_t,
                static_cast<double>(peak_rss_kb()) / 1024.0,
                static_cast<unsigned long long>(aoi_packets_total),
                static_cast<unsigned long long>(naive_msgs_per_tick * 12ULL),
                static_cast<unsigned long long>((aoi_crowd_msgs / 20ULL) * 12ULL),
                crowd_ms,
                static_cast<unsigned long long>(world_hash));
    return 0;
}
