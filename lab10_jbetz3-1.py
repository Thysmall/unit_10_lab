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
    def __init__(self, filepath: Path, skipped_words: list[str] = []):
        self.pathlibrary: Path = filepath
        self.skipped_words: list[str] = skipped_words
        self.frequencies: dict[str, int] = {}
        
    def process_file(self):
        
        if not self.pathlibrary.exists():
            return False
        try:
            r = self.pathlibrary.open(encoding="utf-8")
        except FileNotFoundError as e:
            print(f"Exception caught: {e}")
        except PermissionError as e:
            print(f"Exception caught: {e}. Likely a directory rather than file")
        else:
            translation_table = str.maketrans('','', string.punctuation+"“”’‘")
            book: str = r.read().replace("\n", " ").translate(translation_table)
            content: list[str] = book.split(" ")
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
            return True
            
        
    def print_report(self):
        sorted_frequencies: dict[str, int] 
        sorted_frequencies = dict(sorted(self.frequencies.items()))
        iterator: int = 0
        for key in sorted_frequencies:
            print(f"{key:<20}:: {sorted_frequencies[key]}")
            iterator += 1
            if iterator % 40 == 0:
                input("Press enter to continue scroll...")
        

def main():
    stories: dict[int, str] = {1: "monte_cristo.txt", 2: "princess_mars.txt",
                          3: "Tarzan.txt", 4: "treasure_island.txt", 5: "exit"}
    choice: int = 0
    while True:
        print("--- Word Analyzer ---\n1. The Count of Monte Cristo",
              "\n2. A Princess of Mars\n3. Tarzan\n4. Treasure Island",
              "\n5. Exit\n")
        input_value: str = input("Enter your choice (1-5): ")
        if not input_value.isdigit() or(not int(input_value) in stories.keys()):
            print("Please enter one of the provided options\n")
            continue
        choice = int(input_value)
        if choice == 5:
            break
        print(f"Processing {stories[choice]}...")
        wordanalyzer: WordAnalyzer = WordAnalyzer(Path.cwd() / stories[choice])
        if wordanalyzer.process_file():
            wordanalyzer.print_report()
            input("\nPress Enter to return to the menu...")
        else:
            print("Errored. Quitting...")

if __name__ == "__main__":
    main()