MA Survey 中文版（20 页）

本目录是当前正式英文演示 MA_Survey_Beamer 的独立中文副本。
保留 16 页主体和 4 页参考文献的顺序、页幅、公式、数值、图表数据与配色。
英文正文、标题、图注、图表标签、参考文献题名和演讲者备注已翻译。
姓名、标准缩写、公式符号、单位、文献编号、链接及 logo 保留原样。

交付文件：
MA_Survey_Beamer_zh.pdf：20 页中文版演示。
MA_Survey_Beamer_zh.pptx：供 PowerPoint 直接播放的同版式副本（位于上一级目录）。
MA_Survey_Notes_zh.pdf：含 16 页中文演讲者备注，共 36 页（位于本目录）。
MA_Survey_Beamer_zh.tex：可编辑 LaTeX 源码。

PowerPoint 放映副本按页嵌入高清图像，并保留原有外部文献链接和中文备注。
若需编辑具体文字、公式或版式，请编辑 LaTeX 源码后重新生成 PDF。

编译：安装 XeLaTeX、常用 Beamer/TikZ 宏包和 Noto Sans CJK SC 字体。
在本目录运行 make slides 或两次运行：
xelatex -interaction=nonstopmode -halt-on-error MA_Survey_Beamer_zh.tex
备注版：make notes
图表中文标签已包含在 figures/ 内的 PDF 中，无需重新生成图表。
xeCJK/ctexhook 等随附支持文件来自 CTeX-kit，按各文件内 LPPL 许可分发。

所有英文原文件均未覆盖或改写。
