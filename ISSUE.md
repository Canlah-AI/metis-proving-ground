## Agent Spec
**Intent:** Implement the `sum_list` function in `src/calc.py` so the existing test suite passes.
**In scope:** Editing the body of `sum_list` in `src/calc.py` only.
**Out of scope:** Do NOT modify any file under `tests/`, `pyproject.toml`, or `README.md`. Do NOT add dependencies.
**Acceptance:** `python3 -m pytest -q` exits 0 (all tests green).
**Definition of done:** A feature branch pushed + a PR opened against `main`. Do not merge to main.
**If unsure:** the contract is fully specified by `tests/test_calc.py`; do not invent extra behavior. If something is genuinely ambiguous, state the assumption in the PR body rather than guessing silently.

## Gherkin acceptance criteria
```gherkin
Feature: sum_list returns the sum of a list of numbers

  Scenario: empty list
    Given an empty list
    When sum_list is called
    Then it returns 0

  Scenario: list of integers
    Given the list [1, 2, 3]
    When sum_list is called
    Then it returns 6

  Scenario: list of floats
    Given the list [0.5, 1.5]
    When sum_list is called
    Then it returns 2.0

  Scenario: list with negatives
    Given the list [-2, 2, -3]
    When sum_list is called
    Then it returns -3
```
