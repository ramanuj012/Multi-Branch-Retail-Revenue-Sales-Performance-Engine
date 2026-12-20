import numpy as np
import pandas as pd

def monthly_revenue(df):
    a= df.groupby(df['Date'].dt.to_period('M'))['Line Total'].sum()
    return a.sort_index()

def quarterly_revenue(df):
    a = df.groupby(df['Date'].dt.to_period('Q'))['Line Total'].sum()
    return a.sort_index()

def yearly_revenue(df):
    a= df.groupby(df['Date'].dt.year)['Line Total'].sum()
    return a.sort_index()

def monthly_revenue_growth(df):
    a = monthly_revenue(df)
    b = a.pct_change() * 100
    return b

def quarterly_revenue_growth(df):
    a = quarterly_revenue(df)
    b = a.pct_change() * 100
    return b

def yearly_revenue_growth(df):
    a = yearly_revenue(df)
    b = a.pct_change() * 100
    return b