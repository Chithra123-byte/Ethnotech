import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
df=pd.read_csv("student_scores.csv")

#avg of per subject
avg_per_subject = df[['MathScore', 'ScienceScore', 'EnglishScore']].mean()
print(f"Average Marks Per Subject:\n{ avg_per_subject}\n")

#average of each student
df['Average'] = df[['MathScore', 'ScienceScore', 'EnglishScore']].mean(axis=1)

#top and bottom performer
top_performer = df.loc[df['Average'].idxmax()]
bottom_performer = df.loc[df['Average'].idxmin()]

print(f"Top Performer:\n{top_performer}\n")
print(f"Bottom Performer:\n {bottom_performer}\n")

#Visualize score distribution with histograms and boxplots.
df[['MathScore', 'ScienceScore', 'EnglishScore']].hist(figsize=(10,6), bins=10)
plt.title("Score Distributions by Subject")
plt.show()

# # plt.figure(figsize=(8,6))
sns.boxplot(data=df[['MathScore', 'ScienceScore', 'EnglishScore']])
plt.title("Boxplot of Scores per Subject")
plt.ylabel("Marks")
plt.show()