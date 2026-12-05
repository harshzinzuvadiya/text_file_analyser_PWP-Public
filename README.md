# Text File Analyzer

A menu-driven Python mini project that reads a text file, creates a backup, analyses its contents, extracts email addresses and saves a timestamped report.

## Features

1. Display the contents of a text file.
2. Create a backup without overwriting the original or an existing backup.
3. Count lines, words and characters.
4. Display unique words in alphabetical order.
5. Display each word's frequency and the five most frequent words.
6. Search for a word without case sensitivity.
7. Extract email IDs using a regular expression.
8. Save a report containing the analysis and the current date and time.

## Project structure

```text
Text-File-Analyzer/
├── main.py
├── text_utils.py
├── sample.txt
├── backup.txt
├── report.txt
├── requirements.txt
└── README.md
```

`main.py` contains the `TextFileAnalyzer` class, file operations and menu. `text_utils.py` is the user-defined module containing the word-cleaning and word-analysis functions.

## Requirements

- Python 3.8 or later
- No external packages are required. The project uses Python standard-library modules: `re`, `datetime`, `shutil`, `pathlib` and `collections`.

## Run the application

Open a terminal in this project folder and run:

```bash
python main.py
```

When prompted, enter:

```text
sample.txt
```

Select a menu option from 1 to 8. Enter 0 to exit.

## Sample file

The included `sample.txt` contains several sentences and three fictional email IDs for testing.

## Counting rules and method

- All words are converted to lowercase, so `Python` and `python` are counted as the same word.
- Email IDs are extracted and removed before word counting.
- Punctuation is excluded when words are extracted.
- Unique words are displayed alphabetically.
- Word frequencies are calculated with `collections.Counter` in the helper module.
- Character count uses the original file text, including spaces and newline characters.
- Line count uses the original file's line breaks.
- Empty input files are rejected with a clear message.
- The program checks that a backup or report destination is not the original file and does not overwrite an existing destination.

## Project method

1. Read the selected UTF-8 text file.
2. Extract email IDs using a regular expression.
3. Remove email IDs from the text used for word analysis.
4. Clean the remaining text and calculate word statistics.
5. Provide the results through a repeating menu.
6. Save a timestamped report when requested.

## Results

Run the program with `sample.txt` to see the actual output. The menu displays the file, statistics, unique words, frequencies, search results and extracted email addresses. The backup and report files are created when their respective menu options are selected.

## Conclusion

The project demonstrates Python file handling, string processing, regular expressions, dictionaries, lists, functions, classes, modules and exception handling. It automates common text-file analysis tasks and preserves the original input file.

## GitHub upload

```bash
git init
git add .
git commit -m "Add Text File Analyzer mini project"
git branch -M main
git remote add origin YOUR_GITHUB_REPOSITORY_URL
git push -u origin main
```
