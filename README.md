# 🌍 Tourism Experience Analytics & Intelligent Prediction System

## 📌 Project Overview

The **Tourism Experience Analytics System** is an end-to-end Machine Learning project that analyzes tourism data and predicts:

- ✅ Tourist Experience (Good / Bad)
- 🚦 Visit Mode Prediction
- 🎯 Personalized Attraction Recommendations
- 📊 Interactive EDA Dashboard

This project combines data preprocessing, machine learning modeling, exploratory data analysis, and deployment using Streamlit.

---

## 🎯 Objectives

- Analyze tourism patterns using multi-dataset merging
- Predict whether a tourist will have a Good or Bad experience
- Predict Visit Mode based on travel details
- Provide an interactive tourism dashboard
- Deploy the ML model as a web application

---

## 🧠 Machine Learning Models Used

### 1️⃣ Experience Prediction Model
- Algorithm: Random Forest Classifier
- Handles class imbalance using `class_weight="balanced"`
- Target variable:
  - Rating ≥ 4 → Good Experience (1)
  - Rating < 4 → Bad Experience (0)
- Accuracy: ~80%

### 2️⃣ Visit Mode Prediction Model
- Algorithm: Random Forest Classifier
- Predicts the tourist's mode of visit (Solo, Family, etc.)

---

## 📊 Dataset Description

Multiple datasets were merged to build a complete tourism dataset:

- Transaction.xlsx
- User.xlsx
- City.xlsx
- Country.xlsx
- Region.xlsx
- Continent.xlsx
- Item.xlsx
- Type.xlsx
- Mode.xlsx

Key columns used:
- UserId
- VisitYear
- VisitMonth
- VisitMode
- AttractionId
- ContinentId
- RegionId
- CountryId
- CityId

After merging:
- Duplicate columns were handled
- A new feature `Rating_Class` was created
- Cleaned dataset saved as `merged_dataset.csv`

---

## 🔄 Project Workflow

1. Load and merge datasets
2. Data cleaning and preprocessing
3. Feature engineering
4. Target variable creation (`Rating_Class`)
5. Train-Test Split (80-20)
6. Model training using Random Forest
7. Model evaluation:
   - Accuracy
   - Confusion Matrix
   - Classification Report
8. Model saving using Joblib
9. Streamlit app development

---

## 📈 Model Performance

- Accuracy: ~80%
- Balanced classification using class weights
- Probability-based prediction with star rating visualization

---

## 📊 Exploratory Data Analysis (EDA)

Performed in `eda_analysis.ipynb`.

Includes:
- Dataset shape and summary
- Rating distribution
- Visit mode distribution
- Monthly tourism trends
- Yearly tourism trends
- Top 10 cities by visits
- Good vs Bad experience comparison
- Correlation heatmap

EDA is also integrated inside the Streamlit App under the **EDA Explorer** module.

---

## 🌐 Streamlit Web Application

The application contains 4 modules:

### 🔵 1. Experience Predictor
- Predicts Good or Bad Experience
- Displays:
  - Predicted rating
  - Star visualization ⭐
  - Probability pie chart

### 🔵 2. VisitMode Predictor
- Predicts Visit Mode
- Shows probability pie chart

### 🔵 3. Recommender System
- Recommends top 5 attractions based on UserId

### 🔵 4. EDA Explorer
- Interactive dataset preview
- Dynamic visualizations
- Correlation heatmap

---

## 🖥️ How to Run Locally

### 1️⃣ Clone Repository

```bash
git clone https://github.com/SanaXD25/Tourism-Experience-Analytics.git
cd Tourism-Experience-Analytics
```

### 2️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

### 3️⃣ Run Streamlit App

```bash
streamlit run app.py
```

---

## 📂 Project Structure

```
Tourism-Experience-Analytics/
│
├── tourism_project.ipynb
├── eda_analysis.ipynb
├── app.py
├── tourism_model.pkl
├── visitmode_model.joblib
├── merged_dataset.csv
├── requirements.txt
└── README.md
```

---

## ⚙️ Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Matplotlib
- Seaborn
- Streamlit
- Joblib

---

## 🚀 Deployment Ready

This project is ready to be deployed on:
- Streamlit Cloud
- Render
- Railway

---

---

## ⭐ Future Improvements

- Hyperparameter tuning
- Improve minority class recall
- Add deep learning model
- Add database integration
- Deploy with authentication system
---
## 👩‍💻 Author

**Sana Kauser V**  
Machine Learning & Data Science Enthusiast  
