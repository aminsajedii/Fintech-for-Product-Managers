# Lessons published ahead of the daily file. A day that appears in the main lessons file replaces the copy here.

## Day 10: Deposit protection: FSCS vs safeguarding

**Date:** 2026-12-21
**Week:** 2, Neobank and banking-as-a-service economics

**Takeaway:** Protection depends on the licence: money in a bank deposit is covered by the FSCS up to a limit, while money held by an EMI is protected by safeguarding, which is not FSCS cover.

### Lesson summary

- **FSCS (Financial Services Compensation Scheme):** the UK scheme that pays eligible depositors if an authorised bank, building society or credit union fails. The limit applies per person, per authorised firm. Check the current limit on fscs.org.uk.
- **Safeguarding:** an EMI or PI must keep customer money in separate accounts, or cover it with insurance or a guarantee, so it can be returned if the firm fails.
- **E-money is not a deposit:** the balance in an EMI app is e-money. Customers often assume it is protected like a bank account, so the product must say which protection applies.
- **Limits per firm:** brands under one authorised firm share one FSCS limit. Money at two different authorised banks can each have cover.
- **Product point:** the app must state protection clearly and accurately. Any "protected" label must match the legal position, which links to the Consumer Duty rules (covered in Week 3).

**Example (illustrative):** A customer has £80,000 in a deposit account at an authorised UK bank and £60,000 in an EMI wallet. If the bank fails, the £80,000 deposit is within the FSCS limit, so it is covered in full (check the limit). The EMI wallet is not covered by FSCS; its customer money should come back through the safeguarding arrangement. The customer holds £140,000 in total, but only the bank deposit has FSCS cover.

**Real-world reference:** FSCS (fscs.org.uk) is the UK scheme that protects eligible deposits. Check its current limit and rules before quoting figures.

### Questions

1. What does the FSCS protect, and how is the limit applied?
2. How is an EMI's customer money protected if the firm fails?
3. Applied case: Your wallet app shows a "Protected" badge next to the balance. Legal says the badge may mislead customers. What do you change, and what do you test before release?
4. Interview question: A customer asks whether their savings in your EMI are as safe as money in a bank. How do you explain the difference in one minute, and which product decisions follow from it?

### Model answers

1. The FSCS covers eligible deposits with an authorised bank, building society or credit union, up to a per-person, per-authorised-firm limit. Check the current limit.
2. Through safeguarding: funds are held in segregated accounts or covered by insurance or a guarantee, so they can be returned. This is not FSCS cover.
3. Remove or reword the badge so it states the exact protection (for example, "Your money is safeguarded, not covered by FSCS"). Test comprehension with real users and get legal sign-off. Track complaints and support contacts about protection after release.
4. Bank deposits are FSCS-covered up to the limit. EMI balances are e-money protected by safeguarding, not deposits. Product decisions: clear labels at sign-up and in the app, balance caps if needed, and a partner-bank savings product if the customer needs FSCS cover.

---

## Day 11: Neobank cost to serve and break-even

**Date:** 2026-12-21
**Week:** 2, Neobank and banking-as-a-service economics

**Takeaway:** A neobank makes money only when each active customer brings in more than it costs to serve, and that gap must cover the fixed platform costs.

### Lesson summary

- **Revenue per active customer:** the monthly income from one active customer, such as interchange, FX fees and subscriptions. Week 5 covers this metric in more depth.
- **Variable cost:** costs that rise with each customer or transaction, such as card production, KYC (know your customer) checks, card processing fees, support contacts and fraud losses.
- **Fixed cost:** costs that do not change with customer count, such as the engineering team, compliance staff, licence costs and minimum platform or partner fees.
- **Contribution margin:** revenue per customer minus variable cost per customer. This is what pays towards fixed costs.
- **Break-even:** fixed costs divided by contribution margin per customer gives the number of active customers needed to cover them.
- **Product point:** cutting cost to serve (automated KYC, fewer support contacts) can move break-even more than adding a new feature.

**Example (illustrative):** Fixed costs are £400,000 a month. An average active customer brings £12 of revenue a month and costs £4 in variable costs, so the contribution margin is £8. Break-even is £400,000 ÷ £8 = 50,000 active customers. If automated KYC cuts variable cost by £1 per customer, the margin becomes £9 and break-even falls to about 44,400 (£400,000 ÷ £9).

**Real-world reference:** Monzo and Starling Bank both publish annual reports with revenue and cost detail. Check the latest report for their current figures before quoting any number.

### Questions

