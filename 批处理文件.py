import os
import sys


def main():
    folder_path = r"C:\Users\40564\Desktop\骨传导咪头鸡蛋检测数据\micro crack egg"

    if not os.path.isdir(folder_path):
        print(f"错误：文件夹不存在 - {folder_path}")
        input("按回车键退出...")
        sys.exit(1)

    # 获取所有.wav文件
    try:
        all_wavs = [f for f in os.listdir(folder_path) if f.lower().endswith('.wav')]
    except PermissionError:
        print("错误：没有权限访问该文件夹")
        input("按回车键退出...")
        sys.exit(1)

    if not all_wavs:
        print("警告：文件夹中没有找到.wav文件")
        input("按回车键退出...")
        sys.exit(0)

    # 按修改时间排序（时间早的在前）
    all_wavs.sort(key=lambda f: os.path.getmtime(os.path.join(folder_path, f)))

    total = len(all_wavs)
    print(f"找到 {total} 个.wav文件，按修改时间排序。")

    # 第一步：重命名为临时唯一文件名（避免冲突）
    temp_names = []
    for i, old_name in enumerate(all_wavs, start=1):
        # 临时文件名格式：__temp_001.wav（确保不会与任何现有文件名冲突）
        temp_name = f"__temp_{i:03d}.wav"
        temp_names.append(temp_name)

    # 执行临时重命名
    print("\n第一步：临时重命名（避免冲突）...")
    success_temp = 0
    for old, temp in zip(all_wavs, temp_names):
        old_path = os.path.join(folder_path, old)
        temp_path = os.path.join(folder_path, temp)
        try:
            os.rename(old_path, temp_path)
            print(f"  {old} -> {temp}")
            success_temp += 1
        except Exception as e:
            print(f"  失败：{old} -> {temp}，错误：{e}")
            # 如果有失败，终止程序（避免部分重命名导致混乱）
            print("临时重命名失败，程序终止。请检查文件是否被占用。")
            input("按回车键退出...")
            sys.exit(1)

    print(f"临时重命名完成，共处理 {success_temp} 个文件。")

    # 第二步：将临时文件按规则重命名为最终名称
    print("\n第二步：按规则重命名为最终名称...")
    final_names = []
    for idx in range(total):
        group = idx // 6 + 1  # 组号从1开始
        num = idx % 6 + 1  # 序号1~6
        final_name = f"骨传导micro crack egg{group}-{num}.wav"
        final_names.append(final_name)

    success_final = 0
    for temp, final in zip(temp_names, final_names):
        temp_path = os.path.join(folder_path, temp)
        final_path = os.path.join(folder_path, final)
        try:
            os.rename(temp_path, final_path)
            print(f"  {temp} -> {final}")
            success_final += 1
        except Exception as e:
            print(f"  失败：{temp} -> {final}，错误：{e}")
            print("最终重命名失败，程序终止。临时文件未被清理，请手动处理。")
            input("按回车键退出...")
            sys.exit(1)

    print(f"\n全部完成！成功重命名 {success_final} 个文件。")
    print("命名规则：骨传导good egg组号-序号（每组6个，共{}组）".format((total + 5) // 6))
    input("按回车键退出...")


if __name__ == "__main__":
    main()