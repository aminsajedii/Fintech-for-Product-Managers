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

## Day 4

### Glossary

- **Card-present:** A payment where the card is physically there, proven by chip or tap.
- **Card-not-present (CNP):** A payment, usually online, where the merchant only gets the card details.
- **3D Secure (3DS):** An extra check by the card issuer, such as a one-time code or approval in the banking app.
- **Strong customer authentication (SCA):** The PSD2 requirement to verify two of three factors: something you know, have or are.
- **Liability shift:** After 3DS authentication, fraud liability usually moves from the merchant to the issuer.
- **Conversion rate:** The share of shoppers who start checkout and finish the purchase.
- **SCA exemption:** A case, such as a low-risk payment, where the rules allow skipping the extra step.
- **Approval rate:** The share of payment attempts that are approved.

### Key points

1. An extra check done by the card issuer, such as a code or app approval | The rule is PSD2 strong customer authentication (SCA) | SCA needs two of three factors: know, have, are
2. No chip or physical card to check | Card details can be stolen and reused anywhere | A second reason of your own, such as fraudsters testing stolen details online
3. Conversion rate and abandonment at the 3DS step | Fraud rate | Chargeback rate | Decide on margin lost versus fraud avoided, then test exemptions
4. Split the gap by card type, issuer, country, device and 3DS use | Separate issuer declines, 3DS failures and your own fraud-rule blocks | Check data quality such as postcode and security code mismatches | Test one fix at a time and watch approval and fraud rates together

## Day 5

### Glossary

- **Scheme fee:** A fee the card scheme charges acquirers and issuers. It is separate from interchange.
- **Interchange Fee Regulation:** The EU rules (Regulation (EU) 2015/751) that cap consumer card interchange.
- **Card mix:** The split of card spend by card type, such as debit, credit, premium or business.
- **Commercial card:** A business card, not capped in the same way as consumer cards.
- **Cashback:** Money returned to the cardholder as a share of their spend.
- **Cost of funds:** What it costs the card provider to finance the balances customers have not yet repaid.

### Key points

1. Consumer debit capped at 0.2% | Consumer credit capped at 0.3% | The acquirer pays interchange to the issuer | Check the current UK version
2. The issuer receives interchange | The merchant pays it indirectly | It is part of the MDR the acquirer charges
3. 1.5% cashback against 0.3% credit interchange loses £12 per £1,000 | No mix of capped consumer cards breaks even on interchange alone | Model spend mix, credit and fraud losses and cost of funding | Find other revenue or higher-interchange spend
4. Compare revenue per card by mix | Subtract rewards, credit losses and fraud | Weigh churn, lifetime value and lost free transfers | Do not optimise for interchange alone, since it ignores customer value and risk

## Day 6

### Glossary

- **Bacs:** The UK bulk payment system for Direct Debits and Direct Credits, run in batches rather than in real time.
- **Direct Debit:** A payment the payee collects from the payer's account on a schedule the payer has authorised.
- **Direct Credit:** A bulk payment pushed into an account, such as a salary.
- **Direct Debit mandate:** The payer's authorisation for the payee to collect payments. The payer can cancel it at their bank.
- **Direct Debit Guarantee:** The promise of a full refund from the bank if a collection is wrong or unauthorised.
- **Failed collection:** A Direct Debit that does not pay, for example because of insufficient funds or a closed account.
- **Re-presentation:** Submitting a failed collection again.
- **Reason code:** The code that says why a collection failed or was rejected.

### Key points

1. Bacs is the UK bulk payment system for Direct Debits and Direct Credits | A standard Direct Debit takes three working days | Submitted day 1, processed day 2, reaches the payee day 3
2. Protects the payer against a wrong or unauthorised collection | Full refund from the bank | Even if the payee has already been paid
3. Show the collection date and status (submitted, paid, failed) | Send reminders before the collection | Build a retry and recovery flow | Track success rate, time to cash, failure rate, retry recovery and churn after a failure
4. Split failures by reason code, date, bank and customer segment | Check collection dates against paydays and mandate details | Fix one cause at a time, such as moving the date or adding a pre-collection notice | Track failure rate and complaints together to avoid customer harm

## Day 7

### Glossary

