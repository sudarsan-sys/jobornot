import streamlit as st
import pandas as pd
import numpy as np
import pickle
from sklearn.preprocessing import StandardScaler

# Page configuration
st.set_page_config(
    page_title="Job Placement Predictor",
    page_icon="🎓",
    layout="wide"
)

# Custom CSS for better styling
st.markdown("""
    <style>
    .main {
        padding: 2rem;
    }
    .stButton>button {
        width: 100%;
        background-color: #4CAF50;
        color: white;
        padding: 0.5rem;
        font-size: 1.2rem;
        border-radius: 10px;
    }
    .prediction-box {
        padding: 2rem;
        border-radius: 10px;
        text-align: center;
        font-size: 1.5rem;
        font-weight: bold;
        margin-top: 2rem;
    }
    .placed {
        background-color: #d4edda;
        color: #155724;
        border: 2px solid #c3e6cb;
    }
    .not-placed {
        background-color: #f8d7da;
        color: #721c24;
        border: 2px solid #f5c6cb;
    }
    </style>
""", unsafe_allow_html=True)

# Load the trained model and preprocessor
@st.cache_resource
def load_model():
    try:
        with open('placement_model.pkl', 'rb') as f:
            model = pickle.load(f)
        with open('preprocessor.pkl', 'rb') as f:
            preprocessor = pickle.load(f)
        with open('feature_names.pkl', 'rb') as f:
            feature_names = pickle.load(f)
        return model, preprocessor, feature_names
    except FileNotFoundError:
        st.error("Model files not found! Please run train_model.py first.")
        return None, None, None

model, preprocessor, feature_names = load_model()

# Title and description
st.title("🎓 Job Placement Prediction System")
st.markdown("""
This application predicts whether an MBA student will be placed based on their academic performance 
and demographic information. Fill in your details below to get a prediction!
""")

if model is not None:
    # Create two columns for input
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("📊 Academic Information")
        
        # SSC (10th) Details
        st.markdown("**Secondary Education (10th)**")
        ssc_p = st.slider("SSC Percentage", min_value=40.0, max_value=100.0, value=67.0, step=0.1)
        ssc_b = st.selectbox("SSC Board", ["Central", "Others"])
        
        # HSC (12th) Details
        st.markdown("**Higher Secondary Education (12th)**")
        hsc_p = st.slider("HSC Percentage", min_value=37.0, max_value=100.0, value=66.0, step=0.1)
        hsc_b = st.selectbox("HSC Board", ["Central", "Others"])
        hsc_s = st.selectbox("HSC Stream", ["Commerce", "Science", "Arts"])
        
        # Degree Details
        st.markdown("**Undergraduate Degree**")
        degree_p = st.slider("Degree Percentage", min_value=50.0, max_value=100.0, value=66.0, step=0.1)
        degree_t = st.selectbox("Degree Type", ["Comm&Mgmt", "Sci&Tech", "Others"])
    
    with col2:
        st.subheader("👤 Personal Information")
        
        gender = st.radio("Gender", ["Male", "Female"])
        
        st.markdown("**Work Experience**")
        workex = st.radio("Do you have work experience?", ["Yes", "No"])
        
        st.markdown("**MBA Details**")
        etest_p = st.slider("Employability Test Percentage", min_value=50.0, max_value=100.0, value=72.0, step=0.1)
        specialisation = st.selectbox("MBA Specialization", ["Mkt&Fin", "Mkt&HR"])
        mba_p = st.slider("MBA Percentage", min_value=50.0, max_value=100.0, value=62.0, step=0.1)
    
    # Predict button
    st.markdown("---")
    if st.button("🔮 Predict Placement Status"):
        # Create input dataframe
        input_data = pd.DataFrame({
            'sl_no': [1],
            'gender': [gender[0]],  # 'M' or 'F'
            'ssc_p': [ssc_p],
            'ssc_b': [ssc_b],
            'hsc_p': [hsc_p],
            'hsc_b': [hsc_b],
            'hsc_s': [hsc_s],
            'degree_p': [degree_p],
            'degree_t': [degree_t],
            'workex': [workex],
            'etest_p': [etest_p],
            'specialisation': [specialisation],
            'mba_p': [mba_p],
            'status': ['Placed'],  # Dummy value
            'salary': [0]  # Dummy value
        })
        
        # Preprocess the input
        input_processed = preprocessor.transform(input_data)
        
        # Get feature names from preprocessor
        numerical_features = ['ssc_p', 'hsc_p', 'degree_p', 'etest_p', 'mba_p']
        categorical_features = ['gender', 'ssc_b', 'hsc_b', 'hsc_s', 'degree_t', 'workex', 'specialisation']
        
        numerical_feature_names = numerical_features
        onehot_feature_names = preprocessor.named_transformers_['cat'].get_feature_names_out(categorical_features).tolist()
        passthrough_features = ['sl_no', 'status', 'salary']
        
        all_columns = numerical_feature_names + onehot_feature_names + passthrough_features
        
        # Convert to DataFrame
        input_df = pd.DataFrame(input_processed, columns=all_columns)
        
        # Convert to numeric
        for col in numerical_feature_names + onehot_feature_names:
            input_df[col] = pd.to_numeric(input_df[col])
        
        # Select only the features used in training
        X_input = input_df[feature_names]
        
        # Make prediction
        prediction = model.predict(X_input)[0]
        prediction_proba = model.predict_proba(X_input)[0]
        
        # Display result
        st.markdown("---")
        st.subheader("📋 Prediction Result")
        
        if prediction == "Placed":
            st.markdown(f"""
                <div class="prediction-box placed">
                    ✅ CONGRATULATIONS! You are likely to be PLACED!
                    <br><br>
                    Confidence: {prediction_proba[1]*100:.2f}%
                </div>
            """, unsafe_allow_html=True)
        else:
            st.markdown(f"""
                <div class="prediction-box not-placed">
                    ⚠️ You might face challenges in placement
                    <br><br>
                    Confidence: {prediction_proba[0]*100:.2f}%
                </div>
            """, unsafe_allow_html=True)
        
        # Show probability breakdown
        st.markdown("---")
        col1, col2 = st.columns(2)
        with col1:
            st.metric("Probability of Being Placed", f"{prediction_proba[1]*100:.2f}%")
        with col2:
            st.metric("Probability of Not Being Placed", f"{prediction_proba[0]*100:.2f}%")
        
        # Feature importance insights
        st.markdown("---")
        st.subheader("💡 Key Insights")
        st.info("""
        **Factors that positively influence placement:**
        - Higher SSC, HSC, and Degree percentages
        - Work experience
        - Good employability test scores
        
        **Tips to improve your chances:**
        - Focus on maintaining good academic performance
        - Gain relevant work experience through internships
        - Develop practical skills and prepare well for employability tests
        """)

else:
    st.error("""
    ### ⚠️ Model Not Found
    
    Please run the following command first to train the model:
    ```
    python train_model.py
    ```
    """)

# Footer
st.markdown("---")
st.markdown("""
    <div style='text-align: center; color: gray;'>
        <p>Built with ❤️ using Streamlit | Job Placement Prediction System</p>
    </div>
""", unsafe_allow_html=True)
