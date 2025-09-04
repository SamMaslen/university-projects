import java.util.*;
import java.io.*;

// Name: Samuel Maslen
// Student Number: 2075689

public class coursework {

  public static void main(String[] args) {
    String GPT3 = "GPT3.txt";
    String stopwords = "stopwords.txt";
    ArrayList<String> GPT3Array = new ArrayList<String>(removeStopwords(GPT3, stopwords));
    ArrayList<String> mergeArray = new ArrayList<String>(mergeSort(GPT3Array));
    int wordCount = 100;
    int totalWords = mergeArray.size();
    Scanner in = new Scanner(System.in);

    // Taking user input to view either of the two sorting types.
    int input;
    boolean options = true;

    while (options == true) {
      System.out.println("Type '1' for insertion sort, type '2' for merge sort, or type '3' to exit:");
      input = in.nextInt();

      switch (input) {
        case 1:
          insertionSort(GPT3Array);
          break;
        case 2:
          for (int i = wordCount; i < totalWords; i += wordCount) {
            mergeSortTime(i, mergeArray);
          }
          mergeSortTime(totalWords, mergeArray);
          break;
        case 3:
          options = false;
          break;
        default:
          System.out.println("Invalid input!");
      }
    }
  }

  // Method for removing stop words and creating an ArrayList of non stop words.
  public static ArrayList<String> removeStopwords(String GPT3, String stopwords) {

    ArrayList<String> stopwordsArray = new ArrayList<String>();
    ArrayList<String> GPT3Array = new ArrayList<String>();

    try {

      Scanner stopwordsFile = new Scanner(new File(stopwords)); // Opening the stop words file.
      while (stopwordsFile.hasNext()) {
        stopwordsArray.add(stopwordsFile.next()); // Adding each element from the .txt file into an ArrayList.
      }
      stopwordsFile.close();

      File GPT3File = new File(GPT3); // Opeining the GPT3 file.
      Scanner GPT3Words = new Scanner(GPT3File, "utf-8");
      while (GPT3Words.hasNext()) {
        GPT3Array.add(GPT3Words.next());  // Adding each element from the .txt file into an ArrayList.
      }
      GPT3Words.close();
    }

    catch (FileNotFoundException e){
      System.out.println("File not found!");
    }

    GPT3Array.removeAll(stopwordsArray);  // Removing all elements found in the stop words ArrayList from the GPT3 ArrayList.

    ArrayList<String> GPT3ArrayClean = new ArrayList<String>();

    for (String i : GPT3Array) {
      GPT3ArrayClean.add(i.replaceAll("[^a-zA-Z0-9]", ""));
    }

    return GPT3ArrayClean;
  }

  // Method for implementing the insertion sort algorithm.
  public static ArrayList<String> insertionSort(ArrayList<String> GPT3Array) {

    long start = System.nanoTime(); // Getting the time at the start of the program.
    int i, j;
    int moves = 0;

    for (i = 1; i < GPT3Array.size(); i++) {
      String item = GPT3Array.get(i);
      j = i - 1;

      while (j >= 0 && item.compareToIgnoreCase(GPT3Array.get(j)) < 0) {
        String item2 = GPT3Array.get(j);
        GPT3Array.set(j, GPT3Array.get(j + 1));
        GPT3Array.set(j + 1, item2);
        j = j - 1;
        }
        moves += 1;
        if (moves % 100 == 0) { // Calculating the time taken and number of moves every 100 words.
          long end = System.nanoTime();
          long timeTaken = end - start;
          System.out.println("\nWords insertion sorted = " + moves + "\nTime taken = " + timeTaken + " ns");
        }
      }
      long end = System.nanoTime(); // Getting the time at the end of the program to calculate the total time.
      long totalTimeTaken = end - start;
      System.out.println("\nTotal words insertion sorted = " + GPT3Array.size() + "\nTotal time taken = " + totalTimeTaken + " ns" + "\nTotal moves = " + moves);
      return GPT3Array;
  }

  public static int mergeMoves = 0;
  public static int mergeSwaps = 0;

  // Method for splitting the ArrayList into two separate ArrayLists.
  public static ArrayList<String> mergeSort(ArrayList<String> GPT3Array) {

    if (GPT3Array.size() == 1) {
      return GPT3Array;
    }
    else {
      int middle = GPT3Array.size() / 2;  // Determining the mid-point of the ArrayList by dividing the number of elements by 2.
      ArrayList<String> leftSubset = new ArrayList<String>();
      ArrayList<String> rightSubset = new ArrayList<String>();

      for (int i = 0; i < middle; i++) {  // Adding the elements left of the mid-point to one array.
        leftSubset.add(GPT3Array.get(i));
        mergeMoves++;
      }
      for (int i = middle; i < GPT3Array.size(); i++) { // Adding the elements right of the mid-point to another array.
        rightSubset.add(GPT3Array.get(i));
        mergeMoves++;
      }

      ArrayList<String> leftArray = mergeSort(leftSubset);
      ArrayList<String> rightArray = mergeSort(rightSubset);

      return mergeArrays(leftArray, rightArray);
    }
  }

  // Method for merging the two ArrayLists.
  public static ArrayList<String> mergeArrays(ArrayList<String> leftSubset, ArrayList<String> rightSubset) {

    ArrayList<String> mergedArray = new ArrayList<String>();

    while (leftSubset.size() > 0 && rightSubset.size() > 0) {
      if (leftSubset.get(0).compareToIgnoreCase(rightSubset.get(0)) > 0) {
        mergedArray.add(rightSubset.get(0));
        rightSubset.remove(0);
        mergeMoves++;
      }
      else {
        mergedArray.add(leftSubset.get(0));
        leftSubset.remove(0);
        mergeMoves++;
      }
    }

    while (leftSubset.size() > 0) {
      mergedArray.add(leftSubset.get(0));
      leftSubset.remove(0);
      mergeSwaps++;
    }

    while (rightSubset.size() > 0) {
      mergedArray.add(rightSubset.get(0));
      rightSubset.remove(0);
      mergeSwaps++;
    }

    return mergedArray;

  }

  // Method for calculating the time taken to merge sort the ArrayList.
  public static void mergeSortTime(int words, ArrayList<String> GPT3Array) {

    ArrayList<String> tempArray = new ArrayList<String>();
    int i;
    int wordCount = GPT3Array.size();

    for (i = 0; i <= wordCount; i += words) {
      tempArray.addAll(GPT3Array.subList(0, words));  // Adding elements to a new ArrayList. Number of elements added depends on the increment on each loop.
    }

    long start = System.nanoTime();
    mergeSort(tempArray);
    long end = System.nanoTime();
    long timeTaken = end - start;

    System.out.println("\nWords merge sorted = " + words + "\nTime taken = " + timeTaken + " ns" + "\nTotal moves = " + mergeMoves + "\nTotal swaps = " + mergeSwaps);

  }

}
