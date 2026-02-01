import pandas as pd

# Load preprocessed data
data = pd.read_csv("data_preprocessed.csv")

# Sample user preferences (same as Step-2)
preferred_cuisine = data["Cuisines"].mode()[0]
preferred_price = 2

# Content-based filtering
recommended = data[
    (data["Cuisines"] == preferred_cuisine) &
    (data["Price range"] == preferred_price)
]

# Sort by rating (best first)
recommended = recommended.sort_values(
    by="Aggregate rating",
    ascending=False
)

# Show top 5 recommendations
print("Top 5 Recommended Restaurants:\n")
print(recommended.head(5)[
    ["Restaurant Name", "Aggregate rating", "Average Cost for two"]
])
