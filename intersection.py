"""Python versions of the two designs (same logic as Intersection.h)."""
import time


def sort_intersect(a, b):
    """Design A: sort + two pointers (transform and conquer)."""
    a, b = sorted(a), sorted(b)
    i = j = 0
    r = []
    while i < len(a) and j < len(b):
        if a[i] < b[j]:
            i += 1
        elif a[i] > b[j]:
            j += 1
        else:
            if not r or r[-1] != a[i]:
                r.append(a[i])
            i += 1
            j += 1
    return r


def hash_intersect(a, b):
    """Design B: hashing (space-time trade-off). Hash the smaller array."""
    small, large = (a, b) if len(a) <= len(b) else (b, a)
    s = set(small)
    r = []
    for x in large:
        if x in s:
            r.append(x)
            s.remove(x)
    return r


DESIGNS = {"Sort + Two Pointers": sort_intersect, "Hashing": hash_intersect}


def timed(f, a, b):
    start = time.perf_counter()
    r = f(a, b)
    return r, (time.perf_counter() - start) * 1000


def benchmark(a, b, runs=5):
    """Verify both outputs match, then return the average time of each design."""
    if sorted(sort_intersect(a, b)) != sorted(hash_intersect(a, b)):
        raise ValueError("The two designs returned different results")
    total = dict.fromkeys(DESIGNS, 0.0)
    for _ in range(runs):
        for name, f in DESIGNS.items():
            total[name] += timed(f, a, b)[1]
    return {name: t / runs for name, t in total.items()}
