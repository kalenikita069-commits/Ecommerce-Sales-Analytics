import pandas as pd
import numpy as np

#Read Excel file
df = pd.read_excel('Ecommerce_Unclean_Project.xlsx')

#Display first 5 rows
print("First 5 Rows:")
print(df.head())

#Check dataset information
print("\nDataset Information:")
df.info()

#Statistical summary
print("\nDataset Description:")
print(df.describe())

#Check rows and columns
print("\nDataset Shape:")
print(df.shape)

#Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

#Replace invalid values with NaN
df.replace(['N/A', 'NULL', ''], np.nan, inplace=True)

#Remove Extra Spaces
df=df.apply(lambda x: x.str.strip() if x.dtype =='object' else x)

#convert text into proper case
df['Customer_Name']=df['Customer_Name'].str.title()

df['City']=df['City'].str.title()

df['State']=df['State'].str.title()

#keep only valid email record
df=df[df['Email'].str.contains('@',na=False)]

#convert Date Columns
df['Order_Date'] = pd.to_datetime(df['Order_Date'], errors='coerce',dayfirst=True)

#convert Numberic Columns
cols=['Qty','Unit_Price','Discount']
for c in cols:
    df[c]=pd.to_numeric(df[c],errors='coerce')

#Remove records having negative or zero quantity
df=df[df['Qty']>0]

#Full Missing Values
df['Discount'] = df['Discount'].fillna(0)
df['Phone'] = df['Phone'].astype('string')
df['Phone'] = df['Phone'].fillna('Unknown')
df['Order_Date'] = pd.to_datetime(df['Order_Date'], errors='coerce', dayfirst=True)

#Feature engineering
df['Sales']=df['Qty']*df['Unit_Price']

#Net Amount
df['Net_Amount']=df['Sales']-(df['Sales']*df['Discount']/100)

#Profit
df['Profit']=df['Net_Amount']*0.20

#Order Month
df['Month']=df['Order_Date'].dt.month_name()

#order year
df['Year']=df['Order_Date'].dt.year

#weekday
df['Weekday']=df['Order_Date'].dt.day_name()

print(df.isnull())
print(df.describe())

#Export Clean Data
df.to_csv('Clean_Ecommerce.csv',index=False)

#Import Data into Mysql
from sqlalchemy import create_engine
from sqlalchemy.engine import URL

# Connect Python to PostgreSQL
connection_url = URL.create(
    drivername="postgresql+psycopg2",
    username="postgres",
    password="Nikk@777",
    host="localhost",
    port=5432,
    database="ecommerce"
)

engine = create_engine(connection_url)

# Import cleaned data into PostgreSQL
df.to_sql(
    name="orders",
    con=engine,
    schema="public",
    if_exists="replace",
    index=False
)

print("Data successfully imported into PostgreSQL!")






























