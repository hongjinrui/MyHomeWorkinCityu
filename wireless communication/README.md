# Wireless Communication / 无线通信

EE6603 Wireless Communication Technologies 课程资料。现已归档 **24 份原始 PDF（共 250 页）**：此前 `course_files_export.zip` 中的 23 份原始 PDF，以及 2026-11-11 补充的 Test 2 官方解答。与前次上传重复的 Lecture 5–6 原稿按字节校验一致，只保留一份。所有原始文件内容均未修改。

## 小组演讲：可移动天线（中英文）

当前正式演示为 **20 页 MA Survey（16 页主体、4 页参考文献）**，提供独立中文版并保留英文原版。

- 中文版：[PowerPoint 放映版](Presentation/MA_Survey_Beamer_zh.pptx) · [PDF](Presentation/MA_Survey_Beamer_zh.pdf) · [含中文备注的 PDF](Presentation/latex_ma_survey_zh/MA_Survey_Notes_zh.pdf)
- 英文原版：[PDF](Presentation/MA_Survey_Beamer.pdf)
- [演讲资料索引与编译说明](Presentation/Readme.md) · [完整中文 LaTeX 源码包](Presentation/MA_Survey_LaTeX_Source_zh.zip)

中文版翻译正文、图表标签及备注，保留原有页序、公式、数据和版式。PowerPoint 为按页嵌入高清图像的放映版；编辑文字和公式请使用随附 LaTeX 源码。

## 先读双语题解

每题按 **英文题目 → 中文题目 → 英文解答 → 中文解答** 排列，保留原题选项；首页可速查答案并点击页码跳转，文末有原题扫描，PDF 书签按讲次、题号组织。

| PDF | 题目范围 | 建议阅读 |
| --- | --- | --- |
| [Lecture 1–3 双语题解](materials/04_bilingual_solutions/Lectures_01-03_Bilingual.pdf) | 19组题；18项选择题、3问开放题 | 前18页正文；后10页原题，共28页 |
| [Lecture 5–6 双语题解](materials/04_bilingual_solutions/Lectures_05-06_Bilingual.pdf) | 16组题；20项选择题 | 前13页正文；后9页原题，共22页 |

**Lecture 4：本次上传没有独立的 additional examples。** 第4讲31页课件已检查并归档。Lecture 1 没有附官方批注解答版，本次题解为独立推导；Lecture 2、3、5、6 使用题目版与批注版交叉核对并重新计算。

## 文件结构

本目录包含课程资料索引、`Presentation/` 演讲资料和 `materials/` 课程原稿。

```text
wireless communication/
├── README.md
├── Presentation/               小组演讲、提案和排练稿
└── materials/
    ├── 01_course_information/   课程指南
    ├── 02_lectures/             Lecture 1–6 主课件
    ├── 03_additional_examples/  按讲次保存例题与批注原稿
    ├── 04_bilingual_solutions/  两册双语速读 PDF
    ├── 05_assignments/          Assignment 1、2 及官方解答
    ├── 06_tests/                Test 1、Test 2 官方解答；后续考卷归入此处
    ├── 07_editable_sources/     双语题解的 LaTeX、构建脚本和核对说明
    ├── SOURCE_MANIFEST.csv      24份原文件的来源、路径、页数、大小、SHA-256
    └── SOURCE_CHECKS.sha256     原文件完整性校验清单
```

## 课程指南与主课件

[课程指南 guidelines.pdf（2页）](materials/01_course_information/guidelines.pdf)：课程组织、先修要求、参考书、考核与小组讨论要求。指南中的要求作为课程资料保留。

| 讲次 | 主题 | 主课件 |
| --- | --- | --- |
| Lecture 1 | 无线通信概览；附加例题复习概率、复向量与矩阵 | [20页](materials/02_lectures/6603_Lecture1.pdf) |
| Lecture 2 | 衰落信道：传播、时延/多普勒、信道模型 | [18页](materials/02_lectures/6603_Lecture2.pdf) |
| Lecture 3 | 分集：时间、空间、频率分集，DSSS、OFDM | [39页](materials/02_lectures/6603_Lecture3.pdf) |
| Lecture 4 | 衰落信道容量：AWGN、遍历容量、中断容量 | [31页](materials/02_lectures/6603_Lecture4.pdf) |
| Lecture 5 | 多址接入：集中式 MAC、正交/非正交接入 | [36页](materials/02_lectures/6603_Lecture5.pdf) |
| Lecture 6 | 分布式 MAC：随机接入与 Wi-Fi 网络 | [40页](materials/02_lectures/6603_Lecture6.pdf) |

## Additional examples 原稿

`_a.pdf` 是相应题目的批注解答版，不作为另一套新题重复整理。

