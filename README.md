# KUNA / LABS · Tharun Kuna

**Data Analyst | Business Intelligence | Data Engineering & Automation**

I build data systems and use them to answer operational questions. My work spans SQL, Python, Power BI, Excel automation, application development and robotics.

[LinkedIn](https://www.linkedin.com/in/tharun-kuna-kunaforgj) · [GitHub](https://github.com/Kuro-Kunaforgj)

## Experience

- **Calcaio L.L.C.** · Data Analyst Intern
- **WPI Business School** · Graduate Assistant – Data Analytics & Automation
- **Sri Harsha Enterprises** · Sales and Data Analyst – Inventory & Business Systems
- **SPJ Developers** · Sales Operations & Data Analyst – Database & Application Development
- **Kunaforgj** · Founder & Robotics Developer
- **Independent freelance projects** · Data & Business Applications Developer
- **WPI Small Business Digitalization Initiative** · Digital Transformation Coordinator & Specialist

## Start here

- [Sri Harsha inventory system](projects/inventory-analytics.md) · I led the team that built an inventory and sales system for 23,000+ sales records. Purchases and sales updated stock automatically. I connected four Power BI dashboards directly to the database.

- **[SPJ sales operations](projects/real-estate-operations.md)** · I designed the database and application for a team migration from paper through Excel to MySQL. The system supported 100,000+ records and about 25 internal users.
- **[CPlan reporting](projects/cplan-reporting.md)** · I automated curriculum planning for 500+ students monthly across 10 programs. I estimate preparation time fell by about 90%.
- **[Zomato audit](projects/zomato-order-audit.md)** · Counting distinct orders removed ₹2,906,525 in duplicate order value from the analysis. The audit keeps unresolved dates and statuses visible.
- **[Customer escalation](projects/customer-escalation.md)** · A classifier achieved 0.9233 holdout ROC-AUC. The validation confusion matrix shows the review workload at a specific cutoff.
- **[Project Kuro](projects/kuro-companion-robot.md)** · I demonstrated an offline greeting and physical wave on a companion robot at WPI.

## Run the examples

Use Python 3.10–3.12. The first two examples and the site generator use only the standard library.

```bash
python3 analysis/escalation.py
python3 verify.py
python3 -c "import sqlite3, pathlib; db=sqlite3.connect(':memory:'); db.executescript(pathlib.Path('analysis/inventory.sql').read_text()); print(db.execute('SELECT * FROM stock_review').fetchall())"
python3 build.py
```

- [Escalation metrics](analysis/escalation.py) reconstructs precision, recall and queue sizes from aggregate validation counts. It does not train a new model.
- [Stock reconciliation](analysis/inventory.sql) shows how balanced stock can coexist with unmet demand using fictional movements. The final example row has a deliberate discrepancy of one unit.
- [Order audit](analysis/orders.py) checks for conflicting dates, amounts and statuses. Run the following from the repository root.

```bash
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
python analysis/orders.py
```

The [synthetic sample](analysis/sample.csv) has five rows, three orders and ₹400 of duplicate value. [Full audit totals](analysis/results.txt) are provided separately. The original private workbook is excluded.

## Browse and maintain

Open [index.html](index.html) locally after downloading the repository to search by skill or exhibit. GitHub displays the Markdown studies directly below. Each study distinguishes professional work, coursework, team results, simulations and proposals.

[Catalog](catalog.txt) stores one JSON object per line. Edit the catalog, [introduction](intro.md) or [HTML template](layout.html), then run [build.py](build.py) to regenerate the directory, README and project files. This public collection contains selected runnable examples and case studies. It excludes employer records, student data and private coursework files.

## 30 project studies

### Data Intelligence

| Project | Evidence | Scope |
| --- | --- | --- |
| [Zomato order audit](projects/zomato-order-audit.md) | 10,000 unique orders | Academic team project · independent audit |
| [Ad click prediction](projects/digital-ad-spend.md) | 10 models compared | WPI Team 7 |
| [Instagram engagement](projects/instagram-engagement.md) | 19,681 posts | Three-person course project |
| [Movie profitability](projects/movie-profitability.md) | 5,438 films before cleaning | Three-person course project |
| [Readmission classification](projects/readmission-classification.md) | 1.27% → 44.2% recall | Academic evaluation memo |
| [Surgical scheduling](projects/surgical-scheduling.md) | 44,286 rows | Course exercises |
| [Sales warehouse queries](projects/sales-warehouse-queries.md) | 6 reporting perspectives | Course exercises |
| [Security investment model](projects/security-investment-model.md) | 12 risk categories | ABC Software classroom scenario |
| [Disaster severity](projects/disaster-severity.md) | 3 proposed classes | Project proposal |
| [Global sales reconciliation](projects/global-sales.md) | 830 orders · 51,317 units | Academic team analysis |
| [Blinkit delivery timing](projects/blinkit.md) | 9,494 orders · 3,525 riders | Academic team analysis |
| [Inventory and fulfillment](projects/inventory-analytics.md) | 23,000+ sales records | Sri Harsha Enterprises · Sales and Data Analyst – Inventory & Business Systems |
| [Real estate sales dashboard](projects/real-estate-analytics.md) | 720 simulated plots | SPJ Developers · Sales Operations & Data Analyst – Database & Application Development · simulated dashboard |
| [SDG reporting dashboard](projects/sdg-impact.md) | 1,200 synthetic records | Impact Academy · public dashboard demonstration |
| [State GDP trends](projects/gdp-analysis.md) | 510 annual observations | Academic visualization |
| [Product score comparison](projects/product-performance.md) | 6 products · 10 criteria | Academic visualization |
| [Insurance loss decision support](projects/insurance-intelligence.md) | Proposed review workflow | Independent research concept |

### Automation Hub

| Project | Evidence | Scope |
| --- | --- | --- |
| [Customer escalation](projects/customer-escalation.md) | 0.9233 holdout AUC | Individual coursework |
| [CPlan reporting](projects/cplan-reporting.md) | 10 academic programs | WPI Business School · Graduate Assistant – Data Analytics & Automation |
| [SMS classification](projects/sms-classification.md) | 3 model families | Course exercise |

### Software Studio

| Project | Evidence | Scope |
| --- | --- | --- |
| [Impact Academy](projects/impact-academy.md) | 4-person team | WPI team proposal and prototype |
| [SPJ sales operations](projects/real-estate-operations.md) | 100,000+ records | SPJ Developers · Sales Operations & Data Analyst – Database & Application Development |
| [Varaha POS](projects/varaha-pos.md) | ₹501 closing float | Independent freelance projects · Data & Business Applications Developer |
| [Retail database](projects/retail-database.md) | 9 tables | Course exercise |
| [Engineering project database](projects/engineering-project-database.md) | 14 tables | Five-person course project |
| [Retail security planning](projects/retail-security-planning.md) | 10 proposed indicators | Target case study · academic team lead |
| [Infrastructure risk register](projects/infrastructure-risk-register.md) | 10 scenarios across 5 assets | Course exercise |
| [Lodge reservations](projects/lodge-reservations.md) | 36 cabins | Individual design proposal |
| [Library application](projects/library-application.md) | 7 book queries | Course tutorials |

### Robotics Lab

| Project | Evidence | Scope |
| --- | --- | --- |
| [Kuro companion robot](projects/kuro-companion-robot.md) | Working prototype | Kunaforgj · Founder & Robotics Developer |
