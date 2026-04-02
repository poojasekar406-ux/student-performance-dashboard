import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load the CSV data
df = pd.read_csv("data/student_scores.csv")

# Print first 5 rows
print(df.head())

# ─────────────────────────────────
# CHART 1 — Average Score per Student
# ─────────────────────────────────
plt.figure(figsize=(10, 5))
plt.bar(df['name'], df['average'], color='skyblue')
plt.title('Average Score per Student')
plt.xlabel('Student Name')
plt.ylabel('Average Score')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('visuals/chart1_average.png')
plt.show()
print("Chart 1 saved!")

# ─────────────────────────────────
# CHART 2 — Subject wise Comparison
# ─────────────────────────────────
plt.figure(figsize=(10, 5))
subjects = ['math', 'science', 'english', 'history']
df[subjects].mean().plot(kind='bar', color=['blue','green','orange','red'])
plt.title('Average Score by Subject')
plt.xlabel('Subject')
plt.ylabel('Average Score')
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig('visuals/chart2_subjects.png')
plt.show()
print("Chart 2 saved!")

# ─────────────────────────────────
# CHART 3 — Heatmap of all scores
# ─────────────────────────────────
plt.figure(figsize=(10, 6))
sns.heatmap(df[subjects], annot=True, fmt='.0f',
            xticklabels=subjects,
            yticklabels=df['name'],
            cmap='YlGnBu')
plt.title('Student Score Heatmap')
plt.tight_layout()
plt.savefig('visuals/chart3_heatmap.png')
plt.show()
print("Chart 3 saved!")

print("All charts saved in visuals folder!")