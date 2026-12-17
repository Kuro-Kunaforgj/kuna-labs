# Impact Academy

WPI team proposal and prototype · Mendix · Process modeling · SDGs

**4-person team**

## How could WPI consolidate impact reporting for accreditation?

As co-project manager and systems analyst, I helped map the manual process and specify spreadsheet intake, validation, keyword tagging and dashboard reporting for the 17 UN goals.

## Result

We translated reporting needs into measurable acceptance criteria, including a target of processing 500 records within 60 seconds. I also built a separate Power BI dashboard as a design reference.

## From scattered records to one intake flow

Faculty and staff had to interpret spreadsheets, webpages and documents before preparing AACSB reports. I shared project management and systems analysis responsibilities. Our four-person team mapped the existing workflow and designed separate use cases for uploading activities, assigning goals and viewing results.

## Designing for review

The proposed Mendix workflow checks required fields and uses a keyword dictionary to suggest relevant UN goals. The reporting view groups activities by goal so reviewers can see what supports each total. The feasibility estimate assumed 120 hours of reduced manual effort annually. We treated that estimate as a planning assumption.

## Can a reviewer trace a dashboard total?

The design links each activity to supporting information and proposed UN Sustainable Development Goals. Select a stage to follow a sample activity about student mentoring.

### Intake

**500 records within 60 seconds**

An upload needs recognizable activity fields before it can be classified. A useful test file would contain both valid records and an activity missing its description. Reviewers should be able to identify the row requiring correction.

> Acceptance target · 500 ÷ 60 ≈ 8.33 records per second on average

### Tagging

**17 possible goals**

A student mentoring description might suggest Goal 4, Quality Education. The reviewer should inspect the activity evidence before accepting the tag. A keyword by itself cannot establish the educational outcome.

> Activity description → suggested goal → review

### Dashboard

**3-second display target**

The proposed summary groups activities by goal. One activity can support several goals, so the sum of individual goal counts can exceed the number of distinct activities. A drill-down should preserve the activity identifier.

> Check each total against the underlying activity records

### Feasibility

**120 hours per year**

The proposal values the estimated effort saved at $20 per hour. Maintenance was estimated at five hours per month at the same rate. These two assumptions alone imply $1,200 of annual labor value after maintenance, excluding setup costs.

> 120 × $20 − 12 × 5 × $20 = $1,200

## Next check

I would test the dashboard with a multi-goal activity and a corrected upload. Both tests should preserve the distinct activity count while updating the goal-level breakdown.

## Evidence and scope

MIS 573 proposal, process design and dashboard prototype. Timing and effort values are proposed acceptance criteria and feasibility assumptions.

[All projects](../README.md)
