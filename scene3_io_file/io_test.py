FILE_PATH = "scene3_io_file/test_data.txt"
TARGET_STR = "Copyright"

def main():
    total_lines = 0
    match_count = 0
    
    try:
        # buffering > 1 表示 buffer size，这里设为 64KB
        with open(FILE_PATH, 'r', encoding='utf-8', buffering=65536) as f:
            for line in f:
                total_lines += 1
                if TARGET_STR in line:
                    match_count += 1
    except FileNotFoundError:
        print("File not found. Please run generate_data.py first.")
        return

    print(f"Total lines: {total_lines}")
    print(f"Matches found: {match_count}")

if __name__ == "__main__":
    main()