import time
import statistics
import torch

torch.set_num_threads(1)
torch.manual_seed(42)

# 尽量避免 FP32 对比中使用 TF32 降低计算精度
torch.set_float32_matmul_precision("highest")

SIZES = [128, 512, 1024, 2048, 4096]
WARMUP = 3
REPEATS = 10


def synchronize(device):
    if device.type == "cuda":
        torch.cuda.synchronize(device)


@torch.inference_mode()
def benchmark_matmul(n, device):
    device = torch.device(device)

    a = torch.randn(
        n, n,
        dtype=torch.float32,
        device=device
    )

    b = torch.randn(
        n, n,
        dtype=torch.float32,
        device=device
    )

    # 预分配输出，减少重复分配的影响
    c = torch.empty_like(a)

    # Warm-up
    for _ in range(WARMUP):
        torch.mm(a, b, out=c)

    synchronize(device)

    times_ms = []

    for _ in range(REPEATS):
        synchronize(device)

        start = time.perf_counter()

        torch.mm(a, b, out=c)

        synchronize(device)

        end = time.perf_counter()

        times_ms.append(
            (end - start) * 1000
        )

    median_ms = statistics.median(times_ms)

    flops = 2 * n ** 3

    gflops = (
        flops / (median_ms / 1000) / 1e9
    )

    return median_ms, gflops


if __name__ == "__main__":
    if not torch.cuda.is_available():
        raise RuntimeError("CUDA is unavailable")

    print("GPU:", torch.cuda.get_device_name(0))
    print("CPU threads:", torch.get_num_threads())

    for n in SIZES:
        cpu_ms, cpu_gflops = benchmark_matmul(
            n, "cpu"
        )

        gpu_ms, gpu_gflops = benchmark_matmul(
            n, "cuda"
        )

        print(f"\nMatrix size: {n} x {n}")
        print(f"CPU: {cpu_ms:.4f} ms")
        print(f"GPU: {gpu_ms:.4f} ms")
        print(f"Speedup: {cpu_ms / gpu_ms:.2f}x")
        print(f"CPU: {cpu_gflops:.2f} GFLOPS")
        print(f"GPU: {gpu_gflops:.1f} GFLOPS")
