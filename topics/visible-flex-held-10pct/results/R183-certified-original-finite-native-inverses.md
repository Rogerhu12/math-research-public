# R183　原有限射击矩阵的全行逆证与切图包络

## 命题

固定环场 `f51939c9…`、固定原度量 `7dbece97…`，取深度 8、32 个非恒定偶模、1152 射击段。表中每个矩阵取自在已存节点处重新计算并验收的末份原 F/J。将该 F/J 的 binary64 字作为精确实数，按原组装程序先以 binary64 除各段动量行的 `portRatio`，所得系数唯一决定本文的实线性系统。它包括 32 个切口行、1152 组 64 个传播行和 32 个远端行，共 73792 行。对这些行同时给任意右端，矩阵可逆，具有下列向上放宽的界。最后一列是精确有限切图和随文对应 binary64 候选图的最大绝对行和误差。

| 原 RK 步数 | 局部左逆残差上界 | 全图修正算子 $\kappa$ 上界 | 平衡范数的全逆上界 | **原节点缩放**的全逆上界 | 切图行和误差上界 |
|---:|---:|---:|---:|---:|---:|
| 16 | $1.431\,10^{-13}$ | $6.673\,10^{-10}$ | $1.436\,10^9$ | $2.745\,10^{13}$ | $2.978\,10^{-5}$ |
| 64 | $1.610\,10^{-13}$ | $5.130\,10^{-10}$ | $1.436\,10^9$ | $2.744\,10^{13}$ | $1.455\,10^{-5}$ |
| 128 | $3.119\,10^{-13}$ | $4.567\,10^{-10}$ | $1.436\,10^9$ | $2.744\,10^{13}$ | $3.448\,10^{-5}$ |

64 与 128 两份精确有限切图的最大逐项绝对差严格落在 $(0.6093828,0.6094800)$，唯一最大元素位于物理模式 $(64,64)$，细档减粗档为负；其余 1023 项的绝对值均小于 $0.323273$。这是同一固定矩阵定义下两个有限端图的实际变化量。

## 原矩阵与范数

记原组装矩阵块为 $J_i$，远端原对角图为 $\operatorname{diag}(g)$，令 $h,p$ 分别表示 32 个高度与动量坐标。未知量 $t_i\in\mathbb R^{64}$ 满足
$$
 t_i-J_i t_{i+1}=b_i,\quad t_0^h=b_{\rm cut},\quad t_N^p-\operatorname{diag}(g)t_N^h=b_{\rm far}.
$$
沿用原射击的正 binary64 节点尺度 $s_i$。其算法取 $s_0=\max(10^{-250},\max_j|q_j|)$，逐段用原图第一模增益的绝对值除前一尺度并舍入。定义 $x_i=(s_0/s_i)t_i$；未知量范数为所有 $x_i$ 分量的最大绝对值。原行范数为 $b_{\rm cut}$、所有 $(s_0/s_i)b_i$ 及 $(s_0/s_N)b_{\rm far}$ 分量的最大绝对值。

再取 $D=\operatorname{diag}(1,\ldots,1,d_1,\ldots,d_{32})$，其中 $d_j=\max(1,|g_j|)$。置 $z_i=D^{-1}x_i$，$A_i=(s_{i+1}/s_i)D^{-1}J_iD$，$f_i=D^{-1}(s_0/s_i)b_i$。平衡范数使用 $z_i$、$f_i$、$b_{\rm cut}$ 和 $\operatorname{diag}(d)^{-1}(s_0/s_N)b_{\rm far}$。这两个范数的全逆均可能很大；修正算子的收缩常数只用来校验近似坐标消元。

## 精确消元

每节点任取一组候选框 $B_i\in\mathbb R^{64\times32}$ 和选行矩阵 $P_i$，满足 $P_i B_i=I$；$Q_i$ 取其余行。两端均取 $P$ 为高度行，$B_N=[I;\operatorname{diag}(g_j/d_j)]$。定义
$$
 c_i=P_i z_i,\quad R_i=Q_i B_i,\quad w_i=Q_i z_i-R_ic_i,\qquad z_i=B_i c_i+Q_i^\top w_i.
