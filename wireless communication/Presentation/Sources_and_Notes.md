# 可移动天线演讲资料与推导

配套 [中文初版演讲稿](Speech_Draft_v1_zh.md)。课程公式、论文结论和自设教学算例分开标明；下列文献为本次主题的代表性来源，不是穷尽2026年全部MA研究的分类。核对日期：2026年11月10日。

## 课程材料与开场依据

所有课件页码按PDF从1开始计数，本次所用页面与课件印刷页码一致。

| 编号 | 仓库材料 | 对应内容 |
| --- | --- | --- |
| C0 | [课程指南](../materials/01_course_information/guidelines.pdf)，第2页 | 3人组队；开头介绍结构、结尾给出结论；强调why、多用图、提前排练、避免照读备稿。获批课堂演讲时长未在此明确；10分钟指未获批团队的视频。 |
| C2 | [Lecture 2](../materials/02_lectures/6603_Lecture2.pdf)，第14页 | 开场的离散时间输入输出式；同页信道抽头包含路径增益、时延与载波相位。第6页双径叠加，第7、12页时延扩展和相干带宽，第17页CSI。 |
| C3 | [Lecture 3](../materials/02_lectures/6603_Lecture3.pdf)，第5至21页、第23至39页 | 时间与空间分集、波束成形、MIMO；DSSS、均衡和OFDM。重点可看第14页波束成形和第34至38页OFDM。 |
| C4 | [Lecture 4](../materials/02_lectures/6603_Lecture4.pdf)，第10至21页 | 衰落下的容量与资源自适应；多天线容量。 |

Lecture 2第14页原式为 $y[m]=\sum_l h_l[m]s[m-l]+z[m]$。主稿随后引入的 $h(x)$ 是增加位置变量、并做窄带与局部远场简化后的空间模型，不能标注为课件原公式。课件同页路径相位含 $e^{-j2\pi f_c\tau_i}$，解释了传播时延为什么也影响载波相位。

## 参考文献

R1至R7与已通过提案的参考文献顺序一致；R8至R10用于补充第一、第二人的综述。

