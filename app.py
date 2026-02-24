import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import joblib
import os
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split

# --- Dark gradient background with white fonts ---
st.markdown(
    """
    <style>
    .stApp {
        background: linear-gradient(135deg, #0f2027, #203a43, #2c5364);
        color: #ffffff;
    }
    h1, h2, h3, h4, h5, h6, label, .stButton>button {
        color: #ffffff !important;
    }
    .stInfo, .stSuccess, .stError {
        border-radius: 12px;
        padding: 10px;
        box-shadow: 2px 2px 10px rgba(0,0,0,0.2);
        color: #ffffff !important;
        background-color: rgba(50,50,50,0.7);
    }
    </style>
    """, unsafe_allow_html=True
)

# --- Load dataset ---
df = pd.read_csv("merged_dataset.csv")

# --- Sidebar Navigation ---
st.sidebar.title("Tourism Dashboard")
module = st.sidebar.radio("Select Module", 
                          ["Experience Predictor", "VisitMode Predictor", "Recommender", "EDA Explorer"])

# --- Train VisitMode model if missing ---
def train_visitmode_model():
    X = df[["UserId","VisitYear","VisitMonth","VisitMode","AttractionId",
            "ContinentId","RegionId","CountryId","CityId"]]
    y = df["VisitMode"]
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    model = RandomForestClassifier(n_estimators=100, random_state=42)
    model.fit(X_train, y_train)
    joblib.dump(model, "visitmode_model.joblib")
    return model

# --- Load models ---
experience_model = joblib.load("tourism_model.joblib")
if os.path.exists("visitmode_model.joblib"):
    visitmode_model = joblib.load("visitmode_model.joblib")
else:
    visitmode_model = train_visitmode_model()

# --- Dropdown helpers ---
def get_regions(continent):
    return sorted(df[df["ContinentId"]==continent]["RegionId"].unique())

def get_countries(region):
    return sorted(df[df["RegionId"]==region]["CountryId"].unique())

def get_cities(country):
    return sorted(df[df["CountryId"]==country]["CityId"].unique())

# --- Experience Predictor Module ---
if module == "Experience Predictor":
    st.title("🌍 Experience Predictor")
    st.write("Select tourist details to predict experience level:")

    VisitYear = st.selectbox("Visit Year", sorted(df["VisitYear"].unique()))
    VisitMonth = st.selectbox("Visit Month", sorted(df["VisitMonth"].unique()))
    VisitMode_input = st.selectbox("Visit Mode", sorted(df["VisitMode"].unique()))
    AttractionId = st.selectbox("Attraction Id", sorted(df["AttractionId"].unique()))
    UserId = st.selectbox("User Id", sorted(df["UserId"].unique()))
    ContinentId = st.selectbox("Continent Id", sorted(df["ContinentId"].unique()))
    RegionId = st.selectbox("Region Id", get_regions(ContinentId))
    CountryId = st.selectbox("Country Id", get_countries(RegionId))
    CityId = st.selectbox("City Id", get_cities(CountryId))

    if st.button("Predict Experience"):
        # --- Include VisitMode column in input to match training ---
        input_data = pd.DataFrame([[UserId, VisitYear, VisitMonth, VisitMode_input, AttractionId,
                                    ContinentId, RegionId, CountryId, CityId]],
                                  columns=["UserId","VisitYear","VisitMonth","VisitMode","AttractionId",
                                           "ContinentId","RegionId","CountryId","CityId"])
        # --- Predict Experience ---
        exp_pred = experience_model.predict(input_data)
        exp_prob = experience_model.predict_proba(input_data)[0]

        if exp_pred[0] == 1:
            st.success("Predicted: Good Experience 😊")
        else:
            st.error("Predicted: Bad Experience 😞")

        rating_score = round(5 * exp_prob[1], 1)
        st.info(f"Predicted Rating: {rating_score} / 5")

        # --- Star visualization ---
        full_stars = int(rating_score)
        half_star = rating_score - full_stars >= 0.5
        stars_display = f"<span style='color:gold; font-size:24px;'>{'⭐'*full_stars}</span>"
        if half_star:
            stars_display += "<span style='color:orange; font-size:24px;'>✰</span>"
        st.markdown(f"Rating Visual: {stars_display}", unsafe_allow_html=True)

        # --- Pie chart ---
        st.subheader("Experience Probability Pie Chart")
        labels = ["Bad Experience", "Good Experience"]
        colors = ["#FF4C4C", "#4CAF50"]
        fig, ax = plt.subplots()
        ax.pie(exp_prob, labels=labels, autopct="%1.1f%%", startangle=90, colors=colors)
        ax.set_title("Confidence Levels")
        st.pyplot(fig)

