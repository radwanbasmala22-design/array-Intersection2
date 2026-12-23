// Correctness tests + benchmark. Run from the project folder.
#include <chrono>
#include <climits>
#include <cstdlib>
#include <fstream>
#include <iostream>
#include <random>
#include <string>
#include "Intersection.h"
using V = std::vector<int>;

V sorted(V v) { std::sort(v.begin(), v.end()); return v; }

// Explicit check (assert() is removed in Release builds).
void check(const V& a, const V& b, const V& want) {
    if (sorted(sortIntersect(a, b)) != want || sorted(hashIntersect(a, b)) != want) {
        std::cerr << "TEST FAILED\n";
        std::exit(1);
    }
}

int main() {
    check({1,4,4,7}, {4,2,7,7}, {4,7});
    check({}, {1}, {});
    check({1}, {}, {});
    check({}, {}, {});
    check({1,2}, {3,4}, {});
    check({5,5,5}, {5,5}, {5});
    check({-1,0}, {0,-1}, {-1,0});
    check({INT_MIN,0,INT_MAX}, {INT_MAX,INT_MIN}, {INT_MIN,INT_MAX});
    check({7}, {9,8,7,6,5,7}, {7});
    std::cout << "All 9 tests passed\n";

    std::ofstream out("results/results.csv");
    if (!out) { std::cerr << "Run this from the project folder\n"; return 1; }
    out << "case,n,common,sort_ms,hash_ms\n";
    std::mt19937 g(42);
    for (std::string kind : {"ordinary", "duplicates", "disjoint"}) {
        for (int n : {1000, 10000, 100000}) {
            std::uniform_int_distribution<int> d(0, kind == "duplicates" ? 100 : 2 * n);
            V a(n), b(n);
            for (int& x : a) x = d(g);
            for (int& x : b) x = d(g);
            if (kind == "disjoint") {            // A only even, B only odd
                for (int& x : a) x = 2 * x;
                for (int& x : b) x = 2 * x + 1;
            }
            std::string name = kind == "ordinary" ? "input_" : kind + "_";
            std::ofstream f("datasets/" + name + std::to_string(n) + ".txt");
            for (int x : a) f << x << ' ';
            f << '\n';
            for (int x : b) f << x << ' ';
            f << '\n';

            // Verify correctness before comparing speed.
            V ra = sorted(sortIntersect(a, b)), rb = sorted(hashIntersect(a, b));
            if (ra != rb) { std::cerr << "Outputs differ\n"; return 1; }

            double t[2] = {0, 0};
            volatile size_t sink = 0;
            for (int k = 0; k < 5; ++k)
                for (int m = 0; m < 2; ++m) {
                    auto s = std::chrono::steady_clock::now();
                    V r = m ? hashIntersect(a, b) : sortIntersect(a, b);
                    auto e = std::chrono::steady_clock::now();
                    sink = sink + r.size();
                    t[m] += std::chrono::duration<double, std::milli>(e - s).count() / 5;
                }
            out << kind << ',' << n << ',' << ra.size() << ',' << t[0] << ',' << t[1] << '\n';
        }
    }
    std::cout << "Results written to results/results.csv\n";
}
