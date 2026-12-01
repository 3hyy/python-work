# -*- coding: utf-8 -*-
"""构建 HW04 Notebook：20244080115_胡勇彦_hw04.ipynb"""
from nbformat.v4 import new_notebook, new_markdown_cell, new_code_cell

cells = []

def md(t): cells.append(new_markdown_cell(t))
def code(t): cells.append(new_code_cell(t))

md("""# 作业4：正则表达式与结构化网页数据

- 学号：20244080115
- 姓名：胡勇彦
- 运行环境：独立 conda 虚拟环境 `exp01`（Python 3.12 + Jupyter）""")

# ============ 第一个代码框 ============
md("## 第一个代码框：身份与环境记录")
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

# ============ 正则练习 ============
md("""## 一、Python 正则表达式练习

### 题1：检查字符串是否仅包含英文字母 a-z、A-Z 和数字 0-9""")
code("""import re

def is_alnum_only(s):
    # fullmatch 要求整个字符串从头到尾完全匹配；+ 表示至少一个字符
    return bool(re.fullmatch(r"[a-zA-Z0-9]+", s))

for text in ["Python123", "Python 123", "20244080115", "abc!", ""]:
    print(f"{text!r:<14} -> {is_alnum_only(text)}")""")

md("### 题2：匹配一个 a 后面跟着零个或多个 b")
code("""def match_a_b_star(s):
    return bool(re.fullmatch(r"ab*", s))   # * 表示前面的 b 出现 0 次或多次

for text in ["a", "ab", "abb", "abbb", "ac", "ba", ""]:
    print(f"{text!r:<6} -> {match_a_b_star(text)}")""")

md("### 题3：匹配一个 a 后面跟着一个或多个 b")
code("""def match_a_b_plus(s):
    return bool(re.fullmatch(r"ab+", s))   # + 表示前面的 b 至少出现 1 次

for text in ["a", "ab", "abb", "abbb", "ac", ""]:
    print(f"{text!r:<6} -> {match_a_b_plus(s=text)}")""")

md("### 题4：匹配以 a 开头、以 b 结尾，中间可以有任意字符")
code("""def match_a_any_b(s):
    # .* 匹配中间任意数量（含 0 个）的任意字符
    return bool(re.fullmatch(r"a.*b", s, flags=re.DOTALL))

for text in ["ab", "a123b", "a b", "axyz", "abx", "a\\nb", ""]:
    print(f"{text!r:<8} -> {match_a_any_b(text)}")""")

md("### 题5：删除 IP 地址中各段数字的前导零")
code("""def strip_ip_leading_zeros(ip):
    # 0+(\\d) 匹配一段中末尾还带数字的前导零，只保留捕获到的最后一位数字
    # 全零段（如 000）匹配后保留一个 0
    return re.sub(r"\\b0+(\\d)", r"\\1", ip)

for ip in ["192.168.001.010", "010.000.001.100", "000.00.0.000", "255.255.255.255"]:
    print(f"{ip:<18} -> {strip_ip_leading_zeros(ip)}")""")

md("### 题6：空格替换为下划线、下划线替换为空格（同时互换）")
code("""def swap_space_underscore(s):
    # 一次扫描中用函数决定替换结果，避免两次替换互相覆盖
    return re.sub(r"[ _]", lambda m: "_" if m.group() == " " else " ", s)

for text in ["hello world", "a_b c_d", "no change", "___   "]:
    print(f"{text!r:<14} -> {swap_space_underscore(text)!r}")""")

md("### 题7：yyyy-mm-dd 日期转换为 dd-mm-yyyy")
code("""def convert_date(s):
    # 三个捕获组分别为年、月、日，按 日-月-年 重新排列
    return re.sub(r"(\\d{4})-(\\d{2})-(\\d{2})", r"\\3-\\2-\\1", s)

for text in ["2026-12-01", "born on 2024-09-01 today", "1999-01-30", "2026/12/01"]:
    print(f"{text!r:<28} -> {convert_date(text)!r}")""")

md("### 题8：找出所有以 a 或 e 开头的单词")
code("""def find_ae_words(s):
    # \\b 单词边界；忽略大小写，所以 A/E 开头也能匹配
    return re.findall(r"\\b[ae]\\w*", s, flags=re.IGNORECASE)

for text in ["apple banana egg orange", "Alice eats an apple every evening", "cat dog bird"]:
    print(f"{text!r:<46} -> {find_ae_words(text)}")""")

