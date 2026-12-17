# Instagram engagement

Three-person course project · Python · statsmodels · OLS · VIF

**19,681 posts**

## Do the same signals explain likes and comments?

We compared six regressions across the full sample and micro and macro influencer groups. We checked coefficients and multicollinearity.

## Result

The fitted model explained 55.5% of variation in likes and 15.1% in comments. Within-group fits were weaker. These associations do not establish causation.

## Separating audience reach from engagement

Our team fitted one model for likes and another for comments, then repeated the process for micro and macro influencers using a 50,000-follower boundary. We examined mentions, tags, text length and posting patterns and used variance inflation factors to check overlap between predictors.

## Why segmenting changed the interpretation

Within the micro and macro groups the likes models explained 4.5% and 14.1% of the variation, respectively. The overall relationship is a poor guide to differences between similar-sized accounts. I would compare creators within audience bands and evaluate comments separately from likes.

## What changes when audiences are similar?

A large account has more potential viewers. Fitting the same question within audience bands helps reveal how much the overall relationship depends on differences between accounts.

| Measure | Likes · explained variance |
| --- | ---: |
| All accounts | 55.5% |
| Micro | 4.5% |
| Macro | 14.1% |

### All accounts

**55.5% for likes**

The comments model explained only 15.1% of variation. Treating likes and comments as a single engagement outcome would obscure that difference.

> Likes R² 0.555 · Comments R² 0.151

### Micro creators

**4.5% for likes**

Below the 50,000-follower boundary, caption length and posting time are candidates for further tests. Most variation remains unexplained, so those features alone offer little basis for ranking creators.

> Within-group likes R² 0.045

### Macro creators

**14.1% for likes**

The report highlights posting period, month and caption structure. Seasonal campaigns can affect both publishing time and audience response, making a timing effect difficult to isolate.

> Within-group likes R² 0.141

## Next check

A follow-up experiment could rotate posting times within each creator and compare comments per thousand impressions. That would require impression data and a planned schedule.

## Evidence and scope

MKT 568 midterm report and notebook. Percentages show in-sample explained variance.

[All projects](../README.md)
