const fs = require('fs');
const readline = require('readline');
const path = 'scene3_io_file/test_data.txt';
const targetStr = 'Copyright';

async function processFile() {
    const fileStream = fs.createReadStream(path, {
        highWaterMark: 64 * 1024, // 64KB chunk
        encoding: 'utf8'
    });

    const rl = readline.createInterface({
        input: fileStream,
        crlfDelay: Infinity
    });

    let totalLines = 0;
    let matchCount = 0;

    for await (const line of rl) {
        totalLines++;
        if (line.includes(targetStr)) {
            matchCount++;
        }
    }

    console.log(`Total lines: ${totalLines}`);
    console.log(`Matches found: ${matchCount}`);
}

processFile();