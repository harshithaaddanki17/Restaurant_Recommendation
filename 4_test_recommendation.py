import pandas as pd

# Load preprocessed data
data = pd.read_csv("data_preprocessed.csv")

# Sample user preferences
preferred_cuisine = data["Cuisines"].mode()[0]
preferred_price = 2

# Apply recommendation logic
recommended = data[
    (data["Cuisines"] == preferred_cuisine) &
    (data["Price range"] == preferred_price)
]

# Sort by rating
recommended = recommended.sort_values(
    by="Aggregate rating",
    ascending=False
)

# Check results
if recommended.empty:
    print("No recommendations found for given preferences.")
else:
    print("Recommendation system working successfully!")
    print("Number of restaurants recommended:", len(recommended))
    print("\nTop Recommended Restaurants:\n")
    print(recommended.head(5)[
        ["Restaurant Name", "Aggregate rating", "Average Cost for two"]
    ])
