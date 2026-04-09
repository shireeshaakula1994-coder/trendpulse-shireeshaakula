import pandas as pd
import os

# ------------------------------------------
# Step 1: Load JSON file
# ------------------------------------------

# change filename if needed
file_path = "data/trends_20260409.json"

# check if file exists
if not os.path.exists(file_path):
    print("File not found. Please run Task 1 first.")
    exit()

# load JSON into DataFrame
df = pd.read_json(file_path)

print(f"Loaded {len(df)} stories from {file_path}")


# ------------------------------------------
# Step 2: Clean the Data
# ------------------------------------------

# 1. Remove duplicates based on post_id
df = df.drop_duplicates(subset="post_id")
print(f"After removing duplicates: {len(df)}")

# 2. Remove rows with missing important fields
df = df.dropna(subset=["post_id", "title", "score"])
print(f"After removing nulls: {len(df)}")

# 3. Fix data types
df["score"] = df["score"].astype(int)
df["num_comments"] = df["num_comments"].astype(int)

# 4. Remove low quality stories (score < 5)
df = df[df["score"] >= 5]
print(f"After removing low scores: {len(df)}")

# 5. Remove extra whitespace from title
df["title"] = df["title"].str.strip()


# ------------------------------------------
# Step 3: Save cleaned data to CSV
# ------------------------------------------

output_path = "data/trends_clean.csv"

df.to_csv(output_path, index=False)

print(f"\nSaved {len(df)} rows to {output_path}")


# ------------------------------------------
# Step 4: Summary (stories per category)
# ------------------------------------------

print("\nStories per category:")
print(df["category"].value_counts())