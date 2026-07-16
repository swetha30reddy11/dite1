import pandas as pd
import joblib

# Load trained models
linear_model = joblib.load("linear_model.pkl")
random_forest = joblib.load("random_forest.pkl")
decision_tree = joblib.load("decision_tree.pkl")
kmeans = joblib.load("kmeans.pkl")

# Load encoders
gender_encoder = joblib.load("gender_encoder.pkl")
activity_encoder = joblib.load("activity_encoder.pkl")
goal_encoder = joblib.load("goal_encoder.pkl")


def predict_calories(age, gender, height, weight, activity):

    gender = gender_encoder.transform([gender])[0]
    activity = activity_encoder.transform([activity])[0]

    user = pd.DataFrame([{
        "Age": age,
        "Gender": gender,
        "Height": height,
        "Weight": weight,
        "Activity": activity
    }])

    linear = int(linear_model.predict(user)[0])
    forest = int(random_forest.predict(user)[0])

    return linear, forest


def predict_goal(age, gender, height, weight, bmi, activity):

    gender = gender_encoder.transform([gender])[0]
    activity = activity_encoder.transform([activity])[0]

    user = pd.DataFrame([{
        "Age": age,
        "Gender": gender,
        "Height": height,
        "Weight": weight,
        "BMI": bmi,
        "Activity": activity
    }])

    prediction = decision_tree.predict(user)

    goal = goal_encoder.inverse_transform(prediction)

    return goal[0]

def predict_cluster(bmi, calories):

    user = pd.DataFrame([{
        "BMI": bmi,
        "Calories": calories
    }])

    cluster = kmeans.predict(user)

    return int(cluster[0])