#pragma once
#include <algorithm>
#include <unordered_set>
#include <vector>

// Design A: sort + two pointers (transform and conquer)
inline std::vector<int> sortIntersect(std::vector<int> a, std::vector<int> b) {
    std::sort(a.begin(), a.end());
    std::sort(b.begin(), b.end());
    std::vector<int> r;
    size_t i = 0, j = 0;
    while (i < a.size() && j < b.size()) {
        if (a[i] < b[j]) ++i;
        else if (a[i] > b[j]) ++j;
        else {
            if (r.empty() || r.back() != a[i]) r.push_back(a[i]);
            ++i; ++j;
        }
    }
    return r;
}

// Design B: hashing (space-time trade-off). Hash the smaller array.
inline std::vector<int> hashIntersect(const std::vector<int>& a, const std::vector<int>& b) {
    const std::vector<int>& small = a.size() <= b.size() ? a : b;
    const std::vector<int>& large = a.size() <= b.size() ? b : a;
    std::unordered_set<int> s(small.begin(), small.end());
    std::vector<int> r;
    for (int x : large)
        if (s.erase(x)) r.push_back(x);  // erase => each ID once
    return r;
}
