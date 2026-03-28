with open("sample.txt", "w") as f:
    f.write("Line 1\nLine 2\nLine 3\n")

# read()
with open("sample.txt") as f:
    print(f.read())

# readline()
with open("sample.txt") as f:
    while (line := f.readline()):
        print(line.strip())

# readlines()
with open("sample.txt") as f:
    print(f.readlines())

# iterate
with open("sample.txt") as f:
    for line in f:
        print(line.strip())