# EE8405 / EE6610 排队论课程资料

2026/27 Semester A 的课程代码为 EE8405。早期课件及历年考试沿用 EE6610 文件名。这里按用途保存课程原件、个人笔记、历年考试与已有作业。

2026-12-14 已对照学校 Outlook 的考试范围通知和 Canvas 完整文件清单补齐资料：新增 37 份课程原件，并加入个人 XMind、复习速查资料及本次期末的重排试卷、独立题解和含公式 Excel。来源、去重和版本取舍见[本次更新记录](../MATERIALS_UPDATE_2026-12-14.md)。

## 2026 期末入口

- [试卷、答案 PDF 与答案 Excel](materials/04_exams/Final_2026/README.md)。
- [老师的考试范围、两阶段考试和 Excel 公式要求](materials/90_administration/Final_2026_Exam_Requirements.md)。
- [个人期末复习资料](materials/06_personal_notes/Final_2026/)与[暑期 XMind](materials/06_personal_notes/Mindmaps/)。

## 从这里开始

1. **上课与期末主线：** [主课件 EE6610_Slides.pdf（521页）](EE6610_Slides.pdf) → [章节和专题页码导航](materials/LECTURE_INDEX.md)。
2. **期中复习：** [个人手写原稿（6页）](materials/06_personal_notes/Midterm/Q%E8%B5%84%E6%96%99%E6%89%8B%E6%8A%84.pdf) → [逐页主题与课件对照](materials/06_personal_notes/Midterm/README.md)；主要覆盖前半程，最后只到M/M/1基础。
3. **做题：** [历年题卷、答案与缺失附件说明](materials/04_exams/README.md)；期中A/B两卷不同，期末按2022、2023、2024、2025/26分组。
4. **查推导、做计算：** [完整教材](materials/01_reference_notes/classnotes.pdf)、[补充讲义和Tutorial导航](materials/LECTURE_INDEX.md)、[Erlang与相关系数工具说明](materials/05_calculation_tools/README.md)，按需使用。

[早期资料导览 PDF](EE6610_%E8%B5%84%E6%96%99%E5%AF%BC%E8%A7%88.pdf) 保留为原整理记录；2026-12-14 补充后的完整路径及附件状态以本 README 和各子目录索引为准。

## 文件结构与优先级

```text
Que Theory/
├── README.md / EE6610_资料导览.pdf
├── EE6610_Slides.pdf               主课件，沿用原路径和版本
├── posted homework/                已有每周作业，保持原样
├── AGENTS.md / Explain.md           已有作业处理规则
└── materials/
    ├── LECTURE_INDEX.md             课件章次、PDF页码和专题对应
    ├── 01_reference_notes/          完整教材，按需查阅
    ├── 02_supplements/              概率、话务、一般排队、状态相关、有限缓冲、移动网络
    ├── 03_tutorials/                Tut1–8、单小区算例、EFPA固定点迭代
    ├── 04_exams/                    历年期末与期中、2026重排试卷和独立答案
    ├── 05_calculation_tools/        Erlang B/C、溢出业务、相关系数、Poisson
    ├── 06_personal_notes/           Midterm、Mindmaps、Final_2026
    ├── 90_administration/           独立考卷封面，复习可跳过
    ├── 91_unclassified/            概率笔记局部照片，缺上下文
    ├── ORGANIZATION_NOTES.md        版本比较、去重与取舍依据
    ├── SOURCE_MANIFEST.csv          全部输入的来源和处理去向
    └── SOURCE_CHECKS.sha256         实际保留原件的完整性校验
```

## 整理时确认的事项

- **主课件只留一份：** 上传版和仓库版不是完全相同的文件。仓库版Processor Sharing部分已有引用修正，保留它可避免回退；上传版另一处措辞澄清另行记录。两版均521页，原有作业页码继续适用，详见[版本取舍](materials/ORGANIZATION_NOTES.md)。
- **第11、12章需要保留：** 主课件第9章后直接到第13章，这两份独立补充不是重复课件。完整教材也有额外推导、习题和未收章节。
- **试卷与答案已配对：** 2024期末保留含题干的答案版，现已补上 Canvas 的两份 Q5 Excel；2026期中A/B答案、早年考试和2026期末独立解答分别标识，不混称官方答案。
- **同名近似不等于重复：** 两组Erlang工具用途不同，PDF是表格快照、Excel可编辑；具体差别见工具索引。独立封面和零散照片归入低优先级目录，不混入学习主线。
- **一处已核实笔误：** EFPA tutorial第1页p_h代入分子应为1/2，原印1/3；结果3/5及后续迭代正确。原件未改，阅读提示见讲义导航。

## 已有作业与后续维护

[每周作业](posted%20homework/) 原样保留。作业规则继续以 [Explain.md](Explain.md) 和 [posted homework/Explain.md](posted%20homework/Explain.md) 为准。

今后新增材料先确认用途、年份和版本，再放相应目录；既有作业引用以课程主课件章次为准，教材章节号可能不同。[原整理说明](materials/ORGANIZATION_NOTES.md)、原来源清单和原校验表保留为早期整理记录。本次完整 Canvas 核对另见 [CANVAS_SYNC_2026-12-14.csv](materials/CANVAS_SYNC_2026-12-14.csv)；新增文件的来源和 SHA-256 见仓库根目录更新记录。
