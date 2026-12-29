# Brain Tumor Segmentation and Classification

A deep learning project that finds the tumor in a brain MRI scan and identifies its type: **glioma**, **meningioma** or **pituitary**. It uses U-Net models with a pretrained ResNet-34 encoder, built in PyTorch.

*Completed in 2025 as a university project. Uploaded to GitHub in December 2026.*

![Example prediction on a test image](figures/example_prediction.png)

## Results

Measured on 860 test images that were not used in training.

**Classification (Base U-Net): 97.4% accuracy**

| Tumor type | Precision | Recall | F1 | Images |
|---|---|---|---|---|
| Meningioma | 0.97 | 0.96 | 0.96 | 306 |
| Pituitary | 0.99 | 0.99 | 0.99 | 300 |
| Glioma | 0.96 | 0.97 | 0.97 | 254 |

![Confusion matrix](figures/confusion_matrix.png)

**Segmentation**

| Model | Training | IoU | Dice |
|---|---|---|---|
| Base U-Net | Segmentation and classification together | 0.767 | 0.860 |
| Attention U-Net | Segmentation only | **0.786** | **0.874** |

![Segmentation results](figures/segmentation_results.png)

## Dataset

[BRISC 2025](https://www.kaggle.com/datasets/briscdataset/brisc2025) on Kaggle. This project uses the images that have a tumor mask: 3,933 for training and 860 for testing.

![Sample images and masks](figures/dataset_samples.png)

## Method

1. Pair each MRI image with its tumor mask and class label
2. Resize to 256 × 256 and normalize with ImageNet statistics
3. Train the **Base U-Net** on both tasks, with Dice loss for the mask and cross-entropy for the tumor type
4. Train the **Attention U-Net**, which adds scSE attention blocks to the decoder, on segmentation only
5. Compare both models on the test set

Both models were trained for 10 epochs with Adam (learning rate 1e-4) and a batch size of 16.

## Repository

```
notebooks/
  brain_tumor_segmentation_classification.ipynb    Full pipeline with results
data/
  README.md                                        Dataset details
  download.py                                      Downloads the dataset
figures/                                           Images used in this README
requirements.txt
```

## How to run

Open the notebook in Google Colab, choose a T4 GPU and run all cells. The dataset downloads automatically.

To run it on your own computer with an NVIDIA GPU:

```bash
pip install -r requirements.txt
jupyter notebook notebooks/brain_tumor_segmentation_classification.ipynb
```

## Limitations

- The models only saw scans that contain a tumor, so they cannot tell whether a scan is healthy.
- The two models differ in both attention and training setup, so the gain cannot be credited to attention alone.
- Each model was trained once, without a separate validation set.
- This is a student project and is not for medical use.

## Author

[Paromita Paul Katha](https://github.com/Paromita44), Department of Computer Science and Engineering, BRAC University

## Dataset citation

Fateh et al., "BRISC: Annotated Dataset for Brain Tumor Segmentation and Classification", *Scientific Data*. [https://doi.org/10.1038/s41597-026-06753-y](https://doi.org/10.1038/s41597-026-06753-y). Sample images in this repository come from this dataset.
