# SPJ sales operations

SPJ Developers · Sales Operations & Data Analyst – Database & Application Development · Java · MySQL · Power BI

**100,000+ records**

## How can sales teams move from paper records to searchable data?

I designed the application and database and worked with teammates on a transition through Excel to MySQL. The workflow included duplicate checks, payment calculations and restricted financial access.

## Result

Approximately 25 internal users supported operations across a network of 1,000+ agents. Managers could refresh Power BI reports manually to review the latest figures.

## Digitizing the workflow

We first moved handwritten records into Excel to keep operations running during development. We migrated records from Excel into MySQL. The Java application connected customer and property data with payment decisions and updated Excel records as staff entered transactions.

## Following a sale

A booking passes through duplicate checks before the application calculates commissions and outstanding balances. Designated PINs restrict financial access. Managers can refresh the Power BI connection to review the database. The public demo reconstructs the workflow without exposing customer records.

## Follow a property from inquiry to registration

The system brought customer, plot and payment records into one workflow. Select a stage to see how the reconstructed demonstration handles a booking. All example amounts are fictional.

### Migration

**Paper → Excel → MySQL**

Excel gave the team a working record while we built the application. I designed the data structure and application screens, then worked with the team to transfer records into MySQL. A migration check would compare record counts and outstanding balances before and after import.

> Java and SQL for the application · HTML, CSS and JavaScript for the interface

### Booking

**Available → reserved**

In the demonstration, a completed visit and matching property development are required. A second request for the same plot is blocked so two customers cannot reserve the same property.

> Customer and plot → booking ID

### Collection

**Payments accumulate by booking**

On an illustrative ₹500,000 booking, two payments of ₹100,000 and ₹50,000 leave ₹350,000 outstanding. The reconstructed ledger rejects payments above the balance and prevents registration until the booking is paid.

> Balance = agreed value − payments received

### Reporting

**Reserved → sold**

The demo marks a fully paid plot as sold after registration. Financial access in the internal system was restricted by designated PINs. Internal app users and the wider sales agent network had different responsibilities.

> Power BI reads the updated records after a manual refresh

## Next check

A manager needs three separate figures for a sales review. Booked value measures commitments, collections measure cash received and registered plots measure completed transfers. Combining them would overstate performance.

## Evidence and scope

SPJ Developers project account and public workflow reconstruction. The demo uses sample records and excludes private financial data.

[All projects](../README.md)
