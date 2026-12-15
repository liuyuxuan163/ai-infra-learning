import torch
import torch.utils.benchmark as benchmark

torch.set_num_threads(1)

n = 1_000

x = torch.randn(n)
y = torch.randn(n)


def python_loop():
    result = torch.empty_like(x)

    for i in range(n):
        result[i] = x[i] + y[i]

    return result


def vectorized():
    return x + y


assert torch.allclose(
    python_loop(),
    vectorized()
)

for name, fn in [
    ("Python loop", python_loop),
    ("Vectorized", vectorized),
]:
    timer = benchmark.Timer(
        stmt="fn()",
        globals={"fn": fn},
        num_threads=1,
    )

    result = timer.blocked_autorange(
        min_run_time=0.5
    )

    print(name)
    print(result)