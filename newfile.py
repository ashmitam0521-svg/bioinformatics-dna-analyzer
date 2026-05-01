def gc_content(sequence):
    gc = sequence.count('G') + sequence.count('C')
    return (gc / len(sequence)) * 100

def reverse_complement(sequence):
    complement = {
        'A': 'T',
        'T': 'A',
        'G': 'C',
        'C': 'G'
    }
    return ''.join(complement[base] for base in reversed(sequence))

def transcribe(sequence):
    return sequence.replace('T', 'U')

def analyze_dna(sequence):
    sequence = sequence.upper()

    print("\n--- DNA Analysis Report ---")
    print(f"Sequence: {sequence}")
    print(f"Length: {len(sequence)} bp")
    print(f"GC Content: {gc_content(sequence):.2f}%")
    print(f"AT Content: {100 - gc_content(sequence):.2f}%")
    print(f"RNA Transcript: {transcribe(sequence)}")
    print(f"Reverse Complement: {reverse_complement(sequence)}")

dna = input("Enter DNA sequence: ")
analyze_dna(dna)