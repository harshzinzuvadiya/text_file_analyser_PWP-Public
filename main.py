import re
import shutil
from datetime import datetime
from pathlib import Path
from text_utils import clean_words, get_word_counts, get_unique_words, get_top_words

EMAIL_PATTERN = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b'

class TextFileAnalyzer:
    def __init__(self, file_name):
        self.file_path = Path(file_name)
        if not self.file_path.exists():
            raise FileNotFoundError(f"File not found: {file_name}")
        if not self.file_path.is_file():
            raise ValueError("The selected path is not a file.")
        self.text = self.file_path.read_text(encoding="utf-8")
        if not self.text.strip():
            raise ValueError("The input file is empty.")

        self.emails = re.findall(EMAIL_PATTERN, self.text)
        self.text_without_emails = re.sub(EMAIL_PATTERN, " ", self.text)
        self.words = clean_words(self.text_without_emails)
        self.frequency = get_word_counts(self.words)

    def display_file(self):
        print("\n----- FILE CONTENTS -----")
        print(self.text)

    def create_backup(self, backup_name):
        destination = Path(backup_name)
        if destination.resolve() == self.file_path.resolve():
            raise ValueError("Backup file cannot be the original file.")
        if destination.exists():
            raise FileExistsError(
                "That backup file already exists. Choose a different name to avoid overwriting it."
            )
        shutil.copy2(self.file_path, destination)
        return destination

    def show_statistics(self):
        # Characters include spaces and newline characters, as required.
        print("\n----- FILE STATISTICS -----")
        print(f"Lines     : {len(self.text.splitlines())}")
        print(f"Words     : {len(self.words)}")
        print(f"Characters: {len(self.text)}")

    def show_unique_words(self):
        unique = get_unique_words(self.words)
        print("\n----- UNIQUE WORDS -----")
        print(", ".join(unique) if unique else "No words found.")

    def show_frequency(self):
        print("\n----- WORD FREQUENCY -----")
        if not self.frequency:
            print("No words found.")
            return
        for word, count in sorted(self.frequency.items()):
            print(f"{word}: {count}")
        print("\n----- FIVE MOST FREQUENT WORDS -----")
        for word, count in get_top_words(self.frequency, 5):
            print(f"{word}: {count}")

    def search_word(self, word):
        cleaned = clean_words(word)
        if not cleaned:
            print("Please enter a valid word.")
            return
        search_term = cleaned[0]
        print(f"'{search_term}' occurs {self.frequency.get(search_term, 0)} times.")

    def extract_emails(self):
        print("\n----- EMAIL IDs -----")
        if self.emails:
            for email in self.emails:
                print(email)
        else:
            print("No email IDs found.")

    def save_report(self, report_name):
        destination = Path(report_name)
        if destination.resolve() == self.file_path.resolve():
            raise ValueError("Report file cannot overwrite the original input file.")
        if destination.exists():
            raise FileExistsError(
                "That report file already exists. Choose a different name to avoid overwriting it."
            )

        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        lines = [
            "TEXT FILE ANALYZER - REPORT",
            "=" * 35,
            f"Input file: {self.file_path}",
            f"Generated on: {timestamp}",
            "",
            "FILE STATISTICS",
            f"Lines: {len(self.text.splitlines())}",
            f"Words: {len(self.words)}",
            f"Characters: {len(self.text)}",
            "",
            "UNIQUE WORDS",
            ", ".join(get_unique_words(self.words)),
            "",
            "WORD FREQUENCY"
        ]
        for word, count in sorted(self.frequency.items()):
            lines.append(f"{word}: {count}")

        lines.extend(["", "TOP FIVE WORDS"])
        for word, count in get_top_words(self.frequency, 5):
            lines.append(f"{word}: {count}")

        lines.extend(["", "EXTRACTED EMAIL IDs"])
        lines.extend(self.emails if self.emails else ["No email IDs found."])
        destination.write_text("\n".join(lines) + "\n", encoding="utf-8")
        return destination


def run_menu(analyzer):
    while True:
        print("\n===== TEXT FILE ANALYZER =====")
        print("1. Display file")
        print("2. Backup file")
        print("3. File statistics")
        print("4. Unique words")
        print("5. Word frequency")
        print("6. Search a word")
        print("7. Extract email IDs")
        print("8. Save report")
        print("0. Exit")

        choice = input("Enter your choice: ").strip()

        try:
            if choice == "1":
                analyzer.display_file()
            elif choice == "2":
                backup_name = input("Enter backup file name: ").strip()
                if not backup_name:
                    print("Backup file name cannot be empty.")
                    continue
                print("Backup created:", analyzer.create_backup(backup_name))
            elif choice == "3":
                analyzer.show_statistics()
            elif choice == "4":
                analyzer.show_unique_words()
            elif choice == "5":
                analyzer.show_frequency()
            elif choice == "6":
                word = input("Enter word: ").strip()
                analyzer.search_word(word)
            elif choice == "7":
                analyzer.extract_emails()
            elif choice == "8":
                report_name = input("Enter report file name: ").strip()
                if not report_name:
                    print("Report file name cannot be empty.")
                    continue
                print("Report saved to:", analyzer.save_report(report_name))
            elif choice == "0":
                print("Thank you for using Text File Analyzer.")
                break
            else:
                print("Invalid choice. Please enter a number from 0 to 8.")
        except (OSError, PermissionError) as error:
            print("File operation error:", error)
        except ValueError as error:
            print("Invalid input:", error)


def main():
    while True:
        file_name = input("Enter file name: ").strip()
        if not file_name:
            print("File name cannot be empty.")
            continue
        try:
            analyzer = TextFileAnalyzer(file_name)
            run_menu(analyzer)
            break
        except FileNotFoundError as error:
            print(error)
        except ValueError as error:
            print(error)
            # Empty files are handled explicitly. Let the user choose another file.
            if "empty" in str(error).lower():
                continue
            break
        except UnicodeDecodeError:
            print("Could not read the file. Please use a UTF-8 text file.")


if __name__ == "__main__":
    main()
