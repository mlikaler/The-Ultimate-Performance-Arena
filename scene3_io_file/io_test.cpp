#include <iostream>
#include <fstream>
#include <string>
#include <vector>

const std::string FILE_PATH = "scene3_io_file/test_data.txt";
const std::string TARGET_STR = "Copyright";

int main() {
    // 性能关键：解除 C++ stream 与 C stdio 的同步
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);

    std::ifstream file(FILE_PATH);
    if (!file.is_open()) {
        std::cerr << "Error opening file" << std::endl;
        return 1;
    }

    // 设置 64KB 缓冲区
    char buf[65536];
    file.rdbuf()->pubsetbuf(buf, sizeof(buf));

    std::string line;
    // 预分配 string 内存以减少 realloc，虽然 getline 会自动管理
    line.reserve(1024); 
    
    long long total_lines = 0;
    long long match_count = 0;

    while (std::getline(file, line)) {
        total_lines++;
        if (line.find(TARGET_STR) != std::string::npos) {
            match_count++;
        }
    }

    std::cout << "Total lines: " << total_lines << "\n";
    std::cout << "Matches found: " << match_count << std::endl;

    return 0;
}