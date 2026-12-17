# Customer escalation

Individual coursework · DataRobot · NLP · AutoML

**0.9233 holdout AUC**

## Which incoming messages need a person?

I evaluated a leaderboard of 10 models using 50,000 messages. Light gradient boosted trees with early stopping achieved 0.2637 holdout log loss.

## Result

At a threshold of 0.3446, the classifier identified 1,224 of 1,605 escalations in 8,000 validation messages. Precision was 70.63% and recall was 76.26%.

[Read the runnable example](../analysis/escalation.py)

## Choosing a routing policy

The team handling inbound messages needs two queues. A person should see messages that need attention, while a bot handles routine requests. I selected escalate as the binary target in DataRobot Workbench and used the model leaderboard to evaluate how well candidate models ranked requests.

## What the queue would look like

On the validation sample, the chosen threshold sent 1,733 messages to review. Of these, 509 were false alarms. Another 381 cases that needed escalation stayed in the automated queue. A manager with spare capacity could test a lower threshold and measure the extra work per additional case caught. The holdout AUC measures ranking across thresholds.

## Where did the 8,000 messages go?

The team would review 21.66% of validation messages at the selected cutoff. Choose a queue to trace the counts and see what an operator would need to manage.

| Measure | Validation messages by outcome |
| --- | ---: |
| Correctly escalated | 1,224 |
| Routine sent to review | 509 |
| Correctly automated | 5,886 |
| Missed escalation | 381 |

### Human review

**1,733 messages**

The model routed 1,224 genuine escalations and 509 routine messages here. Precision answers a staffing question. How often does opening a flagged message uncover a real escalation?

> 1,224 ÷ 1,733 = 70.63% precision

### Automated queue

**6,267 messages**

Of these, 5,886 were routine messages and 381 required escalation. Sampling from this queue would help detect customer issues that never reach a human agent.

> 6,267 − 381 = 5,886 routine messages

### All escalations

**1,605 messages**

Counting across both queues changes the denominator. Recall measures how much of the actual escalation workload reached a person, regardless of how many routine requests were also flagged.

> 1,224 ÷ 1,605 = 76.26% recall

## Next check

Before changing the cutoff I would ask how many daily reviews the team can complete and how costly a missed escalation is. Recomputing another cutoff requires the original prediction scores.

## Evidence and scope

DataRobot validation confusion matrix, threshold 0.3446. The holdout ranking score comes from a separate evaluation.

[All projects](../README.md)
