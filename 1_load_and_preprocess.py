import pandas as pd
from sklearn.preprocessing import LabelEncoder

# Load dataset
data = pd.read_csv("Dataset.csv")

# Select useful columns for recommendation
data = data[
    [
        "Restaurant Name",
        "City",
        "Cuisines",
        "Average Cost for two",
        "Price range",
        "Aggregate rating"
    ]
]

# Handle missing values
data = data.dropna()

# Encode categorical columns
le = LabelEncoder()
data["City"] = le.fit_transform(data["City"])
data["Cuisines"] = le.fit_transform(data["Cuisines"])

# Save preprocessed data
data.to_csv("data_preprocessed.csv", index=False)

print("Step 1 completed: Data loaded and preprocessed")
