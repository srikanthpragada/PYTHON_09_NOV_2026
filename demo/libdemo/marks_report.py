# Marks Report

f = open("marks.txt", "rt")

for line in f.readlines():
    if len(line.strip()) < 1:
        continue  # ignore blank line

    parts = line.strip().split(',')
    name = parts[0]
    # marks = list(map(int, parts[1:]))
    marks = [int(m) for m in parts[1:] if m.isdigit() and 0 <= int(m) <= 100]
    # print(marks)
    max_marks = max(marks)
    min_marks = min(marks)
    total = sum(marks)
    avg = total / len(marks)

    print(f"{name:20}  {total:3} {avg:5.2f}  {min_marks:2} {max_marks:2}")

f.close()
