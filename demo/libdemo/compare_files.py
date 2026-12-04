def comparefiles(file1, file2):
    with open(file1, "rt") as f1, open(file2, "rt") as f2:
        lineno = 1
        while True:
            line1 = f1.readline()
            line2 = f2.readline()
            if line1 == line2:
                if line1 == "":  # whether we reached EOF
                    print("Files are same!")
                    return
                lineno += 1
                continue

            # found lines that do not match.
            # now find out at which char they do not match
            charpos = 1
            for ch1, ch2 in zip(line1, line2):
                if ch1 != ch2:
                    print(f'Mismatch at line {lineno} and char {charpos}')
                    return
                charpos += 1

            # lines have different length
            if len(line1) != len(line2):
                print(f'Mismatch at line {lineno} and char {charpos}')
                return


comparefiles("names.txt", "names2.txt")
