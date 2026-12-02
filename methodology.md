# CASHFLOW | Financial methodology
All monetary values INR lakh; month YYYY-MM; fiscal year April–March. Amounts unrounded internally; display 2 decimals, days 1 decimal. Stocks are opening/closing month balances, flows cover the month. 36 synthetic historical months April 2023–March 2026; 12 forecast months April 2026–March 2027. Cash sales are received immediately; customer_collections means credit receipts ONLY. Purchases are all on credit. No GST, write-offs, other accruals or inventory losses. Wages = 60% of cash operating expenses; opex excludes wages.

## Direct cash flow and working capital
| Metric | Formula / interpretation | Excel (forecast row 2) |
|---|---|---|
| Cash sales | revenue × cash share | =E2*'Forecast Assumptions'!C2 |
| Credit sales | revenue − cash sales | =E2-F2 |
| Credit collections | opening AR + credit sales − closing AR | =I2+G2-J2 |
| Purchases | COGS + closing inventory − opening inventory | =K2+M2-L2 |
| Supplier payments | opening AP + purchases − closing AP | =O2+N2-P2 |
| Total cash inflows | cash sales + credit collections + loan proceeds + other operating receipts | =F2+H2+W2+Z2 |
| Total outflows | supplier payments + wages + opex + interest + tax + capex + debt repayments + dividends + other operating outflows | =SUM(Q2:V2)+X2+Y2+AA2 |
| Net flow | inflows − outflows | =AG2-AH2 |
| Closing cash | opening cash + net cash; next month opening = this closing | =D2+AI2 |
| CFO | cash sales + collections + other inflows − supplier payments − wages − opex − taxes − other outflows | =F2+H2+Z2-Q2-R2-S2-U2-AA2 |
| CFI | −capex | =-V2 |
| CFF | proceeds − principal repayments − interest − dividends | =W2-X2-T2-Y2 |
| NWC | cash + AR + inventory − AP − short debt | =IF(AJ2<0,"N/M",AJ2+J2+M2-P2-AB2) |
| Current ratio | (cash+AR+inventory)/(AP+short debt) | =IF(OR(AJ2<0,P2+AB2<=0),"N/M",(AJ2+J2+M2)/(P2+AB2)) |
| Quick ratio | (cash+AR)/(AP+short debt) | same guard, numerator AJ2+J2 |
| Cash ratio | cash/(AP+short debt) | same guard, numerator AJ2 |
| DSO | average AR / total monthly revenue × actual days (LEDGER convention; credit-only DSO optional and separately labelled) | =IF(E2>0,AVERAGE(I2,J2)/E2*C2,"N/M") |
| DIO | average inventory / monthly COGS × actual days | =IF(K2>0,AVERAGE(L2,M2)/K2*C2,"N/M") |
| DPO | average AP / monthly purchases × actual days | =IF(N2>0,AVERAGE(O2,P2)/N2*C2,"N/M") |
| CCC | DSO + DIO − DPO; undefined if any component undefined | =IF(COUNT(AT2:AV2)=3,AT2+AU2-AV2,"N/M") |
| Operating burn | MAX(0,−CFO), excludes capex/debt | =MAX(0,-AD2) |
| Runway | MAX(0,closing cash)/operating burn; N/M when burn zero (no finite operating-burn runway), 0 if deficit and positive burn | =IF(AN2>0,MAX(0,AJ2)/AN2,"N/M") |
| Reserve | editable fixed management target, default 75; not legal minimum | ='Forecast Assumptions'!M2 |
| Reserve shortfall | MAX(0,reserve−closing cash) | =MAX(0,AK2-AJ2) |
| Zero cash gap | MAX(0,−closing cash) | =MAX(0,-AJ2) |
| External funding requirement | max monthly reserve gap over horizon (single upfront injection equivalent, no financing costs, assuming all explicit financing already included); never sum monthly gaps | =MAX(AL2:AL13) |

## Forecast sequence
FY26 revenue 2400 × (1+growth) = annual forecast revenue; monthly revenue = annual × seasonal weight. Weights normalized to sum 1, fixed across years. Annual COGS = revenue × COGS share. Closing AR target = annual credit sales × collection_days_credit/365, capped at opening AR + credit sales. Closing inventory = MAX(0, opening inventory−monthly COGS, annual COGS×inventory_days/365). Closing AP = MIN(opening AP+purchases, annual COGS×supplier_days/365). Supplier days are a COGS-proxy target, not the measured purchases-based DPO. Target balances reset monthly, not an invoice ageing simulation; immediate release of excess opening working capital is optimistic where target reduces sharply. Annual wages/opex baseline 288/192 grow by opex_growth, spread evenly. Annual capex, interest, tax, debt principal, dividends and explicit loan proceeds divided by 12. Principal reduces short debt; any explicit new proceeds add to short debt; long debt unchanged. Reject negative debt, growth below −100%, invalid shares, negative amounts and missing values before calculating. No automatic funding. Negative cash is a projected unfinanced deficit, not an accounting asset or overdraft; suppress NWC and liquidity ratios until funded. Historical annual CCC uses 365 days consistent with LEDGER; monthly uses actual calendar days and simple opening/closing average.

## Research and decisions
Direct cash budgeting reveals timing; indirect bridge checks accrual profit against cash after noncash and working-capital adjustments. IAS 7 classifies operating/investing/financing cash flows. Historical interest classification is retained from LEDGER, not a universal statutory policy. Working capital targets reflect management policy, not industry benchmarks. Cash reserve should be calibrated using unavoidable payments, variability, credit access and stress scenarios; fixed 75 is illustrative. Seasonal weights represent synthetic sales patterns; repeat pattern cannot establish actual seasonality or predictive skill. Alternatives: invoice-level cash receipt schedules, 13-week rolling forecasts, regression/ETS/seasonal-naive forecasts; evaluate using chronological holdout and MAE, RMSE and bias in INR lakh (avoid MAPE where cash can be zero/negative). Use rolling-origin validation, avoid leakage, compare against seasonal naive and deterministic baseline. 36 synthetic observations are insufficient to infer real predictive accuracy. Runway is a static operating burn estimate; reserve/zero-crossing forecast is superior for uneven capex and debt. No guarantee of funding access or liquidity.

## April 2026 base worked example
- revenue: 190.080000
- cash_sales: 38.016000
- credit_sales: 152.064000
- customer_collections: 162.792767
- purchases: 127.282301
- supplier_payments: 136.131616
- inflows: 200.808767
- outflows: 199.989950
- net_cash: 0.818817
- closing_cash: 34.818817
- reserve_gap: 40.181183
- nwc: 446.125667
- current_ratio: 2.072029
- quick_ratio: 0.971019
- cash_ratio: 0.083669
- dso_total_sales: 59.128096
- dio: 106.686454
- dpo: 57.881262
- ccc: 107.933288
- operating_burn: 0.000000
- runway_months: None
