from pathlib import Path
import os
import pandas as pd
import matplotlib.pyplot as plt

print( os.getcwd())

basedir = Path(__file__).resolve().parent
csv_path = basedir / 'healthy-food-survey-public.csv'

# Load the dataset
df_public = pd.read_csv(csv_path)

df_public['public'] = df_public.eval('yes / (yes + no + no_opinion)')
df_public['public'] = df_public['public'].mul(100).round()
df_public = df_public.sort_values(by='public', ascending=False)
print(df_public[['food', 'public']].head(10))
print("\nExperts data")

df_expert = pd.read_csv(basedir / 'healthy-food-survey-experts.csv')
df_expert['expert'] = df_expert.eval('yes / (yes + no + no_opinion)')
df_expert['expert'] = df_expert['expert'].mul(100).round()
df_expert = df_expert.sort_values(by='expert', ascending=False)
print(df_expert[['food', 'expert']].head(10))

df_merged = pd.merge(df_expert[['food', 'expert']], df_public[['food', 'public']], on='food', how='right')
print("\nMerged public and expert data")
print(df_merged.head(10))

def add_label(df, x_col, y_col, label_col):
    for i, row in df.iterrows():
        x = row[x_col]
        y = row[y_col]
        label = row[label_col]
        plt.text(x + 1, y + 1, label, va='center', ha='left', fontsize=9)


plt.scatter(df_merged['public'], df_merged['expert'])
plt.title('Public vs Expert Opinion on Healthy Foods')
plt.xlabel('Public Opinion (%)')
plt.ylabel('Expert Opinion (%)')
x = [0,50,100]
y = [0,50,100]
def square_the_plot():
    plt.xlim(0, 100)
    plt.ylim(0, 100)
ax = plt.gca()
ax.set_aspect(1)

df_merged['public_minus_expert'] = df_merged['public'] - df_merged['expert']
df_merged = df_merged.sort_values(by='public_minus_expert', ascending=False)
highest_disagreement = df_merged[['food', 'public_minus_expert']].head(4)
print("\nTop 4 highest public-minus-expert differences")
print(highest_disagreement)

# Label top 4 public-minus-expert points on the plot
add_label(highest_disagreement.merge(df_merged[['food','public','expert']], on='food'), 'public', 'expert', 'food')

square_the_plot()
plt.plot(x, y, 'r--', label='y=x', alpha=0.5)
plt.show()

