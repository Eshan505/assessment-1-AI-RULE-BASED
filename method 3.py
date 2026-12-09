"""
method 3
nutrition ratio rule based system
"""

import pandas as pd #import pandas library

foodData = []#empty list to store food data

calories = float(input("Enter calories: "))
sugar = float(input("Enter sugar (g): "))
fat = float(input("Enter fat (g): "))
protein = float(input("Enter protein (g): "))
# Asks the user for the nutritional values of the food item they eating
foodData.append([calories, sugar, fat, protein])# adds the values entered to the list

food = pd.DataFrame(
    foodData,
    columns=["Calories", "Sugar", "Fat", "Protein"]
)#creates dataframe with the entered values

for i in range(len(food)):#loops through the dataframe

    protein = food.loc[i, "Protein"]
    sugar = food.loc[i, "Sugar"]
    fat = food.loc[i, "Fat"]# Retrieves values from the current row

    ratio = protein / (sugar + fat + 1) #this creates variable to calculate health ratio using protein sugar ad fat user input

    if ratio >= 1:
        result = "Healthy"

    elif ratio >= 0.5:
        result = "Moderate"

    else:
        result = "Unhealthy"

    print("Health Ratio =", round(ratio, 2))# this displays the health ratio to 2 decimal places.
    print("Food Classification =", result)# this classifies and displays if the food is healthy or moderate or unhealthy.