1. What is the difference between a fixed cost and a variable cost? Give one example of each for a neobank.
2. How do you calculate break-even active customers?
3. Applied case: 30% of your accounts have no transaction in the last 90 days. Monthly fixed costs are £400,000. What do you look at first, and what do you test?
4. Interview question: A CFO wants the neobank to reach monthly profit within 18 months. How do you decide which costs to reduce first?

### Model answers

1. Fixed: the engineering team's salaries. Variable: the card cost or KYC check for each new customer.
2. Fixed costs ÷ contribution margin per active customer.
3. Split the inactive accounts by segment, source and cost to keep open. Check the contribution margin of the active customers and the reactivation rate. Test a reactivation prompt or a pricing change on one segment, and track cost per active customer.
4. Start with variable costs that grow with volume and can be reduced without hurting the product (KYC, support, card production). Review fixed commitments at renewal. Sequence by size and by how easily each cost can be reversed, and check the unit economics by customer cohort.

---

## Day 12: Regulatory capital: why a bank needs more own funds than an EMI

**Date:** 2026-12-21
**Week:** 2, Neobank and banking-as-a-service economics

**Takeaway:** Regulators require a firm to hold its own money, called capital or own funds, to absorb losses, and the amount depends on the licence type and the risks the firm takes.

### Lesson summary

- **Own funds (capital):** the firm's own money, such as share capital and retained profit. It absorbs losses and is separate from customer money.
- **Initial capital:** the minimum to get authorised. An EMI has a lower minimum than a bank (check the current figures in the FCA Handbook).
- **Ongoing capital:** the firm must keep own funds above a level linked to its activity, such as payment volume or e-money outstanding (check the current formula).
- **Bank capital:** a bank lends, so credit risk drives its requirement. Under the Basel framework (applied in the UK), banks hold capital as a percentage of risk-weighted assets, with a minimum total capital ratio of 8% (check the current UK rules).
- **Product point:** capital is a cost. Every pound held is not available for growth, so a lending feature needs its capital cost in the business case.

**Example (illustrative):** A firm lends £50,000,000 with a 100% risk weight. At an 8% minimum, it must hold £4,000,000 of capital against those loans. The same firm's e-money balances, held in safeguarded accounts, do not create lending capital needs, but it still needs its own-funds requirement, which is a smaller figure (illustrative: £400,000).

**Real-world reference:** The FCA Handbook (handbook.fca.org.uk) sets out the UK capital rules for EMIs and banks. Check the current text, as the figures are updated.

### Questions

1. What are own funds, and why does a regulator require them?
2. Why does a bank need more capital than an EMI for the same number of customers?
3. Applied case: You want to add a 12-month loan to an EMI product. What capital and licence question do you raise first, and what are your options?
4. Interview question: An investor says holding capital lowers return on equity. How do you respond, and when is the trade-off worth it?

### Model answers

1. Own funds are the firm's own money that absorbs losses, which protects customers and creditors and keeps the firm solvent.
2. Banks lend, so they carry credit risk and must hold capital against risk-weighted assets. An EMI mainly holds safeguarded customer money and has a smaller own-funds requirement.
3. First question: can the licence allow lending at all? An EMI cannot lend customer balances. Options: apply for a bank licence (high capital and time), partner with a lender or bank (lower capital, less control), or keep the product without lending.
4. Capital is idle money that does not grow the business, so return on equity falls as capital rises. The trade-off is worth it when the capital protects the licence, enables a product the licence needs, or covers a risk that could cause serious loss.

---

## Day 13: Liquidity and deposit concentration

**Date:** 2026-12-21
**Week:** 2, Neobank and banking-as-a-service economics

**Takeaway:** A firm that takes deposits must hold enough cash and liquid assets to pay customers on request, so a profitable firm can still fail if too many deposits leave at once.

### Lesson summary

- **Liquidity:** the ability to pay out cash when customers ask. Cash, central bank balances and government bonds that can be sold quickly are liquid. A five-year loan is not.
- **Maturity mismatch:** deposits can be withdrawn on demand, but loans run for years. The firm bridges the gap with a buffer of liquid assets.
- **Deposit concentration:** if a large share of deposits comes from a few customers or one segment, such as business accounts or one employer, a shock to that group can drain funds quickly.
- **Liquidity rules:** UK banks must hold enough high-quality liquid assets to survive a stressed 30-day outflow, measured by the liquidity coverage ratio (LCR) (check current PRA rules).
- **Product point:** instant-access savings need a bigger liquidity buffer than fixed-term products. Pricing and withdrawal terms are liquidity decisions too.

