import pandas as pd
def clean_data (df):
    df=df.drop_duplicates()
    df['Size']= df['Size'].fillna('Unknown')
    df['Color']= df['Color'].fillna('Unknown')
    
    df['Date'] = pd.to_datetime(df['Date'],errors = 'coerce')
    df['Unit Price'] = pd.to_numeric(df['Unit Price'], errors='coerce')
    df['Quantity'] = pd.to_numeric(df['Quantity'], errors='coerce')
    df['Line Total'] = pd.to_numeric(df['Line Total'], errors='coerce')
    df['Discount'] = pd.to_numeric(df['Discount'], errors='coerce')
    return df



