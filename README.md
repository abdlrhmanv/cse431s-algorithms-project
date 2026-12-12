# CSE431s (UG2023) - Design and Analysis of Algorithms

**Ain Shams University — Faculty of Engineering — Computer Engineering and Software Systems Program**

This repository contains the Python implementations and test cases for all eight tasks of the 2026/2027 course project.

[Course on LMS](https://lms.eng.asu.edu.eg/course/view.php?id=20537#section-6)

## Project Structure

```text
cse431s-algorithms-project/
├── README.md
├── src/
│   ├── task1_coin_removal.py          # Greedy
│   ├── task2_domino_tiling.py         # Brute Force
│   ├── task3_security_switches.py     # Decrease and Conquer
│   ├── task4_point_coloring.py        # Iterative Improvement
│   ├── task5_round_table.py           # Dynamic Programming (Held-Karp)
│   ├── task6_killing_squares.py       # Dynamic Programming (Bitmask DP)
│   ├── task7_poisoned_wine.py         # Divide and Conquer
│   └── task8_colored_tromino.py       # Divide and Conquer
└── tests/
    ├── test_task1_coin_removal.py
    ├── test_task2_domino_tiling.py
    ├── test_task3_security_switches.py
    ├── test_task4_point_coloring.py
    ├── test_task5_round_table.py
    ├── test_task6_killing_squares.py
    ├── test_task7_poisoned_wine.py
    ├── test_task8_colored_tromino.py
    └── run_all_tests.py
```

## Run the Tests

Run the tests for all eight tasks from the repository root. The runner uses the Python standard library, so there are no packages to install.

```bash
python3 tests/run_all_tests.py
```

All test files use `unittest`. Run any task individually by passing its test module to `unittest`.

```bash
python3 -m unittest -v tests.test_task2_domino_tiling
python3 -m unittest -v tests.test_task6_killing_squares
```

## Use a Solver

Import the task function from its module. Each module explains the problem, algorithm, and complexity. The function docstring specifies accepted inputs, output format, and input errors where applicable.

```python
from src.task2_domino_tiling import tileDominoes

possible, cells = tileDominoes(2, (0, 0), (0, 1))
print(possible, cells)  # True [(1, 0), (1, 1)]
```

In Task 2, every two consecutive coordinates in the returned list represent one domino.

## Task & Technique Matrix

| Task | Problem | Function Signature | Assigned Technique |
| :--- | :--- | :--- | :--- |
| 1 | Coin Removal | `removeCoins(n, coins)` | Greedy |
| 2 | Domino Tiling | `tileDominoes(n, missing1, missing2)` | Brute Force |
| 3 | Security Switches | `turnOffSwitches(n)` | Decrease and Conquer |
| 4 | Point Coloring | `colorPoints(n, points)` | Iterative Improvement |
| 5 | King Arthur's Round Table | `seatKnights(n, friends)` | Dynamic Programming |
| 6 | Killing Squares | `breakAllSquares(n)` | Dynamic Programming |
| 7 | Poisoned Wine | `designWineTests(testers)` | Divide and Conquer |
| 8 | Colored Tromino Tiling | `tileTromino(n, missingRow, missingCol)` | Divide and Conquer |
