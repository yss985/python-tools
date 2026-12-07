import os

folder = r"C:\windows"
prefix = ""
ok_ext = [".ma", ".mb", ".fbx"]

files = os.listdir(folder)
i = 0
total = 0
bad = 0

while i < len(files):
    name = files[i]
    path = os.path.join(folder, name)

    if not os.path.isfile(path):
        i = i + 1
        continue

    total = total + 1
    ext = os.path.splitext(name)[1].lower()

    if not name.startswith(prefix):
        print("[不合格]", name, "缺少前缀", prefix)
        bad = bad + 1
    elif ext not in ok_ext:
        print("[不合格]", name, "扩展名不允许", ext)
        bad = bad + 1
    else:
        print("[合格]", name)

    i = i + 1

print("共检查", total, "个，不合格", bad)