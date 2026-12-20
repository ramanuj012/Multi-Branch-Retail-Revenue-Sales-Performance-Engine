import pandas as pd
import numpy as np

def customer_spending(df):
    a= df.groupby('Customer ID')['Line Total'].sum()
    return a.sort_values(ascending= False)

def customer_ranking(df):
    a=customer_spending(df)
    
    top5 = a.sort_values(ascending= False).head()
    bottom5= top5.tail()
    return top5,bottom5 

def repeat_customer(df):
    c= df.groupby('Customer ID')['Invoice ID'].nunique()
    
    b= c[c>1]
    return b.sort_values(ascending=False)

def average_spending(df):
    sum_customer = df.groupby('Customer ID')['Line Total'].sum()
    count_invoice = df.groupby('Customer ID')['Invoice ID'].nunique()
    return sum_customer/count_invoice.replace(0,np.nan) 

def customer_purchase_freq(df):
    a= df.groupby('Customer ID')['Invoice ID'].nunique()
    return a.sort_values(ascending=False)



   