#include <iostream>
using namespace std;

double calculate_throughput(int tokens, double seconds) {
    if (seconds <= 0) {
        return 0.0;
    }

    return tokens / seconds;
}

double calculate_throughput(int tokens, double seconds);

double calculate_latency(double seconds, int requests);

int max_tokens(int a, int b);

int main() {
    int tokens = 256;
    double seconds = 2.5;

    double throughput = calculate_throughput(
        tokens, seconds
    );

    cout << "Throughput: "
              << throughput
              << " tokens/s"
              << endl;

    return 0;
}