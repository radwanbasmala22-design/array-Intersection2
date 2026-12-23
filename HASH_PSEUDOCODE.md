### Design B: Hashing
    small, large = the shorter array, the longer array
    S = set(small); R = []
    for x in large:
        if x in S: append x to R; remove x from S
    return R