md("### 题9：将 Road 缩写为 Rd")
code("""def road_to_rd(s):
    # \\b 保证只替换独立单词 Road，不会影响 Railroad 等词
    return re.sub(r"\\bRoad\\b", "Rd", s)

for text in ["12 Main Road", "Road Roadstreet", "Silk Road and Old Road", "railroad"]:
    print(f"{text!r:<28} -> {road_to_rd(text)!r}")""")

md("### 题10：找出所有长度至少为 4 个字符的单词")
code("""def find_long_words(s):
    return re.findall(r"\\b\\w{4,}\\b", s)

for text in ["I love Python programming", "a bb ccc dddd eeeee", "Data Analysis 2024"]:
    print(f"{text!r:<32} -> {find_long_words(text)}")""")

md("### 题11：删除除字母和数字之外的所有字符")
code("""def remove_non_alnum(s):
    # 取反字符集 [^...] 匹配所有非字母数字字符并删除
    return re.sub(r"[^a-zA-Z0-9]", "", s)

for text in ["Python 3.14!", "a@b#c_1 2 3", "2024-08-01 15:30", "纯中文abc123"]:
    print(f"{text!r:<20} -> {remove_non_alnum(s=text)!r}")""")

md("### 题12：删除括号及括号内的内容")
code("""def remove_parentheses(s):
    # 连同括号前的空白一起删除；[^)]* 匹配括号内任意非 ) 字符
    return re.sub(r"\\s*\\([^)]*\\)", "", s)

samples = [
    "example (.com)",
    "w3resource",
    "github (.com)",
    "stackoverflow (.com)",
]
for text in samples:
    print(f"{text:<24} -> {remove_parentheses(text)!r}")""")

# ============ 网页气候数据 ============
md("""## 二、从网页检索气候数据

- 实际使用站点：英文维基百科（URL 在各测试中动态给出）
- 访问日期：2026-12-01
- 网络说明：本机通过本地代理 `127.0.0.1:7897` 访问，下面先配置代理；若 HTTP 请求返回 403/429 等错误会按要求说明并更换页面，而不是当作“没有气候表”。""")

code("""import os
import re
import requests
from bs4 import BeautifulSoup

# 配置本地代理（requests 会自动读取这两个环境变量）
os.environ["HTTP_PROXY"] = "http://127.0.0.1:7897"
os.environ["HTTPS_PROXY"] = "http://127.0.0.1:7897"

HEADERS = {"User-Agent": "Mozilla/5.0 (compatible; HW04/1.0)"}
WIKI_BASE = "https://en." + "wikipedia.org/"
_WS = re.compile(r"\\s+")

def normalize_text(node):
    # get_text 取文本后合并连续空白
    return _WS.sub(" ", node.get_text(" ", strip=True)).strip()

def city_url(city):
    return WIKI_BASE + "wiki/" + city""")

md("### 题1：读取并解析页面，定位气候表，观察表格节点结构")
code("""url = city_url("Harbin")
response = requests.get(url, headers=HEADERS, timeout=40)
print("请求 URL:", url)
print("HTTP 状态码:", response.status_code)
response.raise_for_status()

soup = BeautifulSoup(response.text, "lxml")

# 气候表特征：class 含 wikitable，标题（caption 或首行 th）含 "Climate data for"
tables = soup.find_all("table")
print("页面中 table 节点总数:", len(tables))

climate_tables = []
for tbl in tables:
    cap = tbl.find("caption")
    cap_text = normalize_text(cap) if cap else ""
    first_th = tbl.find("tr").find("th") if tbl.find("tr") else None
    th_text = normalize_text(first_th) if first_th else ""
    if cap_text.startswith("Climate data for") or "Climate data for" in th_text:
        climate_tables.append(tbl)

print("定位到的气候表数量:", len(climate_tables))
climate_table = climate_tables[0]

print("表格标签:", climate_table.name, "| class:", climate_table.get("class"))
child_tags = [c.name for c in climate_table.children if getattr(c, "name", None)]
print("直接子节点标签:", child_tags, "| 直接子节点数量:", len(list(climate_table.children)))
print("表内行数 <tr>:", len(climate_table.find_all("tr")))
print("标题文本:", normalize_text(climate_table.find("tr").find("th"))[:100])""")

