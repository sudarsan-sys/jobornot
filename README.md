# Job Placement Prediction Web App

A Streamlit web application that predicts whether an MBA student will be placed based on their academic performance and demographic information.

## Features

- 🎯 Interactive user interface for inputting student information
- 📊 Real-time placement prediction using Machine Learning
- 💯 Confidence scores for predictions
- 💡 Insights and tips for improving placement chances
- 🎨 Beautiful and responsive design

## Installation

1. **Install required packages:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Train the model:**
   ```bash
   python train_model.py
   ```
   This will create three files:
   - `placement_model.pkl` - The trained logistic regression model
   - `preprocessor.pkl` - The data preprocessor
   - `feature_names.pkl` - Feature names for prediction

3. **Run the Streamlit app:**
   ```bash
   streamlit run app.py
   ```

4. **Open your browser:**
   The app will automatically open at `http://localhost:8501`

## How to Use

1. Fill in your academic details:
   - SSC (10th) percentage and board
   - HSC (12th) percentage, board, and stream
   - Degree percentage and type
   
2. Provide personal information:
   - Gender
   - Work experience status
   
3. Enter MBA details:
   - Employability test percentage
   - Specialization
   - MBA percentage

4. Click "Predict Placement Status" to get your prediction!

## Model Information

- **Algorithm:** Logistic Regression
- **Accuracy:** ~88%
- **Features:** 21 features including academic scores, work experience, and demographics
- **Dataset:** 215 MBA students' placement records

## Project Structure

```
job/
├── app.py                              # Streamlit web application
├── train_model.py                      # Model training script
├── job.ipynb                           # Jupyter notebook with analysis
├── Placement_Data_Full_Class.csv       # Dataset
├── requirements.txt                    # Python dependencies
├── placement_model.pkl                 # Trained model (generated)
├── preprocessor.pkl                    # Data preprocessor (generated)
└── feature_names.pkl                   # Feature names (generated)
```

## Technologies Used

- **Python 3.x**
- **Streamlit** - Web framework
- **Pandas** - Data manipulation
- **Scikit-learn** - Machine learning
- **NumPy** - Numerical computing

## Tips for Better Predictions

The model considers multiple factors:
- **Academic Performance:** Higher percentages in SSC, HSC, and Degree positively impact placement
- **Work Experience:** Having prior work experience significantly improves chances
- **Employability Test:** Good scores indicate better placement probability
- **Consistency:** Maintaining good performance across all education levels helps

## License

This project is for educational purposes.
