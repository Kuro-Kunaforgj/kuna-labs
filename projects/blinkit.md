# Blinkit delivery timing

Academic team analysis · Tableau · Excel · Operations analytics

**9,494 orders · 3,525 riders**

## Where does the time go between ordering and delivery?

I compared allocation, acceptance, pickup and delivery times for the January 26, 2024 sample.

## Result

Pickup and final delivery together account for about 12 of the 13 average minutes. Of 9,494 orders, 2,904 finished within ten minutes.

## Validate the clock

The source audit compared each lifecycle duration with the elapsed time between the order and delivery timestamps. Distinct riders were counted within each reporting slice to avoid double counting people active across hours.

## Compare mean and median

The median was 12.03 minutes, about one minute below the mean. Inspecting the distribution alongside the ten-minute share helps distinguish typical service from the slower tail.

## Trace an order

These averages cover one day. Select a stage to identify the next operational question.

| Measure | Average stage duration · minutes |
| --- | ---: |
| Allocation | 0.58 |
| Acceptance | 0.43 |
| Pickup | 5.86 |
| Delivery | 6.13 |

### Dispatch

**1.01 minutes**

Allocation averaged 0.58 minutes and acceptance 0.43. Even eliminating both waits would save only about one minute on average.

> 0.5809 + 0.4287 minutes

### Pickup

**5.86 minutes**

Pickup accounts for almost half the elapsed time. The stage can combine travel and store waiting. Separating those would help determine whether a change to picking or dispatch is appropriate.

> 5.8594 minutes per order

### Delivery

**6.13 minutes**

The last stage has the longest average duration. Comparing similar delivery distances by hour would make the operational comparison more useful.

> 2,904 ÷ 9,494 = 30.59% within ten minutes overall

## Next check

I would repeat the comparison across weekdays and weekends before recommending staffing changes.

## Evidence and scope

Aggregate timing and rider summaries from the Blinkit project. The ten-minute cut is a reporting threshold.

[All projects](../README.md)
