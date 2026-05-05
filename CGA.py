#!/usr/bin/env python
# coding: utf-8

# In[ ]:


import sys

try:
    from faker import Faker
except ImportError:
    get_ipython().system('{sys.executable} -m pip install faker')
    from faker import Faker

import pandas as pd
import numpy as np
import sqlite3
import datetime
import matplotlib.pyplot as plt
import seaborn as sns

print("✅ All dependencies are installed and imported successfully.")


# In[ ]:


# Initializing Faker for realistic names/locations
fake = Faker()
np.random.seed(42)

# 1. Generate Customers Data
num_customers = 500
customers = pd.DataFrame({
    'customer_id': range(1, num_customers + 1),
    'customer_name': [fake.name() for _ in range(num_customers)],
    'segment': np.random.choice(['B2B', 'B2C', 'Enterprise'], num_customers),
    'region': np.random.choice(['EMEA', 'APAC', 'LATAM', 'NA'], num_customers)
})

# 2. Generate Orders with Logistics Latency
num_orders = 2000
order_dates = [fake.date_between(start_date='-2y', end_date='today') for _ in range(num_orders)]

orders = pd.DataFrame({
    'order_id': range(1001, 1001 + num_orders),
    'customer_id': np.random.randint(1, num_customers + 1, num_orders),
    'order_date': order_dates,
    'order_value': np.random.uniform(50, 5000, num_orders).round(2),
    'status': np.random.choice(['Delivered', 'Cancelled', 'Shipped'], num_orders, p=[0.85, 0.05, 0.10])
})

# Add simulated delivery logic: Actual date vs Estimated date
orders['estimated_delivery'] = orders['order_date'].apply(lambda x: x + datetime.timedelta(days=7))
# Introduce random delays: 20% of orders are late
orders['actual_delivery'] = orders['estimated_delivery'].apply(lambda x: x + datetime.timedelta(days=np.random.randint(-2, 10)))

# 3. Save to SQL (In-memory for portability)
conn = sqlite3.connect(':memory:')
customers.to_sql('customers', conn, index=False)
orders.to_sql('orders', conn, index=False)

print("✅ Synthetic Database Engine is ready.")


# In[ ]:


query_logistics = """
WITH Delay_Analysis AS (
    SELECT 
        c.region,
        o.order_id,
        julianday(o.actual_delivery) - julianday(o.estimated_delivery) AS days_diff
    FROM orders o
    JOIN customers c ON o.customer_id = c.customer_id
    WHERE o.status = 'Delivered'
)
SELECT 
    region,
    COUNT(order_id) as total_shipments,
    ROUND(AVG(CASE WHEN days_diff > 0 THEN days_diff ELSE 0 END), 2) as avg_delay_days,
    ROUND(SUM(CASE WHEN days_diff > 0 THEN 1 ELSE 0 END) * 100.0 / COUNT(order_id), 2) as late_delivery_rate_pct
FROM Delay_Analysis
GROUP BY region
ORDER BY late_delivery_rate_pct DESC;
"""
df_logistics = pd.read_sql(query_logistics, conn)
df_logistics


# In[ ]:


query_clv = """
WITH Customer_Spending AS (
    -- Step 1: Aggregate spending per customer
    SELECT 
        c.customer_name,
        c.region,
        SUM(o.order_value) as total_spent
    FROM customers c
    JOIN orders o ON c.customer_id = o.customer_id
    WHERE o.status = 'Delivered'
    GROUP BY 1, 2
),
Ranked_Customers AS (
    -- Step 2: Calculate percentile rank
    SELECT 
        customer_name,
        region,
        total_spent,
        PERCENT_RANK() OVER (PARTITION BY region ORDER BY total_spent DESC) as p_rank
    FROM Customer_Spending
)
-- Step 3: Final filter using the rank calculated in the previous step
SELECT 
    customer_name,
    region,
    ROUND(total_spent, 2) as revenue,
    ROUND(p_rank, 2) as percentile_rank
FROM Ranked_Customers
WHERE p_rank <= 0.05
ORDER BY region, total_spent DESC;
"""

df_vip = pd.read_sql(query_clv, conn)
df_vip


# In[ ]:


import seaborn as sns
import matplotlib.pyplot as plt

# Professional Styling
sns.set_style("ticks")
plt.figure(figsize=(10, 6))

# Fixed the FutureWarning by assigning hue='region' and setting legend=False
ax = sns.barplot(
    data=df_logistics, 
    x='region', 
    y='late_delivery_rate_pct', 
    hue='region', 
    palette='viridis', 
    legend=False
)

# Adding the OKR Threshold line
plt.axhline(15, color='#e74c3c', linestyle='--', linewidth=2, label='OKR Target: Max 15%')

# Data Labels: Adding the exact percentage on top of bars for clarity
for p in ax.patches:
    ax.annotate(f'{p.get_height():.1f}%', 
                (p.get_x() + p.get_width() / 2., p.get_height()), 
                ha = 'center', va = 'center', 
                xytext = (0, 9), 
                textcoords = 'offset points',
                fontsize=10, fontweight='bold')

# Refined Labels & Title
plt.title('Logistics Performance vs OKR Threshold', fontsize=16, pad=20, fontweight='bold')
plt.ylabel('Late Delivery Rate (%)', fontsize=12)
plt.xlabel('Global Region', fontsize=12)
plt.ylim(0, max(df_logistics['late_delivery_rate_pct']) + 5) # Adding space for labels
plt.legend(loc='upper right')
sns.despine() # Removing top and right spines for a clean Looker look

plt.show()


# ### 💡 Strategic Insights & Actions
# 1. **Logistics Crisis in APAC:** With a **79.1% late delivery rate**, APAC is the primary bottleneck. We need to investigate if this is due to 'Last Mile' courier issues or warehouse processing lags.
# 2. **High-Value Segment Protection:** The SQL analysis identified **Darrell Espinoza (NA)** and **Douglas Walker (EMEA)** as our top revenue drivers. I recommend implementing a 'VIP Logistics Lane' for the top 5% of customers to ensure 0% delays for high-impact accounts.
# 3. **OKR Alignment:** All regions are currently failing the **15% Max Delay OKR**. The immediate goal is to stabilize EMEA first, as it has the highest shipment volume (516).

# In[ ]:


# Code Cell: Data Preparation for Looker / Google Sheets Integration
import os

# Creating a master summary dataset that consolidates Logistics KPIs and VIP Customer insights
# This table is designed for high-level stakeholder review (Executive Dashboard)
summary_data = {
    'Metric': [
        'Total Orders', 
        'Avg Global Delay', 
        'EMEA Shipment Vol', 
        'Top Tier Revenue Share'
    ],
    'Value': [
        num_orders, 
        df_logistics['avg_delay_days'].mean(), 
        516, 
        '40% (Est.)'
    ],
    'Status': [
        'On Track', 
        'CRITICAL', 
        'HIGH PRIORITY', 
        'OPPORTUNITY'
    ]
}

df_summary = pd.DataFrame(summary_data)

# Exporting to CSV for Google Drive / Google Sheets synchronization
# This file serves as the data source for automated reporting and Pivot Table analysis
df_summary.to_csv('Executive_Summary_KPIs.csv', index=False)

print("✅ Executive summary exported to CSV for Google Sheets integration.")


# In[ ]:




