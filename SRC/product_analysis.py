import pandas as pd
import numpy as np

def revenue_by_product(df,sf):
    c=pd.merge(df,sf,on='Product ID',how= 'outer').groupby('Product ID')['Line Total'].sum()
    c=c.sort_values(ascending=False)
    return c
def top_10_products(df,sf):
    a= revenue_by_product(df,sf)
    top= a.head(10)
    bottom = a.tail(10)
    return top,bottom 

def revenue_by_product_category(df,sf):
    c=pd.merge(df,sf,on='Product ID',how= 'left').groupby('Category')['Line Total'].sum()
    
    return c.sort_values(ascending=False)


def return_rate_by_product(df):
    sales = df[df['Transaction Type'] == 'Sale'].groupby('Product ID')['Quantity'].sum()

    returns = df[df['Transaction Type'] == 'Return'].groupby('Product ID')['Quantity'].sum()

    returns = returns.reindex(sales.index, fill_value=0)

    return_rate = (returns.abs() / sales.replace(0, np.nan)) * 100

    return return_rate.sort_values(ascending=False)

def rev_by_product_size(df):
    k = df.groupby('Size')['Line Total'].sum()
    return k.sort_values(ascending= False)

def revenue_by_colour(df):
    k=df.groupby('Color')['Line Total'].sum()
    
    return k.sort_values(ascending= False)
    
    