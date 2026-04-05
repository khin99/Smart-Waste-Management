import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os
import random
from datetime import datetime, timedelta

# ✅ Create charts folder
os.makedirs("charts", exist_ok=True)

# =========================
# 1. Generate Dataset
# =========================
data = []

locations = ["Downtown", "Residential", "Park", "Mall", "University"]
waste_types = ["Plastic", "Organic", "Metal", "Paper", "Glass"]

start_date = datetime(2024, 1, 1)

for i in range(200):
    row = {
        "Bin_ID": f"Bin_{random.randint(1,20)}",
        "Location": random.choice(locations),
        "Fill_Level": random.randint(10, 100),
        "Waste_Type": random.choice(waste_types),
        "Date": start_date + timedelta(days=random.randint(0, 60)),
        "Weight": round(random.uniform(2, 20), 2)
    }
    data.append(row)

df = pd.DataFrame(data)

# Save dataset
df.to_csv("waste_data_generated.csv", index=False)

# =========================
# 2. Basic Info
# =========================
print(df.head())
print(df.describe())

# =========================
# 3. Charts
# =========================

# 📊 1. Waste Type Distribution
plt.figure()
sns.countplot(x="Waste_Type", data=df)
plt.title("Waste Type Distribution")
plt.savefig("charts/waste_type.png")
plt.close()

# 📊 2. Fill Level Distribution
plt.figure()
sns.histplot(df["Fill_Level"], kde=True)
plt.title("Fill Level Distribution")
plt.savefig("charts/fill_level.png")
plt.close()

# 📊 3. Waste by Location
plt.figure()
sns.countplot(x="Location", data=df)
plt.title("Waste Collection by Location")
plt.xticks(rotation=30)
plt.savefig("charts/location.png")
plt.close()

# 📊 4. Average Fill Level by Location
plt.figure()
sns.barplot(x="Location", y="Fill_Level", data=df)
plt.title("Average Fill Level by Location")
plt.xticks(rotation=30)
plt.savefig("charts/avg_fill_location.png")
plt.close()

# 📊 5. Collection Trend (by Date)
df["Date"] = pd.to_datetime(df["Date"])
trend = df.groupby("Date").size()

plt.figure()
trend.plot()
plt.title("Waste Collection Trend Over Time")
plt.savefig("charts/trend.png")
plt.close()

# =========================
# 4. Insights
# =========================

print("\nKey Insights:")
print("- Most common waste type:", df["Waste_Type"].mode()[0])
print("- Average fill level:", df["Fill_Level"].mean())
print("- Busiest location:", df["Location"].mode()[0])