# metis-proving-ground

A deliberately trivial repo whose only purpose is to prove the Metis supervisor loop
(INGEST → BUILD → TEST → retry → PR → Telegram sign-off) works end-to-end.
The coding task is intentionally easy; the LOOP is what's under test.

## Test command
```
python3 -m pytest -q
```
Ground truth = the pytest exit code (0 = pass).
