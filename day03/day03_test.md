Q1
1.镜像是一个可读模板，包含代码、配置、环境、依赖等。
2.容器时运行起来的镜像的实例，镜像是静态的，而容器是动态的，可3.以在镜像的基础上扩展。
4.镜像是只读的。多个容器共享底层镜像，但拥有独立的可写层。
虚拟器拥有独立的系统内核，而容器没有。
5.因为容器不需要完整的内核，只包含必备的应用和依赖库，体积小。
Q2
1.容器可写层
2.还在，可写层跟着容器保存。
3.看不到
4.不在了，没有挂载数据卷的情况下，删除容器会删除其可写层
5.不会
Q3
1.test-a 
2.test-b test-c
3.-d 只是后台运行，echo hello执行完成后主进程立即退出，容器跟着退出
4.C中的主进程是bash，执行完成后，就会退出
5.容器的生命状态由主进程来决定
Q4
1.docker images
2.docker run -it --name ubuntu-lab ubuntu:24.04 bash
3.docker ps -a
4.docker exec -it ubuntu-lab bash
5.docker stop ubuntu-lab && docker rm ubuntu-lab
Q5
1.0
2.1,c2 状态Exited
3.1
4.--rm，会在进程结束后自动删除容器
5.docker start c2
Q6
1.0 正常执行退出，1 一般性运行错误
2.137=128+9，代表主进程收到了SIGKILL，被强制终止。
3.不能，触发137的原因有很多，docker stop 超时后强制杀死进程、手动执行 kill -9、宿主机 OOM killer 因内存不足杀掉进程
4.docker inspect --format '{{.State.ExitCode}}' exit-error
5.docker stop是停止容器运行， docker rm是删除容器
Q7
1.FROM指定基础镜像，WORKDIR设定镜像内的工作目录。后续的相对路径，以该目录为基础。
2.ENV两个生效场景，镜像构建阶段的RUN等构建命令可以读取。容器启动阶段，容器内的进程应用，可以通过系统环境变量来读取。
3.不是，ECPOSE是声明性的文档指令，说明容器内服务计划监听8000端口，不会自动配置端口映射。必须在docker run的时候-p做端口映射，4.宿主机才能访问容器的8000端口。
5.CMD在容器启动阶段执行，-u是无缓冲输出
Q8
1.完整Dockerfile
FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip instrall -r --no-cache-dir requirements.txt
COPY app.py .
ENV MODEL_NAME=Qwen
EXPOSE 9000
CMD ["python","-u","app.py"]

2  .dockerignore
.venv/
__python__/
.env
.git/
*.pyc
*.log
*.pid
*.pem
id_ed25519

3 docker build -t inference-api:v1

Q9
1.不需要重新执行，会复用构架缓存。Docker采用分层机制，每条Dockerfile对应一层镜像。缓存命中条件是，指令本身没有改变，且该层的输入（文件内容、上层镜像）没有变化。第二次构建时，requirements.txt内容没有改动，COPY requirements.txt层缓存命中。
2.COPY requirements.txt层的输入文件发生变化，缓存失效，后续的RUN pip install -r requirements.txt层也会重新执行。
3.如果是COPY再装依赖，那么任何代码文件的修改，都会导致COPY ..这一层的缓存失败。后面的pip install 步骤就要重新执行，拖慢构建速度。
4.不完全独立，相同内容的镜像层只会在宿主机上存储一份，v1、v2的基础层完全一致，会共享。只有COPY server.py，及之后的层是独立的。
5.不会。
Q10
1.8080：宿主机端口，8000：容器内部端口，python服务实际监听的端口
2.curl http://127.0.0.1:8080/health
3.docker run -d \
    --name model-b \
    -p 127.0.0.1:8081:8000 \
    -e MODEL_NAME=Model-A \
    mock-inference:v1
