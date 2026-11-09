# Wireless Communication / 无线通信

**直接阅读：[中英双语习题与解答 PDF](wireless_communication_bilingual.pdf)**

根据上传的 `Lecture_Notes_export.zip` 整理，包含 16 组题目、20 个选择题作答项。每题依次提供英文题目、中文题目、英文解答、中文解答；保留原题数值与全部选项，英文仅做轻微语法整理。

PDF 共 22 页：前 13 页是可搜索的双语正文，后 9 页是原题扫描。第 1 页有答案速查表和可点击的正文页码；PDF 书签可跳转到题目及原稿。快速复习阅读前 13 页即可。

## 题目顺序与原稿

按讲次、组次和题号排序；`_a.pdf` 是同一组题的批注解答版，不重复计算为新题。

| 顺序 | 题目版 | 批注解答版 | 题号 |
| --- | --- | --- | --- |
| 1 | [Lecture 5, set 1](source/6603_Lecture5_additional%20examples_1.pdf) | [批注版](source/6603_Lecture5_additional%20examples_1_a.pdf) | Q1–Q5 |
| 2 | [Lecture 5, set 2](source/6603_Lecture5_additional%20examples_2.pdf) | [批注版](source/6603_Lecture5_additional%20examples_2_a.pdf) | Q1–Q8，含小问 |
| 3 | [Lecture 6](source/6603_Lecture6_additional%20examples.pdf) | [批注版](source/6603_Lecture6_additional%20examples_a.pdf) | Q1–Q3 |

原稿逐页目视核对，题目版与批注版交叉检查；对易混淆的小数、百分比和距离比另做放大核对。6 份源文件保持原始字节，见 [SHA-256 校验清单](SOURCE_CHECKS.sha256)。

## 核对中明确的细节

- L5-1 Q1：距离是 1 km 和 500 m，故 `d1/d2 = 2`。红色批注误写成 `1/2`；重新计算的正确功率比仍是 `1/16`，选 D。
- L5-2 Q4、Q5：“received power ... 0 dB / 10 dB”按前后文及批注理解为接收 SNR，PDF 中明确说明这一简写。
- L5-2 Q5(b)：最优资源比例为 `1/11 = 9.0909%`；原选项 `9%` 为近似值。用户 1 速率用精确比例计算，为 `0.3259 bit/s/Hz`。
- L5-2 Q5(a)：按未舍入值计算的和速率为 `2.9886 bit/s/Hz`；批注用已舍入数值相加得到 `2.9887`。
- L5-2 Q7：原选项 C 的 `0.0142` 照录。实际单用户速率约 `0.0143553`，该题问和速率，正确答案是 A 的 `1.4355`。
- L5-2 Q8：原选项 A 是 `0.0666`，是单用户速率的近似值；和速率答案为 B 的 `6.6582`。
- L6 Q3：沿用固定发送概率和碰撞模型，求长期平均和速率，答案为 `1.41 bit/s/Hz`。独立尝试、包含最终成功时隙的时延定义、正交接入的固定平均功率模型均在正文中说明。

## 可编辑源文件与重新生成

- [LaTeX 正文](wireless_communication_bilingual.tex)
- [生成脚本](build.py)：使用 XeLaTeX 排版两遍，再追加 9 页原题扫描，生成书签及附录页码。

依赖：Python 3、PyMuPDF、XeLaTeX，以及 Noto Serif CJK SC / Noto Sans CJK SC 字体。TeX 需要 `fontspec`、`amsmath`、`amssymb`、`booktabs`、`tabularx`、`tcolorbox`、`fancyhdr`、`enumitem`、`hyperref`、`bookmark` 等常见包。

在本目录运行：

```bash
python build.py
sha256sum --check SOURCE_CHECKS.sha256
```

English: A bilingual study edition of the uploaded Lecture 5–6 additional examples. It includes the English question, Chinese translation, English worked solution, and Chinese worked solution for every item, followed by the original question scans. Source annotations are checked and corrected where necessary; all six original PDFs are preserved.
