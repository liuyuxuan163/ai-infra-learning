#include <iostream>
#include <vector>
#include <stdexcept>

// 返回数组最小值，空数组抛出异常
float min_value(const std::vector<float>& values) {
    if (values.empty()) {
        throw std::invalid_argument("Cannot compute minimum of an empty vector");
    }
    float min_val = values.front();
    for (float v : values) {
        if (v < min_val) {
            min_val = v;
        }
    }
    return min_val;
}

// 统计严格小于阈值的元素数量，空数组返回0
int count_fast(const std::vector<float>& values, float threshold) {
    int count = 0;
    for (float v : values) {
        if (v < threshold) {
            ++count;
        }
    }
    return count;
}

// 测试用例执行辅助函数
void run_test(int case_id, const std::vector<float>& nums, float threshold,
              float expected_min, int expected_count) {
    std::cout << "=== Test Case " << case_id << " ===" << std::endl;

    // 测试 min_value
    try {
        float res_min = min_value(nums);
        bool pass = (res_min == expected_min);
        std::cout << "min_value:  " << res_min
                  << " | expected: " << expected_min
                  << " | " << (pass ? "PASS" : "FAIL") << std::endl;
    } catch (const std::invalid_argument& e) {
        bool pass = nums.empty();
        std::cout << "min_value:  threw exception"
                  << " | expected: throw for empty vector"
                  << " | " << (pass ? "PASS" : "FAIL") << std::endl;
    }

    // 测试 count_fast
    int res_cnt = count_fast(nums, threshold);
    bool cnt_pass = (res_cnt == expected_count);
    std::cout << "count_fast: " << res_cnt
              << " | expected: " << expected_count
              << " | " << (cnt_pass ? "PASS" : "FAIL") << std::endl;
    std::cout << std::endl;
}

int main() {
    run_test(1, {120, 85, 230, 95, 170}, 100, 85, 2);
    run_test(2, {100, 100, 100},        100, 100, 0);
    run_test(3, {-5, -2, -9},           -4,  -9,  2);
    run_test(4, {7},                    10,   7,  1);
    run_test(5, {0, 0, 0},               0,   0,  0);
    run_test(6, {},                    100, 0.0f, 0);

    return 0;
}
