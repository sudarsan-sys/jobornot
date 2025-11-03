import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
import pickle

# Load the dataset
# Try multiple possible locations
import os

csv_paths = [
    'Placement_Data_Full_Class.csv',
    'sample_data/Placement_Data_Full_Class.csv',
    '/content/sample_data/Placement_Data_Full_Class.csv'
]

df = None
for path in csv_paths:
    if os.path.exists(path):
        df = pd.read_csv(path)
        print(f"Dataset loaded from: {path}")
        break

if df is None:
    print("Dataset not found in local directories.")
    print("Attempting to download from online source...")
    try:
        # Try multiple URLs
        urls = [
            "https://raw.githubusercontent.com/YBI-Foundation/Dataset/main/Placement%20Data%20Full%20Class.csv",
            "https://raw.githubusercontent.com/dsrscientist/dataset1/master/Placement_Data_Full_Class.csv"
        ]
        
        for url in urls:
            try:
                print(f"Trying: {url}")
                df = pd.read_csv(url)
                # Save it locally for future use
                df.to_csv('Placement_Data_Full_Class.csv', index=False)
                print("Dataset downloaded and saved successfully!")
                break
            except:
                continue
        
        if df is None:
            raise Exception("All download attempts failed")
            
    except Exception as e:
        print(f"Error downloading dataset: {e}")
        print("\nPlease manually download the dataset from:")
        print("https://www.kaggle.com/datasets/benroshan/factors-affecting-campus-placement")
        print("or search for 'Placement_Data_Full_Class.csv' online")
        exit(1)

# Fill missing salary values
df['salary'] = df['salary'].fillna(0)

# Identify categorical and numerical columns
categorical_features = df.select_dtypes(include=['object']).columns
if 'status' in categorical_features:
    categorical_features = categorical_features.drop('status')

numerical_features = df.select_dtypes(include=np.number).columns
numerical_features = numerical_features.drop(['sl_no', 'salary'])

# Create preprocessing pipeline
preprocessor = ColumnTransformer(
    transformers=[
        ('num', StandardScaler(), numerical_features),
        ('cat', OneHotEncoder(handle_unknown='ignore'), categorical_features)
    ],
    remainder='passthrough'
)

# Apply preprocessing
df_processed_array = preprocessor.fit_transform(df)

# Get feature names
numerical_feature_names = numerical_features.tolist()
onehot_feature_names = preprocessor.named_transformers_['cat'].get_feature_names_out(categorical_features).tolist()
passthrough_features = ['sl_no', 'salary', 'status']
original_columns = df.columns.tolist()
actual_passthrough_features = [col for col in original_columns if col in passthrough_features]
all_processed_columns = numerical_feature_names + onehot_feature_names + actual_passthrough_features

# Convert to DataFrame
df_processed = pd.DataFrame(df_processed_array, columns=all_processed_columns)

# Convert columns to appropriate data types
for col in numerical_feature_names + onehot_feature_names:
    df_processed[col] = pd.to_numeric(df_processed[col])

df_processed['sl_no'] = df_processed['sl_no'].astype(int)
df_processed['salary'] = df_processed['salary'].astype(float)

# Split data
X = df_processed.drop(['status', 'salary', 'sl_no'], axis=1)
y = df_processed['status']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Train model
model = LogisticRegression(random_state=42)
model.fit(X_train, y_train)

# Save the model and preprocessor
with open('placement_model.pkl', 'wb') as f:
    pickle.dump(model, f)

with open('preprocessor.pkl', 'wb') as f:
    pickle.dump(preprocessor, f)

# Save feature names
with open('feature_names.pkl', 'wb') as f:
    pickle.dump(X.columns.tolist(), f)

print("Model trained and saved successfully!")
print(f"Model Accuracy: {model.score(X_test, y_test):.4f}")