4.每个容器具有独立的Network Namespace，有独立的网络栈和端口监听
表.
5.不能，127.0.0.1 是容器自身的回环地址，只能接收容器内部进程发起的请求。
Q11
1.Model-A
2.mock-llm
3.Host-Model
4.不会，容器的环境变量在启动时就确定并传递给主进程。
5.无法直接修改运行容器中已经生效的环境变量，可以停止并删除容器A，重新创建时显式指定环境变量。
Q12
1.位于容器内的/data/model.txt 挂载规则将宿主机目录映射到容器的/data路径，对应文件直接落在该目录下
2.不能执行，挂载时指定了：ro只读，容器对/data目录只有读权限，写入操作会被系统拒绝
3.依然存在，Bind Mount直接映射宿主机真实目录，容器删除不会影响宿主机本地文件；且只读挂载本身也不会修改文件。
4.docker -rm -v inference-data:/data ubuntu:24.04 cat /data/result.txt
5.Bind Mount 将宿主机用户指定的目录/文件直接映射到容器，路径可控，适合主机与容器共享文件，开发调试。
Named Volume 由Docker统一管理存储，声明周期独立于容器。用户无需关心底层存放路径，适合容器数据持久化、多容器共享数据。
在部署大模型时，如果宿主机已经下载了模型权重，我会优先使用Bind Mount，因为可直接挂载路径使用，而且路径清晰，方便管理。
Q13
1.都在运行
2.容器的运行状态和业务的健康状态是两个独立维度。Up代表主进程还存活。unhealehy代表健康检查失败。
3.不一定，starting是容器启动阶段健康检查的正常过渡状态。在配置的启动等待期内,即使失败也不会判定为unhealehy，专门用于给服务预留初始化、加载模型的时间。
4.docker inspect --format '{{json.State.Health}}' model-b
默认不会自动重启。
5.不能证明模型推理功能一切正常。/health返回200仅代表HTTP接口可达，进程存活。健康检查不是完整的业务功能验证。
Q14
1.100 + 80 + 120 + 60 + 140 = 500
2.服务端处理时间总和：200 + 400 + 300 + 200 + 400 = 1500 ms
平均延迟 = 总处理时间 ÷ 请求数 = 1500 ÷ 5 = 300 ms
3.请求吞吐量 = 总请求数 ÷ 客户端总耗时 = 5 ÷ 1.6 = 3.125 requests/s
4.Token 吞吐量 = 总 Token 数 ÷ 客户端总耗时 = 500 ÷ 1.6 = 312.5 tokens/s
5.客户端总耗时是端到端的完整耗时，出了纯服务端的处理时间，还包括额外的开销，比如网络传输延迟，连接与协议开销，系统调度开销，客户端自身开销。
模拟服务结果无真实计算负载，是人为伪造的延迟，没有真实的矩阵运算、显存读写、KV cache管理等真实大模型计算开销；延迟特征不符，真实大模型是逐token生成，存在首token延迟高，后续token稳定生成的特征。
Q15
A
宿主机的8000端口号已经被占用，
查看是否有其他容器占用该端口 docker ps | grep 8000
查看宿主机层面的端口占用进程 ss-tlnp | grep 8000
停止并删除该容器，重新创建时使用另一个宿主机映射端口号
B
退出码1表示通用运行错误，排查命令

