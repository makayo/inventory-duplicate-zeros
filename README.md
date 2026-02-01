# Inventory Management System – Duplicate Zeros In-Place Algorithm

## Overview

This project implements an efficient **in-place inventory update algorithm**. For every product with a stock count of **zero**, the system duplicates that entry (representing a restock order) and shifts the remaining elements to the right **without using extra memory**.

This solution is optimized for:

* **Time efficiency:** O(n)
* **Space efficiency:** O(1) extra space

The project includes:

* A fully implemented Python solution
* Edge-case handling
* Automated unit testing
* Algorithm flow diagrams for clarity

---

## Problem Statement

Given an array `inventory` where each element represents the stock count of a product:

* Every occurrence of `0` indicates an out-of-stock item.
* Each `0` must be **duplicated in-place**.
* All elements to the right must be shifted.
* The array size remains fixed.

### Example

**Input:**

```
[4, 0, 1, 3, 0, 2, 5, 0]
```

**Output:**

```
[4, 0, 0, 1, 3, 0, 0, 2]
```

---

## Solution Strategy

The algorithm uses a **two-pass approach**:

### Pass 1 — Zero Counting & Boundary Detection

We determine how many zeros can be duplicated **without exceeding array bounds**.

### Pass 2 — Reverse In-Place Shifting

We shift elements **from right to left**, duplicating zeros as we go.

This prevents overwriting values before they are processed.

---

## Algorithm Flow Diagram

### High-Level Flow

```
START
  ↓
Count duplicatable zeros
  ↓
Compute final write positions
  ↓
Backward traversal + shifting
  ↓
Duplicate zeros in-place
  ↓
END
```

---

## Detailed Logic Flowchart

```
              ┌─────────────────────┐
              │   Start Algorithm   │
              └──────────┬──────────┘
                         ↓
              ┌─────────────────────┐
              │  Initialize counters │
              └──────────┬──────────┘
                         ↓
              ┌────────────────────────────┐
              │ Count zeros within bounds  │
              └──────────┬──────────┬──────┘
                         ↓          ↓
                    Zero found?   No zero
                         ↓
              ┌────────────────────────────┐
              │ Check boundary condition   │
              └──────────┬──────────┬──────┘
                         ↓          ↓
                   Edge case?     Normal zero
                         ↓
              ┌────────────────────────────┐
              │ Adjust last index          │
              └──────────┬──────────┘
                         ↓
              ┌────────────────────────────┐
              │ Reverse traversal          │
              └──────────┬──────────┬──────┘
                         ↓          ↓
                    Zero?         Non-zero
                         ↓             ↓
               Duplicate twice      Shift once
                         ↓             ↓
                         └───────► Continue loop
                                      ↓
                                   Finished
                                      ↓
                                    End
```

---

## Implementation Overview

The full source code and unit tests are included directly in this repository for clarity and review. This README focuses on **explaining the algorithm, design decisions, and flow diagrams**, allowing reviewers and interviewers to quickly understand the logic without duplicating the full source listing.

---

## Unit Testing

Comprehensive test coverage ensures correctness across all edge cases:

### Test Scenarios

* Standard case
* No zeros
* All zeros
* Trailing zero at array boundary
* Zero near array edge

### Sample Test Output

```
==============================
✨ ALL TESTS PASSED! ✨
==============================
Ran 5 tests in 0.000s
```

---

## Time & Space Complexity

| Metric           | Value               |
| ---------------- | ------------------- |
| Time Complexity  | **O(n)**            |
| Space Complexity | **O(1)** (in-place) |

---

## Why This Approach Is Optimal

* Avoids creating auxiliary arrays
* Prevents overwriting by using backward traversal
* Handles all edge conditions safely
* Production-quality in-place algorithm

---

## How to Run

```bash
python inventory_manager.py
python test_inventory_manager.py
```

---

## Author Notes

This project demonstrates:

* In-place array manipulation
* Defensive edge-case handling
* Algorithm optimization
* Professional testing practices

---