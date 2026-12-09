"""
line graph for table
"""

import matplotlib.pyplot as plt

# Methods being compared
methods = ["Method 1", "Method 2", "Method 3"]

# Positive classifications (Healthy only)
positiveResults = [4, 4, 4]

# Negative classifications (Unhealthy only)
negativeResults = [1, 1, 6]

# Create graph
plt.figure(figsize=(8, 5))

# Positive trend line
plt.plot(
    methods,
    positiveResults,
    marker="o",
    linewidth=3,
    color="green",
    label="Positive Results (Healthy)"
)

# Negative trend line
plt.plot(
    methods,
    negativeResults,
    marker="s",
    linewidth=3,
    color="red",
    label="Negative Results (Unhealthy)"
)

# Add values above points
for i in range(len(methods)):
    plt.text(
        i,
        positiveResults[i] + 0.15,
        str(positiveResults[i]),
        ha="center",
        color="green"
    )

    plt.text(
        i,
        negativeResults[i] + 0.15,
        str(negativeResults[i]),
        ha="center",
        color="red"
    )

# Labels and title
plt.title("Positive and Negative Classification Results")
plt.xlabel("Rule-Based AI Methods")
plt.ylabel("Number of Food Products")

# Show legend
plt.legend()

# Show grid
plt.grid(True)

# Display graph
plt.show()