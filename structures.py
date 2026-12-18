
class SortedArray:

    def __init__(self):
        self.data = []

    def insert(self, patient):
        key = patient.get_priority()

        left = 0
        right = len(self.data)

        while left < right:

            mid = (left + right) // 2

            if self.data[mid].get_priority() < key:
                left = mid + 1
            else:
                right = mid
        self.data.insert(left, patient)

    def get_most_urgent(self):

        if len(self.data) == 0:
            return None
        return self.data.pop()

    def linear_search(self, fin):

        for patient in self.data:

            if patient.fin == fin:
                return patient

        return None

    def __len__(self):
        return len(self.data)
class MaxHeap:
    def __init__(self):
        self.heap = []

    def insert(self, patient):
        self.heap.append(patient)
        self._sift_up(len(self.heap) - 1)

    def _sift_up(self, index):
        while index > 0:
            parent = (index - 1) // 2

            if self.heap[index].get_priority() > self.heap[parent].get_priority():
                self.heap[index], self.heap[parent] = (
                    self.heap[parent],
                    self.heap[index]
                )
                index = parent
            else:
                break

    def get_most_urgent(self):
        if not self.heap:
            return None

        if len(self.heap) == 1:
            return self.heap.pop()

        result = self.heap[0]
        self.heap[0] = self.heap.pop()
        self._sift_down(0)

        return result

    def _sift_down(self, index):
        size = len(self.heap)

        while True:
            largest = index
            left = 2 * index + 1
            right = 2 * index + 2

            if left < size and self.heap[left].get_priority() > self.heap[largest].get_priority():
                largest = left

            if right < size and self.heap[right].get_priority() > self.heap[largest].get_priority():
                largest = right

            if largest == index:
                break

            self.heap[index], self.heap[largest] = (
                self.heap[largest],
                self.heap[index]
            )

            index = largest

    def __len__(self):
        return len(self.heap)
class HashTable:
    def __init__(self, capacity=16):
        self.capacity = capacity
        self.size = 0
        self.buckets = [[] for _ in range(capacity)]

    def _hash(self, key):
        value = 0

        for char in key:
            value = (value * 31 + ord(char)) % self.capacity

        return value

    def add(self, fin, patient):
        index = self._hash(fin)
        bucket = self.buckets[index]

        for entry in bucket:
            if entry[0] == fin:
                entry[1].append(patient)
                return

        bucket.append([fin, [patient]])
        self.size += 1

        if self.size / self.capacity > 0.75:
            self._resize()

    def search(self, fin):
        index = self._hash(fin)

        for key, history in self.buckets[index]:
            if key == fin:
                return history

        return None

    def _resize(self):
        old_buckets = self.buckets

        self.capacity *= 2
        self.buckets = [[] for _ in range(self.capacity)]
        self.size = 0

        for bucket in old_buckets:
            for key, history in bucket:
                for patient in history:
                    self.add(key, patient)