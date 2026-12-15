import torch

x = torch.arange(12).reshape(3, 4)
y = x.transpose(0, 1)

print("x:\n", x)
print("y:\n", y)

print("x shape:", x.shape)
print("y shape:", y.shape)

print("x stride:", x.stride())
print("y stride:", y.stride())

print("x contiguous:", x.is_contiguous())
print("y contiguous:", y.is_contiguous())

print("x storage:", x.untyped_storage().data_ptr())
print("y storage:", y.untyped_storage().data_ptr())

try:
    z = y.view(-1)
    print(z)
except RuntimeError as e:
    print("View failed:", e)

z = y.reshape(-1)

w = y.contiguous()

print("z:", z)
print("w stride:", w.stride())

print("y storage:", y.untyped_storage().data_ptr())
print("z storage:", z.untyped_storage().data_ptr())
print("w storage:", w.untyped_storage().data_ptr())