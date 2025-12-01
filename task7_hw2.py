from test_alg import universal_test_system
from test_for_all_tasks2 import task7


class FenwickTree:
    def __init__(self, n):
        self.n = n
        self.tree = [0] * (n + 1)

    def update(self, index, delta):
        i = index + 1
        while i <= self.n:
            self.tree[i] += delta
            i += i & -i

    def query(self, index):
        res = 0
        i = index + 1
        while i > 0:
            res += self.tree[i]
            i -= i & -i
        return res


def func(n, m, arr):
    result = []
    fenwik = FenwickTree(n)

    for i in range(n):
        fenwik.update(i, arr[i])

    for j in range(n, n + m):
        parts = arr[j].split()
        c = int(parts[0])
        l = int(parts[1])
        r = int(parts[2])

        if c == 1:
            left_idx = l - 1
            right_idx = r - 1
            total = fenwik.query(right_idx)
            before = fenwik.query(left_idx - 1) if left_idx > 0 else 0
            result.append(total - before)
        else:
            pos = l - 1
            old_value = arr[pos]
            delta = r - old_value
            fenwik.update(pos, delta)
            arr[pos] = r

    return result


name, solution, tests = task7()

solution[name] = func

universal_test_system(solution, tests)