# Wireless Communication Presentation

当前采用 **Movable Antennas: Communication, Channel Acquisition, and ISAC**，面向没有MA背景的听众，按教师反馈组织为10分钟survey。三块核心综述分别覆盖通信优化、空间信道获取与实现、感知与通感一体化。原始proposal和v1深挖移动时延的讲稿保留作历史资料，不再作为当前分工依据。

## 最新审核框架 v3

- [讲稿框架 PDF](Survey_Outline_v3_zh.pdf)：供三人审核的九画面大纲，含逐页计时、课程公式出处、三块综述的联系、交接句和Hong开场／总结口述示例。
- [讲稿框架 LaTeX](Survey_Outline_v3_zh.tex)：可修改、可重新编译的源文件。

v3从 **Lecture 2第14页** 的离散时间输入输出公式出发，解释MA后交代全场路线；最后单独预留45秒总结。分工保持Li讲通信优化、Zhang讲信道获取与实现、Hong负责开场和感知／ISAC及总结。Hong最后3分钟拆为2分15秒综述与45秒总结，总时长10分钟。

这次提交是框架审核版；v2完整逐字稿保留供对照，尚未按v3重写开场和总结。两者不一致时，**以v3审核框架为后续改稿依据**。此文档不是最终幻灯片。

在本目录执行以下命令生成框架PDF，依赖XeLaTeX与Noto CJK字体：

```bash
python source/build_outline.py
```

## 完整逐字稿 v2（对照稿）

- [中文survey演讲稿 Markdown](Speech_Survey_v2_zh.md)：此前完整正文，含8个画面建议与可直接排练的口述段落。
- [中文survey演讲稿 PDF](Speech_Survey_v2_zh.pdf)：阅读与排练版。
- [中文survey演讲稿 Word](Speech_Survey_v2_zh.docx)：三人协作编辑版；最终内容应回写Markdown并重新导出。
- [survey来源、模型边界与问答](Survey_Sources_and_Notes.md)：S1–S11文献、论断定位、教学图说明及问答准备。

| 顺序 | 讲者 | 内容 | 时间预算 |
| --- | --- | --- | --- |
| 开场 | Jinrui Hong | MA原理与三块研究地图 | 1分钟 |
| 第一部分 | Peide Li | 信号增强、MIMO空间复用、多用户干扰管理 | 3分钟 |
| 第二部分 | Zhanwen Zhang | 空间信道获取、两类方法、原型与控制闭环 | 3分钟 |
| 第三部分 | Jinrui Hong | 阵列几何与感知、角度歧义、ISAC性能权衡及收束 | 3分钟 |

总时长10分钟，交接、指图和总结包含在内；排练目标约9分40秒。时间为写作预算，需真人排练确认。讲稿暂用中文，保留英文术语。此阶段提供演讲稿与配图，尚未制作幻灯片。

## 教学图与重建

- `assets/two_path_position.png`：保留的理想双径教学图，供开场说明相长相消。
- `assets/survey_channel_acquisition.png`：合成三径信道的完整空间图与少量测量点对照；不展示或声称某种重构算法的精度。
- `assets/survey_sensing_geometry.png`：同样6个阵元、不同布局的角度响应相关度，帮助解释孔径与角度歧义；不是CRB、MSE、优化结果或实测曲线。

依赖Python 3、NumPy、Matplotlib、Pandoc、XeLaTeX和Noto CJK字体。在本目录执行：

```bash
python source/generate_survey_figures.py
python source/build_documents.py
```

导出脚本默认使用v2源稿，生成同名PDF与Word；中间TeX和日志保存在仓库外的`work/`。如需重新生成历史v1：

```bash
python source/generate_figures.py
python source/build_documents.py --manuscript Speech_Draft_v1_zh.md
```

## 历史资料

- [已通过提案](proposal_V3.pdf)：原文件保留，不反向改写。
- [v1 Markdown](Speech_Draft_v1_zh.md)、[v1 PDF](Speech_Draft_v1_zh.pdf)、[v1 Word](Speech_Draft_v1_zh.docx)：旧15分钟预算，以移动时延为重点。
- [v1来源与推导](Sources_and_Notes.md)：对应旧稿R系列编号，勿与当前S系列混用。
- `assets/movement_tradeoff.png`与`assets/teaching_example.csv`：旧稿移动时延教学算例，不属于当前主讲。

v3框架与v2对照稿更新日期：2026年11月12日。
