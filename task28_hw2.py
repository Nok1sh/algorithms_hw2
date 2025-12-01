from test_alg import universal_test_system
from test_for_all_tasks2 import task28
from tools.mergesort import MergeSort


def build_suffix_array(s, n):
    suffixes = []
    for i in range(n):
        suffixes.append((s[i:], i))
    suffixes = MergeSort.merge(suffixes)

    indexes = []
    for st, i in suffixes:
        indexes.append(i)

    return indexes


def build_lcp(s, sa, n):
    rank = [0] * n
    for i, suf in enumerate(sa):
        rank[suf] = i

    lcp = [0] * n
    k = 0
    for i in range(n):
        if rank[i] == 0:
            k = 0
            continue
        j = sa[rank[i] - 1]
        while i + k < n and j + k < n and s[i + k] == s[j + k]:
            k += 1
        lcp[rank[i]] = k
        if k:
            k -= 1
    return lcp


def func(s):
    n = len(s)
    suffixes = build_suffix_array(s, n)
    lcp = build_lcp(s, suffixes, n)
    result = n * (n+1)//2
    for i in range(n):
        result -= lcp[i]
    return result


name, solution, tests = task28()

solution[name] = func

universal_test_system(solution, tests)