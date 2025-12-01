from test_alg import universal_test_system
from test_for_all_tasks2 import task26


def func(s):
    n = len(s)
    left = 0
    right = n - 1
    static_left = left
    while left < right:
        if s[static_left:left+1] == s[right:][::-1]:
            left += 1
            right -= 1
        else:
            static_left += 1
            left = static_left
            right = n-1

    if s[static_left:left+1] == s[right:][::-1]:
        return s + s[:static_left][::-1]
    return s + s[1:-1:-1]


name, solution, tests = task26()

solution[name] = func

universal_test_system(solution, tests)