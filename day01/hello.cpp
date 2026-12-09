#include <iostream>

int main(){
	int tokens = 128;
	double seconds = 2.0;
	double throughput = tokens / seconds;
	std::cout << "throughput:"
		  << throughput
		  <<" tokens/s"
		  << std::endl;
	return 0;
}
