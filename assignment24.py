# Lab Assignment-2: New Recruitments Visualization

# Step 1: Import libraries
import pandas as pd
import matplotlib.pyplot as plt

# Step 2: Create dataset
data = {
    'Company': ['Microsoft', 'Google', 'Amazon', 'IBM', 'Deloitte', 'Capgemini', 'ATOS Origin', 'Amdocs'],
    'New_Recruits': [120, 150, 200, 90, 110, 130, 70, 95]
}

df = pd.DataFrame(data)
print("Dataset of New Recruitments:\n", df)

# Step 3: Bar Chart
plt.figure(figsize=(10,6))
plt.bar(df['Company'], df['New_Recruits'], color='skyblue')
plt.title('New Recruitments in Companies')
plt.xlabel('Company')
plt.ylabel('Number of New Recruits')
plt.xticks(rotation=45)
plt.show()

# Step 4: Pie Chart
plt.figure(figsize=(8,8))
plt.pie(df['New_Recruits'], labels=df['Company'], autopct='%1.1f%%', startangle=140)
plt.title('Recruitments Distribution')
plt.show()

# Step 5: Customized Pie Chart
colors = ['gold', 'lightgreen', 'lightcoral', 'lightskyblue', 'pink', 'orange', 'violet', 'cyan']
# Explode the company with maximum recruitment
explode = [0.1 if x == max(df['New_Recruits']) else 0 for x in df['New_Recruits']]

plt.figure(figsize=(8,8))
plt.pie(df['New_Recruits'], labels=df['Company'], autopct='%1.1f%%', startangle=140, colors=colors, explode=explode, shadow=True)
plt.title('Customized Recruitment Distribution')
plt.show()

# Step 6: Doughnut Chart
plt.figure(figsize=(8,8))
plt.pie(df['New_Recruits'], labels=df['Company'], autopct='%1.1f%%', startangle=140, colors=colors, wedgeprops={'width':0.3})
plt.title('Doughnut Chart of Recruitments')
plt.show()

# Step 7: Compare IBM & Amdocs
compare_df = df[df['Company'].isin(['IBM','Amdocs'])]
plt.figure(figsize=(6,6))
plt.bar(compare_df['Company'], compare_df['New_Recruits'], color=['blue','green'])
plt.title('Comparison of New Recruitments: IBM vs Amdocs')
plt.ylabel('Number of New Recruits')
plt.show()