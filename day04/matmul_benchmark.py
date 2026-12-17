import time
import torch
import statistics

# 实验参数配置
torch.set_num_threads(1)
MATRIX_SIZE = 2048
WARMUP_ROUNDS = 3
TEST_ROUNDS = 10
DTYPE = torch.float32
DEVICE = "cpu"

# 预先创建输入张量，不计入计时
a = torch.randn(MATRIX_SIZE, MATRIX_SIZE, dtype=DTYPE, device=DEVICE)
b = torch.randn(MATRIX_SIZE, MATRIX_SIZE, dtype=DTYPE, device=DEVICE)

# Warm-up 
for _ in range(WARMUP_ROUNDS):
    _ = a @ b

# 正式测量
times_ms = []
for _ in range(TEST_ROUNDS):
    start = time.perf_counter()
    _ = a @ b
    end = time.perf_counter()
    times_ms.append((end - start) * 1000)

# 统计指标
min_ms = min(times_ms)
median_ms = statistics.median(times_ms)
max_ms = max(times_ms)

# 按指定格式输出
print(f"Device: {DEVICE}")
print(f"Dtype: {DTYPE}")
print(f"Threads: 1")
print(f"Matrix size: {MATRIX_SIZE} x {MATRIX_SIZE}")
print(f"Warmup: {WARMUP_ROUNDS}")
print(f"Repeats: {TEST_ROUNDS}")
print()
print(f"Min: {min_ms:.3f} ms")
print(f"Median: {median_ms:.3f} ms")
print(f"Max: {max_ms:.3f} ms")
