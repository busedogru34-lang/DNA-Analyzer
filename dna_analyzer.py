while True:
    print("===== DNA ANALYZER =====\n\n1. Enter DNA sequence\n2. Exit")
    option = input("Choose an option:")

    if option == "1":
        dna = input("Enter DNA:")
        dna = dna.upper()
        valid = True
        a = 0
        t = 0
        g = 0
        c = 0
        for base in dna :
            if base == "A":
                a += 1
            elif base == "T":
                t += 1
            elif base == "G":
                g += 1
            elif base == "C":
                c += 1
            else:
                print("Invalid DNA sequence")
                valid = False
                break
        if valid:
            print(f"A:{a}, T:{t}, G:{g}, C:{c}")
        else:
            continue

    elif option == "2":
        print("Goodbye")
        break
    else:
        print("Invalid choice")
