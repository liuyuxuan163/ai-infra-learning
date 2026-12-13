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