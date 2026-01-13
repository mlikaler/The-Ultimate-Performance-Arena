import java.io.BufferedReader;
import java.io.FileReader;
import java.io.IOException;

public class IoTest {
    private static final String FILE_PATH = "scene3_io_file/test_data.txt";
    private static final String TARGET_STR = "Copyright";

    public static void main(String[] args) {
        long totalLines = 0;
        long matchCount = 0;

        // 设置 64KB 缓冲区
        try (BufferedReader br = new BufferedReader(new FileReader(FILE_PATH), 65536)) {
            String line;
            while ((line = br.readLine()) != null) {
                totalLines++;
                if (line.contains(TARGET_STR)) {
                    matchCount++;
                }
            }
        } catch (IOException e) {
            e.printStackTrace();
            return;
        }

        System.out.println("Total lines: " + totalLines);
        System.out.println("Matches found: " + matchCount);
    }
}