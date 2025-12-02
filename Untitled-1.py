import kagglehub

# Download latest version
path = kagglehub.dataset_download("d3lhomi10/medical-cost-personal-dataset")

print("Path to dataset files:", path)


import os
import pandas as pd

# Assuming the CSV file is named 'insurance.csv' based on common Kaggle datasets
csv_file_path = os.path.join(path, 'insurance.csv')

# Load the CSV file into a pandas DataFrame
meddata = pd.read_csv(csv_file_path)


print(meddata.head())