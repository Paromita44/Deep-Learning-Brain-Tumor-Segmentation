# Dataset

This project uses [BRISC 2025](https://www.kaggle.com/datasets/briscdataset/brisc2025). The images are not stored in this repository. The notebook downloads them automatically, or you can run:

```bash
python data/download.py
```

Folders used:

```
brisc2025/
  classification_task/   train and test images, one folder per class
  segmentation_task/     train and test images with tumor masks
```
