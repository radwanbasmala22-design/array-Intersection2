#include <iostream>
#include "Intersection.h"

bool readArray(const char* name, std::vector<int>& v) {
    int n = 0, x;
    std::cout << "Size of " << name << ": ";
    if (!(std::cin >> n) || n < 0) return false;
    if (n > 0) std::cout << "Values: ";
    for (int k = 0; k < n; ++k) {
        if (!(std::cin >> x)) return false;
        v.push_back(x);
    }
    return true;
}

int main() {
    std::vector<int> a, b;
    int c = 0;
    if (!readArray("A", a) || !readArray("B", b)) { std::cout << "Invalid input\n"; return 1; }
    std::cout << "1) Sort + Two Pointers  2) Hashing: ";
    if (!(std::cin >> c) || (c != 1 && c != 2)) { std::cout << "Invalid choice\n"; return 1; }
    auto r = c == 1 ? sortIntersect(a, b) : hashIntersect(a, b);
    std::cout << "Common: {";
    for (size_t i = 0; i < r.size(); ++i) std::cout << (i ? "," : "") << r[i];
    std::cout << "}\n";
}
