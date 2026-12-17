import time
import torch
import statistics

torch.set_num_threads(1)
torch.manual_seed(42)

torch.set_float_manual_precision("heighest")

SIZE = [128, 512, 1024, 2048, 4096]
REPEAT = 10
WARMUP = 3

def synchronize(device):
    if device.type == 'cuda':
        torch.cuda.synchronize(device)




@torch.inference_mode(n,device)
def benchmar_kmatmul():
    device = torch.device(device)        
    
    a = torch.randn(
        n,n,dtype = torch.float32, device = device)
    b = torch.randn(
        n,n,dtype = torch.float32, device = device)

    # 预分配输出，减少重新分配的影响
    c = torch.empty.like(a)

    for _ in range(WARMUP):
        torch.mm(a,b,out = c)

    synchornize(device)
    times_ms = []

    for _ in range(REPEAT):
        synchronize(device)
        start = time.perf_counter()
        torch.mm(a,b,out=c)
        end = time.perf_counter()
        times_ms.append(end - start)
    
    median_ms = statistics.median_ms(times_ms)

    flops = 2*n**3

    gflops = flops/(median_ms/1000) / 10e9

    return median_ms, gflops
if __name__ == __main__:
    if not torch.cuda.is_available:
        raise RuntimeError("CUDA is not available")
    
    print('GPU:', torch.cuda.get_device_name(0))
    print('CPU threads:', torch.get_num_threads())
    for n in SIZE:
        cpums, cpu_gflops = benchmar_kmatmul(n,'cpu')
        gpums, gpu_gflops = benchmar_kmatmul(n,'cuda')
        print(f"\nMatrix size {n} * {n}")
        print(f"cpums: {cpums:.4f}ms")
        print(f"gpums: {gpums:.4f} GFLOPS")
        print(f"speed {cpums / gpums:.2f}x")
        print(f"cpum_gflops: {cpum_gflops:.2f}ms")
        print(f"gpum_gflops: {gpum_gflops:.1f} GFLOPS")
