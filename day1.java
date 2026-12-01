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

        int maxTotal = 1, minTotal = 1;
        for (int i = 0; i < 3; i++) {
            maxTotal *= getMax(nums);
            minTotal *= getMin(nums);
        }
        System.out.printf("Max Total: %d, Min Total: %d%n", maxTotal, minTotal);

        scan.close();
    }

    private static int getMax(Map<Integer, Integer> nums) {
        Map.Entry<Integer, Integer> maxEntry = null;
        for (Map.Entry<Integer, Integer> entry : nums.entrySet()) {
            if (maxEntry == null || entry.getValue() > maxEntry.getValue()) {
                maxEntry = entry;
            }
        }
        nums.remove(maxEntry.getKey());
        return maxEntry.getKey();
    }

    private static int getMin(Map<Integer, Integer> nums) {
        Map.Entry<Integer, Integer> minEntry = null;
        for (Map.Entry<Integer, Integer> entry : nums.entrySet()) {
            if (minEntry == null || entry.getValue() < minEntry.getValue()) {
                minEntry = entry;
            }
        }
        nums.remove(minEntry.getKey());
        return minEntry.getKey();
    }
}