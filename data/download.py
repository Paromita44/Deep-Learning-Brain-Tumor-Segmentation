"""Downloads the BRISC 2025 dataset from Kaggle (about 250 MB) and prints where it is saved."""

import kagglehub

path = kagglehub.dataset_download("briscdataset/brisc2025")
print("Dataset saved in:", path)