# --- VisitMode Predictor Module ---
elif module == "VisitMode Predictor":
    st.title("🚦 VisitMode Predictor")
    st.write("Select tourist details to predict VisitMode:")

    VisitYear = st.selectbox("Visit Year", sorted(df["VisitYear"].unique()))
    VisitMonth = st.selectbox("Visit Month", sorted(df["VisitMonth"].unique()))
    AttractionId = st.selectbox("Attraction Id", sorted(df["AttractionId"].unique()))
    UserId = st.selectbox("User Id", sorted(df["UserId"].unique()))
    ContinentId = st.selectbox("Continent Id", sorted(df["ContinentId"].unique()))
    RegionId = st.selectbox("Region Id", get_regions(ContinentId))
    CountryId = st.selectbox("Country Id", get_countries(RegionId))
    CityId = st.selectbox("City Id", get_cities(CountryId))

    if st.button("Predict VisitMode"):
        input_data = pd.DataFrame([[UserId, VisitYear, VisitMonth, AttractionId,
                                    ContinentId, RegionId, CountryId, CityId]],
                                  columns=["UserId","VisitYear","VisitMonth","AttractionId",
                                           "ContinentId","RegionId","CountryId","CityId"])
        mode_pred = visitmode_model.predict(input_data)
        mode_prob = visitmode_model.predict_proba(input_data)[0]

        st.info(f"Predicted Visit Mode: {mode_pred[0]}")

        st.subheader("Visit Mode Probability Pie Chart")
        labels = visitmode_model.classes_
        fig, ax = plt.subplots()
        ax.pie(mode_prob, labels=labels, autopct="%1.1f%%", startangle=90)
        ax.set_title("Visit Mode Confidence")
        st.pyplot(fig)

# --- Recommender Module ---
elif module == "Recommender":
    st.title("🎯 Recommender")
    st.write("Top recommended attractions for selected UserId:")
    UserId = st.selectbox("Select User Id", sorted(df["UserId"].unique()))
    top_attractions = df[df["UserId"]==UserId]["AttractionId"].value_counts().head(5)
    st.write(top_attractions)

# --- EDA Explorer Module ---
elif module == "EDA Explorer":
    st.title("📊 EDA Explorer")
    st.write("Explore the dataset interactively.")

    st.subheader("Dataset Preview")
    st.dataframe(df.head(10))

    st.subheader("Rating Class Distribution")
    fig, ax = plt.subplots()
    sns.countplot(x="Rating_Class", data=df, ax=ax)
    st.pyplot(fig)

    st.subheader("Visit Mode Distribution")
    fig, ax = plt.subplots(figsize=(8,4))
    sns.countplot(x="VisitMode", data=df, ax=ax)
    st.pyplot(fig)

    st.subheader("Tourism by Month")
    fig, ax = plt.subplots(figsize=(8,4))
    sns.countplot(x="VisitMonth", data=df, ax=ax)
    st.pyplot(fig)

    st.subheader("Tourism by Year")
    fig, ax = plt.subplots(figsize=(8,4))
    sns.countplot(x="VisitYear", data=df, ax=ax)
    st.pyplot(fig)

    st.subheader("Top 10 Cities by Visits")
    top_cities = df["CityId"].value_counts().head(10)
    fig, ax = plt.subplots(figsize=(8,5))
    sns.barplot(x=top_cities.values, y=top_cities.index.astype(str), ax=ax)
    st.pyplot(fig)

    st.subheader("Correlation Matrix")
    fig, ax = plt.subplots(figsize=(8,6))
    sns.heatmap(df.corr(), cmap="coolwarm", ax=ax)
    st.pyplot(fig)