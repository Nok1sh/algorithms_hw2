from test_alg import universal_test_system
from test_for_all_tasks2 import task13


class Node:
    def __init__(self, key, value=None):
        self.key = key
        self.value = value
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    def put(self, key, value):
        if self.head is None:
            self.head = Node(key, value)
        else:
            current = self.head
            prev= current
            while current:
                if current.key == key:
                    return False
                prev = current
                current = current.next
            prev.next = Node(key, value)

        return True

    def update_value(self, key, new_value):

        current = self.head
        if current is None:
            return False
        while current:
            if current.key == key:
                current.value = new_value
                return True
            current = current.next
        return False

    def delete_item(self, key):

        current = self.head
        value = None
        if current is None:
            return False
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

            value = None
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

        return False


class HashTable:
    def __init__(self, capacity=5):
        self.capacity = capacity
        self.table = []
        for _ in range(self.capacity):
            self.table.append(LinkedList())

        self.fullness = 0.75
        self.size = 0

    def _hash(self, key):
        return hash(key) % self.capacity

    def get_bucket(self, key):
        hash_index = self._hash(key)
        return self.table[hash_index]

    def get_table(self):
        return self.table

    def get_value(self, key):
        bucket = self.get_bucket(key)
        return key, bucket.get_value(key) if bucket != "ERROR" else "ERROR"

    def put(self, key, value):
        bucket = self.get_bucket(key)
        result = bucket.put(key, value)
        self.size += 1
        if self.capacity * self.fullness <= self.size:
            self.__resize()
        return result

    def update_value(self, key, new_value):
        bucket = self.get_bucket(key)
        result = bucket.update_value(key, new_value)
        return result

    def delete_key(self, key):
        bucket = self.get_bucket(key)
        result = bucket.delete_item(key)
        return result

    def __resize(self):
        self.capacity = self.capacity * 2
        copy_table = self.table
        self.table = []
        self.size = 0
        for _ in range(self.capacity):
            self.table.append(LinkedList())

        for bucket in copy_table:
            if bucket.head is None: continue
            for node in bucket.get_items():
                self.put(node.key, node.value)

        del copy_table


def func(n, commands):
    res = []
    hash_table = HashTable()
    for command in commands:
        result = True
        com = command.split()
        if com[0] == "ADD":
            result = hash_table.put(com[1], com[2])
        elif com[0] == "DELETE":
            result = hash_table.delete_key(com[1])
        elif com[0] == "UPDATE":
            result = hash_table.update_value(com[1], com[2])
        elif com[0] == "PRINT":
            result = hash_table.get_value(com[1])
            if result[1]:
                res.append(" ".join(result))
            result = result[1]

        if not result:
            res.append("ERROR")
    return res


name, solution, tests = task13()

solution[name] = func

universal_test_system(solution, tests)