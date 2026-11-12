这个文件夹是给排队论（EE6610）用的。

## 每次完成作业的规则

以下规则于 2026-11-05 按用户要求记录，后续处理本课程作业时默认沿用。

- 先查看 `posted homework` 中最近几周的实际提交，确定已经完成到哪里，再补到用户本次说明的学习进度。以课程课件的章节编号为准；公开课本的新版可能调整过编号。
- 周次沿用用户说明和已有提交记录，不用日历周数代替课程周次。2026-11-05 这次按 Week 10 处理，用户说明当天已学完 Section 19。
- 学生信息：Hong Jinrui，学号 60632824，课程 EE6610。作业正文沿用之前几周的英文。
- 最终压缩包命名为 `homework_week{周次}_60632824.zip`，其中 PDF 命名为 `homework_week{周次}_60632824.pdf`。
- PDF 使用简单朴素的作业格式：A4、黑白、普通字号，写题号、必要推导、计算结果及简短说明。沿用之前的 Problem / Solution 风格，不做复杂封面、装饰或过度包装。
- 编程题提供可运行的解题代码；仿真要实际运行，说明参数及比较指标，按题目和既往做法给出必要的置信区间。
- **ZIP 内只放最终 PDF 和解题代码。** 不放排版用的 `.tex`、编译文件、日志、CSV/JSON 结果、截图、草稿、缓存、测试和其他过程性文件。规则文档也不放进作业 ZIP。
- 最终 ZIP 存入本仓库的 `Que Theory/posted homework/`。过程性文件留在工作区，不提交到 GitHub；已提交的旧作业不因新规则而自动改包。
- 课件明确引用的书中习题也要核对来源；课件演示计算有笔误时，以题设和正确方程计算，并在必要处简短说明。

## 最近一次完成记录

- Week 9：已覆盖 Chapter 7、Chapter 8，最后一道明确作业到 Chapter 8 slide 39。
- Week 10：补齐 Chapter 8 之后至课件 Section 19 结束的明确作业：Chapter 16 优先级队列推导及所引课本优先级习题 16.11--16.15、Section 19.2 四节点环网 EFPA、49 小区网络仿真及 EFPA 对比。Chapter 9、Chapter 13 和 Section 19.1 的课件没有额外明确 Homework。
- Week 10 交付：`posted homework/homework_week10_60632824.zip`，内含一份 PDF 和两份 Python 解题代码。

- Week 11（2026-11-12，课程结束）：核对第 10 周已覆盖课件全部明确 Homework；用户确认本周没有新题，要求检查并补齐课程末尾内容。因此补充 Cellular Mobile Networks slides 27--31（PDF 517--521 页）的信道预留模型：稳态分布、两类阻塞概率、边界检查、精确数值及 CTMC 仿真比较。PDF 明确标为 Supplementary Exercises，不将补充练习写成老师新增布置的题目。
- Week 11 交付：`posted homework/homework_week11_60632824.zip`，内含一份 3 页英文 PDF 和 `channel_reservation.py`。仿真实际运行，每种预留设置 20 次独立重复，附 95% 置信区间；过程文件留在仓库外的工作区。