$$
由原传播行直接得到
$$
 \begin{split}
 C_i&=P_iA_iB_{i+1},\quad T_i=P_iA_iQ_{i+1}^\top,\\
 E_i&=(Q_i-R_iP_i)A_iB_{i+1},\quad S_i=(Q_i-R_iP_i)A_iQ_{i+1}^\top,\\
 w_i&=S_iw_{i+1}+E_ic_{i+1}+(Q_i-R_iP_i)f_i.
 \end{split}
$$
远端给定 $w_N$，切口给定 $c_0$。取任意候选 $V_i$；验证 $H_i=I-V_iC_i$ 的绝对行和均小于一，于是 $V_iC_i$、$V_i$、$C_i$ 均可逆。将高度行乘 $V_i$ 并移项，得到等价的原行
$$
 c_{i+1}=V_i c_i - V_iT_i w_{i+1}+H_i c_{i+1}-V_iP_i f_i.
$$
固定一列暂定值 $c$，先逆序求 $w$，以右式的 $H_i c_{i+1}$ 取该暂定值、$V_i c_i$ 取本次已更新前值，顺序生成新列 $c'=d+Kc$。这个仿射映射的不动点与全套原行解一一对应。

## 有向界的递推证明

下文的乘法、绝对值和不等式均逐分量，$\mathbf1$ 是 32 个一。设 $U_i=|V_iT_i|$。为同向输入所有行同时取得上界，置 $a_N=0$、$b_0=0$，递推
$$
 a_i=|S_i|a_{i+1}+|E_i|\mathbf1,\qquad b_{i+1}=|V_i|b_i+U_i a_{i+1}+|H_i|\mathbf1.
$$
任意 $\|c\|_\infty\le1$ 的齐次输入所产生的 $w_i$、$(Kc)_i$ 分别由 $a_i,b_i$ 控制，故 $\|K\|_\infty\le\kappa=\max_{ij}b_{ij}<1$。有限维 Neumann 级数给出存在唯一性。

对平衡原行范数至多一的任意右端，置 $W_N=\mathbf1$、$F_0=\mathbf1$，递推
$$
 W_i=|S_i|W_{i+1}+\mathbf1+|R_i|\mathbf1,\quad
 F_{i+1}=|V_i|F_i+U_i W_{i+1}+|V_i|\mathbf1.
$$
则 $|d_i|\le F_i$，完整修正后 $\|c\|_\infty\le M=\max F/(1-\kappa)$。每节点可以再取 $|c_i|\le F_i+b_iM$，$|w_i|\le W_i+a_iM$。将其代入 $P_i z_i=c_i,\ Q_i z_i=R_ic_i+w_i$ 得平衡全逆界；在对应分量乘 $D$ 后取最大值得原节点缩放的全逆界，因为每组原右端经 $D^{-1}$ 变换的最大绝对值只会减小。

最后仅切口有数据，令 $\|b_{\rm cut}\|_\infty\le1$，$f_i=w_N=0$，取 $u_0=\mathbf1$、$u_{i+1}=|V_i|u_i$ 作为无修正列 $d$ 的界。重做上文 $a,b$ 递推，仅把 $|E_i|\mathbf1$、$|H_i|\mathbf1$ 的输入换为 $u_{i+1}$；所得 $a'_i,b'_i$ 分别界住 $d$ 产生的 $w$ 与 $Kd$。故 $\|c-d\|_\infty\le \max b'/(1-\kappa)$，$|w_0|\le a'_0+a_0\max b'/(1-\kappa)$。切口真实动量为 $\operatorname{diag}(d)(R_0 b_{\rm cut}+w_0)$。对于 binary64 候选图 $G_*$，取 $|\operatorname{diag}(d)R_0-G_*|\mathbf1$ 并加上 $\operatorname{diag}(d)|w_0|$ 的上述统一界，逐行即得所报绝对行和误差。证明覆盖单位立方体中每个输入方向。

