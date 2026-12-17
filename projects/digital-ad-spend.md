# Ad click prediction

WPI Team 7 · Classification · XGBoost · Cross-validation

**10 models compared**

## Can click probabilities inform ad allocation?

Our team analyzed 10,000 records, checked leakage and missing values, and compared classifiers using stratified evaluation.

## Result

Soft voting led the ten manually compared classifiers with 0.6831 ROC-AUC, 74.31% precision and 72.77% recall. A separate AutoML run reported 0.78588 ROC-AUC. The evaluation conditions may differ.

## Why the ranking matters

A campaign may have room for only a fraction of available impressions. We used a stratified 80/20 split and five-fold validation, removed identifiers and retained missingness indicators. We compared methods ranging from logistic regression to boosted trees and a soft voting ensemble.

## Choosing the right comparison

The voting approach combines probability estimates. In our manual comparison it ranked users most effectively by ROC-AUC. The dashboard lets a reviewer switch to precision, recall or F1. To estimate actual business value I would next compare clicks per fixed impression budget against a control campaign.

## Which model wins depends on the decision

Of 10,000 impressions, 6,500 resulted in clicks. A rule that predicts a click every time would be 65% accurate. Switch between objectives to see why the ranking matters.

| Measure | Missing fields · records |
| --- | ---: |
| Browsing history | 1,100 |
| Age | 1,000 |
| Income | 950 |
| Gender | 900 |

### Ranking

**0.6831 ROC-AUC**

Soft voting averaged model probabilities. Random forest reached 0.6798 on the same comparison, a gap of 0.0033. That small gap alone cannot establish a reliable advantage.

> Voting 0.6831 · Forest 0.6798 · XGBoost 0.6744

### Finding clicks

**97.46% recall**

Gradient boosting caught the highest fraction of clicks. Its precision was 65.99%, close to the overall click share. Showing an ad to almost everyone can recover many clicks while spending budget on low-value impressions.

> Gradient boosting · F1 0.7870

### Limiting waste

**74.31% precision**

Of the impressions the voting model classified as likely clicks, roughly three in four clicked. To plan a fixed-size campaign, I would sort scores and measure precision within the number of impressions the budget permits.

> Soft voting · Recall 72.77% · F1 0.7353

### Input quality

**1,100 missing histories**

Age was missing in 1,000 rows, income in 950 and gender in 900. These counts can overlap. Missingness indicators preserve the distinction between an unrecorded value and an observed one.

> 1,100 ÷ 10,000 = 11% missing browsing history

## Next check

To compare AutoML with the manual ensemble fairly, I would freeze the same test rows, use identical features and compare paired predictions. The separate AutoML score cannot establish improvement on its own.

## Evidence and scope

Team 7 model comparison and missing-value counts. Metrics below describe the manual benchmark.

[All projects](../README.md)
