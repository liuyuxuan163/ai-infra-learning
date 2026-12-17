import torch
import time
import statistics

x = torch.randn(4096, 4096)
y = torch.empty_like(x, device="cuda")

times = []

for i in range(13):
    torch.cuda.synchronize()

    start = time.perf_counter()

    y.copy_(x)

    torch.cuda.synchronize()

    end = time.perf_counter()

    if i >= 3:
        times.append(end - start)

seconds = statistics.median(times)

size_bytes = x.numel() * x.element_size()

print("Transfer size MiB:", size_bytes / 1024**2)
print("Median ms:", seconds * 1000)
print("Bandwidth GB/s:", size_bytes / seconds / 1e9)
