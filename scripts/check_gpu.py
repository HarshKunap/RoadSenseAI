# Checks that PyTorch can use the NVIDIA GPU.
import torch

print("PyTorch version:", torch.__version__)
print("GPU available:", torch.cuda.is_available())

if torch.cuda.is_available():
    print("GPU name:", torch.cuda.get_device_name(0))

    # Make two 1000x1000 grids of random numbers on the GPU and multiply them.
    a = torch.rand(1000, 1000, device="cuda")
    b = torch.rand(1000, 1000, device="cuda")
    print("Result was calculated on:", (a @ b).device)
