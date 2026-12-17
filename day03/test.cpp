#include <iostream>
double average_latency_ms(double second, int request){
    if (second <= 0.0 || request <= 0){
        return 0.0;
    }
    return second * 1000 / request;
}
int main(){
    std::cout << average_latency_ms(1.5,5) << std::endl;
    std::cout << average_latency_ms(2.0,8) << std::endl;
    std::cout << average_latency_ms(1.0,0) << std::endl;
    std::cout << average_latency_ms(-1.0,5) << std::endl;
    return 0;
}