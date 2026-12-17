import torch

torch.set_float32_matmul_precision("highest")

a = torch.randn(512, 512, device="cuda")
b = torch.randn(512, 512, device="cuda")

ref = a @ b

for dtype in [torch.float16, torch.bfloat16]:
    if (
        dtype == torch.bfloat16
        and not torch.cuda.is_bf16_supported()
    ):
        continue

    result = (a.to(dtype) @ b.to(dtype)).float()

    abs_error = (result - ref).abs()

    print("Dtype:", dtype)
    print("Mean absolute error:", abs_error.mean().item())
    print("Max absolute error:", abs_error.max().item())
