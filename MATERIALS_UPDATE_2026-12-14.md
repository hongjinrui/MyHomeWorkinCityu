# 2026-12-14 资料补充记录

本次核对 GitHub 当前文件、用户截图所指本地原件、学校 Outlook 中 EE8405 教师通知，以及 Canvas 的 EE8405、EE6603 文件清单。

## 新增文件

新增来源文件和生成成品共 **49 份**，另更新必要的说明与导航。

| 来源 | 数量 | 处理 |
| --- | ---: | --- |
| My_cloud 截图列出的原文件 | 9 | 按排队论、无线通信与通信优化归档，原件字节不变 |
| EE8405 Canvas 缺失原件 | 37 | 讲义、Tut1–8、Poisson 表格、历史试卷和配套表、课程说明 |
| 2026 期末整理成品 | 3 | 重排试卷 PDF、独立解答 PDF、含公式答案 Excel |

第一张截图中未画框的文件也已纳入。`Caustic Beam.xmind` 和 `SURVEY.xmind` 属于无线通信研究阅读图，存于 `wireless communication/personal_notes/Research/`；`Wireless Communication.xmind` 存于同课程个人笔记。`通信中的优化问题.xmind` 按主题独立归档，未推测课程代码。

两份排队论复习 PDF、Word 速查页和暑期 XMind 为个人复习资料；双语历年试卷也是个人整理，与教师原稿分开保存。

## Canvas 的去重与取舍

完整导出包有 62 个文件：

- 23 份与仓库已有原件 SHA-256 一致，复用既有路径。
- 37 份此前缺失的课程原件已补充。
- 1 份主课件是已有另一版本。两版均 521 页，文本差异仅在第 416–431、506 页，与先前整理记录一致。保留根目录的 Processor Sharing 引用修正版，不把 Eq. (??) 重新引入主课件。Canvas 原件哈希及取舍记录在同步表中。
- 1 份 `Microsoft_Lens.pdf` 是扫描工具说明，与课程学习和考试范围无关，未新增到仓库。

当前 Canvas 的 2025/26 答案 Word 与已存版不同，包含 Q1 图中状态标签及排版变化。现把当前版以 `_Canvas_2026-12-14` 后缀放入对应年份，与旧版并存。2024 Q5 的两份原配套 Excel 已补齐，导航中原有“缺失”说明已更新。

无线通信 Canvas 根目录的指南、作业、测验解答，以及 Lecture Notes 中 17 份课件和例题，均已在仓库中找到对应资料，本次不重复导入。既有 Seminar 文件和每周作业未改写。

## 考试通知与试卷

[教师通知摘要](Que%20Theory/materials/90_administration/Final_2026_Exam_Requirements.md)保存了 2026-12-10 的考试范围、期中内容、两阶段考试、手写双面 A4 速查页、复制打印手写材料，以及 Excel 公式要求。只记录相关课程信息，没有发布 Outlook 收件人列表或无关邮件。

[2026 期末目录](Que%20Theory/materials/04_exams/Final_2026/README.md)包含全部 Q1–Q5。提供的题面是原卷第 2–4 页；未提供封面，未推测封面内容。PDF 使用可搜索文字、重新制作的表格与公式，没有合并照片。未依据答题册里的手写答案生成独立解答，也没有上传含学号和座位号的答题册照片。

独立解答明确说明 Q1 缺失的分配策略，并分别给出策略结果；Q4 得到 5/119 秒；Q5 的最小 N 为 7。尚无本次考试官方答案可供比对。

## 核验与来源

- 新增文件来源、相对路径、字节数和哈希：[ADDITIONS_2026-12-14.csv](ADDITIONS_2026-12-14.csv)。
- 新增原件与生成成品校验：[ADDITIONS_2026-12-14.sha256](ADDITIONS_2026-12-14.sha256)，从仓库根目录运行 `sha256sum --check ADDITIONS_2026-12-14.sha256`。
- 全部 Canvas 输入的导入、复用、排除和版本记录：[CANVAS_SYNC_2026-12-14.csv](Que%20Theory/materials/CANVAS_SYNC_2026-12-14.csv)。其中 variant_not_retained 行的哈希属于未保留的 Canvas 版本，不应拿该哈希校验所指的修正版路径。
- 两份 PDF 已检查文字、页数与逐页渲染。答案工作簿使用公式重新计算，并测试 Q5 更改到达率、零到达和缺失输入，Q1 的策略切换，以及 Q3 的方差变化。保存后的公式、字体、标题、页设置与引用检查通过。未在原生 Microsoft Excel 中打开重算。

教材公式参考：[Moshe Zukerman, Introduction to Queueing Theory and Stochastic Teletraffic Models](https://arxiv.org/abs/1307.2968)。原卷、教师课件与通知、个人笔记、独立推导分别标识，资料中的考试提交说明没有作为本次操作指令执行。
