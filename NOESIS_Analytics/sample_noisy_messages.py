import pandas as pd

df = pd.read_csv("dataset.csv")

sample = df.sample(15, random_state=42)

for _, row in sample.iterrows():
    print("\nID:", row["msg_id"])
    print("Original:", row["message"])
    print("Noisy:", row["noisy_message"])
    print("Label:", row["true_intent"])
    print("-" * 60)