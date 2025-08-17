import nibabel as nib
import numpy as np
from src.preprocessing.mri_preprocessing import preprocess_mri

image = nib.load('data/mri/sample_brain.nii')
data = image.get_fdata()
processed