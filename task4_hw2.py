from test_alg import universal_test_system
from test_for_all_tasks2 import task4
from tools.mergesort import MergeSort


def func(n, array_symbols):

    set_symbols = set(array_symbols)
    result = []

    for i in array_symbols:
        l = len(i)
        if l == 1:
            continue
        for j in range(l):
            left_part = i[:j]
            right_part = i[j:]
            if left_part in set_symbols and right_part in set_symbols:
                result.append(i)
                break
    return MergeSort.merge(result)


name, solution, tests = task4()

solution[name] = func

universal_test_system(solution, tests)