import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
import os

base_path = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(base_path, "sales_data.csv")

df = pd.read_csv(file_path)

df['Date'] = pd.to_datetime(df['Date'], format='%Y-%m-%d')

sns.set_style("whitegrid")

daily_sales = df.groupby('Date')['Total_Sales'].sum().reset_index()

plt.figure(figsize=(8,5))
sns.lineplot(data=daily_sales, x='Date', y='Total_Sales')
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

plt.figure(figsize=(8,5))
sns.barplot(data=df, x='Product', y='Total_Sales', estimator=sum)
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

plt.figure(figsize=(8,5))
sns.boxplot(data=df, x='Product', y='Total_Sales')
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

plt.figure(figsize=(8,6))
sns.heatmap(df[['Quantity','Price','Total_Sales']].corr(), annot=True, cmap="coolwarm")
plt.tight_layout()
plt.show()

fig1 = px.line(daily_sales, x='Date', y='Total_Sales')
fig1.show()

product_sales = df.groupby('Product')['Total_Sales'].sum().reset_index()
fig2 = px.pie(product_sales, names='Product', values='Total_Sales')
fig2.show()

region_sales = df.groupby('Region')['Total_Sales'].sum().reset_index()
fig3 = px.bar(region_sales, x='Region', y='Total_Sales', color='Region')
fig3.show()
