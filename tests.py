from patient import Patient
from structures import SortedArray, MaxHeap, HashTable
def create_patient(fin, urgency, arrival):
    return Patient(
        fin,
        "Test Patient",
        urgency,
        "10:00",
        "Test",
        arrival
    )

def test_empty_queue():
    sorted_array = SortedArray()
    heap = MaxHeap()

    assert sorted_array.get_most_urgent() is None
    assert heap.get_most_urgent() is None

def test_single_patient():
    heap = MaxHeap()
    patient = create_patient("TEST000001", 8, 1)

    heap.insert(patient)

    assert heap.get_most_urgent() == patient

def test_priority_order():
    heap = MaxHeap()

    p1 = create_patient("TEST000001", 5, 1)
    p2 = create_patient("TEST000002", 10, 2)
    p3 = create_patient("TEST000003", 7, 3)

    heap.insert(p1)
    heap.insert(p2)
    heap.insert(p3)

    assert heap.get_most_urgent() == p2

def test_same_priority():
    heap = MaxHeap()

    p1 = create_patient("TEST000001", 9, 1)
    p2 = create_patient("TEST000002", 9, 2)

    heap.insert(p1)
    heap.insert(p2)

    assert heap.get_most_urgent() == p1

def test_duplicate_fin():
    table = HashTable()

    p1 = create_patient("TEST000001", 9, 1)
    p2 = create_patient("TEST000001", 7, 2)

    table.add(p1.fin, p1)
    table.add(p2.fin, p2)

    result = table.search("TEST000001")

    assert len(result) == 2

def test_unknown_fin():
    table = HashTable()

    assert table.search("TEST999999") is None

def test_many_patients():
    heap = MaxHeap()

    for i in range(100):
        patient = create_patient(
            f"TEST{i:06d}",
            (i % 10) + 1,
            i
        )
        heap.insert(patient)

    previous_priority = None

    while len(heap) > 0:
        patient = heap.get_most_urgent()
        current_priority = patient.get_priority()

        if previous_priority is not None:
            assert current_priority <= previous_priority

        previous_priority = current_priority
if __name__ == "__main__":
    tests = [
        test_empty_queue,
        test_single_patient,
        test_priority_order,
        test_same_priority,
        test_duplicate_fin,
        test_unknown_fin,
        test_many_patients
    ]

    for test in tests:
        test()
        print(f"PASS: {test.__name__}")

    print("All 7 tests passed!")