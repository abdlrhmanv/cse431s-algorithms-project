# EED461: Design and Analysis of Algorithms (2026/2027)

**Ain Shams University — Faculty of Engineering — Computer Engineering and Software Systems Program**

This repository contains the complete Python implementation, automated test suite, technical report content, and presentation blueprint for all 8 algorithmic tasks of the EED461 project, strictly adhering to each task's assigned algorithmic technique and exact function signature.

## Project Structure

```text
eed461-algorithms-project/
├── README.md
├── src/
│   ├── __init__.py
│   ├── task1_coin_removal.py          # Greedy
│   ├── task2_domino_tiling.py         # Brute Force
│   ├── task3_security_switches.py     # Decrease and Conquer
│   ├── task4_point_coloring.py        # Iterative Improvement
│   ├── task5_round_table.py           # Dynamic Programming (Held-Karp)
│   ├── task6_killing_squares.py       # Dynamic Programming (Bitmask DP)
│   ├── task7_poisoned_wine.py         # Divide and Conquer
│   └── task8_colored_tromino.py       # Divide and Conquer
├── tests/
│   ├── test_task2_domino_tiling.py
│   ├── test_task3_security_switches.py
│   └── run_all_tests.py               # Automated test suite (26 verified test cases)
└── docs/
    ├── EED461_Project_Report.md       # Deliverable 2: PDF Report content
    └── EED461_Presentation_Blueprint.md # Deliverable 3: PowerPoint (.pptx) blueprint
```

## Running the Automated Test Suite

Run Task 2 and Task 3 independently from the repository root.

```bash
python3 -m unittest -v tests.test_task2_domino_tiling
python3 -m unittest -v tests.test_task3_security_switches
```

Run the full project harness after all task modules have been integrated.

```bash
python tests/run_all_tests.py
```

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
