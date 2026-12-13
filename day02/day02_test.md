Q1
1.600 644 755
2.私钥不能泄露，只能所有者自己可读写
3.chmod 700 start.sh
4.把权限直接暴漏给其他人，不安全

Q2
第一次什么都不输出，第二次是Qwen
不可以，环境变量是进程隔离的，只在当前终端存活期有效
可以写进配置文件

Q3
1.PATH是环境变量，Shell根据PAYTH给出的路径，一层一层扫描，直到找到可执行程序
2.激活虚拟环境会修改环境变量，把虚拟环境的PATH写进去，
3.会把PATH改回去
4.可以，只要写上虚拟环境的完整路径/home/guoguo/ai-infra/.venv/bin/python -u xx.py

Q4
1.私钥提供一个签名，公钥用来验证签名
2.服务器保存了公钥，连接时用客户端用私钥对服务器的挑战签名，后者用公钥来验证签名
3.不需要而且不应该泄露
4.应当销毁，重新创建

Q5
1.ssh -p 23456 root@gpu.example.com
2.Host ai-gpu
    Host: gpu.example.com
    User: root
    Port: 23456
3.scp ~/ai-infra/day02/check_env.sh ai-gpu:/root/
4.在本地，scp ai-gpu:/root/server.log ./

Q6
1.连接超时，可能是网络问题，
先检查有没有写错，再检查网络
2.没有程序在监听，可能是服务没有启动
检查服务有没有开启
3.公钥认证被拒绝
检查配置文件

Q7
$1 脚本第一个位置参数
$? 获取上一条命令退出码
$! 获取最近后台运行的PID
$$ 获取进程本身的PID
$(command) 获取命令输出
echo $!sleep 100 & 的PID
echo $? sleep 100 &的推出码
echo $$ 脚本本身的PID

Q8
1.检查 设备上有没有 GPU
2.是一个输出黑洞
3.看command -v nvidia-smi > /dev/null 2>&1的退出码，如果找到了GPU，则退出码为0，条件成立
4.GPU tool not found
Check finished
5.说明不是正常退出

Q9
1.A程序停止，B、C继续
2.nohup 让进程忽略SIGHUP信号，进程脱离终端后无法再交互，tmux 可以随时离开、重新进入会话
3.先ctrl+B，松手再 D
4.tmux -l显示会话
tmux -attach XXX 重新进去
5.不能

Q10
1 cat server.pid 会报错，找不到文件，后续 kill 会出错。
先加一个对 server.pid文件的检查
2 kill -TERM 会报错（进程不存在），但脚本依然继续执行 rm server.pid
加一个对PID为$PID的进程存在性检查
3 误杀其他进程，
加一个对实际运行进程的校验，防止 PID 复用误杀
4 脚本依旧继续执行 rm server.pid，删掉 pid 文件

5 后续的启动逻辑可能会混乱
循环等待进程消失，确认进程退出后再删除 pid 文件

kill -0 "$PID"检查进程是否存在，不能证明该进程一定是你的模拟服务
我的stop_server.sh代码：
#!/usr/bin/env bash

PID_FILE="./server.pid"

if [ ! -f "$PID_FILE" ]; then
    echo "Stop failed: server.pid not found, service may not be running."
    exit 1
fi

PID=$(cat "$PID_FILE")

if ! kill -0 "$PID" 2>/dev/null; then
    echo "Process $PID does not exist. Removing stale PID file."
    rm -f "$PID_FILE" 
    exit 0
fi

if ! ps -p "$PID" -o args= | grep -q "mock_server.py"; then
    echo "Safety check failed: PID $PID is not the mock server, skip killing."
    exit 1
fi

kill "$PID"
echo "Stop signal sent to PID $PID, waiting for exit..."

for i in {1..10}; do
    if ! kill -0 "$PID" 2>/dev/null; then
    echo "Process exited. Removing PID file."
    rm -f "$PID_FILE"
    exit 0
    fi
    sleep 0.5
done

echo "Warning: The precess did not exit within the timeout."
Q11
IP地址和端口号
ip地址用来确定要通信的是哪个机器，端口号来确定是哪个服务
HTTP更高层，使用了下层的TCP协议
两个服务使用不同的端口号来区分
不知道
Q12
比较维度	TCP	UDP
是否需要建立连接	是	否
是否保证可靠传输	是	否
是否保证数据顺序	是	否
传输开销	大	小
常见应用场景	HTTP、SSH、文件传输	实时音视频、DNS
Q13
SYN SYN+ACK ACK
使服务端知道客户端可以发送
如果只有前两次，只是确认了客户端可以发送，服务端可以接收，服务端可以发送，少了第三次，服务端不能确认客户端能不能接收

Q14
访问方式	方式 A	方式 B
服务器自身访问 127.0.0.1:8000	可行	可行
服务器自身访问 192.168.1.100:8000	不可行	可行
其他局域网电脑访问 192.168.1.100:8000	不可行	可行
loclhost是域名，默认解析到127.0.0.1（IPV4）::1(IPV6)
绑定本机所有可用的IPV4网卡地址，外部网络发到本机任意网卡上该端口的请求都能被接收。
0.0.0.0再客户端侧的含义是 本机所有地址，不是指向远端机器。客户端发起连接时，需要明确填写目标服务器的真实IP。
Q15
客户端域名解析，把域名翻译成IP地址，
客户端对目标Ip和端口HTTPS默认443发起TCP三次握手，
再TCP连接基础上完成TLS加密，然后客户端通过TCP发送HTTP请求,
服务端接收，发送HTTP相映
客户端解析响应，拿到内容，curl输出结果。
Q16
请解释每个结果是如何计算出来的，这个程序很简单，没什么可解释的
double avg = total / count;后面是整数除法，可能结果偏小
Q17
#include <iostream>

int main(){
    int total_tokens = 0;
    int count_total = 0;
    int count_bigger128 = 0;
    int max_one = 0;
    for (int i = 1; i <= 10; i++ ){
        int tokens = i * 25;
        total_tokens += tokens;
        count_total += 1;
        if (tokens > max_one){
            max_one = tokens;
        }

        std::cout << "Request " << i
                << ": " << tokens
                << " tokens" << std::endl;
        if (tokens > 128){
            count_bigger128 += 1;
        }
    }

    std::cout << "Total: "
                << total_tokens << std::endl;
    std::cout << "Average tokens: " << double(total_tokens)/count_total << std::endl;
    std::cout << "Morethan 128: " << count_bigger128 <<std::endl; 
    std::cout << "max: " << max_one << std::endl;
    return 0;
}
Q18
1 慢指针指向下一个非0数的位置，快指针找下一个非0数
2 按照从左到右的顺序遍历，把快指针的值赋值慢指针
3 因为移动之后，低变短了，只有高变长，面积才可能变大
4 移动零 时间ON，空间O1，盛水，时间ON，空间O1
Q19
1 服务器只绑定了环回地址，只接收本机内部访问，不监听外部的IP
2 ss -tlnp查看监听IP和端口
3 把服务监听地址改成0.0.0.0
4 确认服务器监听变成0.0.0.0：8000，也可能有代理的问题，
5 不知道