import os

FILE_PATH = os.path.join(os.path.dirname(__file__), "test_data.txt")
TARGET_SIZE = 1024 * 1024 * 1024  # 1 GB

def main():
    if os.path.exists(FILE_PATH):
        print(f"File {FILE_PATH} already exists. Skipping generation.")
        return

    print(f"Generating ~1GB file at {FILE_PATH}...")
    
    # 模拟日志行
    lines = [
        "2026-01-12 10:00:00 INFO  System starting up, initialization sequence began.\n",
        "2026-01-12 10:00:01 WARN  Memory usage slightly high, running GC.\n",
        "2026-01-12 10:00:02 ERROR Connection timeout while reaching database 192.168.1.50.\n",
        "2026-01-12 10:00:03 INFO  User logged in from IP 10.0.0.1.\n",
        "2026-01-12 10:00:04 DEBUG Payload received: { 'id': 123, 'status': 'active' }.\n",
        "2026-01-12 10:00:05 INFO  Copyright (c) 2026 Benchmark Corp. All rights reserved.\n", # Target line
        "2026-01-12 10:00:06 INFO  Scheduled maintenance task completed successfully.\n",
        "2026-01-12 10:00:07 TRACE Stack trace dumped to /var/log/crash.log.\n"
    ]
    
    current_size = 0
    with open(FILE_PATH, "w", encoding="utf-8") as f:
        while current_size < TARGET_SIZE:
            for line in lines:
                f.write(line)
                current_size += len(line)
                
    print("Generation complete.")

if __name__ == "__main__":
    main()