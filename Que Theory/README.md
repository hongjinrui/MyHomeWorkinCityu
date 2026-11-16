# EE6610 排队论课程资料

本目录已整合网上课程文件、个人期中手写资料和已有作业。本次导出包含25个文件，另有1份手写PDF；复用仓库已有主课件，新增25个原始文件。实际保留的26个课程原始文件按用途分层，原件内容均未改写。

## 从这里开始

1. **上课与期末主线：** [主课件 EE6610_Slides.pdf（521页）](EE6610_Slides.pdf) → [章节和专题页码导航](materials/LECTURE_INDEX.md)。
2. **期中复习：** [个人手写原稿（6页）](materials/06_personal_notes/Midterm/Q%E8%B5%84%E6%96%99%E6%89%8B%E6%8A%84.pdf) → [逐页主题与课件对照](materials/06_personal_notes/Midterm/README.md)；主要覆盖前半程，最后只到M/M/1基础。
3. **做题：** [历年题卷、答案与缺失附件说明](materials/04_exams/README.md)；期中A/B两卷不同，期末按2022、2023、2024、2025/26分组。
4. **查推导、做计算：** [完整教材](materials/01_reference_notes/classnotes.pdf)、[补充讲义和Tutorial导航](materials/LECTURE_INDEX.md)、[Erlang与相关系数工具说明](materials/05_calculation_tools/README.md)，按需使用。

[资料导览 PDF](EE6610_%E8%B5%84%E6%96%99%E5%AF%BC%E8%A7%88.pdf) 提供简明离线导航；本README及各子目录索引提供具体文件链接。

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
    ├── 02_supplements/              Chapter11状态相关、Chapter12有限缓冲
    ├── 03_tutorials/                单小区算例、EFPA固定点迭代
    ├── 04_exams/                    历年期末、2024期中A/B及答案
    ├── 05_calculation_tools/        Erlang B/C、溢出业务、相关系数
    ├── 06_personal_notes/Midterm/   个人手写原稿与逐页索引
    ├── 90_administration/           独立考卷封面，复习可跳过
    ├── 91_unclassified/            概率笔记局部照片，缺上下文
    ├── ORGANIZATION_NOTES.md        版本比较、去重与取舍依据
    ├── SOURCE_MANIFEST.csv          全部输入的来源和处理去向
    └── SOURCE_CHECKS.sha256         实际保留原件的完整性校验
```

## 整理时确认的事项

- **主课件只留一份：** 上传版和仓库版不是完全相同的文件。仓库版Processor Sharing部分已有引用修正，保留它可避免回退；上传版另一处措辞澄清另行记录。两版均521页，原有作业页码继续适用，详见[版本取舍](materials/ORGANIZATION_NOTES.md)。
- **第11、12章需要保留：** 主课件第9章后直接到第13章，这两份独立补充不是重复课件。完整教材也有额外推导、习题和未收章节。
- **试卷与答案已配对：** 2024期末只有含完整题干的答案版；其Q5引用的`Q5_MMkk`、`Q5_MMk`原附表缺失。2024期中合并答案覆盖A/B两卷，不复制成两份。
- **同名近似不等于重复：** 两组Erlang工具用途不同，PDF是表格快照、Excel可编辑；具体差别见工具索引。独立封面和零散照片归入低优先级目录，不混入学习主线。
- **一处已核实笔误：** EFPA tutorial第1页p_h代入分子应为1/2，原印1/3；结果3/5及后续迭代正确。原件未改，阅读提示见讲义导航。

## 已有作业与后续维护

[每周作业](posted%20homework/) 原样保留；最近为Week11课程末尾信道预留补充。作业规则继续以 [Explain.md](Explain.md) 和 [posted homework/Explain.md](posted%20homework/Explain.md) 为准。

今后新增材料先确认用途、年份和版本，再放相应目录；既有作业引用以课程主课件章次为准，教材章节号可能不同。来源与取舍记录见[整理说明](materials/ORGANIZATION_NOTES.md)；需要校验原件时，在本目录运行 `sha256sum --check materials/SOURCE_CHECKS.sha256`。
