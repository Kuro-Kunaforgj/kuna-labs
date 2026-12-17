# Lodge reservations

Individual design proposal · Requirements · Use cases · Domain models

**36 cabins**

## How can a lodge avoid missed charges?

I mapped reservation and checkout workflows, including repeat guests, service requests and dining charges.

## Result

The case projected $40,920 in annual benefits against a $27,000 initial investment. These estimates describe a design exercise.

## Designing around the guest stay

For Bide-A-While I mapped two use cases in detail. Staff check available cabins and occupancy before booking. At checkout they review dining and special-service charges before issuing an invoice. Guest history helps staff recover prior preferences when someone returns.

## Testing the business case

The estimate combines $25,000 in avoided billing errors, $10,920 in staff time and $5,000 in reduced service mistakes per year. The labor estimate assumes seven hours saved per week at $30 an hour. These are feasibility assumptions for a proposed system.

## What would make the reservation system pay for itself?

The lodge case covers 36 cabins at about 60% estimated occupancy. The design connects booking availability to checkout so each guest receives one consolidated account.

| Measure | Estimated annual benefit |
| --- | ---: |
| Billing errors avoided | $25,000 |
| Staff time | $10,920 |
| Service errors avoided | $5,000 |

### Reservation

**Check dates and capacity**

Staff compare the requested arrival, departure and party size with available cabins. A useful boundary test is a departure on the same date another guest arrives. The rule must leave enough time for turnover.

> Guest → stay dates → cabin assignment

### Checkout

**Reconcile the guest account**

Dining and special services belong to the stay that incurred them. A guest returning months later should see a new account while staff can still consult previous preferences.

> Room charges + dining + services − prior payments

### Investment

**$27,000 upfront**

The estimate combines $20,000 for development, $3,500 for hardware and software, and $3,500 for training and contingency. Hosting appears in the initial estimate and would need a recurring budget in later years.

> $20,000 + $3,500 + $3,500 = $27,000

### Payback

**About 7.9 months**

The estimated $25,000 reduction in billing errors is the largest component of the projected benefit. At half the total forecast benefit, simple payback stretches to about 15.8 months.

> Simple payback in months = 12 × $27,000 ÷ annual benefit

## Next check

Before approving the investment I would reconcile several months of guest invoices against service records. That would test whether the largest benefit assumption is realistic.

## Evidence and scope

Bide-A-While requirements and feasibility assignments. The payback illustration assumes uniform benefits and excludes subsequent recurring costs.

[All projects](../README.md)
