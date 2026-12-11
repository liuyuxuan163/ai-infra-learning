import os
import time

print(f"PID:{os.getpid()}", flush = True)

count = 0

while True:
	count += 1
	print(f"count = {count}", flush = True)
	time.sleep(1)
