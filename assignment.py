import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

data = {
    "Model": ["RoBERTa-Large", "BERT-Base", "DistilBERT", "XLNet", "Albert-Base"],
    "Accuracy": [0.953, 0.940, 0.932, 0.945, 0.925],
    "F1-Score": [0.954, 0.941, 0.930, 0.942, 0.910],
    "Inference Time (ms)": [45, 30, 15, 60, 25],
    "Model Size (MB)": [1300, 420, 250, 1200, 45]
}

df = pd.DataFrame(data)

weights = np.array([0.35, 0.35, 0.15, 0.15]) 

impacts = ["+", "+", "-", "-"]

print("Initial Data:")
print(df)
print("-" * 50)

matrix = df.iloc[:, 1:].values
norm_matrix = matrix / np.sqrt((matrix**2).sum(axis=0))

weighted_matrix = norm_matrix * weights

ideal_best = []
ideal_worst = []

for i in range(len(weights)):
    if impacts[i] == "+":
        ideal_best.append(weighted_matrix[:, i].max())
        ideal_worst.append(weighted_matrix[:, i].min())
    else:
        ideal_best.append(weighted_matrix[:, i].min())
        ideal_worst.append(weighted_matrix[:, i].max())

ideal_best = np.array(ideal_best)
ideal_worst = np.array(ideal_worst)

dist_best = np.sqrt(((weighted_matrix - ideal_best)**2).sum(axis=1))
dist_worst = np.sqrt(((weighted_matrix - ideal_worst)**2).sum(axis=1))

topsis_score = dist_worst / (dist_best + dist_worst)

df['TOPSIS Score'] = topsis_score
df['Rank'] = df['TOPSIS Score'].rank(ascending=False).astype(int)

df_sorted = df.sort_values(by='Rank')

print("\nFinal Results:")
print(df_sorted)

output_csv = "result.csv"
df_sorted.to_csv(output_csv, index=False)
print(f"\nResults saved to {output_csv}")

plt.figure(figsize=(10, 6))
bars = plt.bar(df_sorted['Model'], df_sorted['TOPSIS Score'], color=['#4CAF50', '#2196F3', '#FF9800', '#F44336', '#9C27B0'])

plt.xlabel('Pre-trained Models')
plt.ylabel('TOPSIS Score')
plt.title('Comparison of Text Classification Models using TOPSIS')
plt.ylim(0, 1)

for bar in bars:
    height = bar.get_height()
    plt.text(bar.get_x() + bar.get_width()/2., height,
             f'{height:.3f}',
             ha='center', va='bottom')

plt.tight_layout()
output_img = "topsis_graph.png"
plt.savefig(output_img)
print(f"Graph saved to {output_img}")
plt.show()

# Evaluated using Keshav Peshawaria's details (Roll No: 102303502)

