import pandas as pd
import numpy as np
from SRC.data_cleaning import clean_data
from SRC.revenue_engine import *
from SRC.branch_analysis import *
from SRC.product_analysis import *
from SRC.Customer_analysis import *
from SRC.employee_analysis import *
from SRC.time_analysis import *

df= pd.read_csv(r"C:\Users\KIIT\OneDrive\Desktop\cpp\Multi-Branch Retail Revenue & Sales Performance Engine\data\transactions.csv")
pf=pd.read_csv(r"C:\Users\KIIT\OneDrive\Desktop\cpp\Multi-Branch Retail Revenue & Sales Performance Engine\data\stores.csv")
sf=pd.read_csv(r"C:\Users\KIIT\OneDrive\Desktop\cpp\Multi-Branch Retail Revenue & Sales Performance Engine\data\products.csv")

df= clean_data (df)
print("Transactions:", df.shape)
print("Stores:", pf.shape)
print("Products:", sf.shape)

print("\nMissing values after cleaning:")
print(df.isna().sum())




print("\n========== REVENUE ANALYSIS ==========")

print("Total Revenue:", calculate_revenue(df))

print("\nNet Revenue:", net_revenue(df))

print("\nSales Revenue :",sale_revenue(df))



print("\n========== BRANCH ANALYSIS ==========")

print("\nRevenue by Store:")
print(revenue_by_store(df))

print("\nTop 5 Stores:")
print(top_stores(df))

print("\nBottom 5 Stores:")
print(bottom_stores(df))

print("\nAverage Store Revenue:")
print(average_store_revenue(df))

print("\nRevenue by Country:")
print(revenue_by_country(df, pf))

print("\nStores by Country:")
print(stores_by_country(pf))

print("\nStore Performance:")
print(store_performance(df)) 

print("\nReturn rate analysis :")
print(return_rate_by_store(df))



print("\n========== PRODUCT ANALYSIS ==========")

print("\nRevenue by Product:")
print(revenue_by_product(df, sf))

top, bottom = top_10_products(df, sf)

print("\nTop 10 Products:")
print(top)

print("\nBottom 10 Products:")
print(bottom)

print("\nRevenue by Category:")
print(revenue_by_product_category(df, sf))

print("\nReturn Rate by Product:")
print(return_rate_by_product(df))

print("\nRevenue by Size:")
print(rev_by_product_size(df))

print("\nRevenue by Color:")
print(revenue_by_colour(df))



print("\n========== EMPLOYEE ANALYSIS ==========")

print("\nEmployee Revenue:")
print(employee_revenue(df))

top, bottom = employee_performance(df)

print("\nTop 10 Employees:")
print(top)

print("\nBottom 10 Employees:")
print(bottom)

print("\nEmployee Invoice Count:")
print(employee_invoice_count(df))

print("\nAverage Employee Revenue per Invoice:")
print(average_employee_revenue(df))







print("\n========== CUSTOMER ANALYSIS ==========")

print("\nCustomer Spending:")
print(customer_spending(df))

top, bottom = customer_ranking(df)

print("\nTop 10 Customers:")
print(top)

print("\nBottom 10 Customers:")
print(bottom)

print("\nRepeat Customers:")
print(repeat_customer(df))

print("\nAverage Invoices per Customer:")
print(average_spending(df))

print("\nCustomer Purchase Frequency:")
print(customer_purchase_freq(df))








print("\n========== TIME ANALYSIS ==========")

print("\nMonthly Revenue:")
print(monthly_revenue(df))

print("\nQuarterly Revenue:")
print(quarterly_revenue(df))

print("\nYearly Revenue:")
print(yearly_revenue(df))

print("\nMonthly Revenue Growth (%):")
print(monthly_revenue_growth(df))

print("\nQuarterly Revenue Growth (%):")
print(quarterly_revenue_growth(df))

print("\nYearly Revenue Growth (%):")
print(yearly_revenue_growth(df))