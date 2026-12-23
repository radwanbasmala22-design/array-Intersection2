import random

from intersection import DESIGNS

CASES = [
    ("Handbook example", [1, 4, 4, 7], [4, 2, 7, 7], [4, 7]),
    ("A empty", [], [1], []),
    ("B empty", [1], [], []),
    ("Both empty", [], [], []),
    ("No common values", [1, 2], [3, 4], []),
    ("All duplicates", [5, 5, 5], [5, 5], [5]),
    ("Negative values", [-1, 0], [0, -1], [-1, 0]),
    ("32-bit limits", [-2147483648, 0, 2147483647], [2147483647, -2147483648], [-2147483648, 2147483647]),
    ("Very different sizes", [7], [9, 8, 7, 6, 5, 7], [7]),
]


def run():
    for label, a, b, want in CASES:
        for name, f in DESIGNS.items():
            assert sorted(f(a, b)) == want, (label, name)
    g = random.Random(1)
    for _ in range(2000):
        a = [g.randint(-20, 20) for _ in range(g.randint(0, 30))]
        b = [g.randint(-20, 20) for _ in range(g.randint(0, 30))]
        for f in DESIGNS.values():
            assert sorted(f(a, b)) == sorted(set(a) & set(b))
    print(f"All {len(CASES)} cases and 2000 random checks passed")


if __name__ == "__main__":
    run()
