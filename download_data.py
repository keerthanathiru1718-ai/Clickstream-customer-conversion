"""
Download Clickstream Data from UCI ML Repository
"""
import os
import pandas as pd

try:
    from ucimlrepo import fetch_ucirepo
    
    print("Fetching clickstream data from UCI ML Repository...")
    # Fetch dataset
    clickstream_data_for_online_shopping = fetch_ucirepo(id=553)
    
    # Data (as pandas dataframes)
    X = clickstream_data_for_online_shopping.data.features
    y = clickstream_data_for_online_shopping.data.targets
    
    # Combine features and target
    data = pd.concat([X, y], axis=1)
    
    # Create Datasets directory if it doesn't exist
    os.makedirs('Datasets', exist_ok=True)
    
    # Save to CSV
    output_file = 'Datasets/clickstream_data.csv'
    data.to_csv(output_file, index=False)
    
    print(f"\n✓ Dataset downloaded successfully!")
    print(f"✓ Saved to: {output_file}")
    print(f"\nDataset Info:")
    print(f"- Shape: {data.shape}")
    print(f"- Columns: {list(data.columns)}")
    print(f"\nFirst few rows:")
    print(data.head())
    
    # Metadata
    print("\n" + "="*60)
    print("Dataset Metadata:")
    print("="*60)
    print(clickstream_data_for_online_shopping.metadata)
    
    # Variable information
    print("\n" + "="*60)
    print("Variable Information:")
    print("="*60)
    print(clickstream_data_for_online_shopping.variables)
    
except ImportError:
    print("ERROR: ucimlrepo package not installed.")
    print("Please install it using: pip install ucimlrepo")
except Exception as e:
    print(f"ERROR: {e}")
    print("\nTrying alternative download method...")
    
    # Alternative: Download directly from URL
    import urllib.request
    import zipfile
    
    url = "https://archive.ics.uci.edu/static/public/553/clickstream+data+for+online+shopping.zip"
    zip_file = "Datasets/clickstream_data.zip"
    
    os.makedirs('Datasets', exist_ok=True)
    
    print(f"Downloading from {url}...")
    urllib.request.urlretrieve(url, zip_file)
    
    print("Extracting files...")
    with zipfile.ZipFile(zip_file, 'r') as zip_ref:
        zip_ref.extractall('Datasets/')
    
    print(f"✓ Dataset downloaded and extracted to Datasets/")
    
    # List extracted files
    print("\nExtracted files:")
    for file in os.listdir('Datasets/'):
        print(f"  - {file}")
