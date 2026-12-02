# CASHFLOW / Day 32
Local Next.js + FastAPI prototype. Run backend and frontend in separate terminals. Python 3.10+ and Node 22 recommended.

Backend: `cd backend`, `py -3.10 -m venv .venv`, `.\.venv\Scripts\Activate.ps1`, `python -m pip install -r requirements.txt`, `python -m uvicorn main:app --port 8000`.
Frontend: `cd frontend`, `npm install`, `npm run dev`. Open http://localhost:3000.

All values INR lakh. Starting balances from Day 31 LEDGER reference statements, FY2026. Forecast months April 2026–March 2027. No Day 32 collaborator file supplied. Monthly revenue uses annual revenue / 12, annual growth assumption and sinusoidal seasonality. AR uses assumed 57-day baseline plus delay; inventory and AP scale with COGS using FY2026 closing balances. Cash tax estimated at 25% of positive earnings before tax; interest and debt repayments assumed 5 lakh/month each; capex 200/12. No dividends assumed. Financing optional in month one only. Negative cash represents an unfunded deficit. Peak funding gap is maximum reserve shortfall, not a sum of monthly gaps. No historical monthly data or fitted statistical model. Not financial advice. API and cash bridge tested; npm registry unavailable in build environment, so frontend compilation and browser verification pending.

## V2 collaborator integration
Uses the original financial_reference files. Seven reference scenarios independently reproduced in Python (4,116 field comparisons, including identifiers and nulls). UI exposes three main scenarios and editable growth, incremental collection delay, expense growth, reserve and annual financing. Financing spread monthly. Full forecast CSV includes all reference fields. Browser/build not verified; workbook test cases, statistical forecasts, PDF export and historical upload/validation UI not implemented.
