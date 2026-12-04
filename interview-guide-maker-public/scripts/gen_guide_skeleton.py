# -*- coding: utf-8 -*-
"""
面试攻略 Word 生成脚本骨架（配套 interview-guide-maker skill 使用）。

用法：
  1. 复制本骨架到工作目录，重命名为 gen_<主题缩写>_guide.py
  2. 修改 OUT 为实际输出路径，按 SKILL.md 的五部分结构填充正文
  3. 运行：python gen_<主题缩写>_guide.py

依赖：pip install python-docx（Python 3.10+）
说明：第四部分仅在目标岗位非法务岗时生成；生成后读回统计字数，确认计入口径 ≤ 4 万字。
"""
from docx import Document
from docx.shared import Pt, RGBColor, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn

# 修改为实际输出路径（由使用者指定）
OUT = r"./output/XX公司XX岗面试攻略.docx"

doc = Document()

# ---------- 全局样式 ----------
style = doc.styles["Normal"]
style.font.name = "Times New Roman"
style.font.size = Pt(11)
style.element.rPr.rFonts.set(qn("w:eastAsia"), "宋体")
pf = style.paragraph_format
pf.space_after = Pt(4)
pf.line_spacing = 1.3

for i in range(1, 4):
    h = doc.styles[f"Heading {i}"]
    h.font.name = "Times New Roman"
    h.element.rPr.rFonts.set(qn("w:eastAsia"), "黑体")
    h.font.color.rgb = RGBColor(0x1F, 0x3B, 0x63)
    h.font.size = Pt(16 if i == 1 else (14 if i == 2 else 12))

sec = doc.sections[0]
sec.top_margin = Cm(2.2)
sec.bottom_margin = Cm(2.2)
sec.left_margin = Cm(2.5)
sec.right_margin = Cm(2.5)

# 目录文字单独登记：统计字数时从合计中扣除（目录不计入 4 万字）
TOC_ITEMS = []


def toc_line(text, level=1):
    """静态目录行。level=1 为各部分，level=2 为小节/专题（缩进）。"""
    p = doc.add_paragraph()
    p.paragraph_format.left_indent = Cm(0.8 * level)
    p.add_run(("　" * (level - 1)) + text)
    TOC_ITEMS.append(text)
    return p


# ---------- 辅助函数 ----------
def para(text, bold=False, indent=True):
    """正文段落：首行缩进 2 字符（22pt）。"""
    p = doc.add_paragraph()
    if indent:
        p.paragraph_format.first_line_indent = Pt(22)
    r = p.add_run(text)
    r.bold = bold
    return p


def bullet(text):
    """无序列表项，用于要点罗列。"""
    p = doc.add_paragraph(style="List Bullet")
    p.add_run(text)
    return p


def kv(k, v):
    """加粗键值对，用于「问题X：」式问答预演与公司信息条目。"""
    p = doc.add_paragraph()
    p.add_run(k).bold = True
    p.add_run(v)
    return p


def say_no(text, why, fix):
    """雷区三段式：不能说（红）→ 为什么 → 换成（绿）。"""
    p = doc.add_paragraph()
    r = p.add_run("不能说：" + text)
    r.bold = True
    r.font.color.rgb = RGBColor(0xB0, 0x30, 0x30)
    doc.add_paragraph("为什么：" + why)
    p3 = doc.add_paragraph()
    r3 = p3.add_run("换成：" + fix)
    r3.font.color.rgb = RGBColor(0x1E, 0x6B, 0x3A)


def add_table(headers, rows):
    """统一表格：Table Grid，首行表头加粗，表后空一行。"""
    tb = doc.add_table(rows=1, cols=len(headers))
    tb.style = "Table Grid"
    for i, txt in enumerate(headers):
        r = tb.rows[0].cells[i].paragraphs[0].add_run(txt)
        r.bold = True
    for row in rows:
        cells = tb.add_row().cells
        for i, txt in enumerate(row):
            cells[i].paragraphs[0].add_run(txt)
    doc.add_paragraph()
    return tb


