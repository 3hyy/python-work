# -*- coding: utf-8 -*-
"""生成 20244080115_胡勇彦_hw05.ipynb"""
import os

import nbformat as nbf

nb = nbf.v4.new_notebook()
cells = []

def md(s):
    cells.append(nbf.v4.new_markdown_cell(s))

def code(s):
    cells.append(nbf.v4.new_code_cell(s))

# ---------------- 0. 环境与身份信息 ----------------
md("""# 作业5：UNIX/Linux 命令与文件处理

- 学号：20244080115
- 姓名：胡勇彦
- 运行环境：WSL2 Ubuntu（Python 3.14），通过 `subprocess` 模块驱动 Shell 命令

本作业所有 Shell 命令均在 WSL Ubuntu 中执行，工作目录为 WSL 内的 `~/hw05_work`。""")

code("""import hashlib
import os
import platform
import uuid

# 修改为自己的学号
STUDENT_ID = 20244080115

CONDA_ENV = os.environ.get("CONDA_DEFAULT_ENV")
print(f"[Conda 环境] {CONDA_ENV}")

MACHINE_FP = hashlib.sha256(
    f"{platform.node()}|{platform.machine()}|{platform.system()}|{uuid.getnode()}".encode()
).hexdigest()[:16]
RUN_ID = f"{STUDENT_ID}-{MACHINE_FP}"
print(f"[学号] {STUDENT_ID}")
print(f"[机器指纹] {MACHINE_FP}")
print(f"[RUN_ID] {RUN_ID}")""")

# ---------------- 通用工具 ----------------
md("""## 准备工作：subprocess 执行工具

封装 `run_cmd()`：通过 `subprocess.run(..., shell=True)` 调用 bash，打印执行的命令、标准输出、标准错误和返回码。所有作业文件统一放在 WSL 的 `~/hw05_work` 目录中。""")

code("""import glob
import os
import subprocess

WORK_DIR = os.path.expanduser("~/hw05_work")
os.makedirs(WORK_DIR, exist_ok=True)
os.chdir(WORK_DIR)
print("当前工作目录：", os.getcwd())


def run_cmd(cmd, check=True):
    \"\"\"在 bash 中执行 Shell 命令并返回完成结果。\"\"\"
    print(f"$ {cmd}")
    result = subprocess.run(
        cmd,
        shell=True,
        executable="/bin/bash",
        capture_output=True,
        text=True,
    )
    if result.stdout:
        print(result.stdout, end="" if result.stdout.endswith("\\n") else "\\n")
    if result.stderr:
        print("[stderr]", result.stderr, end="" if result.stderr.endswith("\\n") else "\\n")
    print(f"[returncode] {result.returncode}")
    if check and result.returncode != 0:
        raise RuntimeError(f"命令执行失败：{cmd}")
    return result


# 确认运行环境确实是 Linux
run_cmd("uname -a")
run_cmd("which wget split wc grep sed")""")

# ---------------- 一、文件分割与统计 ----------------
md("""## 一、文件分割与统计

### 1. 下载 Moby Dick 文本

题目给出的是 GitHub 网页（blob）地址，直接 wget 得到的是 HTML 页面，因此使用其对应的 **raw 原始文件地址**下载，保存为 `mobydick.txt`。""")

code("""# 清理旧文件，保证结果可重复
run_cmd("rm -f mobydick.txt x* part-*")

URL = ("https://raw.githubusercontent.com/KDDing/KDDing.github.io/"
       "main/books/data_analysis_slides/moby.txt")
run_cmd(f"wget -q {URL} -O mobydick.txt")
run_cmd("ls -lh mobydick.txt")
run_cmd("head -n 3 mobydick.txt")""")

md("### 2. 按默认方式 split 分割（每 1000 行，前缀 xaa、xab、xac …）")

code("""run_cmd("split mobydick.txt")
run_cmd("ls -1 x*")""")

md("### 3. 用 wc -l 统计原文件及各分片行数")

code("""run_cmd("wc -l mobydick.txt x*")""")

md("""可以看到：原文件共 22655 行；前 22 个分片各 1000 行，最后一个分片为剩余的 655 行（22×1000 + 655 = 22655）。""")

md("### 4. 再次 split，指定输出前缀为 part-，并列出 part-* 文件")

code("""run_cmd("split mobydick.txt part-")
run_cmd("ls -1 part-*")
run_cmd("wc -l part-* | tail -n 3")""")

# ---------------- 二、自动化文本处理 ----------------
md("""## 二、自动化文本处理

### 1. grep 找出所有包含 Mountains 的行，保存到 mobydick.Lines-with-Mountains.txt""")

code("""run_cmd("grep 'Mountains' mobydick.txt > mobydick.Lines-with-Mountains.txt; "
        "wc -l mobydick.Lines-with-Mountains.txt")""")

