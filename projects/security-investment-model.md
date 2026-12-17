# Security investment model

ABC Software classroom scenario · Excel · Loss expectancy · Cost-benefit analysis

**12 risk categories**

## Which controls justify their cost?

I calculated annual exposure from incident cost and frequency, then compared expected losses and control costs.

## Result

Recalculated annual net benefit is $183,500 using $567,500 initial loss, $214,000 residual loss and $170,000 costs. These are modeled assumptions.

## Turning incident frequency into cost

For the ABC Software exercise I multiplied loss per incident by annual frequency. For example, a $5,000 weekly programming error implies $260,000 in annual exposure. The proposed control reduces that estimate to $130,000 and costs $20,000 annually.

## Choosing investments

The example yields a modeled net benefit of $110,000. I applied the same calculation to all twelve categories. The combined portfolio can have a positive result even when individual safeguards cost more than their estimated loss reduction. The chart shows loss estimates before control costs.

## Where the modeled benefit comes from

The spreadsheet compares expected annual losses before and after safeguards. The cost of running a safeguard is an additional expense. Select a step to reconcile the portfolio.

| Measure | Annual scenario comparison |
| --- | ---: |
| Initial exposure | $567,500 |
| Residual loss | $214,000 |
| Safeguards | $170,000 |
| Net benefit | $183,500 |

### Initial exposure

**$567,500**

Annualizing each scenario puts routine errors and infrequent events on the same scale. A $5,000 error every week alone contributes about 46% of the initial exposure across the twelve categories.

> $5,000 × 52 = $260,000

### Avoided losses

**$353,500**

The model leaves $214,000 of expected losses after safeguards. The difference measures gross reduction before paying for controls.

> $567,500 − $214,000 = $353,500

### Net benefit

**$183,500**

Adding $170,000 in control costs to residual losses gives $384,000 in modeled annual cost after the change. Comparing that amount with initial exposure produces the net benefit.

> $353,500 − $170,000 = $183,500

### Sensitivity

**Break-even near 48.1%**

If annual control costs stay fixed, the safeguards need to deliver about 48.1% of the assumed gross reduction to cover their cost. Lower effectiveness changes the sign of the result.

> $170,000 ÷ $353,500 ≈ 48.1%

## Next check

I would first challenge the frequency estimate for programming errors. That single category accounts for $110,000 of modeled net benefit, so a change in its assumptions can materially change the recommendation.

## Evidence and scope

ABC Software classroom cost-benefit exercise. All values are annual assumptions, with no realized savings claimed.

[All projects](../README.md)
