import os, shutil

shutil.copy("a.txt", "b.txt")
shutil.copy2("a.txt", "c.txt")

os.rename("b.txt", "renamed.txt")

if os.path.exists("renamed.txt"):
    os.remove("renamed.txt")