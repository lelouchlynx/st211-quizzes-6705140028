# Week 7: Mocking & Test Doubles

This folder contains lab exercises and practical tasks for Week 7 of **ST211 Automated Software Testing**, focusing on isolating dependencies, `unittest.mock.Mock`, patching with `@patch` and context managers, configuring `return_value` / `side_effect`, and verifying mock interactions.

---

## Folder Structure

```text
week_07/
├── README.md
├── Mock_Exercises/                       # Lab worksheet & introductory mock exercise
│   ├── Lab_Mock_Objects.pdf              # Completed Mock Objects lab worksheet
│   └── test_mock_basics.py               # Introductory Mock object behavior test
└── mock_lab/                             # Mocking & test doubles lab exercises
    ├── date_utils.py                     # Year and report-name helper functions
    ├── notifications.py                  # Email notification helpers (smtplib)
    ├── payment.py                        # PaymentGateway and OrderProcessor classes
    ├── return_values.py                  # UserService database lookup helper
    ├── test_date_utils.py                # Patching functions with @patch decorator
    ├── test_mock_basics.py               # Mock return values, arbitrary calls, and attributes
    ├── test_notifications.py             # Patching external calls using context managers
    ├── test_payment.py                   # Dependency injection with Mock()
    ├── test_return_values.py             # Using return_value and side_effect sequences
    ├── test_verify_calls.py              # Verifying calls with assert_called / assert_called_once
    ├── test_verify_payments.py           # Verifying call arguments with assert_called_once_with
    ├── test_weather.py                   # Patching weather.get_temperature with @patch
    └── weather.py                        # Temperature and weather description helpers
```

---

## Key Topics Covered

1. **Mock Object Basics (`test_mock_basics.py`, `Mock_Exercises/`)**
   - Understanding how `Mock()` dynamically creates attributes and methods, stores attributes, and returns configured values.

2. **Dependency Injection (`payment.py`, `test_payment.py`)**
   - Passing a `Mock()` collaborator into `OrderProcessor` instead of invoking a real `PaymentGateway`.

3. **Controlling Responses (`return_values.py`, `test_return_values.py`)**
   - Configuring fixed outputs with `return_value` and sequential outputs across calls with `side_effect=[...]`.

4. **Patching Dependencies (`notifications.py`, `date_utils.py`, `weather.py`)**
   - Temporarily replacing imported or module-level dependencies using `with patch(...)` context managers and `@patch(...)` decorators.

5. **Verifying Interactions (`test_verify_calls.py`, `test_verify_payments.py`)**
   - Asserting how mocked dependencies were called using `assert_called()`, `assert_called_once()`, and `assert_called_once_with(...)`.

---

## Running Tests

Run pytest inside the `mock_lab/` (or `Mock_Exercises/`) directory so local module imports resolve cleanly and the two `test_mock_basics.py` files do not collide:

```bash
cd mock_lab
pytest -v
```
