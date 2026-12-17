# Infrastructure risk register

Course exercise · Excel · NIST SP 800-30

**10 scenarios across 5 assets**

## What could interrupt service, and how would we recover?

I built an Excel risk register for a classroom network. For each asset I compared a deliberate attack with a failure caused by equipment, software, human error or a power outage.

## Result

Five intentional threats received a High risk rating. For five operational failures I documented the conditions that could interrupt service. Their final risk scores remain open.

## How I organized the workbook

I used separate worksheets for intentional threats and operational failures. A firewall rule can expose a network because someone bypasses a restriction or because an administrator makes a mistake. Recording the cause changes which controls I would recommend.

## What the scores tell us

The heatmap summarizes only the intentional threats. For operational failures I recorded event likelihood, potential effects and weak points. To assign final ratings, I would also need to assess the likelihood of harm and the severity of its impact.

## Paired threats and operational failures

Each intentional threat has High likelihood and High impact in the exercise. Operational likelihood is shown independently below.

### Web server

**Denial of service (DDoS)**

External hacker. Operational event — Power outage (occasional). A single data center leaves the site dependent on one power supply location.

> Check traffic alerts and test whether service can move to another location during a power outage.

### Email server

**Phishing**

Cybercriminal group. Operational event — Hardware failure (occasional). Aging equipment and limited redundancy could interrupt email service.

> Review reporting procedures for suspicious mail and test the standby system before retiring old equipment.

### Database server

**SQL injection**

External hacker. Operational event — Disk failure (low). Insufficient backups put stored records at risk even when disk failure is unlikely.

> Review how applications submit database queries. Restore a backup to a separate environment and check the recovered records.

### Firewall

**Rule bypass attempt**

Insider. Operational event — Configuration error (occasional). Without change control, a mistaken rule could expose internal services.

> Require an independent review of rule changes and keep a tested rollback configuration.

### Router

**Configuration hijack**

External actor. Operational event — Firmware bug (occasional). Unpatched firmware could destabilize routing and interrupt connectivity.

> Monitor configuration changes and test firmware updates before rollout.

## Next check

I would start by testing whether a database backup can be restored and measuring the time needed to recover.

## Evidence and scope

NIST SP 800-30 worksheet exercise. Checks are proposed actions.

[All projects](../README.md)
