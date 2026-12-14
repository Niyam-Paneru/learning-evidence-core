# Failure modes

## Assisted work is promoted as mastery
The learner succeeds with material help. Response: record practice evidence, not independent mastery.

## Two rapid successes look durable
Correct attempts happen minutes apart. Response: require spacing before durable mastery.

## Project completion inflates prerequisites
A large project is completed with help and all underlying skills are marked mastered. Response: project evidence does not auto-promote every prerequisite.

## Old mastery is treated as permanent
Evidence ages without a retention check. Response: move to refresh-due.

## Wrong independent attempt disappears
Only successful attempts are considered. Response: the mastery logic still distinguishes practice state from qualifying success.

## Unrelated evidence leaks across skills
Success in one topic affects another. Response: mastery is computed per skill.

## Future evidence changes an earlier state
A clock error or a historical query includes attempts dated after the evaluation time. Response: compare UTC instants and use only attempts at or before the timezone-aware `now`; future successes cannot promote or refresh that state. Ordering, spacing, and recency also use elapsed UTC time so repeated or skipped local hours do not change the result.

## A failed attempt counts as success

Python treats the string `"false"` as truthy. An attempt requires boolean flags, an integer help level and a timestamp with a timezone. This catches malformed imports before they affect a learner’s record.
