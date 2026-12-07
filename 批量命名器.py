import os

folder = r"C:\windows"
prefix = "chr_"
start = 1

if not os.path.isdir(folder):
    print(f"错误：文件夹不存在或不是文件夹 -> {folder}")
else:
    all_files = os.listdir(folder)
    files = []
    i = 0
    while i < len(all_files):
        f = all_files[i]
        full_path = os.path.join(folder, f)
        if os.path.isfile(full_path):
            files.append(f)
        i = i + 1
    files.sort()
    if len(files) == 0:
        print("文件夹里没有文件，什么也没做")
    else:
        rename_list = []
        count = start
        j = 0
        while j < len(files):
            name = files[j]
            old_path = os.path.join(folder, name)
            ext = os.path.splitext(name)[1]
            new_name = f"{prefix}{count:03d}{ext}"
            new_path = os.path.join(folder, new_name)
            rename_list.append((old_path, new_path, name, new_name))
            count = count + 1
            j = j + 1

        print("====预览列表====")
        k = 0

        while k < len(rename_list):
            _, _, oldname, newname = rename_list[k]
            print(f"{oldname}  ->  {newname}")
            k = k + 1

        ok = input("确认开始改名？输入 y 确认：")
        if ok.lower() == "y":
            success = 0
            skipped = 0
            failed = 0
            m = 0
            while m < len(rename_list):
                old_path, new_path, oldname, newname = rename_list[m]

                if old_path == new_path:
                    print(f"跳过：{oldname} 名字本来就一样")
                    skipped = skipped + 1
                    m = m + 1
                    continue

                if os.path.exists(new_path):
                    print(f"跳过：{newname} 已存在，避免覆盖")
                    skipped = skipped + 1
                    m = m + 1
                    continue

                try:
                    os.rename(old_path, new_path)
                    print(f"{oldname} -> {newname}")
                    success = success + 1
                except OSError as e:
                    print(f"失败：{oldname} -> {newname}，原因：{e}")
                    failed = failed + 1

                m = m + 1

            print(f"\n完成：成功{success}，跳过{skipped}，失败{failed}")   
        else:
            print("已取消，没有修改任何文件")