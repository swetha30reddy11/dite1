import pandas as pd
import joblib

from sklearn.model_selection import train_test_split

from sklearn.preprocessing import LabelEncoder

from sklearn.linear_model import LinearRegression

from sklearn.ensemble import RandomForestRegressor

from sklearn.tree import DecisionTreeClassifier

from sklearn.cluster import KMeans

from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score,
    accuracy_score
)

# ----------------------------
# Load Dataset
# ----------------------------

df = pd.read_csv("calorie_dataset.csv")

# ----------------------------
# Encode Categorical Data
# ----------------------------

gender_encoder = LabelEncoder()
activity_encoder = LabelEncoder()
goal_encoder = LabelEncoder()

df["Gender"] = gender_encoder.fit_transform(df["Gender"])
df["Activity"] = activity_encoder.fit_transform(df["Activity"])
df["Goal"] = goal_encoder.fit_transform(df["Goal"])

# ----------------------------
# Regression
# ----------------------------

X = df[
    [
        "Age",
        "Gender",
        "Height",
        "Weight",
        "Activity"
    ]
]

y = df["Calories"]

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# ----------------------------
# Linear Regression
# ----------------------------

linear = LinearRegression()

linear.fit(X_train, y_train)

pred1 = linear.predict(X_test)

print("\nLinear Regression")

print("MAE :", mean_absolute_error(y_test, pred1))

print("RMSE :", mean_squared_error(y_test, pred1) ** 0.5)

print("R2 :", r2_score(y_test, pred1))

# ----------------------------
# Random Forest
# ----------------------------

forest = RandomForestRegressor(
    n_estimators=200,
    random_state=42
)

forest.fit(X_train, y_train)

pred2 = forest.predict(X_test)

print("\nRandom Forest")

print("MAE :", mean_absolute_error(y_test, pred2))

print("RMSE :", mean_squared_error(y_test, pred2) ** 0.5)

print("R2 :", r2_score(y_test, pred2))

# ----------------------------
# Decision Tree
# ----------------------------

X_goal = df[
    [
        "Age",
        "Gender",
        "Height",
        "Weight",
        "BMI",
        "Activity"
    ]
]

y_goal = df["Goal"]

X_train2, X_test2, y_train2, y_test2 = train_test_split(
    X_goal,
    y_goal,
    test_size=0.2,
    random_state=42
)

tree = DecisionTreeClassifier(random_state=42)

tree.fit(X_train2, y_train2)

goal_pred = tree.predict(X_test2)

print("\nDecision Tree Accuracy")

print(
    accuracy_score(
        y_test2,
        goal_pred
    )
)

# ----------------------------
# KMeans Clustering
# ----------------------------

cluster_data = df[
    [
        "BMI",
        "Calories"
    ]
]

kmeans = KMeans(
    n_clusters=3,
    random_state=42,
    n_init=10
)

kmeans.fit(cluster_data)

print("\nClusters Created Successfully")

# ----------------------------
# Save Models
# ----------------------------

joblib.dump(linear, "linear_model.pkl")

joblib.dump(forest, "random_forest.pkl")

joblib.dump(tree, "decision_tree.pkl")

joblib.dump(kmeans, "kmeans.pkl")

joblib.dump(gender_encoder, "gender_encoder.pkl")

joblib.dump(activity_encoder, "activity_encoder.pkl")

joblib.dump(goal_encoder, "goal_encoder.pkl")

print("\nAll Models Saved Successfully")