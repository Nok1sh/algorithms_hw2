from test_alg import universal_test_system
from test_for_all_tasks2 import task16
from tools.mergesort import MergeSort


def func(array, n, r):
    pts = []
    for s in array:
        x, y = s.split()
        pts.append((float(x), float(y)))

    array = pts

    grid = {}
    for i, (x, y) in enumerate(array):
        gx = x // r
        gy = y // r
        if (gx, gy) in grid:
            grid[(gx, gy)].append(i)
        else:
            grid[(gx, gy)] = []
            grid[(gx, gy)].append(i)

    result = []

    for i, (x, y) in enumerate(array):
        gx = x // r
        gy = y // r

        count = 0

        for dx in (-1, 0, 1):
            for dy in (-1, 0, 1):
                cell = (gx + dx, gy + dy)
                if cell not in grid:
                    continue

                for j in grid[cell]:
                    x2, y2 = array[j]
                    if (x - x2) ** 2 + (y - y2) ** 2 <= r**2:
                        count += 1

        result.append((count, i))

    result = MergeSort.merge_ind(result)

    res = []
    for count, idx in result[:10]:
        res.append([idx, count])

    return res

name, solution, tests = task16()

solution[name] = func

universal_test_system(solution, tests)
