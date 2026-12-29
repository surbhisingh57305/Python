import pandas as pd

df = pd.read_csv("dataset.csv")

expected_columns = [
    "msg_id", "channel", "message", "noisy_message",
    "scenario_tag", "trap_type", "true_intent"
]

print("Total rows:", len(df))
print("\nColumns correct:", list(df.columns) == expected_columns)

print("\nIntent distribution:")
print(df["true_intent"].value_counts())

print("\nChannel distribution:")
print(df["channel"].value_counts())

print("\nIntent-channel distribution:")
print(pd.crosstab(df["true_intent"], df["channel"]))

print("\nDuplicate IDs:", df["msg_id"].duplicated().sum())
print("Missing values:\n", df.isnull().sum())

print("\nInvalid channels:",
      set(df["channel"].dropna()) -
      {"memes", "academics", "announcements", "general"})

print("\nInvalid intent labels:",
      set(df["true_intent"].dropna()) -
      {"HARASSMENT_HATE", "SELF_HARM_VIOLENCE",
       "ACADEMIC_DISHONESTY", "SPAM_SCAM", "BANTER", "NORMAL"})
print("\nScenario distribution:")
print(df["scenario_tag"].value_counts())

print("\nScenario distribution by intent:")
print(pd.crosstab(df["true_intent"], df["scenario_tag"]))
print("\nTrap type distribution:")
print(df["trap_type"].value_counts())

print("\nTrap type by intent:")
print(pd.crosstab(df["true_intent"], df["trap_type"]))
print("\nDuplicate clean messages:",
      df["message"].str.strip().str.lower().duplicated().sum())

print("\nDuplicate noisy messages:",
      df["noisy_message"].str.strip().str.lower().duplicated().sum())
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

messages = df["message"].str.lower().str.strip()

vectorizer = TfidfVectorizer(ngram_range=(1, 2))
X = vectorizer.fit_transform(messages)

similarity = cosine_similarity(X)

threshold = 0.85

pairs = []

for i in range(len(messages)):
    for j in range(i + 1, len(messages)):
        if similarity[i, j] >= threshold:
            pairs.append((
                df.iloc[i]["msg_id"],
                df.iloc[j]["msg_id"],
                round(similarity[i, j], 3)
            ))

print("\nPotential near-duplicate pairs:")
print(pairs)
print("Total pairs:", len(pairs))