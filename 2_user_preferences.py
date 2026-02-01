import pandas as pd

# Load preprocessed data
data = pd.read_csv("data_preprocessed.csv")

# Sample user preferences
user_preference_cuisine = data["Cuisines"].mode()[0]   # most common cuisine
user_preference_price = 2                              # medium price range

print("User Preferences:")
print("Cuisine Code:", user_preference_cuisine)
print("Price Range:", user_preference_price)
