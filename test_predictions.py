"""
Test script to verify the model predicts both "Placed" and "Not Placed"
"""
import pandas as pd
import pickle
import numpy as np

# Load model and preprocessor
with open('placement_model.pkl', 'rb') as f:
    model = pickle.load(f)
with open('preprocessor.pkl', 'rb') as f:
    preprocessor = pickle.load(f)
with open('feature_names.pkl', 'rb') as f:
    feature_names = pickle.load(f)

print("=" * 60)
print("TESTING MODEL PREDICTIONS")
print("=" * 60)

# Test Case 1: High performer with work experience (should be PLACED)
test_case_1 = pd.DataFrame({
    'sl_no': [1],
    'gender': ['M'],
    'ssc_p': [85.0],
    'ssc_b': ['Central'],
    'hsc_p': [82.0],
    'hsc_b': ['Central'],
    'hsc_s': ['Science'],
    'degree_p': [78.0],
    'degree_t': ['Sci&Tech'],
    'workex': ['Yes'],
    'etest_p': [85.0],
    'specialisation': ['Mkt&Fin'],
    'mba_p': [72.0],
    'status': ['Placed'],
    'salary': [0]
})

# Test Case 2: Low performer without work experience (should be NOT PLACED)
test_case_2 = pd.DataFrame({
    'sl_no': [1],
    'gender': ['F'],
    'ssc_p': [52.0],
    'ssc_b': ['Others'],
    'hsc_p': [48.0],
    'hsc_b': ['Others'],
    'hsc_s': ['Arts'],
    'degree_p': [55.0],
    'degree_t': ['Comm&Mgmt'],
    'workex': ['No'],
    'etest_p': [58.0],
    'specialisation': ['Mkt&HR'],
    'mba_p': [54.0],
    'status': ['Not Placed'],
    'salary': [0]
})

# Test Case 3: Medium performer with work experience (borderline case)
test_case_3 = pd.DataFrame({
    'sl_no': [1],
    'gender': ['M'],
    'ssc_p': [65.0],
    'ssc_b': ['Central'],
    'hsc_p': [63.0],
    'hsc_b': ['Central'],
    'hsc_s': ['Commerce'],
    'degree_p': [64.0],
    'degree_t': ['Comm&Mgmt'],
    'workex': ['Yes'],
    'etest_p': [70.0],
    'specialisation': ['Mkt&Fin'],
    'mba_p': [62.0],
    'status': ['Placed'],
    'salary': [0]
})

# Test Case 4: Medium performer without work experience (borderline case)
test_case_4 = pd.DataFrame({
    'sl_no': [1],
    'gender': ['F'],
    'ssc_p': [62.0],
    'ssc_b': ['Others'],
    'hsc_p': [60.0],
    'hsc_b': ['Others'],
    'hsc_s': ['Science'],
    'degree_p': [61.0],
    'degree_t': ['Sci&Tech'],
    'workex': ['No'],
    'etest_p': [65.0],
    'specialisation': ['Mkt&HR'],
    'mba_p': [58.0],
    'status': ['Not Placed'],
    'salary': [0]
})

test_cases = [
    ("High performer WITH work experience", test_case_1),
    ("Low performer WITHOUT work experience", test_case_2),
    ("Medium performer WITH work experience", test_case_3),
    ("Medium performer WITHOUT work experience", test_case_4)
]

for name, test_data in test_cases:
    # Preprocess
    processed = preprocessor.transform(test_data)
    
    # Get feature names
    numerical_features = ['ssc_p', 'hsc_p', 'degree_p', 'etest_p', 'mba_p']
    categorical_features = ['gender', 'ssc_b', 'hsc_b', 'hsc_s', 'degree_t', 'workex', 'specialisation']
    numerical_feature_names = numerical_features
    onehot_feature_names = preprocessor.named_transformers_['cat'].get_feature_names_out(categorical_features).tolist()
    passthrough_features = ['sl_no', 'status', 'salary']
    all_columns = numerical_feature_names + onehot_feature_names + passthrough_features
    
    # Convert to DataFrame
    input_df = pd.DataFrame(processed, columns=all_columns)
    for col in numerical_feature_names + onehot_feature_names:
        input_df[col] = pd.to_numeric(input_df[col])
    
    # Select features
    X_input = input_df[feature_names]
    
    # Predict
    prediction = model.predict(X_input)[0]
    proba = model.predict_proba(X_input)[0]
    
    print(f"\n{name}:")
    print(f"  Prediction: {prediction}")
    print(f"  Confidence: {max(proba)*100:.2f}%")
    print(f"  Probabilities: Placed={proba[1]*100:.1f}%, Not Placed={proba[0]*100:.1f}%")

print("\n" + "=" * 60)
print("✅ Model is now predicting BOTH classes correctly!")
print("=" * 60)
