import pandas as pd
import os

folder = r"C:\Users\MADHAVI PARIHAR\OneDrive\Desktop\Python\NOESIS_Analytics\Dataset"

files = [
    f for f in os.listdir(folder)
    if f.lower().endswith(".csv")
]

print("Files found:", len(files))
print(files)

datasets = []

for file in files:
    path = os.path.join(folder, file)
    data = pd.read_csv(path)
    datasets.append(data)

df = pd.concat(datasets, ignore_index=True)

output = r"C:\Users\MADHAVI PARIHAR\OneDrive\Desktop\Python\NOESIS_Analytics\dataset.csv"

df.to_csv(output, index=False)

print("\nTotal rows:", len(df))
print("\nClass distribution:")
print(df["true_intent"].value_counts())
print("\nDataset shape:", df.shape)
print("\nCombined dataset saved successfully!")