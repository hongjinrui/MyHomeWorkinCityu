# Wireless Communication Presentation

主题为 **Movement-Delay-Aware Movable Antenna Communications**。本目录保存presentation相关资料；原始已通过提案保留不改，演讲分工采用本次讨论的新结构。

## 初版演讲稿

- [中文演讲稿 Markdown](Speech_Draft_v1_zh.md)：便于GitHub阅读与逐段修改。
- [中文演讲稿 PDF](Speech_Draft_v1_zh.pdf)：排练与阅读版。
- [中文演讲稿 Word](Speech_Draft_v1_zh.docx)：方便三人编辑；公式保留为Word数学对象。
- [来源、推导与问答准备](Sources_and_Notes.md)：课程页码、论文链接、模型条件、单位和教学算例。
- [已通过提案](proposal_V3.pdf)：研究背景；不再按其旧分工组织初稿。

## 三人分工

| 顺序 | 讲者暂沿用提案 | 内容 | 暂定排练时间 |
| --- | --- | --- | --- |
| 第一人 | Zhanwen Zhang | Lecture 2信道公式、非MA方法综述、MA的数学机制 | 5分钟 |
| 第二人 | Peide Li | MA代表性研究方向，并引出移动时延 | 4分钟 |
| 第三人 | Jinrui Hong | 移动时延、单用户取舍、多用户耦合、求解思路与结论 | 6分钟 |

15分钟是本稿预算，不是课程已确认时长；稿末附10分钟压缩方案。课程指南建议理解后脱稿表达，因此本稿用于排练与内容讨论。讲述语言暂为中文，英文术语和论文题名保留。

本稿的Time-delay明确指机械 **movement delay**，区别于传播时延、多径时延扩展和true time delay。两张图为自制教学示意，其中三候选数值例子不是论文仿真或硬件实测结果。本阶段完成演讲稿与配套材料，尚未制作幻灯片。

## 文件与重新生成

`assets/` 保存两张教学图和算例CSV；`source/` 保存生成脚本。原论文通过来源链接访问，不重复归档全文。

依赖Python 3、NumPy、Matplotlib、Pandoc、XeLaTeX、Noto CJK字体。所有输出仍在本目录，中间编译文件在仓库外的 `work/` 下。

```bash
python source/generate_figures.py
python source/build_documents.py
```

正文修改后重新生成PDF与Word，再一起提交，避免版本不同步。初稿日期：2026年11月10日。
