import os, shutil

shutil.move("a.txt", "folder/a.txt")
shutil.copy("a.txt", "folder/a.txt")

for f in os.listdir("folder"):
    if f.endswith(".txt"):
        print(f)

shutil.copytree("folder", "backup", dirs_exist_ok=True)