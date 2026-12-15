import torch

x = torch.arange(12, dtype=torch.float32)
x = x.reshape(3, 4)

print("Tensor:\n", x)
print("Shape:", x.shape)
print("Dimensions:", x.ndim)
print("Elements:", x.numel())
print("Dtype:", x.dtype)
print("Device:", x.device)
print("Stride:", x.stride())
print("Element size:", x.element_size())
print("Storage offset:", x.storage_offset())
print("Contiguous:", x.is_contiguous())
print("Data pointer:", x.data_ptr())