
import time

from patient import Patient
from structures import SortedArray, MaxHeap, HashTable
def create_patients(n):
    patients = []

    for i in range(n):
        patient = Patient(
            f"TEST{i:08d}",
            f"Patient {i}",
            (i % 10) + 1,
            "10:00",
            "Test",
            i
        )

        patients.append(patient)

    return patients


def benchmark_sorted_array(patients):
    queue = SortedArray()

    start = time.perf_counter()

    for patient in patients:
        queue.insert(patient)

    insert_time = time.perf_counter() - start

    start = time.perf_counter()

    while len(queue) > 0:
        queue.get_most_urgent()

    remove_time = time.perf_counter() - start

    return insert_time, remove_time


def benchmark_max_heap(patients):
    heap = MaxHeap()

    start = time.perf_counter()

    for patient in patients:
        heap.insert(patient)

    insert_time = time.perf_counter() - start

    start = time.perf_counter()

    while len(heap) > 0:
        heap.get_most_urgent()

    remove_time = time.perf_counter() - start

    return insert_time, remove_time


def benchmark_linear_search(patients, target_fin, repetitions=1000):
    start = time.perf_counter()

    for _ in range(repetitions):
        result = None

        for patient in patients:
            if patient.fin == target_fin:
                result = patient

    search_time = time.perf_counter() - start

    return search_time

def benchmark_hash_search(patients, target_fin, repetitions=1000):
    table = HashTable()

    for patient in patients:
        table.add(patient.fin, patient)

    start = time.perf_counter()

    for _ in range(repetitions):
        result = table.search(target_fin)

    search_time = time.perf_counter() - start

    return search_time

if __name__ == "__main__":

    sizes = [1000, 10000, 100000]
    repetitions = 1000

  
    print("EMERGENCY PRIORITY MANAGEMENT SYSTEM")
    print("BENCHMARK RESULTS")
    

    for n in sizes:

        patients = create_patients(n)

        sorted_insert, sorted_remove = benchmark_sorted_array(patients)

        heap_insert, heap_remove = benchmark_max_heap(patients)
        target_fin = patients[-1].fin

        linear_time = benchmark_linear_search(
            patients, target_fin, repetitions
        )

        hash_time = benchmark_hash_search(
            patients, target_fin, repetitions
        )
        print(f"\nPATIENT COUNT: {n:,}")
        print("-" * 65)

        print("QUEUE OPERATIONS:")

        print(
            f"SortedArray | Insert: {sorted_insert:.6f}s "
            f"| Remove: {sorted_remove:.6f}s"
        )

        print(
            f"MaxHeap     | Insert: {heap_insert:.6f}s "
            f"| Remove: {heap_remove:.6f}s"
        )

        print("\nFIN SEARCH OPERATIONS:")
        print(f"Repetitions: {repetitions}")

        print(f"Linear Search: {linear_time:.6f}s")
        print(f"Hash Table:    {hash_time:.6f}s")


    print("BENCHMARK COMPLETED")
  
