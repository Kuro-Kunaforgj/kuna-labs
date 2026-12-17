# SDG reporting dashboard

Impact Academy · public dashboard demonstration · Mendix · Power BI · SQL

**1,200 synthetic records**

## Can reviewers trace a goal count to its underlying activities?

The dashboard recreates reporting across 17 UN goals with sample publications, projects, courses and initiatives from 2021 through 2025.

## Result

The sample covers five departments and assigns one goal to each record. Every goal has 70 or 71 records by construction.

## Define a record

A unique ID represents an activity with a year, department, type and goal. The sample contains one primary goal per ID. This lets the totals reconcile under a year or department filter.

## Read the distribution

The generator intentionally produces near-even counts. A one-record difference here does not demonstrate that one area of institutional activity is stronger than another.

## Validate a dashboard view

Use the filters in the exhibit to repeat these checks with a smaller subset.

### Goal totals

**17 goals**

Ten goals have 71 activities each. The remaining seven have 70. Their sum recovers the complete sample.

> 10 × 71 + 7 × 70 = 1,200

### Department

**5 departments**

Select one department and compare the total above the chart with the number of activity IDs available in the filtered records.

> Count distinct activity IDs after filtering

### Export

**One row per activity**

A reviewer can use the exported sample to check the goal counts. If future activities have multiple goals, they will need an activity-to-goal association table.

> Reconcile unique IDs separately from tag counts

## Next check

I would test how the dashboard handles an activity assigned to more than one goal. The related Impact Academy study covers the proposed intake and review process.

## Evidence and scope

Portfolio SDG record generator. All 1,200 activities are synthetic. No institutional records are included.

[All projects](../README.md)