1. **R1** H. Wang, Q. Wu, Y. Gao, W. Chen, W. Mei, G. Hu, L. Xu, “Throughput Maximization for Movable Antenna Systems With Movement Delay Consideration,” *IEEE Transactions on Wireless Communications*, vol. 25, pp. 883–899, 2026. [DOI](https://doi.org/10.1109/TWC.2025.3587526)；[作者预印本](https://arxiv.org/abs/2411.13785)。本次模型和算法定位使用 [arXiv v1 PDF](https://arxiv.org/pdf/2411.13785v1)，共13页，以下R1页码与公式号均指该版本，不是期刊排版页码。

2. **R2** L. Zhu, W. Ma, R. Zhang, “Movable Antennas for Wireless Communication: Opportunities and Challenges,” *IEEE Communications Magazine*, vol. 62, no. 6, pp. 114–120, Jun. 2024. [DOI](https://doi.org/10.1109/MCOM.001.2300212)；[作者预印本](https://arxiv.org/abs/2306.02331)；[v2全文](https://arxiv.org/html/2306.02331v2)。支持信号增强、干扰管理、波束成形、空间复用与硬件、CSI问题的基础综述。

3. **R3** L. Zhu, W. Ma, R. Zhang, “Modeling and Performance Analysis for Movable Antenna Enabled Wireless Communications,” *IEEE Transactions on Wireless Communications*, vol. 23, no. 6, pp. 6234–6250, Jun. 2024. [DOI](https://doi.org/10.1109/TWC.2023.3330887)；[作者预印本](https://arxiv.org/abs/2210.05325)。支持远场多径场响应、空间信道变化及单接收MA的性能分析。

4. **R4** W. Ma, L. Zhu, R. Zhang, “MIMO Capacity Characterization for Movable Antenna Systems,” *IEEE Transactions on Wireless Communications*, vol. 23, no. 4, pp. 3392–3407, Apr. 2024. [DOI](https://doi.org/10.1109/TWC.2023.3307696)；[作者预印本](https://arxiv.org/abs/2210.05396)。联合收发天线位置与发射协方差设计；不能据此宣称任意环境下MA都能增加矩阵秩。

5. **R5** L. Zhu, W. Ma, B. Ning, R. Zhang, “Movable-Antenna Enhanced Multiuser Communication via Antenna Position Optimization,” *IEEE Transactions on Wireless Communications*, vol. 23, no. 7, pp. 7214–7229, Jul. 2024. [DOI](https://doi.org/10.1109/TWC.2023.3338626)；[作者预印本](https://arxiv.org/abs/2302.06978)。用户MA、基站固定阵列的上行模型，在最低速率要求下联合位置、功率和接收合并以减小总发射功率。

6. **R6** Z. Dong, Z. Zhou, Z. Xiao, C. Zhang, X. Li, H. Min, Y. Zeng, S. Jin, R. Zhang, “Movable Antenna for Wireless Communications: Prototyping and Experimental Results.” [作者预印本 arXiv:2408.08588](https://arxiv.org/abs/2408.08588)，2024。支持已有受控移动原型和空间接收功率测量。提案列有2026年期刊卷页；本稿引用已核实的预印本，不依赖该刊期信息。空间峰谷功率差不能直接解释为相对固定基线的净吞吐量增益。

7. **R7** Z. Xiao, X. Pi, L. Zhu, X.-G. Xia, R. Zhang, “Multiuser Communications With Movable-Antenna Base Station: Joint Antenna Positioning, Receive Combining, and Power Control,” *IEEE Transactions on Wireless Communications*, vol. 23, no. 12, pp. 19744–19759, Dec. 2024. [DOI](https://doi.org/10.1109/TWC.2024.3486320)；[作者预印本](https://arxiv.org/abs/2308.09512)。基站MA的上行max-min用户速率；移动天线所在端、指标及算法均不同于R5和R1。

8. **R8** Q. Wu, R. Zhang, “Intelligent Reflecting Surface Enhanced Wireless Network via Joint Active and Passive Beamforming,” *IEEE Transactions on Wireless Communications*, vol. 18, no. 11, pp. 5394–5409, Nov. 2019. [DOI](https://doi.org/10.1109/TWC.2019.2936025)；[作者预印本](https://arxiv.org/abs/1810.03961)。支持课外补充的RIS反射控制与有源、无源波束联合设计。

9. **R9** Z. Xiao, S. Cao, L. Zhu, Y. Liu, X.-G. Xia, R. Zhang, “Channel Estimation for Movable Antenna Communication Systems: A Framework Based on Compressed Sensing.” [作者预印本 arXiv:2312.06969](https://arxiv.org/abs/2312.06969)，2023；[期刊DOI](https://doi.org/10.1109/TWC.2024.3385110)。有限位置测量、路径参数估计与空间CSI重建；收益依赖模型、采样设计与估计精度。

10. **R10** L. Zhu, W. Ma, Z. Xiao, R. Zhang, “Performance Analysis and Optimization for Movable Antenna Aided Wideband Communications.” [作者预印本 arXiv:2401.08974](https://arxiv.org/abs/2401.08974)，2024；[期刊DOI](https://doi.org/10.1109/TWC.2024.3471698)。多抽头场响应与OFDM整体速率的位置优化，支持宽带不能直接沿用单频最优位置的讨论。

## 空间模型与双径推导

主稿的 $\alpha_p$ 已吸收参考位置的传播相位；$u_p$ 的符号按所选坐标和相位约定定义。不能再给同一项额外重复乘一次参考载波相位。

在局部、静态、远场、窄带模型下，令

$$
h(x)=\alpha_1e^{j2\pi u_1x/\lambda}
+\alpha_2e^{j2\pi u_2x/\lambda},\qquad
\alpha_p=ae^{j\phi_{p,0}}.
$$

则

$$
|h(x)|^2=2a^2+2a^2\cos\left[\phi_{2,0}-\phi_{1,0}
+\frac{2\pi}{\lambda}(u_2-u_1)x\right].
$$

自制图设 $a=1$、$u_1=1$、$u_2=-1$、$\phi_{1,0}=0$、$\phi_{2,0}=\pi$，因此 $|h(x)|^2=4\sin^2(2\pi x/\lambda)$。在 $x=0$ 功率为0，在 $x=\lambda/4$ 为4。这是理想化说明相位机制的例子；不把课件的实际双径幅度设定改称等幅，不声称任意MA都能用四分之一波长获得相同增益。

单路径恒幅模型给出 $|\alpha_1e^{j2\pi u_1x/\lambda}|^2=|\alpha_1|^2$。其“移动不增单天线功率”的结论不能推广成“所有LoS场景移动都无用”：近场幅度、遮挡、阵列几何、姿态和多用户干扰会改变问题。

## 移动时延模型与单位

主稿在固定带宽、块内信道近似稳定、CSI可用、先移动后发有效载荷的条件下，使用恒速一维模型：

$$
t_m(x)=\frac{|x-x_0|}{v},\qquad
r(x)=\log_2(1+\gamma(x)),\qquad t_m(x)<T.
$$

其中单用户 $\gamma$ 为SNR，多用户为SINR。常数速率表达采用理想高斯信令与相应接收模型，用于解释权衡，未计有限码长、包错误等额外损失。

| 物理量 | 定义 | 单位 |
| --- | --- | --- |
| 数据阶段频谱效率 | $r=\log_2(1+\gamma)$ | bit/s/Hz |
| 块内归一化信息量 | $q=(T-t_m)r$ | bit/Hz |
| 整块平均频谱效率 | $\bar R=q/T$ | bit/s/Hz |
| 固定带宽为 $B$ 时的块内比特数 | $D=Bq$ | bit |
| 整块平均比特率 | $D/T=B\bar R$ | bit/s |

对于块内不可达的目标，不把负的剩余时间代入公式；在本稿采用的协议下排除该候选。若只用于数值可视化，可用 $[T-t_m]_+$ 表示该块无有效载荷，但这不等于已经在块内完成移动。

**何时值得移动。** 原位速率为 $r_0$，候选点速率为 $r_1>r_0$，忽略其他开销，则

$$
(T-t_m)r_1>Tr_0
\quad\Longleftrightarrow\quad
\frac{t_m}{T}<1-\frac{r_0}{r_1}
\quad\Longleftrightarrow\quad
T>\frac{t_mr_1}{r_1-r_0}.
$$

若 $r_1\le r_0$ 且移动耗时非负，就不会因这次移动增加块内信息量。这是两个候选点之间的比较结论，不是对连续空间给出全局最优解。

**移到哪里。** 在 $x>x_0$ 且 $r(x)$ 可微的一段，

$$
\frac{dq}{dx}=\left(T-\frac{x-x_0}{v}\right)r'(x)-\frac{r(x)}{v}.
$$

前项代表再移动一点带来的速率收益，后项代表因此损失的数据时间；在原位的绝对值拐点、边界或不可微处另作比较。此式适合问答，不必放主画面。

## 教学数值例子复算

这组候选数据由本稿自设，**不是R1仿真复现，也不是前述等幅双径曲线的采样点**。目的只是比较移动成本与已知位置速率。设 $v=0.1$ m/s，距离为0、1、5 mm，数据阶段频谱效率为2、3、5 bit/s/Hz；对应线性SNR为3、7、31，仅用于解释这些速率可以代入Shannon表达式。所有速率在各自数据阶段视为恒定，且没有额外导频、加速、定位稳定时间。

| 块长 | 原位平均频谱效率 | 附近点平均频谱效率 | 远处点平均频谱效率 | 三候选中的最佳选择 |
| --- | --- | --- | --- | --- |
| 20 ms | 2.00 | 1.50 | 块内不可达 | 原位 |
| 100 ms | 2.00 | 2.70 | 2.50 | 附近点 |
| 200 ms | 2.00 | 2.85 | 3.75 | 远处点 |

数值单位均为bit/s/Hz。在100 ms下，块内信息量分别为 $0.1\times2=0.20$、$0.09\times3=0.27$、$0.05\times5=0.25$ bit/Hz。若额外假设带宽1 MHz，则分别为200、270、250 kbit；主稿无需引入这个额外参数。

原位与附近点的临界块长为30 ms；原位与远处点为约83.33 ms；附近点与远处点为110 ms。综合三个候选：小于30 ms时原位最佳，30至110 ms时附近点最佳，大于110 ms时远处点最佳；临界点并列。连续空间的最优点不一定是其中任何一个。

自制图和CSV由 [source/generate_figures.py](source/generate_figures.py) 生成。脚本同时核对以上表格、双径极值和两个最佳选择切换点。

## 多用户模型与论文定位

R1 v1第3页至第4页，Sec. II、Fig. 1、式(1)至(7)：基站使用固定阵列，用户各有一个一维接收MA。用户并行开始移动，全部到位后共同进入数据阶段；移动期间可维持基本信令，但不传有效信息。因此式(5)取各用户移动时间的最大值，式(6)计算块内信息量。这个max来自协议，不是任何MA网络都必须遵循的物理规律。

用本稿统一的记号表示该结构：

$$
\gamma_k(\boldsymbol{x},\boldsymbol{W})=
\frac{|\boldsymbol{h}_k^H(x_k)\boldsymbol{w}_k|^2}
{\sum_{j\ne k}|\boldsymbol{h}_k^H(x_k)\boldsymbol{w}_j|^2+\sigma_k^2},
\qquad
t_m(\boldsymbol{x})=\max_k\frac{|x_k-x_{k,0}|}{v_k}.
$$

$$
\max_{\boldsymbol{x},\boldsymbol{W}}\ \min_k
\bigl(T-t_m(\boldsymbol{x})\bigr)\log_2(1+\gamma_k)
$$

受总发射功率、位置区域及 $t_m<T$ 等约束。这是与原文一致的目标结构，符号为本稿重写。论文重点是 **max-min块内信息量**，不能改说sum-rate。所有用户共享同一 $T$ 时，目标除以常数 $T$，不改变最优决策。

| 内容 | R1 v1定位 | 讲述边界 |
| --- | --- | --- |
| 单路径恒幅分析 | 第5页，式(12) | 单用户局部场响应条件下，只改相位、不增功率，因此不移动较好 |
| 单用户位置更新 | Sec. III-B，第6至7页，Algorithm 1 | 使用SCA，解释为在当前解附近构造可解近似 |
| 多用户联合设计 | Sec. IV，第7至9页，Algorithm 2 | AO交替优化，配合SCA与SDR；最终恢复波束可能用高斯随机化 |
| 参数与性能趋势 | Sec. V，第10至12页，Fig. 3至8 | 仿真场景中时延感知设计优于相应基线，不是实测硬件普遍收益 |

AO是交替更新变量组，SCA是逐次凸近似，SDR是半定松弛；它们是不同工具，不是所有MA论文共用的单一算法。SDR后若需恢复秩一波束，最终可行解的性能须重新计算。局部迭代收敛也不等于原始非凸问题全局最优。

如果后续使用原论文图，建议先看Fig. 5的块长趋势和Fig. 6的速度趋势，并保留原参数。其部分仿真采用秒级块长，例如Fig. 6采用 $T=1.5$ s；不能据此直接断言已验证毫秒级高速移动应用。本初稿使用自设图表，不截取原论文图、不引用脱离参数的收益百分比。

## 问答准备

**MA是否替代MIMO和波束成形？** 位置是额外变量。固定位置时可以做波束成形；位置可调时，还可以联合设计传播响应与复权重。相同射频链数下调整位置，不意味着硬件整体无成本。

**OFDM是不是改善了信道？** 它改善处理和利用频率选择性信道的方式；在准静态且循环前缀足够等条件下，将卷积转成并行子信道。它不会自动缩短物理传播路径，也不会自动消除所有深衰落。

**Time-delay究竟指什么？** 本次深入的是机械移动耗时。传播时延是电磁波沿路径传播的时间，时延扩展描述多径到达差异；true time delay是另一类延迟处理或波束成形硬件概念。它们不能直接互换。

**天线能不能边动边传？** 可以研究这样的协议，但需要把运动期间的时变信道、多普勒、跟踪和收发控制纳入模型；不能继续原样使用“移动阶段零有效载荷”的表达式。

**三人的内容为什么和proposal不完全一致？** 本次分工按讨论调整为“课程与原理、研究综述、移动时延深挖”，研究主题仍围绕已通过提案的移动代价与通信收益。原始提案不改写。

**训练和稳定时间放在哪里？** 若固定总开销为 $t_o$，可以先将剩余数据时间改为 $T-t_o-t_m$；若训练开销、稳定时间依赖目标位置，或能与其他阶段重叠，就必须按实际时间线重建模型。移动能耗也应单独进入能效或能量约束。

**为什么高速变化信道可能不适合远距离搜索？** 预测好位置后，如果训练、计算和移动时间接近信道变化的时间尺度，原来的CSI会过时。扩大搜索区域可能增加理想增益，同时增加搜索和移动成本。
