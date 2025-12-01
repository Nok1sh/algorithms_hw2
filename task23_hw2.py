from test_alg import universal_test_system
from test_for_all_tasks2 import task23


def func(text, words):
    n = len(text)
    indexes = [0] * (n + 1)
    indexes[0] = 1
    len_words = set()
    for i in words:
        len_words.add(len(i))

    min_length = min(len_words)

    for i in range(1, n+1):
        if i >= min_length:
            for l in len_words:
                if i - l >= 0 and indexes[i - l] and text[i - l : i] in words:
                    indexes[i] = 1
                    break
    return "YES" if indexes[-1] else "NO"

name, solution, tests = task23()

solution[name] = func

universal_test_system(solution, tests)