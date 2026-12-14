# Learning Evidence Core — local guide

[Back to the project](README.md)

## Run one learning history

With Git and Python 3.10+, run the local example. It uses only the standard library.

```sh
git clone https://github.com/Niyam-Paneru/learning-evidence-core.git
cd learning-evidence-core/src
python -m learning_evidence.demo
```

| Evidence for one skill | State in the example |
| --- | --- |
| Solved with help | `practice` |
| Solved independently once | `qualified` |
| Solved independently again after sufficient spacing | `durable` |
| Checked 31 days later | `refresh_due` |
| A fresh independent success | `durable` |

## Change the policy

The defaults require two independent successes at least a day apart and use a 30-day refresh window. You can change all three in `mastery_for()`. The labels describe this rule set. A learner’s actual mastery needs evidence beyond a software label.

Pass an explicit timezone for each timestamp. Use booleans for `correct` and `project_completion`, and a non-negative integer for `help_level`. When you ask about a past date, attempts after that instant are excluded.
 [Runnable history](src/learning_evidence/demo.py) · [Mastery rules](src/learning_evidence/mastery.py) · [Test cases](docs/verification.md)
