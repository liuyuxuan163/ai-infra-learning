#include <iostream>

int main(){
    int total_tokens = 0;
    int count_total = 0;
    int count_bigger100 = 0;
    for (int i = 1; i <= 5; i++ ){
        int tokens = i * 32;
        total_tokens += tokens;
        count_total += 1;

        std::cout << "Request " << i
                << ": " << tokens
                << " tokens" << std::endl;
        if (tokens > 100){
            count_bigger100 += 1;
        }
    }

    if (total_tokens > 400){
        std::cout << "High workload" << std::endl; 
    } else {
        std::cout << "Normal workload" << std::endl;
    }

    std::cout << "Total: "
                << total_tokens << std::endl;
    std::cout << "Average tokens: " << total_tokens/count_total << std::endl;
    std::cout << "Morethan 100: " << count_bigger100 <<std::endl; 
    return 0;
}
