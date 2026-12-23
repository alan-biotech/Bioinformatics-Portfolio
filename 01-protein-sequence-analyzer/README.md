
# Protein Sequence Analyzer

## Project Overview

This project is a Python-based bioinformatics tool designed to analyze protein sequences using Biopython.

The program reads protein sequences from FASTA files and calculates basic physicochemical properties.

## Scientific Case Study

- Protein: Alpha-amylase
- Organism: Bacillus licheniformis
- UniProt accession: P06278
- Data format: FASTA

## Analyses Performed

- Protein sequence length
- Molecular weight estimation
- Theoretical isoelectric point
- Amino acid composition

## Technologies

- Python 3.14.5
- Biopython 1.89
- FASTA

## Project Structure

```text
01-protein-sequence-analyzer/
├── data/
│   └── alpha_amylase.fasta
├── src/
│   └── analyzer.py
├── results/
├── docs/
└── README.md
```

## How to Run

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

Run the analyzer from the project directory:

```bash
python src/analyzer.py
```

## Limitations

The calculated molecular weight and isoelectric point are theoretical estimates.

They do not represent experimental measurements of the protein.

## Data Source

UniProt:
https://www.uniprot.org/uniprotkb/P06278/entry

## Author

Biotechnology Student | Aspiring Bioinformatician
