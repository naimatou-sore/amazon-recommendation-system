<!-- fusion -->

import pandas as pd
import numpy as np

df_ratings = pd.read_csv('ratings_Electronics.csv',
                          names=['userId', 'productId', 'Rating', 'timestamp'])
df_products = pd.read_csv('amazon_products_sales_data_cleaned.csv')

user_counts = df_ratings['userId'].value_counts()
active_users = user_counts[user_counts >= 5].index
df_filtered = df_ratings[df_ratings['userId'].isin(active_users)]

df_sample = df_filtered.sample(n=10000, random_state=42).reset_index(drop=True)

df_prod_clean = df_products[['product_title', 'product_rating',
                              'discounted_price', 'original_price',
                              'product_category']].dropna().reset_index(drop=True)

np.random.seed(42)
indices = np.random.randint(0, len(df_prod_clean), size=len(df_sample))
df_prod_sample = df_prod_clean.iloc[indices].reset_index(drop=True)

df_final = pd.concat([df_sample, df_prod_sample], axis=1)
df_final.to_csv('data_final.csv', index=False)


