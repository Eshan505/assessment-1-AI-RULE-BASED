"""
method 1
threshold rule based system
"""
import pandas as pd #import pandas library

food_data = [] #empty list to store food data

calories = float(input("Enter calories: "))
sugar = float(input("Enter sugar (g): "))
fat = float(input("Enter fat (g): "))
protein = float(input("Enter protein (g): "))
# Asks the user for the nutritional values of the food item they eating
food_data.append([calories, sugar, fat, protein])# adds the values entered to the list

food = pd.DataFrame(
    food_data,
    columns=["Calories", "Sugar", "Fat", "Protein"]
)#creates dataframe with the entered values

for i in range(len(food)):#loops through the dataframe

    calories = food.loc[i, "Calories"]
    sugar = food.loc[i, "Sugar"]
    fat = food.loc[i, "Fat"]# Retrieves values from the current row

    if calories < 300 and sugar < 10 and fat < 10:
        result = "Healthy"

    elif calories > 600 or sugar > 25 or fat > 20:
        result = "Unhealthy"

    else:
        result = "Moderate"

    print("Food Classification =", result)