import os
import shutil                           

folder = r"D:\test"

rules = {
    ".jpg": "图片",  ".png": "图片",
    ".mp4": "视频",
    ".ma":  "模型",  ".fbx": "模型",
    ".txt": "文档",  ".pdf": "文档",
}

files = os.listdir(folder)
i = 0

while i < len(files):
    name = files[i]
    old_path = os.path.join(folder, name)

    if not os.path.isfile(old_path):
        i = i + 1
        continue

    ext = os.path.splitext(name)[1].lower()
    target = rules.get(ext, "其他")
    target_dir = os.path.join(folder, target)

    if not os.path.isdir(target_dir):
        os.mkdir(target_dir)

    new_path = os.path.join(target_dir, name)
    shutil.move(old_path, new_path)
    print(name, "->", target)
    i = i + 1

print("完成")