两档比较时，逐行误差半径取各自证明的上界之和 $e_i$。对 binary64 中心的精确有理差 $q_{ij}$，真差的绝对值在 $[\max(0,|q_{ij}|-e_i),|q_{ij}|+e_i]$。对 1024 项分别取界，一项下界严格大于所有其他项的上界，得到上述唯一位置。见[逐项有理复核](../scripts/resume_980f70e5/native_interval_graph_difference.py)及[64 到 128 的回执](../scripts/resume_980f70e5/interval-inverse-receipts/rk64-128.json)。

## 原件与算术

[读入与生成候选框](../scripts/resume_980f70e5/native_interval_inverse.py)逐字核对末份原 F/J 和各段初态，复算全部三类非线性残差，与原历史的数值相同。32 模 1152 段原图的压缩源 SHA256 为 `4d71b9beab9ed3445816902a82be3be9ff62848c9f64aa2d2d0aeea193fe9e27`，展开全部 `graphs` 及 `gains` 与原工厂逐字相同。原空间细分取 `orientation=1`、9 个原段各分 16 份。每个原胞的最外端取 `2**a`，其中 $a=2.75$，其余为 1；1152 个原比例组成的小端 binary64 数组 SHA256 为 `e8a7873f4d1ffeb85bf81b1a43838ca6cf791b0c53c6536747009507f2ba7231`。复用工厂的空间参数、原两端及线性坡与原返回核对。各根的原指纹、状态、F/J 入出、框、候选图及十六进界的 SHA256 均在对应回执。

[独立区间检查器](../scripts/resume_980f70e5/native_interval_inverse.cpp)只接受原组装字、尺度、远图、候选框与待证图，逐框验证所选行等于单位阵及两端准确边界。全部实值矩阵元素均用 x86 64 位有效数的扩展精度闭区间包络。矩阵乘法分别向下和向上计算各四个端点乘积的最小值、最大值与逐项和；减法使用相反端点。所有非负传播均向上，$1-\kappa$ 向下，最终向上转换成 binary64 并写十六进字。编译关掉 fast math 及乘加融合并开启动态舍入；启动时验证有效位数、指数范围、IEC 559 及两种定向舍入在半个末位上的不同结果。候选框由 binary64 QR 和线性解算器提供，其精度未用作假设。

16 步使用原 [artifact 15513542776](https://github.com/Rogerhu12/math-research-public/actions/runs/46686173152) 中的 `deep-00`。见 [RK16 回执](../scripts/resume_980f70e5/interval-inverse-receipts/rk16.json)及[该档候选图](../scripts/resume_980f70e5/interval-inverse-receipts/rk16-claim.npy)。64 步取 [artifact 15519463248](https://github.com/Rogerhu12/math-research-public/actions/runs/46702668848)，128 步取 [artifact 15529609511](https://github.com/Rogerhu12/math-research-public/actions/runs/46715804628)；这两档分别使用 `step-science/steps-64`、`step-science/steps-128` 内的原末份 `final-wire/004.output`。见 [RK64 回执](../scripts/resume_980f70e5/interval-inverse-receipts/rk64.json)、[候选图](../scripts/resume_980f70e5/interval-inverse-receipts/rk64-claim.npy)、[RK128 回执](../scripts/resume_980f70e5/interval-inverse-receipts/rk128.json)及[候选图](../scripts/resume_980f70e5/interval-inverse-receipts/rk128-claim.npy)。

使用 `--save-input` 会保留含所有原系数和候选框的压缩输入，解压后可直接以检查器执行 `checker interval-input.bin bounds.hex`。原系数和各个输入字固定以后，本结果只涉及该有限矩阵。连续常微分方程流图的正则性、变步积分的一致余项、角谱与径深增加时的一致逆界，以及主题所需的固定度量闭合仍待证明。
