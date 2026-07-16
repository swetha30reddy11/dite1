import random
import pandas as pd

data = []

activities = {
    "Sedentary": 1.2,
    "Light": 1.375,
    "Moderate": 1.55,
    "Active": 1.725
}

for _ in range(3000):

    age = random.randint(18, 60)

    gender = random.choice(["Male", "Female"])

    height = random.randint(145, 190)

    weight = random.randint(40, 110)

    activity = random.choice(list(activities.keys()))

    goal = random.choice(["Lose", "Maintain", "Gain"])

    # Mifflin-St Jeor Equation

    if gender == "Male":
        bmr = 10 * weight + 6.25 * height - 5 * age + 5
    else:
        bmr = 10 * weight + 6.25 * height - 5 * age - 161

    calories = bmr * activities[activity]

    if goal == "Lose":
        calories -= 400
    elif goal == "Gain":
        calories += 300

    bmi = round(weight / ((height / 100) ** 2), 2)

    data.append([
        age,
        gender,
        height,
        weight,
        activity,
        bmi,
        goal,
        int(calories)
    ])

df = pd.DataFrame(
    data,
    columns=[
        "Age",
        "Gender",
        "Height",
        "Weight",
        "Activity",
        "BMI",
        "Goal",
        "Calories"
    ]
)

df.to_csv("calorie_dataset.csv", index=False)

print("Dataset Created Successfully")
print(df.head())