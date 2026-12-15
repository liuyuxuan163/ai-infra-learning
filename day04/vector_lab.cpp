#include <iostream>
#include <vector>
#include <cmath>

float sum(const std::vector<float>& values){
    float total = 0.0;
    for (float value : values){
        total += value;
    }
    return total;
}

float mean(const std::vector<float>& values){
    if (values.size() == 0){
        return NAN;
    }
    int nums = 0;
    float total = 0.0;
    for (float value : values){
        total += value;
        nums++;
    }
    return total/nums;
}

float max_value(const std::vector<float>& values){
    if (values.size() == 0){
        return NAN;
    }
    float maxone = -INFINITY;
    for (float value : values){
        if (value > maxone){
            maxone = value;
        }
    }
    return maxone;
}

int main() {
    std::vector<float> values = {1.0f, 2.0f, 3.0f};

    values.push_back(4.0f);

    for (float value : values) {
        std::cout << value << std::endl;
    }

    std::cout << "Size: " << values.size() << std::endl;
    std::cout << "Capacity: " << values.capacity() << std::endl;
    std::cout << "Element bytes: " << sizeof(float) << std::endl;
    std::cout << "sum: " << sum(values) << std::endl;
    std::cout << "mean: " << mean(values) << std::endl;
    std::cout << "max: " << max_value(values) << std::endl;

    return 0;
}