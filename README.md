# FASTA Analyzer

A Python-based bioinformatics tool for analyzing DNA sequences stored in FASTA files.

## Overview

This project reads DNA sequences from FASTA files and performs basic genomic analysis, including nucleotide frequency calculation, GC-content analysis, and sequence visualization.

The tool was tested on real genomic data from the Ensembl Human Genome Project, including Human Chromosome 21 (GRCh38).

---

## Features

* Parse FASTA files
* Validate DNA sequences (A, T, G, C, N)
* Calculate sequence length
* Compute nucleotide frequencies
* Calculate GC and AT content
* Display sequence preview
* Generate nucleotide frequency bar charts
* Generate nucleotide composition pie charts
* Save visualizations as PNG images

---

## Technologies Used

* Python
* Regular Expressions (re)
* Collections (Counter)
* Matplotlib

---

## Project Structure

```text
FASTA-Analyzer/
│
├── fasta_analyzer.py
├── sample.fasta
├── requirements.txt
├── README.md
│
└── screenshots/
    ├── nucleotide_frequency.png
    └── nucleotide_composition.png
```

---

## Example Output

Sequence ID:
Human Chromosome 21

Length:
46,709,983 bp

GC Content:
35.14%

AT Content:
64.86%

---

## Screenshots

### Nucleotide Frequency

![Frequency Plot](screenshots/nucleotide_frequency.png)

### Nucleotide Composition

![Composition Plot](screenshots/nucleotide_composition.png)

---

## Dataset

Human Chromosome 21 FASTA sequence obtained from Ensembl (GRCh38 reference genome).

---

## Challenges Encountered

### 1. Processing Large Genomic Datasets

The project was tested on Human Chromosome 21 from the Ensembl GRCh38 reference genome, containing approximately 46.7 million base pairs.

### 2. Performance Bottleneck During FASTA Parsing

Initially, DNA sequences were constructed using repeated string concatenation:

```python
sequence += line
```

This approach became extremely slow for chromosome-scale datasets because Python strings are immutable, causing repeated memory allocations and copying.

### Solution

The parser was optimized by storing sequence fragments in a list and joining them once after file reading:

```python
sequence_parts.append(line)
sequence = "".join(sequence_parts)
```

This significantly improved performance and enabled efficient processing of large genomic sequences.

### 3. Handling Ambiguous Nucleotides

Real genomic FASTA files often contain the character `N`, representing unknown or unresolved nucleotides.

The validation logic was updated to support:

* A (Adenine)
* T (Thymine)
* G (Guanine)
* C (Cytosine)
* N (Unknown base)

allowing the analyzer to work with real-world genomic datasets.

### 4. Managing Large Output

Printing an entire chromosome sequence would generate tens of millions of characters in the terminal.

To improve usability, the analyzer displays only a short sequence preview while performing statistical analysis on the complete dataset.

---

## Future Improvements

* Multiple FASTA sequence support
* DNA to RNA transcription module
* Reverse complement generation
* Codon analysis
* Machine-learning-ready feature extraction

---

## Author

Zoya
