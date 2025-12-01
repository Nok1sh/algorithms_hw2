from test_alg import universal_test_system
from test_for_all_tasks2 import task19


def func(s, t, n, m):

    if n == 0 and m == 0:
        return 1
    if n == 0:
        return 0

    result = 0

    for pref in range(0, n + 1):
        if pref > m:
            break

        if s[:pref] != t[:pref]:
            continue

        for suf in range(0, n - pref + 1):
            if pref + suf >= n:
                break

            if suf > m:
                break
            if suf > 0 and s[n - suf:] != t[m - suf:]:
                continue

            y_s = s[pref : n - suf]
            y_t = t[pref : m - suf]

            l_y_s = len(y_s)
            l_y_t = len(y_t)

            if l_y_s == 0:
                continue

            if l_y_t % l_y_s != 0:
                continue

            k = l_y_t // l_y_s

            if k < 1:
                continue

            if y_t == y_s * k:
                result += 1

    return result


name, solution, tests = task19()

solution[name] = func

universal_test_system(solution, tests)