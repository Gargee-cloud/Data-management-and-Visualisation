import pandas as pd
import matplotlib.pyplot as plt
import re

# Load CSV file
df = pd.read_csv("companies.csv")

# Clean review_count 
def clean_reviews(x):
    x = str(x)
    num = re.findall(r'[\d.]+', x)
    if 'k' in x:
        return float(num[0]) * 1000
    return float(num[0])

df['review_count'] = df['review_count'].apply(clean_reviews)

# Clean employees
def clean_employees(x):
    x = str(x)
    if "1 Lakh+" in x:
        return 100000
    elif "50k" in x:
        return 75000
    elif "10k" in x:
        return 30000
    return 0

df['employees_clean'] = df['employees'].apply(clean_employees)

# Clean years
df['years_clean'] = df['years'].str.extract(r'(\d+)').astype(int)

# Clean HQ (remove "+ more")
df['hq_clean'] = df['hq'].str.split('+').str[0]


# HEADQUARTERS OF 10 COMPANIES
print("\n--- Headquarter of 10 Companies ---")
print(df[['name', 'hq_clean']].head(10))



# FUNNEL CHART (REVIEWS)

funnel_data = df[['name', 'review_count']].sort_values(by='review_count', ascending=False).head(10)

plt.figure()
plt.barh(funnel_data['name'], funnel_data['review_count'])
plt.gca().invert_yaxis()
plt.title("Funnel Chart - Reviews")
plt.show()



# BAR CHART (YEARWISE)
bar_data = df[['name', 'years_clean']].head(10)

plt.figure()
plt.bar(bar_data['name'], bar_data['years_clean'])
plt.xticks(rotation=45)
plt.title("Bar Chart - Company Age")
plt.show()



# LINE CHART (RATINGS)
line_data = df[['name', 'ratings']].head(10)

plt.figure()
plt.plot(line_data['name'], line_data['ratings'], marker='o')
plt.xticks(rotation=45)
plt.title("Line Chart - Ratings")
plt.grid()
plt.show()



# PIE CHART (EMPLOYEES)
pie_data = df[['name', 'employees_clean']].head(5)

plt.figure()
plt.pie(pie_data['employees_clean'], labels=pie_data['name'], autopct='%1.1f%%')
plt.title("Employees Distribution")
plt.show()