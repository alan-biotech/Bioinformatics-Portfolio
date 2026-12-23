
import csv
from Bio import SeqIO
from Bio.SeqUtils.ProtParam import ProteinAnalysis

# Read protein sequence from FASTA file
fasta_path = "data/alpha_amylase.fasta"

record = SeqIO.read(fasta_path, "fasta")
sequence = str(record.seq)

# Analyze protein
protein = ProteinAnalysis(sequence)

# Calculate properties
length = len(sequence)
molecular_weight = protein.molecular_weight()
isoelectric_point = protein.isoelectric_point()
amino_acid_composition = protein.amino_acids_percent

# Display results
print("PROTEIN SEQUENCE ANALYSIS")
print("-------------------------")
print(f"Protein ID: {record.id}")
print(f"Description: {record.description}")
print(f"Length: {length} amino acids")
print(f"Molecular weight: {molecular_weight:.2f} Da")
print(f"Isoelectric point: {isoelectric_point:.2f}")

print("\nAmino acid composition:")
for amino_acid, percentage in amino_acid_composition.items():
    print(f"{amino_acid}: {percentage:.2f}%")
# Export results to CSV
csv_path = "results/protein_analysis.csv"

with open(csv_path, "w", newline="", encoding="utf-8") as csvfile:
    writer = csv.writer(csvfile)

    writer.writerow(["Category", "Metric", "Value", "Unit"])

    writer.writerow(["General", "Protein ID", record.id, ""])
    writer.writerow(["General", "Description", record.description, ""])
    writer.writerow(["General", "Length", length, "amino acids"])
    writer.writerow(["General", "Molecular weight", round(molecular_weight, 2), "Da"])
    writer.writerow(["General", "Isoelectric point", round(isoelectric_point, 2), ""])

    for amino_acid, percentage in amino_acid_composition.items():
        writer.writerow(["Composition", amino_acid, round(percentage, 2), "%"])

print(f"\nResults exported successfully to: {csv_path}")