- **Decline:** The issuer refuses an authorisation request and returns a decline code.
- **Hard decline:** A final refusal, such as a closed account or a stolen card. Retrying cannot succeed.
- **Soft decline:** A temporary refusal, such as insufficient funds today or a brief issuer outage. A later retry can succeed.
- **Decline code:** The code the issuer returns to explain, in broad terms, why a payment was refused.
- **Retry logic:** The rules for when and how often to retry soft declines, within the card schemes' limits.
- **Involuntary churn:** Customers lost because a payment failed, not because they chose to leave.
- **Recovery rate:** The share of failed payments that succeed on a later attempt.

### Key points

1. A hard decline is final, such as a closed account or stolen card | A soft decline is temporary, such as insufficient funds or an issuer outage | Gives one example of each
2. A retry cannot succeed, so it wastes time and cost | Repeated attempts can hurt the merchant's standing with networks and issuers | It is a poor customer experience
3. Retry only soft declines, spaced out and capped | Show a clear message with a direct link to update the card | Send a reminder before the next attempt | Track failure rate by decline type, recovery rate, involuntary churn, support contacts and duplicate charges
4. Set retries and gaps from data on recovery against cost and churn | Stop when recovery falls below the value of a retry, or on a hard decline | Then ask the customer to update the card or choose another method | Keep messages clear

## Day 8

### Glossary

- **E-money:** A stored balance issued by a firm that the customer can spend or send.
- **Electronic money institution (EMI):** A firm authorised by the FCA to issue e-money and hold customer money in safeguarded accounts. It cannot lend that money.
- **Payment institution (PI):** A firm authorised to provide payment services, such as sending money, but not to issue e-money.
- **Bank licence:** Authorisation to take deposits and lend.
- **Safeguarding:** Holding customer money in separate accounts from the firm's own money.
- **FSCS:** The Financial Services Compensation Scheme, which covers deposits at banks up to a set limit per person.
- **Net interest margin:** The gap between what a lender earns on loans and what it pays on deposits.
- **Banking-as-a-service (BaaS):** A bank offers its licensed services, such as holding deposits, to other companies to build products on.

### Key points

1. An EMI issues e-money and safeguards funds but cannot take deposits or lend them | A bank can take deposits and lend | Bank deposits are covered by FSCS up to the limit
2. Lending a customer's balance is a banking activity | An EMI is not authorised to do it | Doing so would breach the e-money rules
3. Check which licence covers the feature and whether it is a deposit or e-money | Options are a bank licence, a bank partner holding the deposit, or dropping the feature | Weigh time to licence, capital, regulatory risk and the partner's revenue share
4. Compare the revenue from lending, after credit losses and funding cost, with the cost of a bank licence | Include capital, governance and time | Weigh the control and margin lost with a partner | Test with the customer base and loss rates first

## Day 9

### Glossary

- **BaaS partner:** The licensed bank or EMI that holds the licence and customer money in a banking-as-a-service arrangement.
- **Revenue share:** The contractual split of income, such as interchange, between the partner and the fintech.
- **Platform fee:** A fee paid for using the partner's banking platform.
- **Conduct risk:** The risk that a firm's behaviour harms customers, for example through unclear marketing or poor complaint handling.
- **Onboarding:** The sign-up journey, including identity and anti-money-laundering checks, before an account opens.
- **Outsourcing oversight:** A regulated firm's duty to monitor the work it lets another company do for it.

### Key points

1. The partner (a licensed bank or EMI) holds the licence and customer money | The fintech owns the customer relationship, app, brand and marketing | The fintech works within the partner's rules
2. First thing the partner stays accountable for, such as onboarding and identity checks | A second, such as anti-money-laundering monitoring, safeguarding, complaints or outsourcing oversight
3. Treat the partner's control as a regulatory requirement | Find what the four days contain and whether checks can run in parallel or a low-risk fast path is possible | Track sign-up completion, time to open and step drop-off | Track approval rate, fraud rate and waiting-related support tickets
4. Compare licence time, capital and compliance cost with partner speed, cost and lost control | Include margin share, API limits and the risk of the programme being paused | Check whether it is a deposit product | Test demand with a small launch first

## Day 10

### Glossary

- **FSCS limit:** The most the scheme pays per person, per authorised firm, currently £120,000 for bank deposits. Check fscs.org.uk.
- **Eligible deposit:** A deposit with an authorised bank, building society or credit union that the FSCS covers.
- **Safeguarded funds:** Customer money an EMI or PI keeps separate, insured or guaranteed so it can be returned if the firm fails. It is not FSCS cover.

### Key points

