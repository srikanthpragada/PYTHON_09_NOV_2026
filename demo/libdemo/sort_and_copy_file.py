source_filename = "names.txt"

with open(source_filename, "rt") as f:
    lines = f.readlines()

primary,extension = source_filename.split(".")
target_filename = f"{primary}_sorted.{extension}"

with open(target_filename, "wt") as f:
    for line in sorted(lines):
        f.write(line)




