using System;
using System.IO;

const string FILE_PATH = "scene3_io_file/test_data.txt";
const string TARGET_STR = "Copyright";

if (!File.Exists(FILE_PATH))
{
    Console.WriteLine("File not found.");
    return;
}

long totalLines = 0;
long matchCount = 0;

// BufferSize = 64KB
using (var sr = new StreamReader(FILE_PATH, new FileStreamOptions { Mode = FileMode.Open, Access = FileAccess.Read, BufferSize = 65536 }))
{
    string? line;
    while ((line = sr.ReadLine()) != null)
    {
        totalLines++;
        if (line.Contains(TARGET_STR))
        {
            matchCount++;
        }
    }
}

Console.WriteLine($"Total lines: {totalLines}");
Console.WriteLine($"Matches found: {matchCount}");