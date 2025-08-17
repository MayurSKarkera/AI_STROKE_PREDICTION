import torch.nn as nn

class CNNSimple3D(nn.Module):
    def __init__(self):
        super().__init__()
        self.layer = nn.Conv3d(1, 8, 3)

    def forward(self, x):
        return self.layer(x)
