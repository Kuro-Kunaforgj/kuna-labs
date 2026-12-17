# Varaha POS

Independent freelance projects · Data & Business Applications Developer · Flutter · Dart · Retail operations

**₹501 closing float**

## How should a small food business reconcile the counter at closing?

I designed order tracking, owner access, expense entry and a closeout flow that reserves ₹501 for change before calculating the envelope amount.

## Result

The design separates salaries from other expenses and distinguishes open orders from paid orders. Adoption and financial impact remain unmeasured.

## Reconciling a shift

Open and paid orders need to remain visible during a busy shift. I separated order status from payment reporting and gave the owner a view of sales, salaries and other expenses. The Flutter application uses local storage so the counter can continue operating offline.

## A worked example

If the drawer contains ₹3,501 after counting cash, reserving ₹501 leaves ₹3,000 for the envelope. A drawer below ₹501 needs replenishment. Keeping this calculation separate from digital payments prevents a UPI transaction from inflating the physical cash count.

## Close a shift without mixing cash and UPI

An owner needs a physical drawer count and a sales report. They answer different questions. The following shift is fictional and illustrates the application rules.

| Measure | Example shift · payment mix |
| --- | ---: |
| Cash | ₹3,000 |
| UPI | ₹1,000 |

### Orders

**Open and paid remain visible**

An unpaid table stays on the counter view while the operator handles other orders. Separating order state from payment method keeps an open order from increasing the paid sales figure.

> Open order → payment recorded → paid order

### Payment mix

**₹4,000 in paid sales**

Suppose ₹3,000 was paid in cash and ₹1,000 by UPI. With a starting float of ₹501 and no other drawer movements, the expected drawer is ₹3,501. The digital payment belongs in the sales report only.

> ₹501 opening cash + ₹3,000 cash sales = ₹3,501

### Closeout

**Reserve ₹501**

If the counted drawer is above the reserve, the remainder goes into the envelope. Below ₹501 the operator records a replenishment need. Any variance from expected cash still needs a separate explanation.

> Envelope = maximum of zero and counted cash minus ₹501

### Owner review

**Separate salaries and expenses**

The owner can review spending and sales over a selected period. Keeping wages separate avoids counting them twice in general expenses. The envelope amount alone cannot measure profit.

> Sales − wages − other recorded expenses = operating balance for the selected inputs

## Next check

Change the drawer count below. A variance can exist even when there is enough cash to refill the reserve. A useful closeout records both numbers before the next shift.

## Evidence and scope

Varaha POS workflow and closing rules. The sample drawer is an interactive illustration with no live transactions.

[All projects](../README.md)
