import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("titanic.csv")

print("Original Shape:", df.shape)

print("\nMissing Values:")
print(df.isnull().sum())

df['Age'] = df['Age'].fillna(df['Age'].mean())

df = df.drop_duplicates()

print("\nCleaned Shape:", df.shape)

survival_count = df['Survived'].value_counts()

plt.figure(figsize=(5,5))
survival_count.plot(kind='bar')

plt.title("Titanic Survival Count")
plt.xlabel("Survived (0 = No, 1 = Yes)")
plt.ylabel("Passengers")

plt.show()
