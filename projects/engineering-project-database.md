# Engineering project database

Five-person course project · SQL · ERD · Normalization

**14 tables**

## How can a firm relate project staffing to costs?

Our team modeled clients, contracts, employees, equipment and sites. A SQL view aggregates labor hours and costs.

## Result

The SQLite schema and labor summary view ran successfully. We specified 14 reports for project managers, including contract values, staffing costs and equipment utilization.

## Turning a business brief into tables

The civil engineering case required a distinction between employees, professional engineers, clients and construction assets. Our team designed a relational schema around these responsibilities, including separate employee categories and an association between projects and staff.

## A report built from the model

The ProjectLaborSummary view groups stored hours and labor costs by project reference and employee. A project manager can compare contributions without repeating employee details in each report. The design also covers client referrals, equipment records, certification dates and contract shares.

## What can a project manager ask the database?

The Really Good Engineers case uses 14 tables to distinguish people, physical resources and commercial commitments. Select a reporting question to trace the records it needs.

### Staffing

**One row per project and employee**

Labor_ID references Project_ID. Together with Emp_ID it forms the primary key in ProjectLabor. That means the view currently returns one stored labor entry for each pair, even though it uses SUM. Daily timesheets would need a separate entry key.

> Project → ProjectLabor ← Employee

### Qualifications

**Separate employee records**

The base employee record stores shared information. Salaried employees, hourly employees and contractors have their own records. A separate certified engineer record supports checks on professional credentials without making every employee an engineer.

> Employee → Certified_Professional_Engineer

### Contract exposure

**Separate cost and value**

A manager comparing contract obligations with staffing costs needs totals at the same level. I would summarize labor by project before joining contract data to prevent each employee row from repeating a contract amount.

> Project total = sum of its employee labor costs

### Equipment

**Utilization and availability**

The design separates trucks, construction equipment, sites and blueprints. Labor time alone cannot establish equipment use. A utilization report would need to verify which asset was in use and for how long.

> Check equipment identifiers against recorded operating hours

## Next check

The most important design question is whether the system stores a cumulative balance or every work entry. That choice determines whether a manager can reconstruct hours for a particular day.

## Evidence and scope

Database Final report, SQLite table definitions and ProjectLaborSummary view. The schema and view were exercised separately from the proposed report list.

[All projects](../README.md)
