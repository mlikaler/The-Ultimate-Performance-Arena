use std::fs::File;
use std::io::{self, BufRead, BufReader};

const FILE_PATH: &str = "scene3_io_file/test_data.txt";
const TARGET_STR: &str = "Copyright";

fn main() -> io::Result<()> {
    let file = File::open(FILE_PATH)?;
    // Rust 默认 BufReader 缓冲区是 8KB，这里显式设为 64KB
    let reader = BufReader::with_capacity(65536, file);

    let mut total_lines = 0;
    let mut match_count = 0;

    for line_result in reader.lines() {
        let line = line_result?;
        total_lines += 1;
        if line.contains(TARGET_STR) {
            match_count += 1;
        }
    }

    println!("Total lines: {}", total_lines);
    println!("Matches found: {}", match_count);
    
    Ok(())
}