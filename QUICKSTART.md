# Quick Start Guide

## 🚀 Running the Job Placement Predictor

### Step 1: Install Dependencies (if not already installed)
```bash
pip install streamlit pandas numpy scikit-learn
```

### Step 2: Train the Model (Already Done!)
The model has been trained and saved. You should see these files:
- ✅ `placement_model.pkl`
- ✅ `preprocessor.pkl`
- ✅ `feature_names.pkl`

If these files are missing, run:
```bash
python train_model.py
```

### Step 3: Launch the Web App
```bash
python -m streamlit run app.py
```

The app will open automatically in your browser at: **http://localhost:8501**

---

## 📱 How to Use the App

### Input Your Information:

**Left Column - Academic Information:**
1. **SSC (10th Grade):**
   - Percentage (40-100%)
   - Board type (Central/Others)

2. **HSC (12th Grade):**
   - Percentage (37-100%)
   - Board type (Central/Others)
   - Stream (Commerce/Science/Arts)

3. **Undergraduate Degree:**
   - Percentage (50-100%)
   - Type (Commerce & Management / Science & Tech / Others)

**Right Column - Personal Information:**
1. **Gender:** Male or Female
2. **Work Experience:** Yes or No
3. **MBA Details:**
   - Employability Test Percentage (50-100%)
   - Specialization (Marketing & Finance / Marketing & HR)
   - MBA Percentage (50-100%)

### Get Your Prediction:
Click the **"🔮 Predict Placement Status"** button to see:
- ✅ Placement prediction (Placed/Not Placed)
- 📊 Confidence percentage
- 💡 Key insights and tips

---

## 🎯 Example Scenarios

### High Placement Probability:
- SSC: 85%, HSC: 80%, Degree: 75%
- Work Experience: Yes
- Employability Test: 85%
- MBA: 70%

### Lower Placement Probability:
- SSC: 55%, HSC: 50%, Degree: 55%
- Work Experience: No
- Employability Test: 60%
- MBA: 55%

---

## 🛠️ Troubleshooting

### App won't start?
- Make sure you're in the correct directory: `d:/machine/job`
- Check if streamlit is installed: `pip list | findstr streamlit`
- Try: `python -m streamlit run app.py` instead of `streamlit run app.py`

### Model files missing?
- Run: `python train_model.py`
- This will download/create the dataset and train the model

### Port already in use?
- Stop other Streamlit apps
- Or specify a different port: `python -m streamlit run app.py --server.port 8502`

---

## 📊 Understanding the Results

**Confidence Score:**
- 70-80%: Moderate confidence
- 80-90%: High confidence
- 90%+: Very high confidence

**Key Factors:**
- Academic performance (SSC, HSC, Degree) has the strongest impact
- Work experience significantly improves placement chances
- Consistent performance across all education levels is important

---

## 🎓 Next Steps

1. **Experiment:** Try different combinations of inputs
2. **Learn:** Observe which factors most affect the prediction
3. **Improve:** Focus on areas that increase placement probability
4. **Share:** Show the app to friends and get their predictions!

---

**Need Help?** Check the main README.md for more detailed information.
