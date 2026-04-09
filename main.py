
import pandas as pd
from narwhals._compliant import column

df=pd.read_csv('data/daily_sales_data_0.csv')

df1=pd.read_csv('data/daily_sales_data_1.csv')
df2=pd.read_csv('data/daily_sales_data_2.csv')
combined_df=pd.concat([df,df1,df2])
combined_df['sales']=combined_df['price']*combined_df['quantity']
combined_df.columns = ['product', 'price', 'quantity', 'date', 'region', 'sales']





combined_df=combined_df[combined_df['product']=='pink morsel']
combined_df.to_csv('final_output,index=false')

combined_df.to_csv('master_data_csv')
combined_df.info()

