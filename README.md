
# Emergency Priority Management System

## Project Overview

This project implements an Emergency Priority Management System using fundamental data structures and algorithms.

The system manages patient registration, prioritizes patients according to medical urgency, and maintains patient visit history using FIN numbers.

## Objectives

- Prioritize patients based on urgency levels.
- Process patients in the correct order.
- Maintain patient history.
- Compare different data structures.
- Analyze algorithm performance through theoretical and empirical testing.

## Data Structures

### 1. Sorted Array
- Maintains patients in priority order.
- Uses binary search to determine insertion position.
- Retrieves the highest-priority patient from the end.

### 2. Max Heap
- Stores the highest-priority patient at the root.
- Uses heapify operations to maintain heap properties.
- Supports efficient insertion and removal.

### 3. Hash Table
- Uses separate chaining for collision handling.
- Stores patient visit histories by FIN.
- Automatically increases capacity when the load factor exceeds 0.75.

## Priority Rules

1. Patients with higher urgency levels are served first.
2. If two patients have equal urgency, the patient who arrived earlier is served first.

## Project Structure

```text
Mini_case/
│
├── patient.py
├── structures.py
├── main.py
├── tests.py
├── benchmark.py
├── README.md
└── .gitignore
```

## Testing

The project includes 7 test cases:

- Empty queue
- Single patient
- Priority ordering
- Equal urgency handling
- Duplicate FIN history
- Unknown FIN search
- Heap ordering with 100 patients

## Performance Analysis

Benchmarking is performed with:

- 1,000 patients
- 10,000 patients
- 100,000 patients

The following operations are measured:

- Sorted Array insertion and removal
- Max Heap insertion and removal
- Linear Search
- Hash Table search

## Technologies

- Python 3
- Git
- GitHub

## How to Run

Run the main program:

```bash
py main.py
```

Run tests:

```bash
py tests.py
```

Run performance benchmarks:

```bash
py benchmark.py
```

## Author

Fidan Mammadova

Computer Engineering Student
