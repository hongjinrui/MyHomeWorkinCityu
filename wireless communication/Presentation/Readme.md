# Wireless Communication Presentation

## 正式演示：中英文 PDF（22 页）

**可移动天线：通信、信道获取与感知/通感一体化**，含 **20 页正文和 2 页参考文献**。中英文版本使用相同的内容结构，参考文献共 23 条，保留完整题名与链接。含演讲者备注的 PDF 为 42 页。

| 语言 | 演示 PDF | 含演讲者备注的 PDF | 可编辑源码 |
| --- | --- | --- | --- |
| 中文 | [中文版 PDF](MA_Survey_Beamer_zh.pdf) | [中文备注版](latex_ma_survey_zh/MA_Survey_Notes_zh.pdf) | [LaTeX](latex_ma_survey_zh/MA_Survey_Beamer_zh.tex) · [完整源码包](MA_Survey_LaTeX_Source_zh.zip) |
| English | [English PDF](MA_Survey_Beamer.pdf) | [English presenter notes](latex_ma_survey/MA_Survey_Notes.pdf) | [LaTeX](latex_ma_survey/MA_Survey_Beamer.tex) · [Complete source package](MA_Survey_LaTeX_Source.zip) |

第 2 页介绍位置相关信道模型，第 3 页给出研究概览；第 4 至 11 页为 Li 的通信部分，第 12 至 15 页为信道获取与实现，第 16 至 19 页为感知与通感一体化，第 20 页总结，第 21 至 22 页为双栏参考文献。

Li 的部分以[他提供的 PPT 原稿](source/li_communication/Li_Communication_Audience_Friendly.pptx)为准，采用其中全部 8 页内容及 3 张论文仿真图；原稿的参考文献并入演示末尾。内容依次介绍多径、链路可靠性、MIMO 数据流与容量、联合位置设计，以及多用户干扰和功率控制。其他讲者的内容保留。

- [Li 部分的图表与数值来源记录](latex_ma_survey/research_maps/li_section_sources.json)
- [英文版编译方法与逐页索引](latex_ma_survey/README.txt) · [中文版编译方法](latex_ma_survey_zh/README_zh.txt)
- [演示缩略图](latex_ma_survey/Preview.png)
- [文献资料与方法记录](latex_ma_survey/references.json) · [讲者分工与时间安排](latex_ma_survey/talk_plan.json)

使用 XeLaTeX 编译；英文采用 Latin Modern 字体，中文另需 Noto Sans CJK SC。演讲安排为 10 分钟：开场 1 分钟，三位讲者的技术部分各 3 分钟。

当前演示交付为 PDF。旧版 20 页 PPTX 保留为历史文件；上面的 Li PPT 链接保存的是收到的原稿。

## CityUHK 学术 PPT 模板（24 页）

白底、CityUHK logo、可编辑公式和图表，已填入无线通信的模型、推导、仿真结果与说明，并附中文备注。

- **[下载 PPTX 模板](CityUHK_Wireless_Academic_Template.pptx)**
- [PDF 预览](CityUHK_Wireless_Academic_Template.pdf) · [版式缩略图](CityUHK_Academic_Template_Preview.jpg)
- [使用说明与页码索引](CityUHK_Template_Guide_zh.md) · [生成源码与示例数据](source/cityu_academic_template/)

**Movable Antennas: Communication, Channel Acquisition, and ISAC**，10分钟综述。

## 早期展示框架（历史资料）

- [PDF](Survey_Outline_v3_zh.pdf)
- [LaTeX源文件](Survey_Outline_v3_zh.tex)

| 时段 | 讲者 | 内容 |
| --- | --- | --- |
| 0:00–1:00 | Jinrui Hong | 课程公式、MA原理与讲解流程 |
| 1:00–4:00 | Peide Li | 通信性能优化 |
| 4:00–7:00 | Zhanwen Zhang | 空间信道获取与实现 |
| 7:00–9:15 | Jinrui Hong | 感知与ISAC |
| 9:15–10:00 | Jinrui Hong | 整体总结 |

引入公式来自Lecture 2第14页。框架依次涵盖通信收益、信息与实现条件、感知及通感功能，并在结尾总结各部分的联系。

## 讲稿与资料

- v2逐字稿：[Markdown](Speech_Survey_v2_zh.md)、[PDF](Speech_Survey_v2_zh.pdf)、[Word](Speech_Survey_v2_zh.docx)。
- [参考文献与备课资料](Survey_Sources_and_Notes.md)。
- [原proposal](proposal_V3.pdf)。

v3为早期展示框架，其中的时间分配已由当前英文版的讲者备注和 speaking plan 替代。当前版本在全面综述与10分钟讲述之间做了整合，见上方LaTeX章节。v2逐字稿保留供对照。
