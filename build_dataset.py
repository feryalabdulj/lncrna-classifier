import csv

# ---------- READ SEQUENCES ----------
def read_sequences(filename):

    with open(filename, "r") as file:
        content = file.read().strip()

    sequences = content.split("\n\n")

    cleaned_sequences = []

    for seq in sequences:

        seq = seq.replace("\n", "")
        seq = seq.replace(" ", "")
        seq = seq.upper()

        cleaned_sequences.append(seq)

    return cleaned_sequences


# ---------- GC CONTENT ----------
def gc_content(sequence):

    g_count = sequence.count("G")
    c_count = sequence.count("C")

    gc = ((g_count + c_count) / len(sequence)) * 100

    return round(gc, 2)


# ---------- COUNT K-MERS ----------
def count_kmer(sequence, kmer):

    return sequence.count(kmer)


# ---------- LOAD RNA FILES ----------
lncrna_sequences = read_sequences("data/lncrna_sequences.txt")

mrna_sequences = read_sequences("data/mrna_sequences.txt")


# ---------- CREATE CSV DATASET ----------
with open("data/rna_features.csv", "w", newline="") as csvfile:

    writer = csv.writer(csvfile)

    writer.writerow([
        "length",
        "gc_content",
        "AA_count",
        "AT_count",
        "label"
    ])

    # lncRNA = 0
    for seq in lncrna_sequences:

        writer.writerow([
            len(seq),
            gc_content(seq),
            count_kmer(seq, "AA"),
            count_kmer(seq, "AT"),
            0
        ])

    # mRNA = 1
    for seq in mrna_sequences:

        writer.writerow([
            len(seq),
            gc_content(seq),
            count_kmer(seq, "AA"),
            count_kmer(seq, "AT"),
            1
        ])


print("Dataset created successfully!")