import java.util.Scanner;   // The scanner class is needed to take user input.

// Name: Samuel Maslen
// Student Number: 2075689

public class MagicSquareA {
  public static void main(String[] args) {

    int n = squareInput();
    int[][] m = new int[n][n];

    magicSquare(m, n);

  }

    // Method to take user input to create a magic square with that dimension.
    public static int squareInput() {
      Scanner in = new Scanner(System.in);
      System.out.print("Please enter an odd number greater than 1 to create a magic square with those dimensions: ");
      int n = in.nextInt();
      while (n % 2 != 1 || n == 1) {    // If the entered number is not an odd number, the user will be prompted to try again.
        System.out.print("Invalid input, please enter an odd number greater than 1: ");
        n = in.nextInt();
      }
      return n;
    }

    // Method for printing the square
    public static void printSquare(int[][] m) {
      for (int i = 0; i < m.length; i++) {
        for (int j = 0; j < m[i].length; j++) {
          System.out.print("|\t" + m[i][j] + "\t|");
        }
        System.out.println();
        }
        System.out.println();
    }

    // Method for generating the magic square.
    public static void magicSquare(int[][] m, int n) {
      int x = 0;   // Row
      int y = ((n + 1) / 2) - 1;   // Column
      m[x][y] = 1;

      for (int i = 2; i <= (n * n); i++){
        int x2 = x;
        int y2 = y;

        if (x - 1 < 0) {   // Wraps to the last row if it goes below 0 (the first row)
          x2 = n;
        }

        if (y - 1 < 0) {   // Wraps to the last column if it goes below 0 (the first column)
          y2 = n;
        }

        if (m[x2 - 1][y2 - 1] == 0) {
          x = x2 - 1;
          y = y2 - 1;
        }
        else {
          if (x == n - 1) {   // Wraps to the first row if it reaches the end.
            x = 0;
          }
          else {
            x += 1;
          }
        }
        m[x][y] = i;
      }
      System.out.println();
      printSquare(m);
    }
  }