**Example (illustrative):** A neobank holds £200,000,000 of deposits, of which £60,000,000 comes from 50 business customers. If those customers withdraw half, that is £30,000,000 to pay out quickly. With a liquid buffer of £40,000,000, the bank can meet the outflow. With a buffer of £20,000,000, it cannot.

**Real-world reference:** The PRA Rulebook (part of the Bank of England) sets the UK liquidity rules for banks. Check the current text before quoting any ratio.

### Questions

1. What is liquidity, and which assets count as liquid?
2. What is deposit concentration, and why does it matter?
3. Applied case: 25% of your deposits come from one fast-growing customer segment. The CFO wants to pay a higher savings rate to win more of them. What do you check before agreeing?
4. Interview question: A neobank is profitable, but deposits fall 20% in a week after a negative press story. What should a product leader contribute in the first 48 hours?

### Model answers

1. Liquidity is the ability to pay out cash on request. Liquid assets include cash, central bank balances and government bonds that can be sold quickly.
2. Deposit concentration is when a large share of deposits comes from a few customers or one group. A shock to that group can drain funds fast.
3. Check how stable the new deposits are (rate sensitivity and whether they stay after the promotion), the liquidity buffer needed, the cost of the higher rate, and the effect on margin. Test on a cohort first and track balances after the promotional period ends.
4. Work with treasury on the liquidity position, pause new commitments that use cash, give customers clear and accurate information, track daily outflows, and prepare facts for the board. The product lead supports communication and product changes but does not set liquidity policy.

---

## Day 14: Week 2 case: choosing a licence model for a savings-and-spend product

**Date:** 2026-12-21
**Week:** 2, Neobank and banking-as-a-service economics

**Takeaway:** The licence model follows from the product: spend-only features can run on an EMI, but savings deposits need a bank licence or a bank partner, and each choice changes capital, protection, launch time and margin.

### Lesson summary

- **Product scope:** list what the customer gets (spending, transfers, savings, overdraft, lending). Each feature needs a licence permission.
- **Protection:** savings deposits are FSCS-covered when held at an authorised bank. E-money balances are protected by safeguarding.
- **Cost and time:** own-funds capital, compliance staff, audit costs and the time to authorisation.
- **Partner model:** a bank partner gives licence cover and a faster launch, but it takes a share of margin and sets product limits.
- **Decision:** compare the options on time to market, cost, control and margin, then test the choice against the product roadmap.

| Option | Time to launch (illustrative) | Margin kept | Main constraint |
|---|---|---|---|
| A: Own EMI for spend and transfers only | about 6 months | Interchange and FX fees, 100% | No savings deposits |
| B: Bank partner for savings | about 4 months | Partner keeps its share of the spread | Partner's rules and terms |
| C: Own bank licence | 2 to 3 years | 100% of the spread | Capital, time and cost |

**Example (illustrative):** A savings product holds £250,000,000 of deposits (50,000 savers at £5,000 average). The partner pays savers 4% and invests at 5%, so the spread is 1%, or £2,500,000 a year. If the contract splits the spread 60/40 in the partner's favour, the fintech keeps £1,000,000 a year before its own costs. Option B launches sooner but gives up £1,500,000 a year of spread. The business case must show whether the earlier launch is worth that cost.

**Real-world reference:** The FCA Register (register.fca.org.uk) shows which firms are authorised and what permissions they hold. Check it before naming any partner.

### Questions

1. Which licence type can support a spend-only wallet, and which one is needed for savings deposits?
2. What does a partner model give you, and what does it cost you?
3. Applied case: Your team wants a 4% savings feature in 3 months. The partner bank says it needs 6 months. Engineering says the feature is ready. What do you propose?
4. Interview question: Design the licence route for a UK product with spending, savings and an overdraft. Which option would you choose, and what would change your mind?

### Model answers

1. An EMI can support a spend-only wallet. Savings deposits need a bank licence, either your own or through a bank partner.
2. A partner gives licence cover, a faster launch and lower capital needs. It costs a share of margin, control over the product, and dependence on the partner's timeline.
3. Propose a phased launch: ship the wallet on time, and launch savings when the partner's approval is in place. Ask the partner for milestones and confirm which regulatory approvals apply. Test whether an interim feature (for example, a waitlist or an existing product) keeps users engaged. Track waitlist size and conversion.
4. Choose the partner model for speed, with a plan to revisit. Change the choice to an own bank licence if projected deposits are large enough that the extra spread justifies the capital and time, or if partner terms make the margin too thin.

---
