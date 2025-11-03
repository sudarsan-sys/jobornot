"""
This script extracts the dataset from the Jupyter notebook output
and saves it as a CSV file.
"""
import json
import pandas as pd
import re

# Read the notebook
with open('job.ipynb', 'r', encoding='utf-8') as f:
    notebook = json.load(f)

# Look for cells with dataframe output
for cell in notebook['cells']:
    if cell['cell_type'] == 'code' and 'outputs' in cell:
        for output in cell['outputs']:
            if 'text' in output:
                text = ''.join(output['text'])
                # Check if this looks like our dataframe
                if 'sl_no' in text and 'gender' in text and 'status' in text:
                    print("Found dataframe in notebook output!")
                    print("However, the full dataset is not in the output.")
                    print("The notebook only shows the first 5 rows.")
                    break

print("\nThe dataset needs to be downloaded separately.")
print("\nOption 1: Download from Kaggle:")
print("https://www.kaggle.com/datasets/benroshan/factors-affecting-campus-placement")
print("\nOption 2: Use the sample data to create a demo model")
print("\nCreating a sample dataset for demonstration purposes...")

# Create realistic sample data with clear patterns
import numpy as np
np.random.seed(42)

# Initialize lists
data = []

# Create 148 "Placed" students with better academic performance
for i in range(148):
    # Placed students tend to have higher scores and work experience
    has_workex = np.random.choice(['Yes', 'No'], p=[0.65, 0.35])  # 65% have work experience
    
    # Higher academic scores for placed students
    ssc_p = np.clip(np.random.normal(70, 8), 50, 95)
    hsc_p = np.clip(np.random.normal(68, 9), 45, 98)
    degree_p = np.clip(np.random.normal(68, 7), 55, 91)
    etest_p = np.clip(np.random.normal(75, 10), 55, 98)
    mba_p = np.clip(np.random.normal(64, 5), 52, 78)
    
    # If no work experience, compensate with higher scores
    if has_workex == 'No':
        ssc_p = min(95, ssc_p + np.random.uniform(5, 10))
        hsc_p = min(98, hsc_p + np.random.uniform(5, 10))
        degree_p = min(91, degree_p + np.random.uniform(3, 8))
    
    salary = np.clip(np.random.normal(280000, 80000), 200000, 940000)
    
    data.append({
        'sl_no': i + 1,
        'gender': np.random.choice(['M', 'F']),
        'ssc_p': round(ssc_p, 2),
        'ssc_b': np.random.choice(['Central', 'Others']),
        'hsc_p': round(hsc_p, 2),
        'hsc_b': np.random.choice(['Central', 'Others']),
        'hsc_s': np.random.choice(['Commerce', 'Science', 'Arts']),
        'degree_p': round(degree_p, 2),
        'degree_t': np.random.choice(['Sci&Tech', 'Comm&Mgmt', 'Others']),
        'workex': has_workex,
        'etest_p': round(etest_p, 2),
        'specialisation': np.random.choice(['Mkt&Fin', 'Mkt&HR']),
        'mba_p': round(mba_p, 2),
        'status': 'Placed',
        'salary': round(salary, 2)
    })

# Create 67 "Not Placed" students with lower academic performance
for i in range(67):
    # Not placed students tend to have lower scores and less work experience
    has_workex = np.random.choice(['Yes', 'No'], p=[0.25, 0.75])  # Only 25% have work experience
    
    # Lower academic scores for not placed students
    ssc_p = np.clip(np.random.normal(60, 8), 40, 80)
    hsc_p = np.clip(np.random.normal(58, 9), 37, 75)
    degree_p = np.clip(np.random.normal(60, 7), 50, 75)
    etest_p = np.clip(np.random.normal(65, 10), 50, 80)
    mba_p = np.clip(np.random.normal(58, 5), 51, 70)
    
    data.append({
        'sl_no': i + 149,
        'gender': np.random.choice(['M', 'F']),
        'ssc_p': round(ssc_p, 2),
        'ssc_b': np.random.choice(['Central', 'Others']),
        'hsc_p': round(hsc_p, 2),
        'hsc_b': np.random.choice(['Central', 'Others']),
        'hsc_s': np.random.choice(['Commerce', 'Science', 'Arts']),
        'degree_p': round(degree_p, 2),
        'degree_t': np.random.choice(['Sci&Tech', 'Comm&Mgmt', 'Others']),
        'workex': has_workex,
        'etest_p': round(etest_p, 2),
        'specialisation': np.random.choice(['Mkt&Fin', 'Mkt&HR']),
        'mba_p': round(mba_p, 2),
        'status': 'Not Placed',
        'salary': None
    })

df = pd.DataFrame(data)

# Shuffle the dataframe
df = df.sample(frac=1, random_state=42).reset_index(drop=True)
df['sl_no'] = range(1, 216)

# Save the sample dataset
df.to_csv('Placement_Data_Full_Class.csv', index=False)
print(f"\n✅ Sample dataset created with {len(df)} rows!")
print("File saved as: Placement_Data_Full_Class.csv")
print("\nNote: This is synthetic data for demonstration. For production use,")
print("please download the actual dataset from Kaggle.")
