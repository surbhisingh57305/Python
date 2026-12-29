import pandas as pd

df = pd.read_csv("dataset.csv")

# Review one intent class at a time
intent = "SPAM_SCAM"

review = df[df["true_intent"] == intent][
    ["msg_id", "channel", "message", "scenario_tag", "trap_type", "true_intent"]
]

print("Total messages:", len(review))
print(review.to_string(index=False))