| 讲次/组次 | 题目版 | 批注解答版 | 主要内容 |
| --- | --- | --- | --- |
| L1 | [2页](materials/03_additional_examples/Lecture_01/6603_Lecture1_additional%20examples.pdf) | 未提供 | 正态尾概率、加权均值、转置/共轭/范数、矩阵秩 |
| L2 | [5页](materials/03_additional_examples/Lecture_02/6603_Lecture2_additional%20examples.pdf) | [8页](materials/03_additional_examples/Lecture_02/6603_Lecture2_additional%20examples_a.pdf) | 双径时延、多普勒、平坦/选择性及快/慢衰落 |
| L3 | [3页](materials/03_additional_examples/Lecture_03/6603_Lecture3_additional%20examples.pdf) | [3页](materials/03_additional_examples/Lecture_03/6603_Lecture3_additional%20examples_a.pdf) | MIMO/Alamouti、重复分集、DSSS、OFDM |
| L5 第1组 | [2页](materials/03_additional_examples/Lecture_05/6603_Lecture5_additional%20examples_1.pdf) | [2页](materials/03_additional_examples/Lecture_05/6603_Lecture5_additional%20examples_1_a.pdf) | CDMA 近远效应、功率控制、OFDMA |
| L5 第2组 | [4页](materials/03_additional_examples/Lecture_05/6603_Lecture5_additional%20examples_2.pdf) | [4页](materials/03_additional_examples/Lecture_05/6603_Lecture5_additional%20examples_2_a.pdf) | 和容量、Rake/SIC、正交资源分配、多用户和速率 |
| L6 | [3页](materials/03_additional_examples/Lecture_06/6603_Lecture6_additional%20examples.pdf) | [3页](materials/03_additional_examples/Lecture_06/6603_Lecture6_additional%20examples_a.pdf) | ALOHA 成功概率、接入时延、碰撞模型平均和速率 |

## 作业与考卷

作业题目和官方解答均保持原样；本次双语整理范围为 additional examples。Test 2 原上传文件名为 `Test 2_solution(1).pdf`，归档时统一命名为 `Test 2_solution.pdf`，文件内容保持不变。

| 文件组 | 题目 | 官方解答 | 复习重点 |
| --- | --- | --- | --- |
| Assignment 1 | [3页](materials/05_assignments/Assignment_01/Assignment%201.pdf) | [6页](materials/05_assignments/Assignment_01/Assignment%201_solution.pdf) | 大尺度衰落、双径、MRC/MIMO 分集、OFDM、信道容量 |
| Assignment 2 | [2页](materials/05_assignments/Assignment_02/Assignment%202.pdf) | [6页](materials/05_assignments/Assignment_02/Assignment%202_solution.pdf) | 多址容量区域、SIC、功率/带宽分配、CDMA、ALOHA |
| Test 1 | 未提供独立空白试卷 | [Test 1_solution，4页，含题干](materials/06_tests/Test%201_solution.pdf) | 时延/多普勒、空间分集、DSSS、信道容量 |
| Test 2 | 未提供独立空白试卷 | [Test 2_solution，4页，含题干](materials/06_tests/Test%202_solution.pdf) | 多址接入、Rake/SIC、OFDMA、ALOHA/ACB、Wi-Fi |

以后若补充考卷，归入 `materials/06_tests/`，并更新本索引和来源校验清单。

## 手写与解答核对要点

- **L1 Q1**：精确概率约2.275%，原选项2%是最近近似值。**Q7** 左下角为6，矩阵秩为2，已放大并独立复核。
- **L2 Q4**：多普勒支持区间为 [−0.1,0.1] Hz；依本讲第9页的全宽定义，扩展应为0.2 Hz。官方解答写0.1 Hz，正文同时列明原值和差异。
- **L3 Q1**：9阶分集采用批注的3个有效独立发射维度近似；有限、满秩相关本身不必降低渐近分集阶数。**Q5** 保留题给假设参数计算，并说明它们不是实际802.11a标准参数。
- **L5-1 Q1**：红色批注把距离比写反，应为1000/500=2；正确接收功率比仍为1/16。其余舍入、单位和模型说明见对应PDF。

完整核对说明随题目写在PDF中，也保存在 [Lecture 1–3 源文件](materials/07_editable_sources/Lecture_01-03/) 和 [Lecture 5–6 源文件](materials/07_editable_sources/Lecture_05-06/notes.md)。

## 来源完整性与重新生成

[来源清单 CSV](materials/SOURCE_MANIFEST.csv)记录24份原始PDF（此前压缩包中的23份，以及新增的Test 2官方解答），记录原路径、整理后路径、页数、字节数及SHA-256；[校验清单](materials/SOURCE_CHECKS.sha256)可从 `materials/` 中执行 `sha256sum --check SOURCE_CHECKS.sha256`。

重建两册PDF：在 `materials/07_editable_sources/` 中运行 `python build.py`；也可用 `--edition 01-03` 或 `--edition 05-06` 仅重建一册。依赖 Python 3、PyMuPDF、XeLaTeX、Noto Serif/Sans CJK SC 字体及常见 TeX 包。生成过程检查字体缺字和排版溢出，并保留原题正确的显示方向。
