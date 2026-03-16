import streamlit as st
import pickle
import pandas as pd
import numpy as np
from pathlib import Path

# Set page configuration
st.set_page_config(
    page_title="Food Delivery Time Predictor",
    page_icon="🚚",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Load the model and label encoders
@st.cache_resource
def load_model_and_encoders():
    model_path = Path(r"c:\Users\HP\OneDrive\Desktop\Machine Learning project\random forest\random-forest\random-forest\optimized_rf_model.pkl")
    encoder_path = Path(r"c:\Users\HP\OneDrive\Desktop\Machine Learning project\random forest\random-forest\random-forest\label_encoders.pkl")
    
    with open(model_path, 'rb') as f:
        model = pickle.load(f)
    
    with open(encoder_path, 'rb') as f:
        label_encoders = pickle.load(f)
    
    return model, label_encoders

# Load model and encoders
try:
    model, label_encoders = load_model_and_encoders()
    st.success("✅ Model and encoders loaded successfully!")
except Exception as e:
    st.error(f"❌ Error loading model: {e}")
    st.stop()

# App title and description
st.title("🚚 Food Delivery Time Predictor")
st.markdown("---")
st.write("Predict food delivery time based on various factors. Fill in the details below to get an estimate.")

# Create columns for input
col1, col2 = st.columns(2)

with col1:
    st.subheader("📍 Delivery Details")
    distance_km = st.number_input(
        "Distance (km)",
        min_value=0.1,
        max_value=100.0,
        value=5.0,
        step=0.1,
        help="Delivery distance in kilometers"
    )
    
    weather = st.selectbox(
        "Weather Condition",
        options=sorted(label_encoders['Weather'].classes_) if 'Weather' in label_encoders else ['Clear', 'Rainy', 'Cloudy', 'Sunny'],
        help="Current weather condition"
    )
    
    traffic_level = st.selectbox(
        "Traffic Level",
        options=sorted(label_encoders['Traffic_Level'].classes_) if 'Traffic_Level' in label_encoders else ['Low', 'Medium', 'High', 'Very High'],
        help="Current traffic level"
    )
    
    time_of_day = st.selectbox(
        "Time of Day",
        options=sorted(label_encoders['Time_of_Day'].classes_) if 'Time_of_Day' in label_encoders else ['Morning', 'Afternoon', 'Evening', 'Night'],
        help="Time period of delivery"
    )

with col2:
    st.subheader("🚗 Vehicle & Courier Details")
    vehicle_type = st.selectbox(
        "Vehicle Type",
        options=sorted(label_encoders['Vehicle_Type'].classes_) if 'Vehicle_Type' in label_encoders else ['Bike', 'Car', 'Truck', 'Scooter'],
        help="Type of vehicle used for delivery"
    )
    
    preparation_time = st.number_input(
        "Preparation Time (minutes)",
        min_value=0,
        max_value=120,
        value=15,
        step=1,
        help="Time taken to prepare the food"
    )
    
    courier_experience = st.number_input(
        "Courier Experience (years)",
        min_value=0.0,
        max_value=50.0,
        value=2.0,
        step=0.5,
        help="Years of delivery experience"
    )

st.markdown("---")

# Prediction button
if st.button("🔮 Predict Delivery Time", use_container_width=True, type="primary"):
    try:
        # Create a dataframe with user inputs
        input_data = {
            'Distance_km': [distance_km],
            'Weather': [weather],
            'Traffic_Level': [traffic_level],
            'Time_of_Day': [time_of_day],
            'Vehicle_Type': [vehicle_type],
            'Preparation_Time_min': [preparation_time],
            'Courier_Experience_yrs': [courier_experience]
        }
        
        input_df = pd.DataFrame(input_data)
        
        # Encode categorical variables
        for column in ['Weather', 'Traffic_Level', 'Time_of_Day', 'Vehicle_Type']:
            if column in label_encoders:
                input_df[column] = label_encoders[column].transform(input_df[column])
        
        # Make prediction
        prediction = model.predict(input_df)
        
        # Display results
        st.markdown("---")
        st.subheader("📊 Prediction Results")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.metric(
                label="Estimated Delivery Time",
                value=f"{prediction[0]:.2f} minutes",
                delta=None
            )
        
        with col2:
            # Estimate in hours and minutes
            total_minutes = int(prediction[0])
            hours = total_minutes // 60
            minutes = total_minutes % 60
            st.metric(
                label="Time Format",
                value=f"{hours}h {minutes}m" if hours > 0 else f"{minutes}m"
            )
        
        # Summary box
        st.info(f"""
        **Delivery Summary:**
        - Distance: {distance_km} km
        - Weather: {weather}
        - Traffic: {traffic_level}
        - Time of Day: {time_of_day}
        - Vehicle: {vehicle_type}
        - Preparation Time: {preparation_time} min
        - Courier Experience: {courier_experience} years
        """)
        
    except Exception as e:
        st.error(f"❌ Prediction error: {e}")

# Sidebar information
with st.sidebar:
    st.markdown("### 📋 About This App")
    st.write("""
    This application uses a trained Random Forest model to predict 
    food delivery times based on various factors.
    
    The model considers:
    - Distance and weather conditions
    - Traffic levels and time of day
    - Vehicle type and courier experience
    - Preparation and delivery times
    """)
    
    st.markdown("---")
    st.markdown("### 🎯 How to Use")
    st.write("""
    1. Enter the delivery details on the left
    2. Select appropriate options for weather and traffic
    3. Click the "Predict" button
    4. View the estimated delivery time
    """)
    
    st.markdown("---")
    st.write("Made with ❤️ using Streamlit")
