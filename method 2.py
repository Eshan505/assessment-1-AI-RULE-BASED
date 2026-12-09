"""
method 2
weighted rule based system
"""
import pandas as pd #import pandas library

foodData = [] #empty list to store food data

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

    score = 0

    calories = food.loc[i, "Calories"]
    sugar = food.loc[i, "Sugar"]
    fat = food.loc[i, "Fat"]
    protein = food.loc[i, "Protein"]# Retrieves values from the current row

    if protein > 10:
        score += 2

    if calories < 300:
        score += 2

    if sugar < 10:
        score += 2

    if fat < 10:
        score += 2

    if calories > 600:
        score -= 3

    if sugar > 25:
        score -= 3

    if fat > 20:
        score -= 3
#adds and subtracts points based on nutritional values 
    if score >= 5:
        result = "Healthy"

    elif score >= 1:
        result = "Moderate"

    else:
        result = "Unhealthy"
#defines and specifies whether the food item is considered healthy or unhealthy

    print("Final Score =", score)#displays the final score and shows if healthy or unhealthy
    print("Food Classification =", result)