import time
import logging
import random

logging.basicConfig(
	level = logging.INFO,
	format = "%(asctime)s %(levelname)s %(message)s"
)

request_id = 0

while True:
	request_id += 1

	latency = random.uniform(0.1,0.5)
	time.sleep(latency)

	logging.info(
		"request_id=%d latency=%.3fs",
		request_id,
		latency
	)
