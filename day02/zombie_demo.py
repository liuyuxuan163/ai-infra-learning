import os
import time

pid = os.fork()

if pid == 0：
	#子进程
	print(f"Child PID: {os.getpid()}",flush = True)
	print("Child exiting...",flush = True)
	os._exit(7)

else:
	#父进程
	print(f"Parent PID: {os.getpid()}",flush = True)
	print(f"Child PID:{pid}"flush = True)

	print("Parent sleeping for 30 seconds...")
	time.sleep(30)

	print("Parent calling waitpid...")
	child_pid, status = os.waitpid(pid,0)

	exit_code = os.waitstatus_to_exitcode(status)

	print(f"Reaped child: {child_pid}")
	print(f"Child exit code:{exit_code}")
