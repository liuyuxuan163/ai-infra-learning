
import time
import statistics
import torch

torch.set_float32_matmul_precision("highest")

N = 4096
REPEATS = 20

a = torch.randn(N, N, device="cuda")
b = torch.randn(N, N, device="cuda")
c = torch.empty_like(a)

for _ in range(5):
    torch.mm(a, b, out=c)

torch.cuda.synchronize()


def method_a():
    torch.cuda.synchronize()

    start = time.perf_counter()
    torch.mm(a, b, out=c)
    end = time.perf_counter()

    # 清理未完成任务，但不计入时间
    torch.cuda.synchronize()

    return (end - start) * 1000


def method_b():
    torch.cuda.synchronize()

    start = time.perf_counter()
    torch.mm(a, b, out=c)
    torch.cuda.synchronize()
    end = time.perf_counter()

    return (end - start) * 1000


start_event = torch.cuda.Event(
    enable_timing=True
)

end_event = torch.cuda.Event(
    enable_timing=True
)


def method_c():
    torch.cuda.synchronize()

    start_event.record()

    torch.mm(a, b, out=c)

    end_event.record()

    end_event.synchronize()

    return start_event.elapsed_time(end_event)


# 初始化 CUDA Event，避免首次使用开销
method_c()

for name, fn in [
    ("CPU timer without end sync", method_a),
    ("CPU timer with sync", method_b),
    ("CUDA Event", method_c)
]:
    times = [fn() for _ in range(REPEATS)]

    print(
        f"{name}: "
        f"{statistics.median(times):.4f} ms"
    )

