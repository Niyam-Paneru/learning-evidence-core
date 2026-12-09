# Learning Evidence Core

If I solve a coding exercise with somebody telling me what to type, and it prints the right answer, I've demonstrated at least one skill: typing.

I wanted a learning log that doesn't confuse getting help with getting it. This Python module separates **assisted practice** from independently correct attempts, then checks whether the evidence is recent and repeated.

## Run one learning history

Requires **Python 3.10+**, with no third-party dependencies. All attempts in the example are synthetic.

```sh
git clone https://github.com/Niyam-Paneru/learning-evidence-core.git
cd learning-evidence-core
```

From the repository root, on Linux/macOS:

```sh
PYTHONPATH=src python -m learning_evidence.demo
```

Or Windows PowerShell:

```powershell
$env:PYTHONPATH = "src"
python -m learning_evidence.demo
```

Expected output:

```text
before_practice: unseen
assisted: practice
first_independent: qualified
spaced_independent: durable
after_31_days: refresh_due
refreshed_independently: durable
```

The [example](src/learning_evidence/demo.py) evaluates the same history at six fixed times. Future attempts cannot establish or refresh an earlier state. No student records are loaded and nothing is saved.

## How much of that solution was mine?

| What happened by the evaluation time | State returned by `mastery_for()` |
| --- | --- |
| No attempts | unseen |
| An attempt was helped or not independently correct | practice evidence |
| Correct, independently, once | qualified |
| Enough independent successes separated in time | potentially durable |
| Repeated, spaced evidence exists, but the latest independent success is past the refresh window | refresh_due |

The default policy requires **two independent successes at least one day apart** and checks a **30-day refresh window**. Those are configurable **software defaults**, not a claim about how many hours human brains need to master Python.

An assisted solution can be useful practice, but it can't count as independent mastery evidence. Nor does proving one skill magically unlock evidence for another.

Pass `Attempt` objects to `mastery_for(skill, attempts, now=...)`. Attempt times and `now` must be timezone-aware. The function filters by skill and evaluation time, then applies correctness, assistance, spacing, and recency rules. Override `min_independent_successes`, `min_spacing`, or `refresh_after` when your application needs a different explicit policy.

`classify_attempt()` describes assistance: an unassisted attempt is `qualifying` even if incorrect. `mastery_for()` separately requires `correct=True` before counting it as a success. Correctness and help level are supplied by the caller, not inferred by this module.

Code: [mastery rules](src/learning_evidence/mastery.py), [attempt evidence](src/learning_evidence/evidence.py), [models](src/learning_evidence/models.py), and [tests](tests/). Run the standard-library test suite using the commands in [verification](docs/verification.md).

## Not a whole learning platform

No hosted lessons, login, student history service, or private Learning OS application is included. This is the **evidence rule engine**.

When a skill goes stale, it gets `refresh_due`. Not a punishment — just the system politely asking whether the knowledge still lives in your head or only in your notes. [Provenance](PROVENANCE.md).
