# -- Exercise #1--
import pandas as pd 
df = pd.read_csv("data/messy_sales.csv")
df.info()
print(df.isnull().sum())

# 3 Data Quality Issues:
#1. There are missing values , in the customer ID, 
# the customer ID has 4,438 non-null so there are 362 
# are missing.
#2. The unit price is a string but it should be a float.
#3. The order date is a string but it should be a datetime object.
 
#-- Exercise #2--
df.columns = df.columns.str.lower().str.replace(" ", "_")
print(df.columns.tolist())

#-- Exercise #3-- 
print(df.shape) # shape before the (rows, columns)
df["quantity_sold"] = df["quantity_sold"].fillna(df["quantity_sold"].mean())
#The quantity_sold with the mean, only 2% is missing so
# this is a good estimate to keep orders instead of throwing them away.

df = df.dropna(subset=["order_id", "order_date",])
#drops rows mising the order_id and or order_date,
#identifying the sale so we cant make them up so those rows are unable to be trusted

print(df.shape) #shape after
print(df.isnull().sum()) #check for missing values

# -- Exercise #4--
df["order_date"] = pd.to_datetime(df["order_date"], errors = "coerce")
print(df["order_date"].isna().sum())

df["unit_price"] = df["unit_price"].str.replace("$","").str.replace(",", "").astype(float)
df["quantity_sold"]=df["quantity_sold"].astype(int)
df["revenue"] = (df["unit_price"] * df["quantity_sold"]).round(2)
print(df.dtypes)

#-- Exercise #5--
print(df.duplicated().sum())
df = df.drop_duplicates()
print(df.shape)

# -- Exercise #6--
print(df.describe())
# 1. the quantity sold being 9999 is not feasible, 
# it is good to use as a placeholder I dont know for what reason,
# but its good because it is noticable and changes the numbers drastically.
# 2. the unit_price and revenue mins are negative, having a negative is in place
# possibly to showcase a return or refund.

df = df[df["quantity_sold"] != 9999]
print(df.shape)

# -- Exercise #7--
df.to_csv("data/clean_sales.csv", index=False)
check = pd.read_csv("data/clean_sales.csv")
check.info()
check = pd.read_csv("data/clean_sales.csv", parse_dates=["order_date"])
check.info()