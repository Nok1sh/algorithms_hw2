from test_alg import universal_test_system
from test_for_all_tasks2 import task11


class Node:
    def __init__(self, key, value=None):
        self.key = key
        self.value = value
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    def put(self, key, pos):
        if self.head is None:
            self.head = Node(key, pos)
        else:
            current = self.head
            while current.next:
                current = current.next
            current.next = Node(key, pos)

    def update_value(self, key, new_value):

        current = self.head
        while current.key != key:
            current = current.next

        current.value = new_value

    def delete_item(self, key):

        current = self.head
        value = None
        if current.key == key:
            self.head = current.next
            value = current.value
            current.next = None
        else:
            prev = current
            current = current.next
            while current:
                if current.key == key:
                    prev.next = current.next
                    value = current.value
                    current.next = None
                    break
                prev = current
                current = current.next

        return value

    def get_items(self):
        items = []

        current = self.head
        while current:
            items.append(current)
            current = current.next

        return items

    def check_item(self, key):
        current = self.head
        while current:
            if current.key == key:
                return True
            current = current.next

        return False

    def get_value(self, key):
        current = self.head
        while current:
            if current.key == key:
                return current.value
            current = current.next


class HashTable:
    def __init__(self, capacity):
        self.capacity = capacity
        self.table = []
        for _ in range(self.capacity):
            self.table.append(LinkedList())

    def _hash(self, key):
        return hash(key) % self.capacity

    def get_bucket(self, key):
        hash_index = self._hash(key)
        return self.table[hash_index]

    def get_table(self):
        return self.table

    def get_value(self, key):
        bucket = self.get_bucket(key)
        return bucket.get_value(key)

    def append_position(self, key, pos):
        bucket = self.get_bucket(key)
        bucket.put(key, pos)

    def pop_next_position(self, key):
        bucket = self.get_bucket(key)
        return bucket.delete_item(bucket.head.key)

    def peek_next_position(self, key):
        bucket = self.get_bucket(key)
        if bucket.head is None:
            return None
        return bucket.head.value


class CacheTable(HashTable):
    def __init__(self, capacity):
        super().__init__(capacity=capacity)
        self.max_pos = -1
        self.max_key = None
        self.size = 0
        self.m = capacity

    def put_with_values(self, key, value):
        if self.size == self.m:
            self.check_change(key, value)
        else:
            bucket = self.get_bucket(key)
            bucket.put(key, value)
            self.size += 1
            self.search_new_max_pos()

    def search_new_max_pos(self):
        current_max = -1
        current_key = None
        for buc in self.table:
            if buc.head is not None:
                for node in buc.get_items():
                    if node.value > current_max:
                        current_max = node.value
                        current_key = node.key
        self.max_pos = current_max
        self.max_key = current_key

    def change_cache(self, key, value):
        self.get_bucket(self.max_key).delete_item(self.max_key)
        self.get_bucket(key).put(key, value)

        self.search_new_max_pos()

    def check_change(self, key, value):
        if value < self.max_pos:
            self.change_cache(key, value)

    def check_exists(self, key):
        bucket = self.get_bucket(key)
        return bucket.check_item(key)

    def update_value(self, key, pos):
        bucket = self.get_bucket(key)
        bucket.update_value(key, pos)
        self.search_new_max_pos()


def func(n, m, array):
    call = 0

    future = HashTable(capacity=m)

    for i in range(m):
        future.append_position(array[i], i)

    cache = CacheTable(n)

    for i, data in enumerate(array):

        future.pop_next_position(data)

        next_pos = future.peek_next_position(data)
        if next_pos is None:
            next_pos = 10**18

        if not cache.check_exists(data):
            call += 1
            cache.put_with_values(data, next_pos)
        else:
            cache.update_value(data, next_pos)

    return call


name, solution, tests = task11()

solution[name] = func

universal_test_system(solution, tests)
