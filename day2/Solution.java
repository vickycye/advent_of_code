import java.util.*;
import java.io.*;

class Solution {
    public static void main(String[] args) throws IOException {
        BufferedReader in = new BufferedReader(new FileReader("input.in"));
        PrintWriter out = new PrintWriter(new FileWriter("output.out"));

        StringBuilder sb = new StringBuilder();
        String program = sb.append(in.readLine().trim()).toString();
        in.close();

        long part1 = 0;

        // first part
        // for each color we want to find the position of itself in the cycle
        // since we're starting on red, r = 0, o = 1, y = 2, g = 3, b = 4, v = 5
        String colors = "roygbv";
        int current = 0; // start on red

        for (char c : program.toCharArray()) {
            int target = colors.indexOf(c);
            int distance = (target - current + 6) % 6;
            if (distance == 0) {
                distance = 6; // same color means a full lap to the next one
            }
            part1 += distance;
            current = target;
        }

        out.println("Part 1: " + part1);

        // second part
        // reorder the program, before each move, pick whichever remaining letter makes
        // the robot travel the farthest greedily 
        // step back in terms of distance traveled
        int[] count = new int[6];
        for (char c : program.toCharArray()) {
            count[colors.indexOf(c)]++;
        }

        long part2 = 0;
        current = 0; // back to red

        for (int i = 0; i < program.length(); i++) {
            // try same color (6), then 1 behind (5), 2 behind (4), etc...
            for (int back = 0; back < 6; back++) {
                int candidate = (current - back + 6) % 6;
                if (count[candidate] > 0) {
                    count[candidate]--;
                    part2 += 6 - back;
                    current = candidate;
                    break;
                }
            }
        }

        out.println("Part 2: " + part2);

        out.close();
    }
}