import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
data = pd.read_csv("website_traffic.csv")

# Display dataset
print(data.head())

# Total page views
print("Total Page Views:", data["PageViews"].sum())

# Average session duration
print("Average Session Duration:", data["SessionDuration"].mean())

# Average bounce rate
print("Average Bounce Rate:", data["BounceRate"].mean())

# Traffic source visualization
sns.countplot(x="TrafficSource", data=data)
plt.title("Traffic Sources")
plt.show()

# Device usage
sns.countplot(x="Device", data=data)
plt.title("Device Usage")
plt.show()

# Session duration by page
sns.barplot(x="Page", y="SessionDuration", data=data)
plt.title("Session Duration by Page")
plt.show()

# Page views by page
sns.barplot(x="Page", y="PageViews", data=data)
plt.title("Page Views by Page")
plt.show()

# Drop-off analysis
drop_off = data[data["ExitPage"] == "Yes"]

print("\nDrop-Off Pages:")
print(drop_off["Page"].value_counts())