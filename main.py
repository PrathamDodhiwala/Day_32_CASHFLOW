from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import StreamingResponse
from pydantic import BaseModel, Field
from pathlib import Path
import csv,io,calendar,math
ROOT=Path(__file__).resolve().parent.parent/'financial_reference'
def read(p):
 with (ROOT/p).open() as f:return list(csv.DictReader(f))
H=read('data/historical_cashflow.csv'); S=read('data/forecast_assumptions.csv'); W=[float(r['weight']) for r in read('data/seasonality.csv')]
app=FastAPI(title='CASHFLOW');app.add_middleware(CORSMiddleware,allow_origins=['http://localhost:3000','http://127.0.0.1:3000'],allow_methods=['*'],allow_headers=['*'])
class Assumptions(BaseModel):
 scenario:str='Base'
 growth:float|None=Field(None,ge=-100,le=100)
 delay:float=Field(0,ge=-30,le=90)
 cost:float|None=Field(None,ge=-100,le=100)
 reserve:float=Field(75,ge=0,le=1000)
 financing:float=Field(0,ge=0,le=1000)
def forecast(a):
 s=next((r for r in S if r['scenario']==a.scenario),None)
 if s is None:raise ValueError('Unknown scenario')
 p={k:float(v) for k,v in s.items() if k!='scenario'}; p['growth']=p['growth'] if a.growth is None else a.growth/100;p['opex_growth']=p['opex_growth'] if a.cost is None else a.cost/100
 cash,ar,inv,ap,short,long=[float(H[-1][k]) for k in ['closing_cash','ar','inventory','ap','short_debt','long_debt']]; rows=[]; annual=sum(float(r['revenue']) for r in H[-12:])*(1+p['growth']); ac=annual*p['cogs_share']
 for i,w in enumerate(W):
  y,m=(2026,i+4) if i<9 else (2027,i-8);days=calendar.monthrange(y,m)[1];rev=annual*w;cs=rev*p['cash_sales_share'];cr=rev-cs;cogs=ac*w
  nar=min(ar+cr,annual*(1-p['cash_sales_share'])*(p['collection_days_credit']+a.delay)/365);ni=max(0,inv-cogs,ac*p['inventory_days']/365);pur=cogs+ni-inv;na=min(ap+pur,ac*p['supplier_days']/365);col=ar+cr-nar;sup=ap+pur-na
  wages=288*(1+p['opex_growth'])/12;opex=192*(1+p['opex_growth'])/12;interest,tax,capex,debt,div=[p[k]/12 for k in ['annual_interest','annual_tax','annual_capex','annual_debt_repayment','annual_dividends']];loan=(p['annual_loan_proceeds']+a.financing)/12;short+=loan-debt
  if short < -1e-8 or nar<0:raise ValueError('Invalid debt or collection assumptions')
  cfo=cs+col-sup-wages-opex-tax;cfi=-capex;cff=loan-debt-interest-div;inflows=cs+col+loan;outflows=sup+wages+opex+interest+tax+capex+debt+div;net=inflows-outflows;close=cash+net;cl=na+short;burn=max(0,-cfo);dso=(ar+nar)/2/rev*days if rev>0 else None;dio=(inv+ni)/2/cogs*days if cogs>0 else None;dpo=(ap+na)/2/pur*days if pur>0 else None;ccc=dso+dio-dpo if None not in (dso,dio,dpo) else None
  r=dict(scenario=a.scenario,month=f'{y}-{m:02}',days=days,opening_cash=cash,revenue=rev,cash_sales=cs,credit_sales=cr,customer_collections=col,opening_ar=ar,ar=nar,cogs=cogs,opening_inventory=inv,inventory=ni,purchases=pur,opening_ap=ap,ap=na,supplier_payments=sup,wages=wages,opex=opex,interest=interest,tax=tax,capex=capex,loan_proceeds=loan,debt_repayments=debt,dividends=div,other_inflows=0,other_outflows=0,short_debt=short,long_debt=long,cfo=cfo,cfi=cfi,cff=cff,inflows=inflows,outflows=outflows,net_cash=net,closing_cash=close,reserve=a.reserve,reserve_gap=max(0,a.reserve-close),zero_cash_gap=max(0,-close),operating_burn=burn,runway_months=max(0,close)/burn if burn else None,nwc=close+nar+ni-cl if close>=0 else None,current_ratio=(close+nar+ni)/cl if close>=0 and cl>0 else None,quick_ratio=(close+nar)/cl if close>=0 and cl>0 else None,cash_ratio=close/cl if close>=0 and cl>0 else None,dso_total_sales=dso,dio=dio,dpo=dpo,ccc=ccc);rows.append(r);cash,ar,inv,ap=close,nar,ni,na
 return rows
@app.post('/forecast')
def run(a:Assumptions):
 try: rows=forecast(a)
 except ValueError as e:raise HTTPException(422,str(e))
 display=[dict(r,opening=r['opening_cash'],closing=r['closing_cash'],collections=r['cash_sales']+r['customer_collections'],suppliers=r['supplier_payments'],debt=r['debt_repayments'],financing=r['loan_proceeds'],net=r['net_cash'],gap=r['reserve_gap']) for r in rows];return dict(rows=display,minimum=min(r['closing_cash'] for r in rows),gap=max(r['reserve_gap'] for r in rows),breaches=sum(r['reserve_gap']>0 for r in rows),ending=rows[-1]['closing_cash'])
@app.post('/export')
def export(a:Assumptions):
 rows=forecast(a);s=io.StringIO();w=csv.DictWriter(s,fieldnames=rows[0]);w.writeheader();w.writerows(rows);return StreamingResponse(iter([s.getvalue()]),media_type='text/csv')
