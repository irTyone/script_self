# coding=gbk
import os
import re

# ---------- 配置 ----------
FOLDER = r"h:\images\output_image"   # <- 改为你的文件夹路径（也可用相对路径）
DRY_RUN = True                       # True = 仅打印预览，不实际重命名；改为 False 才会执行重命名
OVERWRITE = False                    # 如果目标文件名已存在，是否覆盖（False = 跳过）
# -------------------------

pattern = re.compile(r'^(\d+(?:-\d+)*?)-(.+)$')  # 捕获开头的数字段（包含多个 - ）与后面内容

def new_name_for(name_without_ext):
    """
    返回新的 base name（不包含扩展名），或 None 表示不需要/不能重命名
    """
    m = pattern.match(name_without_ext)
    if not m:
        return None

    prefix = m.group(1)  # 例如 "2-2-13"
    rest = m.group(2)    # 例如 "一种多模态知识抽取方法"（rest 可能包含连字符）

    # 如果已经包含“代表性专利”则跳过（避免重复插入）
    if re.search(r'代表性专利', rest):
        return None

    last_num_str = prefix.split('-')[-1]
    if not last_num_str.isdigit():
        return None

    last_num = int(last_num_str)
    new_num = last_num - 1

    # 根据需要调整：这里当 new_num <= 0 时 跳过（避免 0 或负数）
    if new_num <= 0:
        # 如果你希望允许0或负数，把下面 return 改为返回拼接好的名字
        return None

    return f"{prefix}-代表性专利{new_num}-{rest}"

def main():
    if not os.path.isdir(FOLDER):
        print("错误：指定路径不是文件夹，请检查 FOLDER 设置。")
        return

    files = os.listdir(FOLDER)
    changed = []
    skipped = []

    for fn in files:
        full_old = os.path.join(FOLDER, fn)
        if not os.path.isfile(full_old):
            # 跳过子文件夹
            continue

        name, ext = os.path.splitext(fn)
        new_base = new_name_for(name)
        if not new_base:
            skipped.append(fn)
            continue

        new_fn = new_base + ext
        full_new = os.path.join(FOLDER, new_fn)

        # 避免覆盖已有文件（可根据 OVERWRITE 修改）
        if os.path.exists(full_new) and not OVERWRITE:
            print(f"跳过（目标存在）：{fn} -> {new_fn}")
            skipped.append(fn)
            continue

        changed.append((fn, new_fn))

    # 打印预览
    if not changed:
        print("没有发现需要修改的文件（或都被跳过）。")
    else:
        print("将要重命名的文件（共 {} 个）：".format(len(changed)))
        for old, new in changed:
            print(f"  {old}  →  {new}")

    if skipped:
        print("\n已跳过的文件（不符合条件或已含代表性专利/编号≤1 等）：")
        for s in skipped[:20]:
            print("  " + s)
        if len(skipped) > 20:
            print("  ...（共 {} 个）".format(len(skipped)))

    # 执行重命名（如非 dry-run）
    if DRY_RUN:
        print("\n当前为 DRY RUN（未执行任何重命名）。如确认无误，请将 DRY_RUN 改为 False 再运行。")
    else:
        for old, new in changed:
            old_path = os.path.join(FOLDER, old)
            new_path = os.path.join(FOLDER, new)
            try:
                # 若存在同名并允许覆盖，则先删除
                if os.path.exists(new_path) and OVERWRITE:
                    os.remove(new_path)
                os.rename(old_path, new_path)
                print(f"已重命名：{old} -> {new}")
            except Exception as e:
                print(f"重命名失败：{old} -> {new}，原因：{e}")

if __name__ == "__main__":
    main()