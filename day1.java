import java.io.File;
import java.io.FileNotFoundException;
import java.util.HashMap;
import java.util.Map;
import java.util.Scanner;

public class day1 {
    public static void main(String[] args) throws FileNotFoundException {
        Scanner scan = new Scanner(new File("day1_pt1_input.txt"));
        Map<Integer, Integer> nums = new HashMap<>();
        while (scan.hasNextLine()) {
            int num = Integer.parseInt(scan.nextLine());
            if (nums.containsKey(num)) {
                nums.put(num, nums.get(num) + 1);
            } else {
                nums.put(num, 1);
            }
        }

        int total = 1;
        for (int i = 0; i < 3; i++) {
            Map.Entry<Integer, Integer> entry = getMax(nums);
            if (entry != null) {
                total *= entry.getKey();
                nums.remove(entry.getKey());
            }
        }
        System.out.printf("Total:%d%n", total);

        scan.close();
    }

    private static Map.Entry<Integer, Integer> getMax(Map<Integer, Integer> nums) {
        Map.Entry<Integer, Integer> maxEntry = null;
        for (Map.Entry<Integer, Integer> entry : nums.entrySet()) {
            if (maxEntry == null || entry.getValue() > maxEntry.getValue()) {
                maxEntry = entry;
            }
        }
        return maxEntry;
    }
}