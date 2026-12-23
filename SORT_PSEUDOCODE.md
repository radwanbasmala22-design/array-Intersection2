### Design A: Sort + Two Pointers
    sort A; sort B; i = j = 0; R = []
    while i < n and j < m:
        if A[i] < B[j]: i++
        else if A[i] > B[j]: j++
        else:
            if R is empty or last of R != A[i]: append A[i] to R
            i++; j++
    return R
