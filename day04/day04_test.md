Q1
1. 相同： 都是多维数组，支持切片，向量化运算。
不同：PyTorch tensor 自带微分运算，tensor可以在GPU上加速运算。
2. torch.size([2,3,4]) 3 24
3. dtype=torch.float32，device=cpu element_size()=4
4. 一个元素占4字节，一共4*24=96字节
5. torch.empty()只分配内存，不初始化，是脏数据，直接参与运算结果不可预测。torch.zeros()把每个元素初始化为0

Q2
1. FP32 1 8 23
FP16 1 5 10
BF16 1 8 7
2. 因为BF16的指数位更多，能表示的数范围就更大
3. BF16的指数位更多，能表示的数范围就更大。对于FP16，大数值更容易越界溢出。
4. FP16 精度主要由尾数位决定，FP16有10位，BF16只有7位
5. 不一定，实际推理速度还与硬件支持差异有关，速度瓶颈也与内存带宽、内核调度等因素有关。

Q3
1. 28 7e9 * 4 / 1e9 = 28
2. 14
3. 7
4. 3.5
5. 不一定可以，还有KV Cache开销。

Q4
1. torch.zize([2,3,4]) (12,4,1)
2. 1*12+2*4+3=23
3. 1000+23*4=1092
4. (3,2) (4,1) 1*12+1=13
5. [[14,15],
    [18,19],
    [22,23]] y不连续，与x共享Storage

Q5
1. (4,3,2) (1,4,12)
2. (3,4,2) (4,1,12)
3. 对应x[0,1,3] 数值7
4. 对应x[1,2,3] 数值23
5. a、b都和x共享同一个底层 Storage,依靠stride来描述怎么从底层读取多维张量。

Q6
1. 不能，.view()要求张量在内存上是连续的，且不会复制
2. 可以，.reshape()会在必要的时候复制
3. 不共享
4. (4,3) (3,1) 连续
5. 共享，不需要，如果对已经连续的 c 再调用 c.contiguous()，直接返回原张量

Q7
1. a b d e
2. a b d e
3. [[0, 99,  2],
[ 3,  4,  5]]
[[99,2]
[4,5]]
4. 不同，相同，两者底层是同一个存储块，只是起始偏移不同。
5. clone()复制 detach()与原量共享内存，detach()脱离梯度追踪。
可以 x.clone().detach()

Q8
1. a (3.4) (1,0) b (3,4) (4,1)
2. 12 12
3. a 3*4=12 b 3*4*4=48
4. expand通过把某一维 stride 设置为 0 实现广播视图，逻辑上这一维度重复读取同一个存储位置。
5. 不安全，会报错。可以先转为连续拷贝，a.contiguous().add_(1)

Q9
1. 可以 (4,6,8)
2. 可以 (2,3,4)
3. 不可以 倒数第二维冲突，3与2
4. 可以 (8,16,32,64)
5. 不一定，像expand进行逻辑扩张就可执行加法。加法会得到一个新的张量，需要新的存储空间。

Q10
1. (8,128,3072)
2. 8*128*768*3072*2
3. x 8*128*768*4/1024/1024 w 768*3072*4/1024/1024 y8*128*3072*4/1024/1024
4. torch.mm()只针对二维矩阵乘法，torch.bmm()3D批量矩阵乘法， torch.matmul()通用矩阵乘法，高维支持广播。
5. (8, 12, 128, 128) 代表注意力分数矩阵

Q11
1.  1000：(7.24 / 0.00185 = 3914)
10000：(64.35 / 0.00272 = 23658)
100000：(686.35 / 0.01484 = 46250)
2. 都是O(n)
3. python解释器开销大；Python-C频繁边界切换；向量化底层可以多线程硬件加速。
4. 对比的是Python循环和向量化，没有对比C++循环。
5. 中位数可以降低噪声，单线程避免cpu并行资源不一样，控制实验变量。

Q12
1. 没有预热；只运行一次，结果噪声大；统计时间里还包含了张量生成的时间；没有统计中位数；
2. 第一次执行算子时，会触发内核编译，框架初始化等一次性开销，时间偏高，预热跑几次把这些一次性成本排除在实验之外。
3. 提前构造好输入张量；多次运行取中位数；固定cpu线程。
4. 不知道
5. 
import time
import torch
import stactitic

x = torch.randn(2048,2048)
y = torch.randn(2048,2048)
times = []

for _ in range(3):
    z = x @ y

repeats = 10

for _ in range(repeats):
    start = time.time()
    z = x @ y
    end = time.time()
    times.append(end - start)

med = statistics.median(times)
print(f"Median time: {med:.6f} s")

