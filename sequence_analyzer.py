
from collections import Counter
import sys

def read_fasta(filename):
    sequences = {}
    header = None
    sequence = []

    with open(filename, "r") as file:
        for line in file:
            line = line.strip()

            if not line:
                continue

            if line.startswith(">"):
                if header is not None:
                    sequences[header] = "".join(sequence)
                header = line[1:]
                sequence = []
            else:
                sequence.append(line.upper())

        if header is not None:
            sequences[header] = "".join(sequence)

    return sequences


def analyze_sequence(sequence):
    counts = Counter(sequence)
    length = len(sequence)
    gc = counts["G"] + counts["C"]
    gc_content = (gc / length * 100) if length else 0
    other = length - sum(counts[b] for b in "ATGC")

    return length, gc_content, counts, other


filename = sys.argv[1] if len(sys.argv) > 1 else "sequence.fasta.txt"

sequences = read_fasta(filename)

with open("output.txt", "w") as output:
    for name, sequence in sequences.items():
        length, gc, counts, other = analyze_sequence(sequence)

        result = (
            f"Sequence: {name}\n"
            f"Length: {length}\n"
            f"GC content: {gc:.2f}%\n"
            f"Composition: A={counts['A']}, T={counts['T']}, "
            f"G={counts['G']}, C={counts['C']}\n"
            f"Other characters: {other}\n\n"
        )

        print(result)
        output.write(result)

print("Analysis completed!")