md("### 题2：retrieve_climate_table(s)——返回气候表 Tag / None，网络错误抛异常")
code("""def retrieve_climate_table(s):
    # 网络错误或 HTTP 错误不捕获，直接向调用方抛出异常
    resp = requests.get(s, headers=HEADERS, timeout=40)
    resp.raise_for_status()

    page = BeautifulSoup(resp.text, "lxml")
    for tbl in page.find_all("table"):
        caption = tbl.find("caption")
        caption_text = normalize_text(caption) if caption else ""

        first_row = tbl.find("tr")
        first_th = first_row.find("th") if first_row else None
        title_text = normalize_text(first_th) if first_th else ""
        # 部分页面标题带 "v t e" 前缀，去掉后再判断
        title_text = title_text.replace("v t e", "").strip()

        if caption_text.startswith("Climate data for") or title_text.startswith("Climate data for"):
            return tbl
    # 页面成功读取但不存在气候表
    return None""")

code("""# 多城市测试：含结构差异页面（Boston 有不带 scope 的表，Hyderabad 标题带 v t e）
test_cities = ["Harbin", "Madison,_Wisconsin", "Buenos_Aires", "Los_Angeles", "Hyderabad", "Boston"]
for city in test_cities:
    u = city_url(city)
    tag = retrieve_climate_table(u)
    if tag is None:
        print(f"{city:<18} -> None（页面读取成功但无气候表）")
    else:
        title = normalize_text(tag.find("tr").find("th")).replace("v t e", "").strip()
        print(f"{city:<18} -> <{tag.name}> {title[:55]}")""")

code("""# 成功读取但无气候表的页面测试：返回 None
no_table_url = city_url("Python_(programming_language)")
print("无气候表页面结果:", retrieve_climate_table(no_table_url))

# 网络错误测试：错误域名会抛出异常（而不是返回 None）
try:
    retrieve_climate_table("https://this-city-page-does-not-exist.invalid/")
except requests.RequestException as e:
    print("网络错误抛出异常:", type(e).__name__)""")

md("### 题3：list_climate_table_row_names(s)——返回行名列表（纯字符串）")
code("""def list_climate_table_row_names(s):
    table = retrieve_climate_table(s)
    if table is None:
        return None

    row_names = []
    for tr in table.find_all("tr"):
        tds = tr.find_all("td")
        first_th = tr.find("th")
        # 数据行：同时含有行首 <th> 和至少一个 <td>
        # 标题行（无 td）、月份行（无 td）、数据来源行（无 th）据此自动排除
        if first_th is not None and tds:
            name = normalize_text(first_th)
            if name:
                row_names.append(name)
    return row_names""")

code("""for city in ["Harbin", "Los_Angeles", "Hyderabad", "Boston"]:
    names = list_climate_table_row_names(city_url(city))
    print("=" * 70)
    print(city, "行名数量:", len(names) if names else names)
    for n in names:
        print("  -", n)
    # 验证全部为去除空白的纯字符串
    print("  类型校验:", all(isinstance(n, str) and n == n.strip() for n in names))""")

md("""## 三、小结

1. 熟练使用 `re` 模块的 `fullmatch / match / search / findall / sub` 及 `* + ?`、字符集、捕获组、`\\b` 边界等正则语法。
2. 掌握用 `requests` 读取网页（含代理、超时、`raise_for_status` 异常处理）和用 BeautifulSoup 解析、定位表格节点。
3. 气候表标题可能位于 `<caption>` 或首行 `<th>`，且可能带 `v t e` 前缀；行名通过“行首 `<th>` + 数据 `<td>`”识别，不依赖 `scope` 属性，可适应不同城市页面的结构差异。""")

nb = new_notebook(cells=cells, metadata={
    "kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
    "language_info": {"name": "python", "version": "3.12"}
})

out = r"C:\Users\胡勇彦\Doubao\chats\2026-10-20\new-chat\20244080115_胡勇彦_hw04.ipynb"
with open(out, "w", encoding="utf-8") as f:
    import nbformat
    nbformat.write(nb, f)
print("Notebook 已生成:", out)
