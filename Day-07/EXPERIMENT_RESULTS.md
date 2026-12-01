# Day 07 — Experimental Results

## Experiment 01: Owner Approval

- Staff: Ravi
- Product: Bandages
- Quantity: 20
- Unit price: INR 50
- Total: INR 1000
- Owner decision: Approved
- Result: PASS

## Experiment 02: Owner Rejection

- Expected: No reorder record saved.
- Result: User-verified.

## Experiment 03: Invalid Input Validation

- Unsupported products
- Negative quantities
- Missing quantities
- Zero quantities
- Excessive quantities
- Invalid approval responses

Manual testing reported complete. Individual test logs are not archived.

## Experiment 04: Unsafe Save Before Interrupt

| Metric | Expected | Actual |
|---|---:|---:|
| Records before approval | 1 | 1 |
| Records after approval | 2 | 2 |
| Premature writes | 1 | 1 |
| Duplicate records | 1 | 1 |

**Result: PASS**

## Conclusion

LangGraph node resumption can repeat side effects performed before interrupt(). The corrected workflow places persistence in a separate Operations node after human approval.

The unsafe experiment was isolated from the main reorder data.