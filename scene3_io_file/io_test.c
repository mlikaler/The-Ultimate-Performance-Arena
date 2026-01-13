#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define BUFFER_SIZE 65536
#define FILE_PATH "scene3_io_file/test_data.txt"
#define TARGET_STR "Copyright"

int main() {
    FILE *fp = fopen(FILE_PATH, "r");
    if (!fp) {
        perror("Error opening file");
        return 1;
    }

    // 设置大缓冲区优化 I/O
    char *buffer = (char *)malloc(BUFFER_SIZE);
    if (setvbuf(fp, buffer, _IOFBF, BUFFER_SIZE) != 0) {
        perror("Failed to set buffer");
        return 1;
    }

    // 用于存储单行的缓冲区
    char line_buf[4096];
    long long total_lines = 0;
    long long match_count = 0;

    while (fgets(line_buf, sizeof(line_buf), fp)) {
        total_lines++;
        if (strstr(line_buf, TARGET_STR) != NULL) {
            match_count++;
        }
    }

    printf("Total lines: %lld\n", total_lines);
    printf("Matches found: %lld\n", match_count);

    free(buffer);
    fclose(fp);
    return 0;
}