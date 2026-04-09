import pandas as pd
import numpy as np
import os

# ------------------------------------------
# Step 1: Load the CSV file
# ------------------------------------------

file_path = "data/trends_clean.csv"

# check file exists
if not os.path.exists(file_path):
    print("File not found. Run Task 2 first.")
    exit()

# load data
df = pd.read_csv(file_path)

print(f"Loaded data: {df.shape}")

# first 5 rows
print("\nFirst 5 rows:")
print(df.head())


# ------------------------------------------
# Basic averages using pandas
# ------------------------------------------

avg_score = df["score"].mean()
avg_comments = df["num_comments"].mean()

print(f"\nAverage score   : {int(avg_score)}")
print(f"Average comments: {int(avg_comments)}")


# ------------------------------------------
# Step 2: NumPy Analysis
# ------------------------------------------

scores = df["score"].values

print("\n--- NumPy Stats ---")

# mean, median, std
print(f"Mean score   : {int(np.mean(scores))}")
print(f"Median score : {int(np.median(scores))}")
print(f"Std deviation: {int(np.std(scores))}")

# max and min
print(f"Max score    : {int(np.max(scores))}")
print(f"Min score    : {int(np.min(scores))}")


# ------------------------------------------
# Category with most stories
# ------------------------------------------

category_counts = df["category"].value_counts()
top_category = category_counts.idxmax()
top_count = category_counts.max()

print(f"\nMost stories in: {top_category} ({top_count} stories)")


# ------------------------------------------
# Most commented story
# ------------------------------------------

max_comments_row = df.loc[df["num_comments"].idxmax()]

print(f"\nMost commented story: \"{max_comments_row['title']}\" — {max_comments_row['num_comments']} comments")


# ------------------------------------------
# Step 3: Add new columns
# ------------------------------------------

# engagement = comments per score
df["engagement"] = df["num_comments"] / (df["score"] + 1)

# is_popular = score > average score
df["is_popular"] = df["score"] > avg_score


# ------------------------------------------
# Step 4: Save updated file
# ------------------------------------------

output_path = "data/trends_analysed.csv"

df.to_csv(output_path, index=False)

print(f"\nSaved to {output_path}")