"""
comparision 3 methods graph
"""

import matplotlib.pyplot as plt  # imports the graphing library
import numpy as np  # imports numpy to help position bars on the graph

# stores the food name and nutritional values for each food product
foods = [
    ["Apple", 91, 21.9, 0.2, 0.2],
    ["Banana", 105, 14.0, 0.4, 1.3],
    ["Chicken Breast", 165, 0.0, 3.6, 31.0],
    ["Greek Yogurt", 61, 3.6, 0.4, 10.3],
    ["Almonds", 164, 1.2, 14.2, 6.0],
    ["Peanut Butter", 191, 3.0, 16.4, 7.1],
    ["White Rice", 205, 0.1, 0.4, 4.3],
    ["Avocado", 240, 1.0, 22.0, 3.0],
    ["Olive Oil", 119, 0.0, 13.5, 0.0],
    ["Whole Wheat Bread", 81, 2.0, 0.2, 4.0]
]

# stores the numerical classification results for Method 1
method1Values = []

# stores the numerical classification results for Method 2
method2Values = []

# stores the numerical classification results for Method 3
method3Values = []

# stores the names of the food products for the x-axis
foodNames = []

# loops through every food item in the list
for food in foods:

    name = food[0]
    calories = food[1]
    sugar = food[2]
    fat = food[3]
    protein = food[4]

    # adds the food name to the list used on the graph
    foodNames.append(name)

    # ==================
    # METHOD 1
    # ==================

    # checks if the food meets all healthy threshold requirements
    if calories < 300 and sugar < 10 and fat < 10:
        result1 = "Healthy"
        method1Values.append(3)  # stores healthy as value 3

    # checks if the food exceeds unhealthy threshold limits
    elif calories > 600 or sugar > 25 or fat > 20:
        result1 = "Unhealthy"
        method1Values.append(1)  # stores unhealthy as value 1

    # if neither condition is met the food is classified as moderate
    else:
        result1 = "Moderate"
        method1Values.append(2)  # stores moderate as value 2

    # ==================
    # METHOD 2
    # ==================

    # starts a score at 0
    score = 0

    # awards points for healthy nutritional characteristics
    if protein > 10:
        score += 2

    if calories < 300:
        score += 2

    if sugar < 10:
        score += 2

    if fat < 10:
        score += 2

    # removes points for unhealthy nutritional characteristics
    if calories > 600:
        score -= 3

    if sugar > 25:
        score -= 3

    if fat > 20:
        score -= 3

    # classifies food using the final weighted score
    if score >= 5:
        result2 = "Healthy"
        method2Values.append(3)

    elif score >= 1:
        result2 = "Moderate"
        method2Values.append(2)

    else:
        result2 = "Unhealthy"
        method2Values.append(1)

    # ==================
    # METHOD 3
    # ==================

    # calculates a health ratio using protein compared to sugar and fat
    ratio = protein / (sugar + fat + 1)

    # classifies the food based on the ratio result
    if ratio >= 1:
        result3 = "Healthy"
        method3Values.append(3)

    elif ratio >= 0.5:
        result3 = "Moderate"
        method3Values.append(2)

    else:
        result3 = "Unhealthy"
        method3Values.append(1)

    # displays the classification result from all three methods
    print(name)
    print("Method 1:", result1)
    print("Method 2:", result2)
    print("Method 3:", result3)
    print()

# creates positions for each food item on the x-axis
x = np.arange(len(foodNames))

# sets the width of each bar
width = 0.25

# creates a graph window
plt.figure(figsize=(14, 6))

# creates bars for Method 1 slightly to the left
plt.bar(
    x - width,
    method1Values,
    width,
    label="Method 1"
)

# creates bars for Method 2 in the centre
plt.bar(
    x,
    method2Values,
    width,
    label="Method 2"
)

# creates bars for Method 3 slightly to the right
plt.bar(
    x + width,
    method3Values,
    width,
    label="Method 3"
)

# displays food names on the x-axis
plt.xticks(x, foodNames, rotation=45)

# replaces numbers with classification labels on the y-axis
plt.yticks(
    [1, 2, 3],
    ["Unhealthy", "Moderate", "Healthy"]
)

# adds a label to the x-axis
plt.xlabel("Food Products")

# adds a label to the y-axis
plt.ylabel("Classification")

# adds a title to the graph
plt.title("Comparison of Rule-Based AI Food Classification Methods")

# displays the graph legend
plt.legend()

# automatically adjusts spacing so labels fit properly
plt.tight_layout()

# displays the completed graph
plt.show()