1. Eligible deposits at an authorised bank, building society or credit union | Pays if the firm fails | Limit applies per person, per authorised firm
2. Safeguarding: separate accounts, insurance or a guarantee | So money can be returned if the firm fails | This is not FSCS cover
3. Remove or reword the badge to state the exact protection | Test that real users understand it | Get legal sign-off | Track complaints and support contacts
4. Bank deposits are FSCS-covered up to the limit | EMI balances are e-money protected by safeguarding, not deposits | Clear labels at sign-up and in the app | Consider a partner-bank savings product or balance caps

## Day 11

### Glossary

- **Revenue per active customer:** The monthly income from one active customer.
- **Variable cost:** A cost that rises with each customer or transaction.
- **Fixed cost:** A cost that does not change with customer numbers.
- **Contribution margin:** Revenue per customer minus variable cost per customer.
- **Break-even:** The number of active customers whose contribution margin covers fixed costs.
- **KYC:** Know your customer: the identity checks done on a customer.

### Key points

1. Fixed costs do not change with customer count, variable costs do | An example of a fixed cost, such as engineering salaries | An example of a variable cost, such as KYC checks or card production
2. Fixed costs divided by contribution margin per active customer | Contribution margin is revenue minus variable cost per customer
3. Split inactive accounts by segment, source and cost to keep open | Check active customers' contribution margin and reactivation rate | Test a reactivation prompt or pricing change on one segment | Track cost per active customer
4. Start with variable costs that grow with volume and will not hurt the product | Review fixed commitments at renewal | Sequence by size and reversibility | Check unit economics by cohort

## Day 12

### Glossary

- **Own funds:** A firm's own money, such as share capital and retained profit, that absorbs losses.
- **Initial capital:** The minimum capital needed to get authorised.
- **Risk-weighted assets:** A bank's assets adjusted for how risky they are, used to set capital needs.
- **Total capital ratio:** A bank's capital as a share of its risk-weighted assets.
- **Return on equity:** Profit as a share of the owners' money in the business.

### Key points

1. The firm's own money | It absorbs losses | It protects customers and creditors and keeps the firm solvent
2. Banks lend and so carry credit risk | They hold capital against risk-weighted assets | An EMI mainly holds safeguarded money and needs less
3. Ask first whether the licence allows lending at all | An EMI cannot lend customer balances | Options: bank licence, lending or bank partner, or no lending
4. Capital lowers return on equity as it rises | It is worth it when it protects the licence or enables a product | Or covers a risk that could cause serious loss

## Day 13

### Glossary

- **Liquidity:** The ability to pay out cash when customers ask.
- **Maturity mismatch:** Deposits can be withdrawn on demand while loans run for years.
- **Deposit concentration:** A large share of deposits coming from a few customers or one group.
- **Liquidity buffer:** Liquid assets held to meet withdrawals.
- **Liquidity coverage ratio (LCR):** The rule that banks hold enough high-quality liquid assets for a stressed 30-day outflow.

### Key points

1. The ability to pay out cash on request | Liquid assets: cash, central bank balances and government bonds that sell quickly
2. A large share of deposits from a few customers or one group | A shock to that group can drain funds fast
3. Check how stable and rate-sensitive the new deposits are | Size the liquidity buffer needed | Weigh the rate cost against margin | Test on a cohort and track balances after the promotion
4. Work with treasury on the liquidity position | Pause new commitments that use cash | Give customers clear, accurate information | Track daily outflows and prepare facts for the board

## Day 14

### Glossary

- **Permission:** An activity a firm's licence allows it to carry out.
- **Partner model:** Offering a feature through a licensed partner instead of your own licence.
- **Spread:** The gap between what money earns when invested and what savers are paid.
- **Phased launch:** Releasing features in stages as each becomes ready and approved.

### Key points

1. An EMI can support a spend-only wallet | Savings deposits need a bank licence, your own or a partner's
2. Gives licence cover, faster launch and lower capital needs | Costs margin share and control | Creates dependence on the partner's timeline
3. Launch the wallet on time and savings once approval is in place | Ask the partner for milestones and confirm the approvals needed | Test an interim option such as a waitlist | Track waitlist size and conversion
4. Partner model for speed, with a plan to revisit | Move to your own bank licence if deposits justify the capital and time | Or if partner terms make the margin too thin

## Day 15

### Glossary

