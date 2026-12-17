#include <iostream>
#include <vector>
#include <cassert>
// int main(){
//     int x = 10;
//     int* p = &x;

//     std::cout << x << '\n';
//     std::cout << &x << '\n';
//     std::cout << p << '\n';
//     std::cout << *p << '\n';

//     *p = 20;
//     std::cout << *p << '\n';
//     std::cout << x << '\n';

//     return 0;
// }

// int main(){
//     std::vector<float> values={
//         10.0f, 20.0f, 30.0, 40.0,
//     };
//     float* p = values.data();
//     for (int i = 0; i < 4; i++ ){
//         std::cout << *(p + i) << '\n';
//     }
//     return 0;
// }

float sum_array(const float* data, int n){
    float sum = 0.0f;
    for (int i = 0; i < n; ++i){
        sum += *(data + i);
    }
    return sum;
}

void scale_array(float* data, int n, float scale){
    for (int i = 0; i < n; ++i) {
        data[i] *= scale;
    }
}

float dot_product(
    const float* a,
    const float* b,
    int n
){
    float dot = 0.0f;
    for (int i = 0; i < n; i++){
        dot += a[i] * b[i];
    }
    return dot;
}

int main(){
    float arr1[] = {1,2,3,4};
    assert(sum_array(arr1, 4) == 10.0f);
    assert(sum_array(arr1, 0) == 0.0f);

    float scale = 2.0f;
    float arr2[] = {1,2,3,4};
    scale_array(arr2, 4, scale);
    assert(arr2[0] == 2.0f && arr2[1] == 4.0f && arr2[2] == 6.0f && arr2[3] == 8.0f);
    
    float a[] = {1, 2, 3};
    float b[] = {4, 5, 6};
    assert(dot_product(a, b, 3) == 32.0f);
    assert(dot_product(a, b, 0) == 0.0f);

    std::cout << "All tests passed.\n";
    return 0;
}