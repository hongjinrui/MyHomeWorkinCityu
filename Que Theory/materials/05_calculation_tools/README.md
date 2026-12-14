# 计算表与公式参考

PDF 与 Excel 分别提供阅读快照和可编辑计算，不能只因名字相近或含相同公式就删掉一份。这里保存教师原始表格，未改写参数，也未把所有原表公式当作已验证的计算程序。

| 文件组 | 阅读版 | 可编辑表 | 实际用途 |
| --- | --- | --- | --- |
| Erlang B/C | [Erlang B and C.pdf（7页）](Erlang/Erlang%20B%20and%20C.pdf) | [erlang B and C.xls](Erlang/erlang%20B%20and%20C.xls) | B、C、ρ及M/M/k队长/延迟；示例λ=19.5、μ=1；PDF为宽表打印 |
| Erlang B及溢出业务 | [erlang.pdf（6页）](Erlang/erlang.pdf) | [erlang.xls](Erlang/erlang.xls) | PDF为Erlang首sheet的B表快照，A=19.5、k=0…307；XLS还含Hayward和REM溢出业务模板 |
| 相关系数 | [Correlation.pdf（3页）](Correlation/Correlation.pdf) | [correlation.xlsx](Correlation/correlation.xlsx) | 总体/样本Pearson相关公式，Excel用CORREL与逐项手算交叉演示 |

日常计算优先打开Excel；PDF是只读参照，无需把它们再当作两套新讲义学习。两组Erlang工具保留，是因为第一组有B/C与延迟，第二组还有溢出业务模板。

**使用前检查：** Erlang C及无限等待室M/M/k延迟要求k>A。B/C原表在ρ≥1处以INFINITY标示，且较大k处部分结果列未填完整；修改参数时需检查公式是否已覆盖目标行，不能只读一个缓存单元格。

2025/26 Q5的光信道表是已代入A=180的考试实例，保存在[相应考试目录](../04_exams/Final_2025-26/)，不与通用表合并。2024 Q5 的两份原配套 XLS 已从 Canvas 补齐，见[考试目录](../04_exams/Final_2024/)。

2026-12-14 新增教师提供的 [Poisson.xlsx](Poisson/Poisson.xlsx)，原样保存公式。新做的 [2026 期末答案 Excel](../04_exams/Final_2026/EE8405_Final_2026_Answers.xlsx)为独立计算文件，其中 Q5_Multiplexer 展示 M/M/N 的完整递推和信道数判断，与这些教师原表分开标识。
