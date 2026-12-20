import numpy as np
import pandas as pd

def revenue_by_store(df):
    b= df.groupby('Store ID')['Line Total'].sum()
    
    
    return b

def top_stores(df):
    z= revenue_by_store(df)
    z = z.sort_values(ascending=False)
    return z.head()

def bottom_stores(df):
    z= revenue_by_store(df)
    z = z.sort_values()
    return z.head()

def average_store_revenue(df):
    z= revenue_by_store(df)
    return z.mean()

def revenue_by_country(df,pf):
    a=pd.merge(df,pf,on='Store ID',how ='left')
    b = a.groupby('Country')['Line Total'].sum()
    b= b.sort_values(ascending=False)
    return b

def return_rate_by_store(df):
    b = df[df['Transaction Type'] == 'Sale'].groupby('Store ID')['Line Total'].sum()
    c= df[df['Transaction Type'] == 'Return'].groupby('Store ID')['Line Total'].sum()
    return_rate = (c.abs()*100)/b
    return  return_rate.sort_values(ascending=False)
    
    


def store_performance(df):
    net_s =df[df['Transaction Type'] == 'Sale'].groupby('Store ID')['Line Total'].sum()
    net_r =df[df['Transaction Type'] == 'Return'].groupby('Store ID')['Line Total'].sum()
    
    net_r = net_r.reindex(net_s.index,fill_value=0)
    
    net_revenue = net_s + net_r
    
    invoice_count = df.groupby('Store ID')['Invoice ID'].nunique()
    
    net_return = (net_r.abs() *100 )/net_s.replace(0,np.nan)
    Average_Transaction_value = net_revenue / invoice_count.replace(0,np.nan)
    
    a = pd.DataFrame({'Sales' :net_s ,
                      'Returns' : net_r,
                      'Net Revenue' : net_revenue,
                      'Invoice Count' : invoice_count,
                      'Net Return' : net_return,
                      'Average Transcation' : Average_Transaction_value})
    
    return a.sort_values('Net Revenue' ,ascending= False)

def stores_by_country(pf):
    c = pf.groupby('Country')['Store ID'].nunique()
    
    return c.sort_values(ascending=False)
    
    