import numpy as np
import pandas as pd

def calculate_revenue(df):
    a =df[df['Transaction Type']=='Sale']['Line Total'].sum() - df[df['Transaction Type']=='Return']['Line Total'].sum()
    
    return a

def net_revenue (df):
    b= df.groupby('Transaction Type')['Line Total'].sum()
    net = b['Sale'] +b['Return']
    return net

def sale_revenue(df):
    a =df[df['Transaction Type']=='Sale']['Line Total'].sum()
    return a
    
    
    