docker logs mock-server 查看标准输出日志，定位报错信息。
docker inspect mock-server | grep -E '(ExitCode|Cmd|Args)' 查看容器启动配置与退出详情
定位到具体错误后对应修复，例如安装缺失的依赖，补全缺失的文件、修复代码逻辑等。
C
可能启动容器时未添加-p端口映射参数，容器的8000端口仅在自身网络命名空间可见。
docker port mock-server 确认无端口映射
停止并删除当前容器，重新启动时添加端口映射参数
D
容器内的HTTP 服务仅监听了容器自身的回环地址 127.0.0.1:8000，
docker exec -it mock-server    ss-tlnp,进去容器内部查看端口监听地址
修改服务代码，将监听地址改为0.0.0.0
Q16
1.docker run --name llm-server -d -p 127.0.0.1:9000:8000 -e MODEL_NAME=Qwen -v /root/models:/models:ro --cpus="2" --memory="4g" mock-inference:v1
2.docker logs llm-server docker logs -f llm-server
docker stats llm-server
3.curl http://127.0.0.1:9000/health
4.ssh -L 8080:127.0.0.1:9000 ai-gpu
改为 ssh -N -L 127.0.0.1:8080:127.0.0.1:9000 ai-gpu
-N 不执行远程命令，仅建立转发连接
在本地的另一终端执行
curl http://127.0.0.1:8080/health
近到远排查，按照本地 ssh隧道 远程宿主机 容器 容器内服务的顺序
推荐使用下面的排查流程：
排查层级	验证命令
本地请求	curl -v http://127.0.0.1:8080/health
SSH 连接	ssh -v ai-gpu
SSH 转发	使用 ssh -v -N -L ... 查看日志
远程宿主机	curl http://127.0.0.1:9000/health
容器状态	docker ps -a
容器端口映射	docker port llm-server
服务日志	docker logs llm-server
容器内部服务	docker exec 后使用 Python 访问接口
Q17
1.是PID Namespace实现的隔离效果
2.一定不相同，容器内的PID是其所属PID命名空间的局部编号，宿主机看到的是系统全局的PID编号，两者是独立的编号体系。
3.PID Namespace隔离进程 ID，Network Namespace隔离网络栈，Mount Namespace隔离文件系统挂载视图。
4.UTS Namespace 用于隔离主机名和域名，每个容器可以有独立的主机名。
5.容器没有独立的 Linux 内核，所有容器共享宿主机的同一个 Linux 内核。Namespace 隔离不代表绝对安全。内核层面的漏洞可以突破隔离，影响宿主机和所有的容器。如果容器被授予特权，--privileged,可以直接访问宿主机设备，突破隔离。
Q18
1.容器最多可以使用0.5个cpu核心的计算能力。
2.不是，--cpus是时间片配额限制，容器进程可以在不同的CPU核心上运行，只是在所有核心上运行时间加起来不超过0.5核的算力。
3.会触发Linux内核的OOM Killer，终止容器的进程以回收内存。
4.docker stats limited-server 
5.Namespace解决能看到什么，做视图隔离，Cgroups解决能用多少，做资源管控。
Q19
1.200 400.0 0.0
2.因为没有使用引用，只更新了形参
3.不存在，因为second是double类型
4.防止除0
5.double average_latency_ms(double latency, int num){
    if num <= 0:
        return 0.0
    return latency/num
}
double average_latency_ms(double seconds, int requests) {
    if (requests <= 0 || seconds < 0) {
        return 0.0;
    }

    return seconds * 1000.0 / requests;
}
Q20
1.2 
2.因为有可能是重复的是左指针这个字符 
3.因为字符上一次出现的位置，可能并不在当前的滑动窗口范围内
4.
class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        if not sums:
            return 0
        l, r = 0, 0
        tmp = 0
        total = 0
        ans = len(nums)
        while r <= len(nums):
            if total >= target:
                if l == r:
                    return 1
                if tmp < ans:
                    ans = tmp
                total -= nums[l]
                tmp -= 1
                l += 1    
            else:
                if r == len(nums):
                    break
                total += nums[r]
                tmp += 1
                r += 1
        return 0 if tmp == len(nums) else ans
5.时间O（n）空间O（1），最坏的情况也就是遍历两次，复杂度为2n，有负数依然可靠。
class Solution:
    def minSubArrayLen(
        self, target: int, nums: list[int]
    ) -> int:

        left = 0
        total = 0
        ans = float("inf")

        for right in range(len(nums)):
            total += nums[right]

            while total >= target:
                ans = min(ans, right - left + 1)

                total -= nums[left]
                left += 1

        return 0 if ans == float("inf") else ans