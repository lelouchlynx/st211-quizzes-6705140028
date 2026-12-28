# Week 8: Code Coverage

This folder contains lab exercises for Week 8 of **ST211 Automated Software Testing**, focusing on measuring statement and branch coverage with `pytest-cov` / `coverage` and identifying untested execution paths.

---

## Folder Structure

```text
week_08/
├── README.md
└── coverage-lab/                         # Code coverage lab workspace
    ├── access1.py                        # Role and active-status access control helper (check_access)
    ├── shipping.py                       # Shipping cost & free-shipping eligibility logic
    ├── test_access1.py                   # Initial access control tests
    ├── test_access1_complete.py          # Expanded access control test combinations
    ├── test_access1_weak.py              # Weak test example for coverage discussion
    ├── test_shipping.py                  # Basic and express shipping tests
    └── test_shipping_complete.py         # Expanded shipping & free-shipping eligibility tests
```

---

## Key Topics Covered

1. **Shipping Cost & Eligibility Coverage (`shipping.py`, `test_shipping.py`, `test_shipping_complete.py`)**
   - `calculate_shipping(weight, express=False)`: Validates positive weight, applies base weight rate, optional express multiplier, and heavy-package surcharge (`weight > 100`).
   - `free_shipping_eligible(order_total)`: Checks whether an order meets the `>= 100` threshold for free shipping.
   - Compares partial vs. expanded branch and edge-case tests.

2. **Statement vs. Branch Coverage (`access1.py`, `test_access1.py`, `test_access1_weak.py`, `test_access1_complete.py`)**
   - `check_access(user_role, is_active)`: Demonstrates how statement coverage differs from branch coverage and assertion quality across role/active-status combinations.

3. **Measuring Code Coverage**
   - Running `pytest-cov` with `--cov`, `--cov-branch`, `--cov-report=term-missing`, and HTML reports to inspect uncovered lines and branch outcomes.

---

## Running Tests with Coverage

Run pytest with coverage inside the `coverage-lab/` directory:

```bash
cd coverage-lab
pytest --cov=shipping --cov-branch --cov-report=term-missing -v
pytest --cov=access1 --cov-branch --cov-report=term-missing -v
```
