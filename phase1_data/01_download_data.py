# 01_download_data.py
import os
import zipfile

# Step 1: Install kaggle CLI and place kaggle.json in ~/.kaggle/
# Get your API key from: https://www.kaggle.com/settings → API → Create New Token

def download_olist():
    print("Downloading Olist dataset...")
    os.system("kaggle datasets download -d olistbr/brazilian-ecommerce --unzip -p ./data/olist/")
    print("✓ Olist downloaded")

def download_adventureworks():
    # AdventureWorks CSV version (no SQL Server needed)
    print("Downloading AdventureWorks CSVs...")
    os.system("kaggle datasets download -d ukveteran/adventure-works --unzip -p ./data/adventureworks/")
    print("✓ AdventureWorks downloaded")

if __name__ == "__main__":
    os.makedirs("./data/olist", exist_ok=True)
    os.makedirs("./data/adventureworks", exist_ok=True)
    download_olist()
    download_adventureworks()