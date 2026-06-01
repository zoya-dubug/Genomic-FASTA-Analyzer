import re
import sys
from collections import Counter
import matplotlib.pyplot as plt

filename = input("Enter FASTA File Name: ")

try:
    with open(filename, "r") as file:
        header = ""
        sequence_parts = []

        for line in file:
            line = line.strip()

            if not line:
                continue

            if line.startswith(">"):
                header = line[1:]
            else:
                sequence_parts.append(line)

    sequence = "".join(sequence_parts)

except FileNotFoundError:
    sys.exit("FASTA file not found.")

# Convert to uppercase
sequence = sequence.upper()

# Validate sequence
if re.search(r'[^ATGCN]+', sequence):
    sys.exit("Invalid DNA sequence found in FASTA file.")

if len(sequence) == 0:
    sys.exit("Empty FASTA file.")

# Basic Information
print(f"\nSequence ID: {header}")
print(f"Length: {len(sequence):,} bp")

print("\nSequence Preview (First 100 Bases):")
print(sequence[:100] + "...")

# Nucleotide Frequency
frequency = Counter(sequence)

print("\nNucleotide Frequency:")

for nucleotide in "ATGCN":
    count = frequency[nucleotide]
    percentage = (count / len(sequence)) * 100

    print(
        f"{nucleotide}: "
        f"{count:,} ({percentage:.2f}%)"
    )

# GC and AT Content
valid_bases = (
    frequency["A"] +
    frequency["T"] +
    frequency["G"] +
    frequency["C"]
)

GC_content = (
    (frequency["G"] + frequency["C"])
    / valid_bases
) * 100

AT_content = (
    (frequency["A"] + frequency["T"])
    / valid_bases
) * 100

print(f"\nGC Content: {GC_content:.2f}%")
print(f"AT Content: {AT_content:.2f}%")

# Bar Chart
plt.figure(figsize=(8, 5))

plt.bar(
    frequency.keys(),
    frequency.values()
)

plt.title("Nucleotide Frequency")
plt.xlabel("Nucleotide")
plt.ylabel("Count")

plt.tight_layout()

plt.savefig(
    "screenshots/nucleotide_frequency.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

# Pie Chart
labels = frequency.keys()
sizes = frequency.values()

plt.figure(figsize=(6, 6))

plt.pie(
    sizes,
    labels=labels,
    autopct="%1.1f%%"
)

plt.title("Nucleotide Composition")

plt.tight_layout()

plt.savefig(
    "screenshots/nucleotide_composition.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("\nAnalysis completed successfully.")