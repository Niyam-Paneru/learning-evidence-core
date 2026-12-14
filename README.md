# Learning Evidence Core

I solved the exercise with someone telling me exactly what to type. We’ve established that my keyboard works.

This Python library tracks what a learner did with help, what they later solved independently, and whether they could still do it a day later.

**[Follow one learner’s history](RUN.md#run-one-learning-history)** · [See how the rules work](src/learning_evidence/mastery.py)

In the example, one independent success qualifies the skill. A second, spaced-out success makes it durable under the sample policy. Jump ahead 31 days and a refresher is due.

[Try the clock tests](tests/test_elapsed_time.py) for a tricky case. Solving a problem at noon on two consecutive days can leave you an hour short of 24 hours when the clocks spring forward.
