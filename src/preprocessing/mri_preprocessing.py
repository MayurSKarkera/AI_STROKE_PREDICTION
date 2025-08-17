def preprocess_mri(volume):
    import numpy as np
    return (volume - np.mean(volume)) / np.std(volume)