- **PSD2:** The Revised Payment Services Directive, the EU law that opened bank account access to regulated third parties. The UK kept its own version.
- **Open Banking:** A customer sharing their bank data or starting a payment through a regulated third party, with their consent.
- **AISP:** Account information service provider: reads account data such as balances and transactions.
- **PISP:** Payment initiation service provider: starts a payment from the customer's account.
- **Consent:** The customer's agreement to a specific access, with clear scope and duration, which they can withdraw.
- **Re-consent:** Confirming access again after it expires. In the UK this is every 90 days for read-only data, confirmed with the app (the AISP).

### Key points

1. An AISP reads account data, for example balances in a budgeting app | A PISP starts a payment from the account, for example a checkout bill payment
2. Explicit consent to the access | Including what data is shared and for how long | The customer can see and withdraw it
3. Remind users before the 90-day point | Add a plain-language screen explaining why the link stops and how to renew | Track re-consent rate, active users lost after expiry and support contacts | Test reminder timing on one segment first
4. Launch the consent flows the partner's API supports today | Keep the rest behind a feature flag | Show leadership the dependency, date risk and customer impact on one page | Offer a fallback such as manual upload if the API is late

## Day 16

### Glossary

- **Consumer Duty:** An FCA rule requiring firms serving UK retail customers to deliver and evidence good outcomes.
- **Four outcomes:** Products and services, price and value, consumer understanding, and consumer support.
- **Price and value:** The firm must show the price is fair for the value the customer receives.
- **Consumer understanding:** Customers understand key features and costs before they buy or use a product.
- **FX fee:** A fee charged for converting currency, usually a percentage of the amount.
- **Outcome data:** Evidence such as complaints, fee-related contacts and feature use, used to judge whether customers are doing well.

### Key points

1. Products and services | Price and value | Consumer understanding | Consumer support (any two are correct)
2. Disclosure is necessary but not sufficient | The firm must show customers understand the costs | The price must be fair for the value received | Testing with real customers is evidence of understanding
3. Check whether the campaign set the wrong expectation about fees | Check whether customers understood the 2% before spending, and who complained | Review whether the fee is justified by value or needs lowering | Track complaints and fee-related contacts after the change
4. Compare the plan's price with the value customers actually use | Test understanding with real users | Track benefit use, complaints and cancellations | Keep the evidence in a document the firm can show the regulator

## Day 17

### Glossary

- **SM&CR:** The Senior Managers and Certification Regime, which makes named senior individuals accountable for their area.
- **Senior manager:** A named person who holds key responsibilities and can be held personally responsible.
- **Statement of responsibilities:** A document setting out what each senior manager is accountable for.
- **Certification:** Annual confirmation that staff who can affect customers or the firm are fit and proper.
- **Decision rights:** Who has the authority to make or approve a given type of decision.

### Key points

1. Holds key responsibilities and is personally accountable | An example area such as fraud risk, compliance or a business line
2. Sets out what each senior manager is accountable for | Shows who owns a product decision | Stops decisions falling between roles
3. The senior manager responsible for fraud risk signs off in writing | Keep the reason, expected loss impact and risk assessment | Keep the approval record | Check the route with compliance
4. Map each product area to a named senior manager | Write down decision rights for thresholds, pricing and launch | Record sign-offs with reason and expected impact | Review the map when roles change

## Day 18

### Glossary

- **Safeguarding:** The rule that a payment or e-money firm keeps customer funds protected so they can be returned if the firm fails.
- **CASS 15:** The part of the FCA Handbook that sets the safeguarding rules for payment and e-money firms.
- **Segregation:** Keeping customer money in a separate account from the firm's own money.
- **Reconciliation:** The daily check that the safeguarded balance matches what customers are owed.
- **Shortfall:** The gap when the safeguarded balance is lower than what customers are owed.
- **Bank guarantee:** A promise by a bank to cover the customer funds if the firm cannot.

### Key points

1. Protects customer funds held by a PI or EMI so they can be returned if the firm fails | FSCS covers eligible bank deposits | Safeguarding is a separate regime for payment and e-money funds
2. Segregate in a separate account at an authorised bank | Hold in liquid, low-risk assets | Cover with an insurance policy or bank guarantee (any two)
3. Check fee timing against the safeguarding account and whether fees move money out of the pool | Check how reconciliation treats the new entries | Add daily reconciliation with variance alerts, fees from a separate account and finance and compliance sign-off | Run a staging test that ends reconciled
4. Confirm the size and cause, then top up or move funds to cover the gap | Pause affected payouts if needed and open an incident record | Tell leadership the amount, cause, fix and whether the regulator must be told | Name the control that prevents a repeat
