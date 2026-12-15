# Study aids added on top of the lessons file

## Day 1

### Glossary

- **Cardholder:** The customer who pays with the card.
- **Issuer:** The cardholder's bank or card-issuing fintech. Holds the account and approves or declines payments.
- **Acquirer:** The merchant's payment processor, which takes card payments for the shop.
- **Card scheme:** A network such as Visa or Mastercard that sets the rules and fees.
- **Authorisation:** The issuer checks funds and fraud and holds the amount. No money moves yet.
- **Clearing:** Transaction details are sent through the scheme.
- **Settlement:** Money actually moves between banks, often 1 to 3 days later.
- **Interchange:** A fee the acquirer pays to the issuer on each card transaction.
- **Chargeback:** A card payment reversed after a dispute, giving the customer protection.
- **Payment rail:** The system a payment travels over, which determines its speed and cost.

### Key points

1. Cardholder pays | Issuer holds the account and approves or declines | Acquirer takes card payments for the merchant | Scheme runs the network and sets rules and fees
2. Authorisation checks funds and fraud | Authorisation holds the amount without moving money | Settlement moves money between banks, later | The customer only sees authorisation
3. Card costs the merchant more (interchange, scheme, acquirer fees) | Bank transfer is usually cheaper and often faster | Cards carry chargeback rights and disputes | Bank transfers have little or no chargeback protection
4. Interchange is issuer revenue in the P&L | Check interchange rate and card spend per active user | Subtract rewards, fraud, chargeback and processing costs | Consider cannibalisation and other revenue streams

## Day 2

### Glossary

- **Faster Payments:** The UK rail for near real-time sterling payments, available 24/7.
- **Pay.UK:** The operator that runs the Faster Payments Scheme.
- **SEPA Instant:** Euro transfers in the EU and EEA that usually arrive within 10 seconds, at any hour.
- **SEPA Credit Transfer:** The standard euro transfer, usually settled the next business day.
- **CHAPS:** Same-day sterling payments for large or urgent amounts.
- **SWIFT:** The global messaging network used for cross-border payments.
- **Correspondent bank:** An intermediary bank that passes a cross-border payment along.

### Key points

1. Faster Payments | Near real-time, sterling, inside the UK | Available 24/7
2. Several intermediary banks can be involved | Slower and less transparent | Fees can be deducted, so the final amount may be unknown
3. The recipient's bank supports the instant rail | The amount is within limits | Failure handling and fallback rail | Say "instant" only when it is true and tell the user when it is slower
4. Choose by currency, speed, cost and reachability | Track share of payouts completed on time | Track failure and return rate and cost per payout | Track "where is my money" tickets and transfer conversion

## Day 3

### Glossary

- **Merchant discount rate (MDR):** The total fee a merchant pays on a card sale. It covers interchange, scheme fees and the acquirer's margin.
- **Acquirer margin:** The part of the MDR the acquirer keeps. It pays for onboarding, fraud tools, reporting and payouts.
- **Payout timing:** How many days after the sale the acquirer pays the merchant.
- **Rolling reserve:** A share of each payment held back for a set period to cover refunds and chargebacks.
- **Working capital:** The cash a business needs to run day to day. Late payouts tie it up.

### Key points

1. The company that takes card payments for the merchant | It pays the merchant | Handles scheme connection, fraud checks, reporting and payouts
2. A share of each payment held back for a set time | Covers refunds and chargebacks that arrive weeks later | Protects the acquirer if the merchant fails or has high disputes
3. Shorten payout timing, which costs working capital or partner margin | Reduce the reserve for low-risk merchants, which adds risk | Offer instant payouts for a fee, which adds revenue but may reduce uptake | Choose by merchant risk and funding cost
4. Compare total cash received over a month, not just the headline fee | Model volume, MDR gap, value of earlier cash, reserve and disputes | Weigh fraud tools and uptime | The best choice depends on the merchant segment
