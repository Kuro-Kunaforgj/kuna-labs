# Readmission classification

Academic evaluation memo · Logistic regression · Class weighting

**1.27% → 44.2% recall**

## What does accuracy hide when readmission is uncommon?

I compared a baseline with class-weighted logistic regression in a diabetes readmission case study.

## Result

The course report shows recall rising 42.93 percentage points, from 1.27% to 44.2%. F1 rose from 0.024 to 0.24. Precision fell from 43.9% to 16.9%, so teams would have more alerts to review for each true case. This was a retrospective exercise.

## Why accuracy was misleading

The initial logistic regression reached 88.7% accuracy while detecting only 1.27% of readmissions. Most encounters belonged to the larger group. I used class weighting to give more influence to missed readmissions during fitting and compared the resulting precision, recall and F1 scores.

## Interpreting the change

For every 100 actual readmissions, the reported recall translates to roughly 44 identified cases instead of one. Accuracy fell to 69.3%. A follow-up evaluation should compare alert volume at a fixed review capacity and use only data available at prediction time. The work was an academic analysis.

## Why a more sensitive model creates more work

The two fits use different class weights. Compare the reported metrics before deciding whether a larger review queue would be practical.

| Measure | Reported rates · baseline and weighted |
| --- | ---: |
| Baseline precision | 43.9% |
| Weighted precision | 16.9% |
| Baseline recall | 1.27% |
| Weighted recall | 44.2% |

### Sensitivity

**+42.93 percentage points**

Giving more weight to the minority class increased the share of readmissions detected. With 1,000 actual positives, the reported rates correspond to roughly 13 detections with the baseline and 442 with weighting.

> 44.20% − 1.27% = 42.93 points

### Review workload

**16.9% precision**

A team reviewing 100 flagged encounters would find about 17 positives with weighting, compared with about 44 at baseline. Flagged encounters and actual readmissions are different populations.

> Weighted · 1 ÷ 0.169 ≈ 5.9 alerts per true positive

### Overall balance

**F1 rose to 0.24**

The F1 score combines precision and recall. Its improvement from 0.024 reflects the gain in sensitivity even as overall accuracy fell from 88.7% to 69.3%.

> F1 = 2 × precision × recall ÷ (precision + recall)

## Next check

I would compare the two ranked lists at the same review capacity and hold out later encounters by patient. This exercise evaluates model behavior and does not establish clinical benefit.

## Evidence and scope

Retrospective diabetes readmission evaluation memo. Counts below illustrate the reported rates.

[All projects](../README.md)
