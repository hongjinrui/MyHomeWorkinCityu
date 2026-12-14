# 讲义与专题导航

主课件为课程根目录的 [EE6610_Slides.pdf](../EE6610_Slides.pdf)，521 页。下列页码均为阅读器从 1 开始计数的 **PDF 物理页码**，不是每章重新编号的幻灯片页脚。

| 课件标识 | 主题 | PDF 页码 |
| --- | --- | --- |
| 说明页 | 教材来源与课件说明 | 1 |
| Basic Probability Topics | 概率、随机变量、分布、矩与极限定理 | 2–124 |
| Chapter 2 | 随机过程；Poisson、DTMC、CTMC、生灭过程、MMPP/IPP | 125–215 |
| Chapter 3 | 排队与话务基本概念、Little 公式、PASTA | 216–250 |
| Section 4.1 | 置信区间 | 251–263 |
| Section 4.2 | G/G/1 离散事件仿真 | 264–273 |
| Chapter 5 | 确定性排队模型 | 274–299 |
| Chapter 6 | M/M/1 | 300–333 |
| Chapter 7 | M/M/∞ | 334–349 |
| Chapter 8 | M/M/k/k；Erlang B、修订与扩展 | 350–399 |
| Chapter 9 | M/M/k；Erlang C | 400–415 |
| Chapter 13 | Processor Sharing | 416–431 |
| Chapter 16 | M/G/1 与扩展；优先级队列 | 432–455 |
| Section 19.1 | Jackson Networks | 456–476 |
| Section 19.2 | 电路交换网络阻塞概率与 EFPA | 477–490 |
| 末尾独立专题 | 蜂窝移动网络分析与仿真；信道预留 | 491–521 |

## 主课件之外的材料

| 材料 | 用途 | 与主线的关系 |
| --- | --- | --- |
| [classnotes.pdf（297页）](01_reference_notes/classnotes.pdf) | Moshe Zukerman《Introduction to Queueing Theory and Stochastic Teletraffic Models》完整教材，查详细推导与习题 | 参考书，不是另一份幻灯片；按需查阅 |
| [Chapter 11（4页）](02_supplements/Chapter_11_State_dependent.pdf) | 状态相关到达/服务率、平衡方程、阻塞概率与 PASTA 限制 | 主课件缺此章；教材对应 PDF 191–193 页 |
| [Chapter 12（7页）](02_supplements/Chapter_12_Finite_buffer.pdf) | 有限缓冲：D/D/1/N、突发到达、M/M/1/N | 主课件缺此章；教材第12章为 PDF 194–213 页，独立讲义主要对应 194–196 页 |
| [Additional Tutorial（2页）](03_tutorials/Additional%20Tutorial.pdf) | 单小区完整计算例题；保持时间、Erlang B、信道数设计 | 配合主课件 494–495 页 |
| [EFPA tutorial（2页）](03_tutorials/EFPA%20tutorial.pdf) | 均匀蜂窝网络固定点迭代；收敛阻塞率约 0.18411 | 配合主课件 497–501 页 |

**编号提示：** 以主课件编号对照现有作业。2025 版教材第19章为 Multi-access，第20章为 Network Models；主课件则用 Section 19.1/19.2 及末尾蜂窝网络专题。教材与课件章节号不能机械对应。

**已核实的阅读提示：** `EFPA tutorial.pdf` 第1页写出 p_h = δ/(μ+δ) 后，代入分子误印为 1/3，应为 1/2；最后结果 3/5 正确，第2页迭代也使用正确值。原文件保留原样，未直接改写。

## 2026-12-14 补齐的讲义与教程

老师的[期末范围通知](90_administration/Final_2026_Exam_Requirements.md)明确覆盖全部课件及期中内容，并点名以下独立文件：

- [Section 19.3 Mobile Networks](02_supplements/Section_19_3_Mobile_networks.pdf)：移动网络专题原稿。
- [teletraffic.pdf](02_supplements/teletraffic.pdf)、[general queueing - suplementary.pdf](02_supplements/general%20queueing%20-%20suplementary.pdf)：话务与一般排队补充。
- [probability.pdf](02_supplements/probability.pdf)、[First lecture question.pdf](02_supplements/First%20lecture%20question.pdf)：概率基础与首课问题。
- [Tut1](03_tutorials/Tut1.pdf)、[Tut2](03_tutorials/Tut2.pdf)、[Tut3](03_tutorials/Tut3.pdf)、[Tut4](03_tutorials/Tut4.pdf)、[Tut5](03_tutorials/Tut5.pdf)、[Tut6](03_tutorials/Tut6.pdf)、[Tut7](03_tutorials/Tut7.pdf)、[Tut8](03_tutorials/Tut8.pdf)。
- [参考链接 PowerPoint](01_reference_notes/Weblinks/)和[课程介绍及公式页示例](90_administration/Course_Introduction/)。

Canvas 主课件与仓库版都为 521 页，文本差异仍仅出现在 416–431、506 页，符合早期整理时已记录的版本差别。保留根目录已有的 Processor Sharing 引用修正版，避免将 Eq. (??) 带回主课件；原始版本的哈希和取舍记录在本次同步 CSV 中。
