

def main(): 
    sequence = input("DNA:")
    sequence = sequence.upper()

    if validation_seq(sequence):
        count = count_bases(sequence)
        gc = calculate_gc(count)
        print(count)
        print(f"GC percentage: {gc:.2f}")

    else:
        print("Invalid DNA sequence")


def validation_seq(sequence):
    if len(sequence) == 0:
        return False
    
    for base in sequence:
        if base not in "ATGC":
            return False
    return True

def count_bases(sequence):
    counts ={}
    a_count = 0
    t_count = 0
    g_count = 0
    c_count = 0

    for base in sequence:
        if base == "A":
            a_count += 1
        elif base == "T":
            t_count += 1
        elif base == "G":
            g_count += 1
        elif base =="C":
            c_count += 1
    counts["A"] = a_count
    counts["T"] = t_count
    counts["G"] = g_count
    counts["C"] = c_count
    return counts

def calculate_gc(counts):
    gc = (counts["G"] + counts["C"]) / sum(counts.values()) * 100
    return gc

    




main()