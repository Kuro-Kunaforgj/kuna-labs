# CPlan reporting

WPI Business School · Graduate Assistant – Data Analytics & Automation · Excel · Office Scripts

**10 academic programs**

## How can staff spend less time preparing recurring student reports?

I automated repeated spreadsheet processing for more than 500 student records per month across 10 programs.

## Result

I estimate about 90% less preparation time. Student data and internal scripts stay private.

## Where staff time went

Curriculum planning involved reading enrollment records, matching course codes and selecting the appropriate planning template for each program and intake. A mistake in template selection could carry through an entire plan. I used Office Scripts to apply the recurring rules consistently across workbooks.

## What the demonstration shows

The reconstructed workflow takes sample enrollment data through matching and semester-plan formatting. Reviewing the generated plan is a separate step from generating it. The time estimate covers the broader WPI process and cannot be measured by the speed of the browser demo.

## How the planner handles exceptions

A curriculum plan has to account for repeated attempts, courses outside a template and conflicting intake information. Explore the sample records used in the public reconstruction.

### Select the plan

**Program and start term**

The reconstruction groups records by student ID and checks that the program and starting term agree. Conflicting records stop generation for that student so the wrong template cannot silently drive the plan.

> Fall 2025 and 2025 Fall resolve to the same starting term

### Match a section

**DEMO 501**

The section suffix identifies a particular offering. Extracting the course code lets sections A and B match one requirement while preserving the number of attempts.

> DEMO 501-A and DEMO 501-B → one requirement

### Handle a repeat

**2 attempts, 1 plan row**

The third sample student has a fall attempt and a spring repeat. The reconstruction shows the later term and preserves the attempt count. A prior enrollment alone cannot establish that a student earned credit.

> Fall 2025 → Spring 2026 · keep both attempts in the source

### Escalate an exception

**DEMO 590**

An additional course stays visible for advisor review. A reviewer can determine whether it qualifies as a substitution or remains extra. This avoids silently dropping coursework that falls outside the standard plan.

> Unmatched code → additional courses → advisor review

## Next check

The estimated time saving applies to preparation. Advisor review still matters for exceptions and substitutions. The calculator translates the reported 90% estimate into a hypothetical workload.

## Evidence and scope

WPI Office Scripts work and the portfolio’s synthetic CPlan engine. The public example supports seven sample templates. The original process covered ten programs.

[All projects](../README.md)
