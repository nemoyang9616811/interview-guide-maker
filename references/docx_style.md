# Word 文档排版规范（面试攻略类文档）

本规范是 `interview-guide-maker` skill 的配套排版参考，定义用 python-docx 生成面试攻略时的统一观感。示例代码均为通用写法，可直接复制到生成脚本中使用；实际输出路径、公司名与正文内容均由使用者指定。

## 全局样式

```python
from docx import Document
from docx.shared import Pt, RGBColor, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn

doc = Document()
style = doc.styles["Normal"]
style.font.name = "Times New Roman"   # 西文
style.font.size = Pt(11)
style.element.rPr.rFonts.set(qn("w:eastAsia"), "宋体")  # 中文宋体
pf = style.paragraph_format
pf.space_after = Pt(4)
pf.line_spacing = 1.3

for i in range(1, 4):
    h = doc.styles[f"Heading {i}"]
    h.font.name = "Times New Roman"
    h.element.rPr.rFonts.set(qn("w:eastAsia"), "黑体")
    h.font.color.rgb = RGBColor(0x1F, 0x3B, 0x63)  # 深蓝
    h.font.size = Pt(16 if i == 1 else (14 if i == 2 else 12))

sec = doc.sections[0]
sec.top_margin = Cm(2.2); sec.bottom_margin = Cm(2.2)
sec.left_margin = Cm(2.5); sec.right_margin = Cm(2.5)
```

## 辅助函数

```python
def para(text, bold=False, indent=True):
    """正文段落：首行缩进 2 字符（22pt）。"""
    p = doc.add_paragraph()
    if indent:
        p.paragraph_format.first_line_indent = Pt(22)
    r = p.add_run(text); r.bold = bold
    return p

def bullet(text):
    """无序列表项，用于要点罗列。"""
    return doc.add_paragraph(style="List Bullet").add_run(text)

def kv(k, v):
    """加粗键值对，用于「问题X：」式问答预演与公司信息条目。"""
    p = doc.add_paragraph()
    p.add_run(k).bold = True
    p.add_run(v)
    return p

def qa_block(background, question, article, points, compare=None):
    """第二部分专用：问答背诵单元（背景→问→答）。
    article: 法条原文字符串（可含换行）
    points:  分点分析列表，每项形如「（1）结论——展开」
    compare: <3>比较/延伸，传 None 时自动不输出
    排版：法条段左缩进 1cm + 楷体小四，便于背诵时区分层次；单元末尾空一行。
    """
    def _line(label, text, bold_label=True, italic=False):
        p = doc.add_paragraph()
        p.paragraph_format.space_after = Pt(2)
        if italic:
            p.paragraph_format.left_indent = Cm(1)
        r = p.add_run(label); r.bold = bold_label
        r2 = p.add_run(text)
        if italic:
            r2.font.name = "Times New Roman"
            r2.element.rPr.rFonts.set(qn("w:eastAsia"), "楷体")
            r2.font.size = Pt(10.5)
        return p

    _line("背景：", background)
    _line("问：", question)
    _line("答：", "")
    _line("<1>相关条款——", article, italic=True)
    _line("<2>法律分析：", "")
    for pt in points:
        p = doc.add_paragraph(pt)
        p.paragraph_format.left_indent = Cm(1)
        p.paragraph_format.space_after = Pt(2)
    if compare:
        _line("<3>比较/延伸：", compare)
    doc.add_paragraph()  # 单元间留白，便于遮挡自测


def say_no(text, why, fix):
    """雷区三段式：不能说（红）→ 为什么 → 换成（绿）。"""
    p = doc.add_paragraph()
    r = p.add_run("不能说：" + text)
    r.bold = True; r.font.color.rgb = RGBColor(0xB0, 0x30, 0x30)
    p2 = doc.add_paragraph(); p2.add_run("为什么：" + why)
    p3 = doc.add_paragraph()
    r3 = p3.add_run("换成：" + fix)
    r3.font.color.rgb = RGBColor(0x1E, 0x6B, 0x3A)
```

## 封面

```python
t = doc.add_paragraph()
t.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = t.add_run("XX公司\nXX岗面试攻略")
r.bold = True; r.font.size = Pt(22)
r.font.color.rgb = RGBColor(0x1F, 0x3B, 0x63)
# 黑体：r.font.name="Times New Roman"; r.element.rPr.rFonts.set(qn("w:eastAsia"), "黑体")

sub = doc.add_paragraph()
sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
sub.add_run("目标岗位：XX公司XX岗\n制作时间：YYYY年M月D日")
sub.runs[0].font.size = Pt(11)
```

## 目录

封面之后、使用说明之前设静态目录（不含页码，python-docx 无法静态计算页码）。目录文字统一登记到 `TOC_ITEMS`，用于字数统计时扣除：

```python
TOC_ITEMS = []

def toc_line(text, level=1):
    p = doc.add_paragraph()
    p.paragraph_format.left_indent = Cm(0.8 * level)
    p.add_run(("　" * (level - 1)) + text)
    TOC_ITEMS.append(text)
    return p

doc.add_heading("目录", level=1)
toc_line("一、公司与岗位深度解析")
toc_line("二、行业与企业常见法律风险")
# ...
doc.add_page_break()
```

一级行＝各部分标题，二级行缩进＝小节／专题（第二部分列到专题并标注单元区间）。目录字数不计入总字数。

## 表格

- 所有表格统一用 `doc.add_table(rows=1, cols=N)` + `table.style = "Table Grid"`，首行表头加粗。
- 每张表后空一行（`doc.add_paragraph()`）再接正文。
- 表头文字用完整中文，避免在单元格内使用嵌套英文引号。

## 结尾

居中一行「—— 祝面试顺利，一举拿下 ——」，深蓝加粗。

## 编码与运行注意事项

- 脚本首行 `# -*- coding: utf-8 -*-`，文件以 UTF-8 保存。
- 中文引号字符串内**禁止嵌套英文引号**（曾导致 SyntaxError）；需要强调时用书名号或全角引号。
- 避免在正文中出现生僻 Unicode 或半角乱码字符；生成后读回 docx 抽查乱码。
- 运行环境：任意装有 `python-docx` 的 Python 3.10+ 环境（`pip install python-docx`）。脚本路径与输出路径均由使用者指定，不依赖任何固定目录；如需解析 PDF 资料再装 `pypdf`。
- 校验命令：读回 docx 打印所有 Heading、表格行数与总字符数；总字数口径为「正文段落 + 表格单元格文本 − 目录文字」，须 ≤ 4 万字。
