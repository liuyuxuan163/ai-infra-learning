import torch

print("PyTorch:", torch.__version__)
print("CUDA available:", torch.cuda.is_available())
print("PyTorch CUDA:", torch.version.cuda)

if torch.cuda.is_available():
    print("GPU count:", torch.cuda.device_count())
    print("GPU name:", torch.cuda.get_device_name(0))
    print("BF16 support:", torch.cuda.is_bf16_supported())

    props = torch.cuda.get_device_properties(0)

    print("SM count:", props.multi_processor_count)
    print("VRAM GiB:", props.total_memory / 1024**3)
    print("Compute capability:",
          torch.cuda.get_device_capability(0))

    x = torch.randn(1024, 1024, device="cuda")
    y = x @ x

    torch.cuda.synchronize()

    print("Result shape:", y.shape)
    print("Result device:", y.device)
