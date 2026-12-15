import torch

dtypes = [
    torch.float32,
    torch.float16,
    torch.bfloat16,
    torch.int8,
    torch.int64,
]

for dtype in dtypes:
    x = torch.zeros((1024, 1024), dtype=dtype)

    memory_bytes = x.numel() * x.element_size()

    print(
        f"dtype={str(dtype):15s} "
        f"elements={x.numel()} "
        f"memory={memory_bytes / 1024**2:.2f} MiB"
    )

import torch

x = torch.arange(12).reshape(3, 4)

a = x
b = x.view(4, 3)
c = x.clone()
d = x.detach()
e = x.transpose(0, 1)
f = x[:, 1:]
g = x[[0, 2]]

for name, tensor in [
    ("x", x),
    ("a", a),
    ("b", b),
    ("c", c),
    ("d", d),
    ("e", e),
    ("f", f),
    ("g", g),
]:
    print(
        name,
        "storage:", tensor.untyped_storage().data_ptr(),
        "data:", tensor.data_ptr(),
        "offset:", tensor.storage_offset(),
    )

import torch

x = torch.tensor([[1], [2], [3]])

a = x.expand(3, 4)
b = x.repeat(1, 4)

print(a)
print(b)

print("a stride:", a.stride())
print("b stride:", b.stride())

print("x bytes:", x.untyped_storage().nbytes())
print("a bytes:", a.untyped_storage().nbytes())
print("b bytes:", b.untyped_storage().nbytes())