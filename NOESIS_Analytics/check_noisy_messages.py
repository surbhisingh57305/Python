import pandas as pd

df = pd.read_csv("dataset.csv")

print("Total rows:", len(df))
print("Missing noisy messages:", df["noisy_message"].isna().sum())
print("Identical clean/noisy pairs:",
      (df["message"] == df["noisy_message"]).sum())