Q13
1. 8 24 
2. z = 2*x**3+4*x   x.grad 28
3. 标记这个张量需要计算梯度,保存反向传播需要计算的信息。
4. 用于反向传播求梯度更新参数；开销：存储中间结果、维护计算图，占用更多内存
5. 梯度会累计，28+28=56

Q14
1. a: True；b: True；c: False；d: False
2. a：开启；b、c、d：关闭
3. eval控制某些层的行为，比如dropout，但仍会记录计算图。而no_grad 关闭梯度记录
4. inference_mode除了不记录梯度，还不保存计算图的反向元数据，不跟踪张量版本；
5. model.eval() + inference_mode()，因为对不同的硬件加速收益可能不一样。

Q15
1. 寄存器、L1 Cache、L2 Cache、L3 Cache、RAM、SSD
2. Cache Hit缓存命中、Cache Miss缓存缺失、 Cache Line缓存与内存传输的最小块
3. 时间局部性现在访问的预算，将来也很有可能访问，例如循环中反复读取同一个变量；空间局部性在某处访问的元素，其临近的元素也很有可能访问到，例如遍历数组。
4. 64 / 4 = 16
5. 利用空间局部性，减少后续缓存缺失，降低慢速内存访问开销

Q16
1. 263.05 / 47.15 = 5.58
2. 元素数量4096*4096
内存占用4096*4096*4/1024/1024=64
3. 复杂度都是 O(N)；按列访问空间局部性差，cache miss 多
4. 按行间隔 4 B；按列间隔 4096*4=16384 B
5. 不必全部 contiguous；部分算子原生支持 stride；contiguous 会拷贝数据，增加开销

Q17
1. 1 200
2. f2传入的参数是引用传递，修改会作用到原始对象，而f1是值传递。
3. &引用能免去复制大数组的开销，const能防止修改，比较安全
4. size()是目前有多少个元素，capacity()是已分配内存最多能容纳多少个元素
5. 无效，重分配会释放旧的内存，旧指针指向已释放空间。

Q18
1. 
2. 
3. 
4. 
5. 
#include <iostream>
#include <vector>
#include <stdexcept>

float mean(const std::vector<float>& values) {
    if (values.empty()) {
        throw std::invalid_argument("vector is empty");
    }
    float sum = 0.0f;
    for (float v : values) {
        sum += v;
    }
    return sum / static_cast<float>(values.size());
}

float max_value(const std::vector<float>& values){
    if (values.empty()) {
        throw std::invalid_argument("vector is empty");
    }
    ans = -INFINITY;
    for (float v : values) {
        if (v > ans){
            ans = v;
        }
    }
    return ans;
}

int count_slow(const std::vector<float>& values, float threshold) {
    int cnt = 0;
    for (float v : values) {
        if (v > threshold) {
            cnt++;
        }
    }
    return cnt;
}

int main() {
    std::vector<float> latencies = {120.0f, 85.0f, 230.0f, 95.0f, 170.0f};
    const float threshold = 150.0f;

    try {
        float avg = mean(latencies);
        float max_lat = max_value(latencies);
        int slow_cnt = count_slow(latencies, threshold);

        std::cout << "mean: " << avg << "\n";
        std::cout << "max: " << max_lat << "\n";
        std::cout << "count_slow (>150): " << slow_cnt << "\n";
    } catch (const std::exception& e) {
        std::cerr << "Error: " << e.what() << std::endl;
        return 1;
    }
    return 0;
}
三个时间复杂度都是O（n），空间复杂度都是O（1）
Q19
1. [0,-2,-2,1,-4,-2,-3]
2. sumRange(0, 2) = prefix[3] - prefix[0] = 1 - 0 = 1
3. sumRange(2, 5) = prefix[6] - prefix[2] = -3 - (-2) = -1
4. class NumArray:

    def __init__(self, nums: list[int]):
        self.array = [0] * (len(nums) + 1)
        for i, num in enumerate(nums):
            self.array[i + 1] = num + self.array[i]

    def sumRange(self, left: int, right: int) -> int:
        return self.array[right + 1] - self.array[left]
5. 预处理 O(N)，查询 O(1)，空间 O(N)；频繁修改时该方案低效

Q20
1. 有负数时窗口和不单调，双指针无法收敛
2. prefix[r+1] - prefix[l] = k
3. 同一前缀和可对应多个起点；{0:1} 匹配从 0 开始的子数组。
4. class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        prefix = {0:1}
        prefix_num = 0
        ans = 0
        for num in nums:
            prefix_num += num
            if prefix_num - k in prefix:
                ans += prefix[prefix_num - k]
            prefix[prefix_num] = prefix.get(prefix_num, 0 ) + 1
        return ans
        预期结果7
5. 时间 O(N)，空间最坏 O(N) 先查后更新防止用当前前缀和自匹配