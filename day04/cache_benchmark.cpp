#include <iostream>
#include <vector>
#include <chrono>

int main() {
    const int n = 4096;

    std::vector<float> matrix(n * n, 1.0f);

    using Clock = std::chrono::steady_clock;

    double sum_row = 0.0;
    double sum_col = 0.0;

    auto start = Clock::now();

    // 按列访问
    for (int j = 0; j < n; ++j) {
        for (int i = 0; i < n; ++i) {
            sum_col += matrix[i * n + j];
        }
    }

    auto end = Clock::now();

    double col_ms =
        std::chrono::duration<double, std::milli>(
            end - start
        ).count();

    start = Clock::now();

    // 按行访问
    for (int i = 0; i < n; ++i) {
        for (int j = 0; j < n; ++j) {
            sum_row += matrix[i * n + j];
        }
    }

    end = Clock::now();

    double row_ms =
        std::chrono::duration<double, std::milli>(
            end - start
        ).count();

    std::cout << "Row sum: " << sum_row << '\n';
    std::cout << "Col sum: " << sum_col << '\n';

    std::cout << "Row access: " << row_ms << " ms\n";
    std::cout << "Col access: " << col_ms << " ms\n";

    std::cout << "Ratio: " << col_ms / row_ms << '\n';

    return 0;
}