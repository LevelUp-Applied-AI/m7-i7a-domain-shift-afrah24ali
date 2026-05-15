import pandas as pd

df = pd.read_csv("predictions.csv")

# -----------------------
# 1. Prediction distribution
# -----------------------
counts = df["predicted_label"].value_counts()

print("\nLABEL DISTRIBUTION")
print(counts)

# -----------------------
# 2. Confidence stats
# -----------------------
probs = df["predicted_probability"]

mean_prob = probs.mean()
median_prob = probs.median()

high_conf = (probs > 0.9).mean()
low_conf = (probs < 0.6).mean()

print("\nCONFIDENCE")
print("Mean:", mean_prob)
print("Median:", median_prob)
print(">0.9:", high_conf)
print("<0.6:", low_conf)

# -----------------------
# 3. pick 5 examples
# -----------------------
sample = df.sample(5, random_state=42)

print("\nSAMPLE CASES")
for _, row in sample.iterrows():
    print("\n---")
    print(row["article_id"])
    print(row["text_excerpt"][:200])
    print(row["predicted_label"], row["predicted_probability"])