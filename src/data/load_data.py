import kagglehub
from kagglehub import KaggleDatasetAdapter
import os
import pandas as pd

# Create data directory if it doesn't exist
os.makedirs('data/raw', exist_ok=True)

def download_and_save(filename):
    print(f"Downloading and loading {filename}...")
    try:
        df = kagglehub.dataset_load(
            KaggleDatasetAdapter.PANDAS,
            "marlesson/meli-data-challenge-2020",
            filename,
        )
        
        # Define output path (saving as CSV for easier preview/usage)
        output_name = filename.replace('.jl', '.csv')
        output_path = os.path.join('data/raw', output_name)
        
        print(f"Saving to {output_path}...")
        df.to_csv(output_path, index=False)
        print(f"Successfully saved {output_name} ({len(df)} records).")
        return df
    except Exception as e:
        print(f"Error processing {filename}: {e}")
        return None

# List of datasets to download
files_to_download = [
    "train_dataset.jl",
    "item_data.jl",
    "test_dataset.jl"
]

# Process all files
datasets = {}
for file in files_to_download:
    df = download_and_save(file)
    if df is not None:
        datasets[file] = df

print("\nAll downloads completed!")
for name, df in datasets.items():
    print(f"\n--- Sample from {name} ---")
    print(df.head())
