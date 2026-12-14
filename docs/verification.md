# Verification

Run from the repository root with Python 3.10+. No test dependencies are required.

```bash
PYTHONPATH=src python -m unittest discover -s tests
python -m compileall -q src
PYTHONPATH=src python -m learning_evidence.demo
```

Windows PowerShell:

```powershell
$env:PYTHONPATH = "src"
python -m unittest discover -s tests
python -m learning_evidence.demo
```

The behavior suite checks the evidence-state journey, skill isolation, spacing, configurable thresholds, and the rule that a later correct independent success refreshes recency after durable evidence exists.

Time-boundary regressions check that future attempts neither create current mastery nor refresh old evidence, and that a naive evaluation timestamp is rejected. Repeated and skipped daylight-saving hours exercise UTC ordering, elapsed spacing, and recency. Those four timezone cases skip if the host has no IANA timezone database; the remaining tests still run. The fixed demo prints the progression from `unseen` through practice and independent evidence to `refresh_due`, then an independent refresh.

CircleCI runs the behavior suite, synthetic walkthrough, and lightweight public-proof file checks. A CI configuration being present is not evidence that a particular commit passed; use the current GitHub check status for that claim.

The [historical query tests](../tests/test_historical_mastery.py) check cutoffs, and the [input tests](../tests/test_input_validation.py) reject malformed records. The [elapsed time tests](../tests/test_elapsed_time.py) cover repeated and skipped hours. They skip if the IANA timezone database is unavailable.
