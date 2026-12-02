# Reference model verification
- Historical reconciliation: 48 annual checks passed (absolute tolerance 0.01 lakh).
- Independent Python vs exported spreadsheet cached numerical values: 3776 comparisons, 0 missing cached numeric values, maximum absolute difference 4.547473509e-13; 0 discrepancies above 1e-6.
- Application test cases: 28 documented, all pending. Desktop Microsoft Excel not independently opened.
- Source: Day 31 inputs and deterministic Python reference; formula engine cached outputs, not statistical validation.
