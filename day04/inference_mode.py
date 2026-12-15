import torch
import torch.nn  as nn
import torch.utils.benchmark as benchmark

torch.set_num_threads(1)

model = nn.Sequential(
    nn.Linear(512, 1024),
    nn.ReLU(),
    nn.Linear(1024, 512),
)

model.eval()

x = torch.randn(32, 512)

def normal_forward():
    return model(x)

@torch.no_grad()
def no_grad_forward():
    return model(x)

@torch.inference_mode()
def inference_forward():
    return model(x)

functions = [
    normal_forward,
    no_grad_forward,
    inference_forward,
]

for fn in functions:
    y = fn()

    print(
        fn.__name__,
        "requires_grad", y.requires_grad,
        "grad_fn", y.grad_fn,
    )

    timer = benchmark.Timer(
        stmt = "fn()",
        globals = {"fn": fn},
        num_threads = 1,
    )

    print(timer.blocked_autorange(min_run_time=0.5))