# Garbage Classification

## Project Overview

This Deep Learning project classifies garbage images into 12 classes with PyTorch. The notebook compares NN, CNN, and MobileNetV2 and fine-tunes MobileNetV2. The [dataset is available on Kaggle](https://www.kaggle.com/datasets/mostafaabla/garbage-classification). Review the source license before redistributing images.

## Dataset

- [Download the dataset from Google Drive](https://drive.google.com/drive/folders/1ZJdbuqToqH6Hdu16LDSunmS4hy8b4U8-?usp=sharing)
- [Original dataset on Kaggle](https://www.kaggle.com/datasets/mostafaabla/garbage-classification)

Extract the images so that `data/raw/` contains one folder per class, or set `GARBAGE_DATA_DIR` to the extracted dataset directory.

## Features

- Image validation and removal of exact duplicates and conflicting labels using MD5.
- Fixed stratified splitting, training-only augmentation, and class weights.
- Training and checkpoint selection using validation accuracy.
- Classification reports, macro F1, confusion matrices, and training curves.
- Single-image prediction using the fine-tuned model.

## Technologies Used

Python, PyTorch, TorchVision, NumPy, Pandas, Pillow, Matplotlib, Seaborn, scikit-learn, and JupyterLab.

## Project Structure

```text
garbage_classification_project.ipynb  # Code and recorded outputs
requirements.txt                     # Runtime dependencies
requirements-dev.txt                 # Smoke-check dependencies
tests/smoke_check.py                  # Synthetic-data smoke check
outputs/                             # Metrics and training histories
data/raw/                            # Local images, excluded from Git
```

## Installation Instructions

Use Python 3.13, as in the recorded run. From the project directory in PowerShell, run

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

For GPU support, select the PyTorch build appropriate for your NVIDIA driver from the [official PyTorch installation page](https://pytorch.org/get-started/locally/). The recorded run used CUDA 13.0. CPU execution is available automatically and may take considerably longer.

Download the Kaggle dataset and extract it so that `data/raw/` contains one directory per class. Alternatively, set the dataset directory before starting Jupyter.

```powershell
$env:GARBAGE_DATA_DIR = "C:\datasets\garbage_classification"
```

## How to Run

```powershell
python -m jupyterlab
```

Open `garbage_classification_project.ipynb`, select the virtual environment kernel, and run all cells. Model weights are saved locally under `outputs/` and excluded from Git. The first run needs internet access to download ImageNet weights.

To run a quick check with synthetic images and random weights, use

```powershell
python -m pip install -r requirements-dev.txt
python tests/smoke_check.py
```

## Team Contribution Guide

1. Create a branch with a descriptive name.
2. Update the notebook or documentation and run the smoke check.
3. Review notebook outputs for personal paths before committing.
4. Push your branch and open a pull request describing the change and check results.
5. Keep dataset images, weights, and environment files out of Git.
