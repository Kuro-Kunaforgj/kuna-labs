# Disaster severity

Project proposal · FEMA · Insurance analytics

**3 proposed classes**

## How could insurers prioritize disaster reviews?

I scoped a low, medium and high severity classifier using incident and regional data. I proposed a rule-based benchmark.

## Result

High-severity recall of 75% was a target. No trained model is claimed. Features used to define severity must be separated from predictors.

## Defining the decision

I proposed classifying historical FEMA declarations into three severity bands to prioritize regional review. Candidate inputs include incident type, duration, affected counties and assistance indicators. The intended users are insurance teams reviewing geographic exposure after an event.

## Designing the evaluation

The proposal sets goals of 75% recall and 0.70 F1 for severe events. A useful comparison would hold out recent disasters, keep counties from the same event together and compare against a fixed rule. Fields used to define the label must stay out of the predictors.

## Designing a test that reflects the decision date

An insurance reviewer needs an event-level priority when information is still arriving. The proposal starts with historical FEMA declarations and defines three severity bands. Explore the proposed checks before model fitting.

### Prediction time

**Freeze the available record**

A region and incident type may be available when an event is declared. Its final duration and full list of affected counties may emerge later. Each field needs an availability date before it can enter an early-warning model.

> Predictors must be observable by the review date

### Label design

**Low, medium or high**

If county coverage or assistance flags determine the label, including those same values as predictors would give the model part of the answer. I would document the label rule separately and remove the defining fields from training.

> Keep label construction separate from feature selection

### Evaluation

**75% recall goal**

With 100 truly severe events, the target requires identifying at least 75. The additional F1 goal of 0.70 places a constraint on how many lower-severity events can flood the priority queue.

> Recall = severe events identified ÷ all severe events

### Holdout

**Test on later events**

All counties belonging to one disaster should stay in a single partition. A time split then evaluates new events without allowing the same disaster to appear on both sides.

> Compare against a fixed severity rule on identical events

## Next check

A validation report should show missed severe events by region alongside the number sent for review. The proposed priority score would support triage. Estimating actual insured losses would require claims data.

## Evidence and scope

Disaster classification proposal. The performance thresholds are design goals. The example counts are hypothetical.

[All projects](../README.md)
