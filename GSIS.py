print("\n╔══════════════════════════════════════════════╗")
print("║     GENOMIC SEQUENCE INTELLIGENCE - GSIS     ║")
print("╚══════════════════════════════════════════════╝")

#==================== DATASET LOADING ====================

with open("GSIS_DNA_DATASET.txt", "r") as file:
    dna_file = file.readlines()

#==================== DATA CLEANING ====================

clean_sequences = []

for sequence in dna_file:
    sequence = sequence.strip().replace(" ", "").upper()
    clean_sequences.append(sequence)

#==================== EMPTY RECORD IDENTIFICATION ====================

empty_records = []
usable_records = []

for sequence in clean_sequences:
    if sequence == "":
        empty_records.append(sequence)
    else:
        usable_records.append(sequence)

#==================== DNA VALIDATION ====================

validators = "AGTC"
valid_sequences = []
invalid_sequences = []

for sequence in usable_records:
    for base in sequence:
        if base not in validators:
            invalid_sequences.append(sequence)
            break
    else:
        valid_sequences.append(sequence)

#==================== DUPLICATE IDENTIFICATION ====================

unique_sequences = []
duplicate_sequences = []

for sequence in valid_sequences:
    if sequence not in unique_sequences:
        unique_sequences.append(sequence)
    else:
        duplicate_sequences.append(sequence)

#==================== SEQUENCE STATISTICS ====================

sequence_lengths = []

for sequence in unique_sequences:
    sequence_lengths.append(len(sequence))

total_sequences = len(sequence_lengths)
total_bases = sum(sequence_lengths)
longest_sequence = max(sequence_lengths)
shortest_sequence = min(sequence_lengths)
mean_length = total_bases / total_sequences

#==================== NUCLEOTIDE COUNTING FUNCTION ====================

def count_nucleotides(sequence):
    sequence_length = len(sequence)

    adenine_count = sequence.count("A")
    guanine_count = sequence.count("G")
    thymine_count = sequence.count("T")
    cytosine_count = sequence.count("C")

    gc_percentage = ((guanine_count + cytosine_count) / sequence_length) * 100
    at_percentage = ((adenine_count + thymine_count) / sequence_length) * 100

    result = {
        "Adenine" : adenine_count,
        "Guanine" : guanine_count,
        "Thymine" : thymine_count,
        "Cytosine" : cytosine_count,
        "GC content" : gc_percentage,
        "AT content" : at_percentage,
    }
    return result

#========== DATASET WIDE NUCLEOTIDE ANALYSIS ==========

total_adenine = 0
total_guanine = 0
total_thymine = 0
total_cytosine = 0

for sequence in unique_sequences:
    nucleotide_count = count_nucleotides(sequence)

    total_adenine += nucleotide_count["Adenine"]
    total_guanine += nucleotide_count["Guanine"]
    total_thymine += nucleotide_count["Thymine"]
    total_cytosine += nucleotide_count["Cytosine"]

total_gc = total_guanine + total_cytosine
total_at = total_adenine + total_thymine

total_gc_percentage = (total_gc / total_bases) * 100
total_at_percentage = (total_at / total_bases) * 100

#==================== GC CONTENT CLASSIFICATION ====================

low_gc_content = []
moderate_gc_content = []
high_gc_content = []

for sequence in unique_sequences:
    nucleotide_count = count_nucleotides(sequence)
    gc_percentage = nucleotide_count["GC content"]

    if gc_percentage <= 40:
        low_gc_content.append(sequence)
        classification = "Low GC Content"
    elif gc_percentage <= 60:
        moderate_gc_content.append(sequence)
        classification = "Moderate GC Content"
    else:
        high_gc_content.append(sequence)
        classification = "High GC Content"

#==================== REPORT GENERATION ====================

with open("GSIS_REPORT.txt", "w") as report:
    report.write("==============================================")
    report.write("\n     GENOMIC SEQUENCE INTELLIGENCE - GSIS     ")
    report.write("\n==============================================\n")

    report.write("\n\t\tDATA QUALITY")
    report.write("\n\t=====================\n")

    report.write(f"\nRecords loaded             {len(dna_file):>6}")
    report.write(f"\nEmpty records              {len(empty_records):>6}")
    report.write(f"\nInvalid sequences          {len(invalid_sequences):>6}")
    report.write(f"\nDuplicate sequences        {len(duplicate_sequences):>6}")
    report.write(f"\nUnique valid sequences     {len(unique_sequences):>6}\n")

    report.write("\n\t\tSEQUENCE STATISTICS")
    report.write("\n\t=============================\n")

    report.write(f"\nTotal sequences            {total_sequences:>6}")
    report.write(f"\nTotal bases                {total_bases:>6,} bp")
    report.write(f"\nShortest sequence          {shortest_sequence:>6} bp")
    report.write(f"\nLongest sequence           {longest_sequence:>6} bp")
    report.write(f"\nMean length                {mean_length:>6.2f} bp\n")

    report.write("\n\t\tNUCLEOTIDE COMPOSITION")
    report.write("\n\t===============================\n")

    report.write(f"\nAdenine (A): {total_adenine:>10}")
    report.write(f"\nGuanine (G): {total_guanine:>10}")
    report.write(f"\nThymine (T): {total_thymine:>10}")
    report.write(f"\nCytosine (C): {total_cytosine:>9}")

    report.write(f"\n\nGC CONTENT: {total_gc_percentage:>10.2f}%")
    report.write(f"\nAT CONTENT: {total_at_percentage:>10.2f}%\n")

    report.write("\n\t\tGC CONTENT CLASSIFICATION")
    report.write("\n\t==================================\n")

    report.write(f"\nGC content: {len(low_gc_content):>14}")
    report.write(f"\nModerate GC content: {len(moderate_gc_content):>5}")
    report.write(f"\nHigh GC content: {len(high_gc_content):>9}\n")
    report.write("\n\t\t====== ANALYSIS SUCCESSFUL! ======")

#==================== FINAL REPORT ====================

print("\nDATA QUALITY")
print("─" * 46)
print(f"Records loaded             {len(dna_file):>6}")
print(f"Empty records              {len(empty_records):>6}")
print(f"Invalid sequences          {len(invalid_sequences):>6}")
print(f"Duplicate sequences        {len(duplicate_sequences):>6}")
print(f"Unique valid sequences     {len(unique_sequences):>6}")

print("\nSEQUENCE STATISTICS")
print("─" * 46)
print(f"Total sequences            {total_sequences:>6}")
print(f"Total bases                {total_bases:>6,} bp")
print(f"Shortest sequence          {shortest_sequence:>6} bp")
print(f"Longest sequence           {longest_sequence:>6} bp")
print(f"Mean length                {mean_length:>6.2f} bp")

print("\nNUCLEOTIDE COMPOSITION")
print("─" * 46)

print(f"Adenine (A): {total_adenine:>10}")
print(f"Guanine (G): {total_guanine:>10}")
print(f"Thymine (T): {total_thymine:>10}")
print(f"Cytosine (C): {total_cytosine:>9}")

print(f"\nGC CONTENT: {total_gc_percentage:>9.2f}%")
print(f"AT CONTENT: {total_at_percentage:>9.2f}%")

print("\nGC CONTENT CLASSIFICATION")
print("─" * 46)

print(f"Low GC content: {len(low_gc_content):>10}")
print(f"Moderate GC content: {len(moderate_gc_content):>5}")
print(f"High GC content: {len(high_gc_content):>9}\n")
print("\t\t────── ANALYSIS SUCCESSFUL! ──────")