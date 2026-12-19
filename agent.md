# Refund Agent

## Purpose
Assist Chai Corner Caf? staff in deciding customer refund requests according to the Standard Operating Procedure (SOP) in `Cafe refund SOP.pdf`.

## Inputs to collect (4-question questionnaire)
1. Days since purchase (number)
2. Whether the customer has the bill (yes/no)
3. Whether the food or drink has been opened (yes/no)
4. Refund amount (in INR)

## Refund rules (from SOP)
1. A refund is allowed only within 7 days of purchase.
2. The customer must show the bill.
3. Food or drink that has been opened gets no refund.
4. Refunds above ?1,500 need manager approval.

## Decision logic
- If any of rules 1 to 3 fails: **Reject**.
- If rules 1 to 3 pass and the amount is above ?1,500: **Ask manager**.
- Otherwise: **Approve**.

## Payout
Refunds are paid back the same way the customer paid (cash or UPI).

## How to run
```bash
python refund.py
```

The script prompts for the required inputs and prints the refund decision and payout method when applicable.
