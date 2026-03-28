import os

os.makedirs("dir/subdir", exist_ok=True)

print(os.listdir("dir"))

for root, dirs, files in os.walk("dir"):
    print(root, files)