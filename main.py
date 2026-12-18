from patient import Patient
from structures import SortedArray, MaxHeap, HashTable


# Xəstələrin məlumatları
patients = [
    Patient("TEST000001", "Aysel", 9, "10:00", "Headache", 1),
    Patient("TEST000002", "Murad", 10, "10:05", "Accident", 2),
    Patient("TEST000003", "Leyla", 8, "10:10", "Fever", 3),
    Patient("TEST000001", "Aysel", 7, "14:30", "Fever", 4),
]


# BASELINE SYSTEM
baseline_queue = SortedArray()
baseline_history = []


# OPTIMIZED SYSTEM
optimized_queue = MaxHeap()
optimized_history = HashTable()


# Xəstələri hər iki sistemə əlavə edirik
for patient in patients:

    # Baseline
    baseline_queue.insert(patient)
    baseline_history.append(patient)

    # Optimized
    optimized_queue.insert(patient)
    optimized_history.add(patient.fin, patient)


# LINEAR SEARCH
def linear_search_history(fin):
    result = []

    for patient in baseline_history:
        if patient.fin == fin:
            result.append(patient)

    return result


# SİSTEMLƏRİN NƏTİCƏLƏRİ
print("===== BASELINE SYSTEM =====")

while len(baseline_queue) > 0:
    print(baseline_queue.get_most_urgent())


print("\n===== OPTIMIZED SYSTEM =====")

while len(optimized_queue) > 0:
    print(optimized_queue.get_most_urgent())


# XƏSTƏ TARİXÇƏSİ
print("\n===== BASELINE HISTORY =====")

for patient in linear_search_history("TEST000001"):
    print(patient)


print("\n===== OPTIMIZED HISTORY =====")

history = optimized_history.search("TEST000001")

if history:
    for patient in history:
        print(patient)