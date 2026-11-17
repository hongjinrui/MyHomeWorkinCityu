MA Survey 中文版（22 页）

可移动天线：通信、信道获取与感知/通感一体化。
当前中英文演示均为 20 页正文和 2 页参考文献，共 22 页。
第 4 至 11 页以 Li 提供的 PPT 为准，采用全部 8 页通信内容和 3 张论文仿真图。
原稿的参考文献并入末尾两页，共保留 23 条题名、编号与链接。
其他讲者内容保留，CSI 获取、NMSE 比较、原型与移动反馈移至第 12 至 15 页。

文件
----
MA_Survey_Beamer_zh.pdf：22 页演示 PDF。
MA_Survey_Notes_zh.pdf：含中文演讲者备注的 PDF，共 42 页。
MA_Survey_Beamer_zh.tex：可编辑 LaTeX 源码。
上一级目录保存演示 PDF 副本和完整中文源码 ZIP。
当前交付为 PDF；此前的中文 PPTX 保留为历史文件。
Li 原稿保存在 ../source/li_communication/Li_Communication_Audience_Friendly.pptx。
图表与数值来源记录在 research_maps/li_section_sources.json。

编译
----
需要 XeLaTeX、常用 Beamer/TikZ 宏包和 Noto Sans CJK SC 字体。
在本目录运行：

  make slides
  make notes

也可两次运行：
xelatex -interaction=nonstopmode -halt-on-error MA_Survey_Beamer_zh.tex
图表中文标签已包含在 figures/ 内的 PDF 中。
xeCJK/ctexhook 等支持文件按各文件内的 LPPL 许可分发。

页码与讲者
----------
1 封面；2 位置相关信道；3 研究概览。
4 至 11 为 Li 的通信部分：多径、可靠性、MIMO 数据流、联合位置设计、
容量仿真、多用户干扰、联合功率控制与 12 用户功率仿真。
12 至 15 为信道获取与实现；16 至 19 为感知与通感一体化；
20 总结；21 至 22 参考文献。

开场由 Jinrui Hong 负责，60 秒；Li 通信部分 180 秒；
Zhanwen Zhang 的信道获取部分 150 秒；Jinrui Hong 的感知部分 180 秒；
Zhanwen Zhang 总结 30 秒，共 600 秒。
Li 的 8 页分别安排 20、20、25、25、25、20、25、20 秒。
完整分工保存在 talk_plan.json 与演讲者备注中。

文字修订采用 Humanizer 写作 skill：
https://github.com/blader/humanizer/blob/main/SKILL.md
