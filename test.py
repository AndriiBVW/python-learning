length = 15
for x in range(length):
    line = ""
    for _ in range(length - x + 1):
        line = line + "_"
    for _ in range(x * 2 + 1):
        line = line + "x"
    for _ in range(length - x + 1):
        line = line + "_"

    print(line)
