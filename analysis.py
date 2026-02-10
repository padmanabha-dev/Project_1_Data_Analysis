import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Read CSV from same folder
df = pd.read_csv("data.csv")


print(df)
print("Average Marks:", df["Marks"].mean())

# Bar chart
plt.bar(df["Hours_Studied"], df["Marks"])
plt.xlabel("Hours Studied")
plt.ylabel("Marks")
plt.title("Bar Chart")
plt.show()

# Scatter plot
plt.scatter(df["Hours_Studied"], df["Marks"])
plt.xlabel("Hours Studied")
plt.ylabel("Marks")
plt.title("Scatter Plot")
plt.show()

# Heatmap
sns.heatmap(df.corr(), annot=True)
plt.title("Heatmap")
plt.show()
