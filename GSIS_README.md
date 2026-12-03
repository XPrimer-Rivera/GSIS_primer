# Genomic Sequence Intelligence System (GSIS)

**A Python-based DNA sequence processing and analysis tool.**

GSIS is a Python bioinformatics project designed to process DNA sequence datasets, perform basic sequence quality checks, calculate nucleotide composition, analyse sequence lengths, classify sequences by GC content, and generate an analytical report.

## 1. Project Overview

DNA sequence datasets may contain inconsistencies such as lowercase characters, unnecessary spaces, empty records, invalid nucleotide symbols, and duplicate sequences.

GSIS uses a simple processing pipeline to clean, validate, and analyse DNA sequences before generating a consolidated report.

## 2. Features

### Data Loading
- Reads DNA sequences from a text file.
- Counts the total number of records loaded.

### Data Cleaning
- Removes leading and trailing whitespace.
- Removes ordinary spaces within sequences.
- Converts all sequences to uppercase.

### Sequence Quality Control
- Identifies empty records.
- Separates usable records from empty records.
- Validates sequences using the DNA nucleotide alphabet: A, T, G, and C.
- Separates valid and invalid sequences.
- Identifies duplicate valid sequences.

### Sequence Statistics
Calculates:
- Number of unique valid sequences.
- Total number of nucleotide bases.
- Longest sequence.
- Shortest sequence.
- Mean sequence length.

### Nucleotide Composition Analysis
Calculates the total occurrences of adenine (A), thymine (T), guanine (G), and cytosine (C), as well as overall GC and AT content percentages.

### GC Content Classification

Classifies unique valid sequences into three categories:

| Classification | GC Content |
|---|---|
| Low | Below 40% |
| Moderate | 40% to below 60% |
| High | 60% and above |

### Report Generation
- Displays a consolidated analytical report in the terminal.
- Saves the report to `GSIS_REPORT.txt`.

## 3. Project Structure

```text
GSIS/
├── GSIS.py
├── DNA_DATASET.txt
├── GSIS_REPORT.txt
└── GSIS_README.md
```

- `GSIS.py` — Python source code.
- `DNA_DATASET.txt` — Input DNA sequence dataset.
- `GSIS_REPORT.txt` — Generated analytical report.
- `GSIS_README.md` — Project documentation.

`GSIS_REPORT.txt` is generated when the program runs successfully.

## 4. Requirements

- Python 3.x
- A text editor or Python IDE.
- A DNA dataset named `DNA_DATASET.txt`.

No external Python libraries are required for the current version.

## 5. How to Run

1. Download or clone the repository.
2. Place `GSIS.py` and `DNA_DATASET.txt` in the same directory.
3. Open a terminal in the project directory.
4. Run:

```bash
python GSIS.py
```

The program displays the analytical report and generates `GSIS_REPORT.txt` in the project directory.

## 6. Dataset Information

The dataset used in this project is synthetic and was created for programming, testing, and demonstration purposes.

It contains varied records to test the program's handling of:
- Lowercase sequences.
- Whitespace.
- Empty records.
- Invalid nucleotide characters.
- Duplicate sequences.
- Sequences of different lengths.

The dataset does not represent experimentally obtained biological samples.

## 7. Current Limitations

GSIS v1.0 is a foundational DNA sequence analysis tool.

The current version:
- Supports DNA sequences containing A, T, G, and C.
- Does not support ambiguous nucleotide codes such as N, R, or Y.
- Does not perform DNA sequence alignment.
- Does not identify genes or mutations.
- Does not perform sequence similarity searches.
- Does not conduct phylogenetic analysis.
- Does not establish biological function or clinical significance.

## 8. Future Development

Potential improvements include:
- Detailed sequence-level reports.
- CSV export for spreadsheet analysis.
- DNA sequence length and GC-content visualizations.
- Improved input validation and error handling.
- Support for FASTA-formatted sequence files.
- Additional sequence analysis features.

## 9. Project Objective

The objective of GSIS is to demonstrate how Python programming techniques can be applied to biological data processing and introductory bioinformatics.

---

**Project:** Genomic Sequence Intelligence System (GSIS)  
**Version:** 1.0  
**Language:** Python  
**Domain:** Bioinformatics / Computational Biology
