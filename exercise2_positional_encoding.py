
# Exercise 2: Explore Positional Encoding

import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Step 1: Define positions and dimensions
positions = 5
dimensions = 6

# Step 2: Create positional encoding matrix
PE = np.zeros((positions, dimensions))

# Step 3: Calculate positional encoding
for pos in range(positions):
    for i in range(dimensions):

        angle = pos / (10000 ** (2 * (i // 2) / dimensions))

        if i % 2 == 0:
            PE[pos, i] = np.sin(angle)
        else:
            PE[pos, i] = np.cos(angle)

# Step 4: Print matrix
print("Positional Encoding Matrix:")
print(PE)

print("\nMatrix Shape:", PE.shape)

# Step 5: Plot heatmap
plt.figure(figsize=(10, 5))

sns.heatmap(
    PE,
    annot=True,
    cmap="coolwarm",
    fmt=".4f",
    xticklabels=["D0", "D1", "D2", "D3", "D4", "D5"],
    yticklabels=[
        "Position 0",
        "Position 1",
        "Position 2",
        "Position 3",
        "Position 4"
    ]
)

plt.title("Positional Encoding Heatmap")
plt.xlabel("Dimensions")
plt.ylabel("Positions")
plt.tight_layout()
plt.show()

# Step 6: Conclusion
print("\nConclusion:")
print("Even columns use Sine.")
print("Odd columns use Cosine.")
print("Different positions have different vectors.")

plt.xlabel("Dimensions")
plt.ylabel("Positions")
plt.tight_layout()
plt.show()
