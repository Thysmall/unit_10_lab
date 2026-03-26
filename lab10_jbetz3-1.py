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
        for key in sorted_frequencies:
            print(f"{key:<20}:: {sorted_frequencies[key]}")
        

def main():
    wordanalyzer: WordAnalyzer = WordAnalyzer(Path.cwd()/"treasure_island.txt")
    if wordanalyzer.process_file():
        wordanalyzer.print_report()
    else:
        print("Errored")

if __name__ == "__main__":
    main()