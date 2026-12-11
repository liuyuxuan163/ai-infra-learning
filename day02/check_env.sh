echo "==== System Information ===="

echo "Time: $(date)"
echo "User: $(whoami)"
echo "Host: $(hostname)"

echo "==== Python ===="
python3 --version

echo "==== Memory ===="
free -h

echo "==== Disk ===="
df -h /

echo "==== GPU ===="

if command -v nvidia-smi > /dev/null 2>&1; then
	nvidia-smi
else
	echo "nvidia-smi not found"
fi

echo "==== Check Finished ===="
