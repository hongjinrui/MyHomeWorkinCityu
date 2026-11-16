MA Survey 中文版（17 页）

可移动天线：通信、信道获取与感知/通感一体化。
当前中英文演示均为 15 页正文和 2 页参考文献，共 17 页。
第 2 页为信道模型，第 3 页为研究概览；原第 15 页方法选择页已删除。
参考文献以双栏排入两页，共 23 条，保留完整题名、编号与链接。
CSI 获取、NMSE 比较、原型和移动反馈四页的源码、图表、措辞与备注保持原样。

文件
----
MA_Survey_Beamer_zh.pdf：17 页演示 PDF。
MA_Survey_Notes_zh.pdf：含中文演讲者备注的 PDF，共 32 页。
MA_Survey_Beamer_zh.tex：可编辑 LaTeX 源码。
上一级目录保存演示 PDF 副本和完整中文源码 ZIP。
当前交付为 PDF；此前的中文 PPTX 保留为历史文件。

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

页码
----
1 封面；2 位置相关信道；3 研究概览；4–6 通信设计；
7–10 信道获取与实现；11–14 感知与通感一体化；15 总结；16–17 参考文献。
讲者分工和 10 分钟时间安排保存在 talk_plan.json 与演讲者备注中。

文字修订采用 Humanizer 写作 skill：
https://github.com/blader/humanizer/blob/main/SKILL.md