def qa_block(background, question, article, points, compare=None):
    """第二部分专用：问答背诵单元（背景→问→答）。

    article: 法条原文字符串（可含换行）
    points:  分点分析列表，每项形如「（1）结论——展开」
    compare: <3>比较/延伸，传 None 时自动不输出
    """
    def _line(label, text, bold_label=True, italic=False):
        p = doc.add_paragraph()
        p.paragraph_format.space_after = Pt(2)
        if italic:
            p.paragraph_format.left_indent = Cm(1)
        r = p.add_run(label)
        r.bold = bold_label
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


# ---------- 封面 ----------
t = doc.add_paragraph()
t.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = t.add_run("XX公司\nXX岗面试攻略")
r.bold = True
r.font.size = Pt(22)
r.font.name = "Times New Roman"
r.element.rPr.rFonts.set(qn("w:eastAsia"), "黑体")
r.font.color.rgb = RGBColor(0x1F, 0x3B, 0x63)

sub = doc.add_paragraph()
sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
sub.add_run("目标岗位：XX公司XX岗\n制作时间：YYYY年M月D日")
sub.runs[0].font.size = Pt(11)

doc.add_paragraph()

# ---------- 目录（封面之后、使用说明之前，静态、不含页码） ----------
doc.add_heading("目录", level=1)
toc_line("使用说明")
toc_line("一、公司与岗位深度解析")
toc_line("二、行业与企业常见法律风险")
toc_line("三、核心法律法规索引")
toc_line("四、岗位说明：与法务岗的异同（仅非法务岗）", level=2)
toc_line("五、面试注意事项")
doc.add_page_break()

# ---------- 使用说明 ----------
doc.add_heading("使用说明", level=1)
# TODO: 法条口径截至 XXXX 年 X 月、时效与事实纠错表（不超过 6 行）、阅读建议

# ---------- 一、公司与岗位深度解析 ----------
doc.add_heading("一、公司与岗位深度解析", level=1)
# TODO: 组织架构 → 招聘主体（注册信息/规模/代表项目/近期动态/薪资口径）
#       → 岗位 JD 拆解 → 近期重大事件与行业动态
#       → 行业新规解读（单独小节，800—1,500 字）
#       → 错配质疑型压力问题预设（3—5 道）
# 每小节末尾附「面试话术提示」

# ---------- 二、行业与企业常见法律风险 ----------
doc.add_heading("二、行业与企业常见法律风险", level=1)
# TODO: 按专题组织「背景—问—答」背诵单元，答案固定
#       <1>法条条号与原文 → <2>分点法律分析 → <3>域外规则对比或追问预判
#       单单元 450—650 字，共 20—26 个

# ---------- 三、核心法律法规索引 ----------
doc.add_heading("三、核心法律法规索引", level=1)
# TODO: 10—14 部，一行一部，只写条号 + 要点，不写条文全文

# ---------- 四、岗位说明（仅目标岗位非法务岗时生成） ----------
# doc.add_heading("四、岗位说明：与法务岗的异同", level=1)
# TODO: 2—3 张表 + 3 段说明

# ---------- 五、面试注意事项 ----------
doc.add_heading("五、面试注意事项", level=1)
# TODO: 现实预期 3 条 + 反问话术库 4—5 个 + 雷区 5 条（say_no）+ 速查卡 15—20 行

# ---------- 结尾 ----------
doc.add_paragraph()
tail = doc.add_paragraph()
tail.alignment = WD_ALIGN_PARAGRAPH.CENTER
tr = tail.add_run("—— 祝面试顺利，一举拿下 ——")
tr.font.color.rgb = RGBColor(0x1F, 0x3B, 0x63)
tr.bold = True

doc.save(OUT)

# ---------- 生成后字数校验 ----------
_n_p = sum(len(p.text) for p in doc.paragraphs)
_n_t = sum(len(c.text) for t in doc.tables for r in t.rows for c in r.cells)
_n_toc = sum(len(x) for x in TOC_ITEMS)
_total = _n_p + _n_t - _n_toc
print("SAVED:", OUT)
print("段落 %d ｜ 表格 %d ｜ 目录 %d ｜ 计入口径 %d ｜ 是否超限（>4万）：%s"
      % (_n_p, _n_t, _n_toc, _total, "是" if _total > 40000 else "否"))
