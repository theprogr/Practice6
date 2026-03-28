# write
with open("file.txt", "w") as f:
    f.write("Hello\n")

# append
with open("file.txt", "a") as f:
    f.write("World\n")

# exclusive
with open("new.txt", "x") as f:
    f.write("New file")

# writelines
with open("list.txt", "w") as f:
    f.writelines(["A\n", "B\n"])