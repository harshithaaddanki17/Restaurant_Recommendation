# Restaurant Recommendation System

## Project Overview
This project implements a **Restaurant Recommendation System** using a content-based filtering approach. The system suggests restaurants based on user preferences such as cuisine and price range, and ranks them according to ratings.

---

## Objective
To build a recommendation system that provides personalized restaurant suggestions based on user interests.

---

## Technologies Used
- Python
- Pandas
- Scikit-learn

---

## Project Structure
Restaurant_Recommendation
│
├── Dataset.csv
├── data_preprocessed.csv
├── 1_load_and_preprocess.py
├── 2_user_preferences.py
├── 3_recommend_restaurants.py
├── 4_test_recommendation.py
├── requirements.txt
└── README.md

---

## How the System Works

### Step 1: Data Preprocessing
- Load dataset
- Handle missing values
- Encode categorical variables

### Step 2: Define User Preferences
- Select preferred cuisine
- Choose price range

### Step 3: Content-Based Filtering
- Filter restaurants matching user preferences
- Sort recommendations based on aggregate rating

---

## How to Run the Project

### 1. Install dependencies
pip install -r requirements.txt

### 2. Preprocess the dataset
python 1_load_and_preprocess.py

### 3. Run the recommendation system
python 3_recommend_restaurants.py

---

## Output
The system displays the top restaurants that match user preferences along with ratings and average cost.

---

## Conclusion
This project demonstrates how content-based filtering can be used to build recommendation systems similar to food delivery or streaming platforms. It showcases a practical machine learning application for personalized suggestions.
