import java.util.Scanner;   // The scanner class is needed to take user input.
import java.util.Random;    // The random class is needed to randomly shuffle the magic square.

// Name: Samuel Maslen
// Student Number: 2075689

public class MagicSquareB {
  public static void main(String[] args) {

    int n = squareInput();
    int[][] m = new int[n][n];

    magicSquare(m, n);
    shuffleSquare(m, n);
    squareGame(m, n);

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

    // Method for shuffling the square by repeatedly choosing a random element and swapping it with a random neighbour.
    public static void shuffleSquare(int[][] m, int n) {
      String[] directions = {"U", "D", "L", "R"};   // 4 directions of movement, no diagonals.
      Random random = new Random();
      int x, y, z;
      String s;

      for (int i = 0; i < (n * n); i++) {   // For loop to shuffle the square randomly n * n times.
        int random_direction = random.nextInt(directions.length);
        s = directions[random_direction];   // Selects one of the four directions at random on every loop.
        x = random.nextInt(n);    // Selects one of the numbers in the square at random.
        y = random.nextInt(n);
        z = m[x][y];

        // Swapping the numbers in the square based on the direction that is randomly selected.
        if (s.equals("U")) {
          if ((x - 1) < 0) {    // Wraps around to the bottom of the square if the value is at the top.
            m[x][y] = m[n - 1][y];
            m[n - 1][y] = z;
          }
          else {
            m[x][y] = m[x - 1][y];
            m[x - 1][y] = z;
          }
        }
        else if (s.equals("D")) {
          if ((x + 1) == n) {   // Wraps around to the top of the square if the value is at the bottom.
            m[x][y] = m[0][y];
            m[0][y] = z;
          }
          else {
            m[x][y] = m[x + 1][y];
            m[x + 1][y] = z;
          }
        }
        else if (s.equals("L")) {
          if ((y - 1) < 0) {    // Wraps around to the far right of the square if the value is at the far left.
            m[x][y] = m[x][n - 1];
            m[x][y] = z;
          }
          else {
            m[x][y] = m[x][y - 1];
            m[x][y] = z;
          }
        }
        else if (s.equals("R")) {
          if ((y + 1) == n) {   // Wraps around to the far left of the square if the value is at the far right.
            m[x][y] = m[x][0];
            m[x][0] = z;
          }
          else {
            m[x][y] = m[x][y + 1];
            m[x][y + 1] = z;
          }
        }
      }
      System.out.println("Below is the randomly shuffled square: ");
      System.out.println();
      printSquare(m);
    }

    // This method checks the sum of the rows / columns / diagonals and returns true if it matches the formula and is therefore back to being the original magic square.
    public static boolean checkSquare(int[][] m, int n) {
      int x, y;
      int diag1 = 0;
      int diag2 = 0;
      int formula = ((n * (n * n + 1)) / 2);    // Formula to check that a row / column / diagonal adds up to what it should.

      for (int i = 0; i < m.length; i++) {
        x = 0;
        y = 0;
        for (int j = 0; j < m[i].length; j++) {
          x += m[i][j];
          y += m[j][i];
          if (i == j) {
            diag1 += m[i][j];
          }
          if (i == n - j - 1) {
            diag2 += m[i][j];
          }
        }
        if (x != formula) {   // If the rows, columns and main diagonal don't all match the value of the formula (e.g. 15 for a 3x3 square), then the method will return false.
          return false;
        }
        if (y != formula) {
          return false;
        }
      }
      if (diag1 != formula || diag2 != formula) {
        return false;
      }
      return true;    // If the rows, columns and main diagonal all match the value of the formula, this method returns true.
    }

    // This method is for the game where the user has to reconstruct the shuffled magic square using input.
    public static void squareGame(int[][] m, int n) {
      int totalMoves = 0;
      System.out.println("You must now reconstruct the magic square!");

      while (checkSquare(m, n) == false) {    // While loop to determine whether the square is back to being a magic square.
        if (totalMoves == 0) {    // This text will only show one time in the game.
          System.out.println("Format for a move: ('Row' 'Column' '[U]p, [D]own, [L]eft, [R]ight' (e.g. '1 3 U')): ");
        }
        System.out.print("Enter a move: ");
        totalMoves += 1;    // Inside the while loop so the number of moves increases by 1 on every loop.

        Scanner in = new Scanner(System.in);
        String move = in.nextLine();
        String[] splitMove = move.split(" ");   // Allows a string to be split.
        int x = (Integer.parseInt(splitMove[0]) - 1);   // Converts the row input from type string to integer.
        int y = (Integer.parseInt(splitMove[1]) - 1);   // Converts the column input from type string to integer.
        String direction = splitMove[2];    // Creates a string containing the third user input (the direction).
        int z = m[x][y];

        // If the user selects [U]p.
        if (direction.equals("U") || direction.equals("u")) {   // Allows some leniency in user input. Capitals or not.
          if ((x - 1) < 0) {    // If the number selected is at the top of the square, it will wrap around to the bottom.
            m[x][y] = m[n - 1][y];
            m[n - 1][y] = z;
          }
          else {
            m[x][y] = m[x - 1][y];
            m[x - 1][y] = z;
          }
        }
        // If the user selects [D]own.
        else if (direction.equals("D") || direction.equals("d")) {
          if ((x + 1) == n) {   // If the number selected is at the bottom of the square it will wrap around.
            m[x][y] = m[0][y];
            m[0][y] = z;
          }
          else {
            m[x][y] = m[x + 1][y];
            m[x + 1][y] = z;
          }
        }
        // If the user selects [L]eft.
        else if (direction.equals("L") || direction.equals("l")) {
          if ((y - 1) < 0) {    // If the number selected is at the far left of the square it will wrap around to the far right.
            m[x][y] = m[x][n - 1];
            m[x][n - 1] = z;
          }
          else {
            m[x][y] = m[x][y - 1];
            m[x][y - 1] = z;
          }
        }
        // If the user selects [R]ight.
        else if (direction.equals("R") || direction.equals("r")) {
          if ((y + 1) == n) {   // If the number selected is at the far right of the square it will wrap around.
            m[x][y] = m[x][0];
            m[x][0] = z;
          }
          else {
            m[x][y] = m[x][y + 1];
            m[x][y + 1] = z;
          }
        }
        printSquare(m);   // Print method within the while loop so the square will print after every user input.
      }
      System.out.println("You win! You reconstructed the magic square in " + totalMoves + " moves!");
    }

  }
