
import torch
import statistics

N = 4096
WARMUP = 5
REPEATS = 20

torch.manual_seed(42)
torch.set_float32_matmul_precision("highest")


@torch.inference_mode()
def benchmark_dtype(dtype):
    a = torch.randn(
        N, N, device="cuda", dtype=dtype
    )

    b = torch.randn(
        N, N, device="cuda", dtype=dtype
    )

    c = torch.empty_like(a)

    for _ in range(WARMUP):
        torch.mm(a, b, out=c)

    torch.cuda.synchronize()

    start = torch.cuda.Event(enable_timing=True)
    end = torch.cuda.Event(enable_timing=True)

    times = []

    for _ in range(REPEATS):
        start.record()

        torch.mm(a, b, out=c)

        end.record()
        end.synchronize()

        times.append(start.elapsed_time(end))

    median_ms = statistics.median(times)

    tflops = (
        2 * N ** 3
        / (median_ms / 1000)
        / 1e12
    )

    memory_mib = sum(
        t.numel() * t.element_size()
        for t in [a, b, c]
    ) / 1024 ** 2

    print(
        f"{dtype}: "
        f"{median_ms:.4f} ms, "
        f"{tflops:.2f} TFLOPS, "
        f"{memory_mib:.2f} MiB"
    )


if __name__ == "__main__":
    print("GPU:", torch.cuda.get_device_name(0))

    benchmark_dtype(torch.float32)
    benchmark_dtype(torch.float16)

    if torch.cuda.is_bf16_supported():
        benchmark_dtype(torch.bfloat16)
    else:
        print("BF16 is not supported")

