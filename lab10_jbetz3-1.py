"""
Name: Story Word Count Analyzer
Author: Jordan Betz
Description: Counts the appearances of words from a list of books.
Date: 3/25/2026
Additional resources: Path Library, Princess Mars, Tarzan, Treasure Island, 
    Monte Cristo
"""

from pathlib import Path
import string

class WordAnalyzer():
    """Class that takes an input file path and uses internal methods to process
    it
    """
    def __init__(self, filepath: Path, skipped_words: list[str] = []):
        """Initialize a new instance of the WordAnalyzer class

        Args:
            filepath (Path): Path to a text file
            skipped_words (list[str], optional): Specified words to skip while
                processing a file. Defaults to [].
        """
        self.pathlibrary: Path = filepath
        self.skipped_words: list[str] = skipped_words
        self.frequencies: dict[str, int] = {}
        
    def process_file(self):
        """Processes the specified text file on WordAnalyzer construction

        Returns:
            bool: True if the method worked, false otherwise.
        """
        
        #If the path doesn't exist, stop
        if not self.pathlibrary.exists():
            return False
        
        try:
            #Try to open the text file
            r = self.pathlibrary.open(encoding="utf-8")
            
        #Catch possible errors
        except FileNotFoundError as e:
            print(f"Exception caught: {e}")
        except PermissionError as e:
            print(f"Exception caught: {e}. Likely a directory rather than file")
            
        #Run if the file is opened
        else:
            #Remove any punctuation
            translation_table: dict[int,int | None]
            translation_table = str.maketrans('','', string.punctuation+"“”’‘")
            book: str = r.read().replace("\n", " ").translate(translation_table)
            
            #Separate words based on spaces
            content: list[str] = book.split(" ")
            
            #For each word, lowercase it, strip extra punctuation missed
            #Then add it to the list of words and increment how many there are
            for key, word in enumerate(content):
                word = word.lower()
                
                if string.punctuation in word:
                    content[key] = word.strip(string.punctuation)

                if word in self.skipped_words:
                    continue
                elif not self.frequencies.get(word):
                    self.frequencies.update({word: 1})
                else:
                    self.frequencies[word] = self.frequencies[word]+1
            #Closes the file and ends the process file method returning true
            r.close()
            return True
            
        
    def print_report(self):
        """Prints the results of the processed file
        """
        #Create a dictionary for the stored frequencies
        sorted_frequencies: dict[str, int] 
        sorted_frequencies = dict(sorted(self.frequencies.items()))
        
        #Using an iterator, slows down the output for readability
        iterator: int = 0
        for key in sorted_frequencies:
            print(f"{key:<20}:: {sorted_frequencies[key]}")
            iterator += 1
            if iterator % 40 == 0:
                input("Press enter to continue scroll...")
        

def main():
    """Function run when the file runs

    Returns:
        None: Doesn't return anything
    """
    #Create variables for choices
    stories: dict[int, str] = {1: "monte_cristo.txt", 2: "princess_mars.txt",
                          3: "Tarzan.txt", 4: "treasure_island.txt", 5: "exit"}
    choice: int = 0
    while True:
        #Print instructions
        print("--- Word Analyzer ---\n1. The Count of Monte Cristo",
              "\n2. A Princess of Mars\n3. Tarzan\n4. Treasure Island",
              "\n5. Exit\n")
        #Get choice input and make sure that it is in the given options
        input_value: str = input("Enter your choice (1-5): ")
        if not input_value.isdigit() or(not int(input_value) in stories.keys()):
            print("Please enter one of the provided options\n")
            continue
        #If input is in options, convert to int and check if they are exiting 
        choice = int(input_value)
        if choice == 5:
            break
        #Get any words they want to skip and formats them properly
        words: str
        words = input("Input words that you want to skip separated by commas: ")
        skipped_words: list[str] = words.split(",") + [" "]
        for index, word in enumerate(skipped_words):
            skipped_words[index] = word.strip().lower()
        #Creates the word analyzer to process and output results of file
        print(f"Processing {stories[choice]}...")
        wordanalyzer: WordAnalyzer 
        wordanalyzer = WordAnalyzer(Path.cwd() / stories[choice], skipped_words)
        if wordanalyzer.process_file():
            wordanalyzer.print_report()
            input("\nPress Enter to return to the menu...")
        else:
            print("Errored. Quitting...")
            break

#If this is the main file (file the run button is pressed on) run main
if __name__ == "__main__":
    main()