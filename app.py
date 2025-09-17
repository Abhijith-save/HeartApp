import streamlit as st
import pickle
import pandas as pd
from streamlit_option_menu import option_menu

# Load the trained model
with open('heart_disease_model.sav', 'rb') as f:
    model = pickle.load(f)

# --- Sidebar Menu ---
with st.sidebar:
    selected = option_menu(
        "Heart Health App",
        ["Home", "Prediction", "About"],
        icons=["house", "heart", "info-circle"],
        menu_icon="cast",
        default_index=0,
        styles={
            "container": {"padding": "5px", "background-color": "#f0f2f6"},
            "icon": {"color": "green", "font-size": "18px"}, 
            "nav-link": {"font-size": "16px", "text-align": "left", "margin":"0px", "--hover-color": "#E0F7FA"},
            "nav-link-selected": {"background-color": "#00C853"},
        }
    )

# --- Home Page ---
if selected == "Home":
    st.markdown(
        """
        <div style='text-align:center'>
            <h1>Welcome to Heart Health App ❤️</h1>
            <p>Predict your risk of heart disease with our AI-powered system.</p>
        </div>
        """, unsafe_allow_html=True
    )

# --- Prediction Page ---
elif selected == "Prediction":
    st.header("Heart Disease Prediction")
    
    # Layout inputs in 2 columns
    col1, col2 = st.columns(2)
    
    with col1:
        age = st.number_input("Age", 1, 120, 50)
        sex = st.selectbox("Sex (1=Male, 0=Female)", [0,1])
        cp = st.number_input("Chest Pain Type", 0, 3, 1)
        trestbps = st.number_input("Resting Blood Pressure", 50, 250, 120)
        chol = st.number_input("Cholesterol", 100, 600, 200)
        fbs = st.selectbox("Fasting Blood Sugar > 120 mg/dl", [0,1])
    
    with col2:
        restecg = st.number_input("Resting ECG", 0, 2, 1)
        thalach = st.number_input("Max Heart Rate Achieved", 50, 250, 150)
        exang = st.selectbox("Exercise Induced Angina", [0,1])
        oldpeak = st.number_input("ST Depression Induced by Exercise", 0.0, 10.0, 1.0)
        slope = st.number_input("Slope of Peak Exercise ST Segment", 0, 2, 1)
        ca = st.number_input("Number of Major Vessels", 0, 3, 0)
        thal = st.selectbox("Thalassemia (1=Normal,2=Fixed,3=Reversible)", [1,2,3])

    # Predict button
    if st.button("Predict"):
        input_data = pd.DataFrame([[age, sex, cp, trestbps, chol, fbs, restecg, thalach,
                                    exang, oldpeak, slope, ca, thal]],
                                  columns=['age','sex','cp','trestbps','chol','fbs','restecg',
                                           'thalach','exang','oldpeak','slope','ca','thal'])
        prediction = model.predict(input_data)[0]
        st.success(f"Prediction Result: {'Heart Disease' if prediction==1 else 'No Heart Disease'}")

