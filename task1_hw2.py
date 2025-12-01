from test_alg import universal_test_system
from test_for_all_tasks2 import task1

def check_parts(arr, k, mid):
    total_pieces = 0
    for wire in arr:
        total_pieces += wire // mid
        if total_pieces >= k:
            return True
    return False


def func(t, arr):
    n, k = t[0], t[1]
    left, right = 1, max(arr)
    result = 0

    while left <= right:
        mid = (left + right) // 2
        if check_parts(arr, k, mid):
            result = mid
            left = mid + 1
        else:
            right = mid - 1

    return result

name, solutions, tests = task1()

solutions[name] = func

print(universal_test_system(solutions, tests))
