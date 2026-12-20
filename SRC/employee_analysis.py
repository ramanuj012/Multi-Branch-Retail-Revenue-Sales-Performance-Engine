import pandas as pd
import numpy as np

def employee_revenue(df):
    rev = df.groupby('Employee ID')['Line Total'].sum()
    return rev.sort_values(ascending= False)

def employee_performance(df):

    a = employee_revenue(df)

    top_10 = a.head(10)
    bottom_10 = a.tail(10).sort_values(ascending=True)

    return top_10, bottom_10

def employee_invoice_count(df):
    rev = df.groupby('Employee ID')['Invoice ID'].nunique()
    return rev.sort_values(ascending=False)

def average_employee_revenue(df):
    revenue = df.groupby('Employee ID')['Line Total'].sum()
    invoice = df.groupby('Employee ID')['Invoice ID'].nunique()
    average = revenue/invoice.replace(0,np.nan)
    return average.sort_values(ascending = False)