md("### 2. echo 打印标题，cat 显示文件内容")

code("""run_cmd("echo 'Lines with Mountains:' && cat mobydick.Lines-with-Mountains.txt")""")

md("### 3. sed 将所有 Mountains 替换为 Hills，保存到 mobydick.Lines-with-Hills.txt")

code("""run_cmd("sed 's/Mountains/Hills/g' mobydick.Lines-with-Mountains.txt "
        "> mobydick.Lines-with-Hills.txt")
run_cmd("wc -l mobydick.Lines-with-Hills.txt")""")

md("### 4. echo 打印标题，cat 显示替换后的内容")

code("""run_cmd("echo 'Lines with Hills:' && cat mobydick.Lines-with-Hills.txt")""")

md("""核验：替换后的文件中已不存在 `Mountains`，且 `Hills` 出现的行数与原文件一致。""")

code("""r1 = run_cmd("grep -c 'Mountains' mobydick.Lines-with-Hills.txt || true")
r2 = run_cmd("grep -c 'Hills' mobydick.Lines-with-Hills.txt")
print("替换后残留 Mountains 的行数：", r1.stdout.strip())
print("包含 Hills 的行数：", r2.stdout.strip())""")

# ---------------- 三、文件行处理 ----------------
md("""## 三、文件行处理

### 1. 编写 Shell 脚本 file_row_processing.sh

脚本要求：
1. 开启错误处理，任一命令返回非零退出码立即终止（`set -euo pipefail`）；
2. 定义并使用变量 `input_text=mobydick.txt`、`rows_file=rows.txt`、`output_file=post_processing_file.txt`；
3. 从 `rows.txt` 逐行读取行号，用 `sed -n 'Np'` 从 `mobydick.txt` 提取对应行并显示，同时写入结果文件；
4. 统计实际处理的行数。""")

code("""shell_script = r'''#!/usr/bin/env bash
# 1) 开启错误处理：任一命令失败（或使用未定义变量、管道中途失败）立即终止
set -euo pipefail

# 2) 按题目要求定义变量
input_text=mobydick.txt
rows_file=rows.txt
output_file=post_processing_file.txt

# 输入文件检查
if [[ ! -f "$input_text" ]]; then
    echo "错误：找不到输入文件 $input_text" >&2
    exit 1
fi
if [[ ! -f "$rows_file" ]]; then
    echo "错误：找不到行号文件 $rows_file" >&2
    exit 1
fi

# 清空/新建结果文件
: > "$output_file"

processed_count=0
# 3) 逐行读取行号，提取对应行并显示、写入结果文件
while read -r line_no; do
    # 跳过空行
    [[ -z "$line_no" ]] && continue
    extracted_line=$(sed -n "${line_no}p" "$input_text")
    echo "$extracted_line"
    echo "$extracted_line" >> "$output_file"
    processed_count=$((processed_count + 1))
done < "$rows_file"

# 4) 统计处理行数并输出（同时写入结果文件末尾）
echo "Processed rows: $processed_count"
echo "Processed rows: $processed_count" >> "$output_file"
'''

with open("file_row_processing.sh", "w", newline="\\n") as f:
    f.write(shell_script)

run_cmd("chmod +x file_row_processing.sh")
run_cmd("cat file_row_processing.sh")""")

md("### 2. 准备包含若干行号的 rows.txt（用 Python 写入）")

code("""row_numbers = [1, 100, 1000, 5000, 12345, 22655]
with open("rows.txt", "w", newline="\\n") as f:
    for n in row_numbers:
        f.write(f"{n}\\n")

run_cmd("cat rows.txt")""")

md("### 3. 用 subprocess 运行脚本，显示脚本输出")

code("""run_cmd("rm -f post_processing_file.txt")
run_cmd("./file_row_processing.sh")""")

md("### 4. 检查结果文件内容与处理行数")

code("""run_cmd("cat post_processing_file.txt")""")

code("""# Python 侧独立核验
with open("post_processing_file.txt") as f:
    result_lines = f.read().splitlines()

summary = result_lines[-1]
data_lines = result_lines[:-1]

# 与直接从 mobydick.txt 提取的内容逐一比对
with open("mobydick.txt") as f:
    moby_lines = f.read().splitlines()
expected = [moby_lines[n - 1] for n in row_numbers]

assert data_lines == expected, "结果文件内容与预期行不一致"
assert summary == f"Processed rows: {len(row_numbers)}"

print("结果文件数据行数：", len(data_lines))
print("脚本统计：", summary)
print("Python 独立核验：全部通过")
print("最终目录清单：")
for p in sorted(glob.glob("*")):
    print(" ", p)""")

nb["cells"] = cells
out = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                   "20244080115_胡勇彦_hw05.ipynb")
with open(out, "w", encoding="utf-8") as f:
    nbf.write(nb, f)
print("已生成：", out)
