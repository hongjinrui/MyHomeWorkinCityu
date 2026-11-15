# Wireless Communication Presentation

## English LaTeX Beamer research survey — ten-minute version

**Movable Antennas: Communication, Channel Acquisition, and Sensing/ISAC** is a
research survey with **16 main slides and four reference slides**. A title page
and research map introduce the connection between communication, channel
acquisition/control, and sensing/ISAC. Each domain links its research questions
to method families and representative studies, with supporting equations and
figures. The ten-minute notes focus on these connections and the main method
choices rather than individual algorithm derivations. Illustrated method
explanations cover local lower bounds within AO/SCA (P6) and joint geometry and
beamforming with self-interference in full-duplex ISAC (P14).

Zhanwen Zhang's section (P7–10) uses the content and figures from his supplied
presentation: model-based versus model-free channel acquisition, the original
NMSE comparison, prototype measurements, arrival feedback, and movement delay.
The first source slide is split across two pages to keep the figures readable;
the source script is incorporated into English presenter notes.

- [Presentation PDF](MA_Survey_Beamer.pdf)
- [LaTeX source](latex_ma_survey/MA_Survey_Beamer.tex)
- [Complete source package](MA_Survey_LaTeX_Source.zip)
- [Build instructions and slide guide](latex_ma_survey/README.txt)
- [PDF with presenter notes](latex_ma_survey/MA_Survey_Notes.pdf)
- [Slide preview](latex_ma_survey/Preview.png)
- [Verified literature and method map](latex_ma_survey/references.json)
- [Private speaking plan and slide budgets](latex_ma_survey/talk_plan.json)

Slides, figure labels, and notes are in English. Compile with **XeLaTeX**;
for Overleaf, upload the complete `latex_ma_survey/` directory, including
`figures/`. Standard Latin Modern fonts are used.

All three presenters use identical styling. Jinrui Hong opens the talk;
technical speaking time is planned at three minutes per person, with one
additional minute for the opening. These assignments appear only in the notes
and private speaking plan. Research areas use a consistent category color.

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
