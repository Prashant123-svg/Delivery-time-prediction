# Food Delivery Time Predictor - Streamlit App

A web-based application that predicts food delivery times using a trained Random Forest machine learning model.

## Features

✅ **Interactive Web Interface** - User-friendly Streamlit UI  
✅ **Real-time Predictions** - Instantly predict delivery times  
✅ **Multiple Input Factors** - Considers distance, weather, traffic, vehicle type, and more  
✅ **Responsive Design** - Works on desktop and mobile browsers  

## Input Features

The model uses the following features for predictions:

- **Distance (km)** - Delivery distance in kilometers
- **Weather** - Current weather condition
- **Traffic Level** - Current traffic congestion level
- **Time of Day** - When the delivery is scheduled
- **Vehicle Type** - Type of vehicle used
- **Preparation Time (min)** - Time taken to prepare the food
- **Courier Experience (yrs)** - Delivery courier's experience in years
- **Delivery Time (min)** - Current estimated delivery time

**Note:** Order_ID is not used in predictions.

## Requirements

- Python 3.8+
- Dependencies listed in `requirements.txt`

## Installation & Setup

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Run the Application

```bash
streamlit run main.py
```

The app will open in your default browser at `http://localhost:8501`

## File Structure

```
Random Forest 2/
├── main.py                 # Streamlit application
├── requirements.txt        # Python dependencies
└── README.md              # This file
```

## Model Files

The application requires:
- `optimized_rf_model.pkl` - Trained Random Forest model
- `label_encoders.pkl` - Label encoders for categorical features

**Location:** `c:\Users\HP\OneDrive\Desktop\Machine Learning project\random forest\random-forest\random-forest\`

## How to Use

1. Enter the delivery details:
   - Distance in kilometers
   - Select weather condition
   - Select traffic level
   - Select time of day
   - Select vehicle type
   - Enter preparation time
   - Enter courier experience
   - Enter current delivery time

2. Click the **"Predict Delivery Time"** button

3. View the predicted delivery time in minutes and time format

## Output

The app displays:
- **Estimated Delivery Time** (in minutes)
- **Time Format** (hours and minutes format)
- **Delivery Summary** (all input parameters)

## Troubleshooting

### Model not loading?
- Verify pickle files exist in the specified path
- Check file permissions
- Ensure pickle files are compatible with your Python version

### Encoding errors?
- Make sure label encoders match your model's expected categories
- Verify the categorical variables match the original training data

## Future Enhancements

- Add confidence intervals to predictions
- Show feature importance analysis
- Compare multiple scenarios
- Export results to CSV
- Add delivery time trends visualization

## Author

Created for Food Delivery Time Prediction using Random Forest ML Model

---

**Enjoy using the Food Delivery Time Predictor!** 🚚
