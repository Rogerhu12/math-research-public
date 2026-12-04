# 原位首行的固定 Hecke 模与局部 Cartier 展开

本笔记使用 [R20 的原固定尖点和 Hasse 公式 (17)–(22)](../../Astra-ShaPair-94578025-20261204/results/R20-supplement-hasse-reconstruction-and-fixed-cusp-transfer.md)、[R20 的两原输入独立性](../../Astra-ShaPair-94578025-20261204/results/R20-both-original-digits-in-one-explicit-genus-three-cartier-matrix.md) 以及 [R41 的全超奇异 Witt 修正 (5)–(7)](../../Astra-ShaPair-94578025-20261204/results/R41-the-supersingular-hecke-correction-on-the-original-witt-lifts.md)。

**固定的部分。** 在固定足够深的 tame 级别 $K(N)$，两个分子向量在同一有限维空间 $\pi_A^{K(N)}$，$\pi_A$ 对应 $A:y^2=x^3-5x$。在 $v\nmid800N$ 的完整未分歧 Hecke 算子在二者上都是 $a_v(A)$。两标记在 $137$ 的局部分量不同，第一份是带非平凡二次单位特征的 Gauss 向量，第二份球面。故共同好 Hecke 代数在其二维张成空间上作标量。作为同级别上的算子，仅靠这些标量无法把指定两个坐标中的非零相互传递。对惰 $p$，$\operatorname{Car}(\omega_d)=0$：直接将超奇异目标 $A$ 的不变微分 Cartier 为零沿可分模参数映射拉回即可，亦可用 R20 已构造的实际 $\omega_d=dU_d$。

**整个加权输入空间的极阶。** 写 $\omega_d=P_d^*\omega_A$，统一标记为 $O$，局部参数 $t$。R20 的精确原位读数为
$$
 D_{p,d}=\operatorname{Res}_{O}\{P_p(t^{-2})\,\omega_d\},
 \qquad \deg P_p=p+1,\qquad [Y^{p+1}]P_p(Y)=1/2 .
$$
这里 $D_{p,d}$ 采用其公式 (17) 的标度；转到 R40 时乘的是已给的单位。在 $O$ 可以去掉 (17) 的 $s^{p^2}$，因为 $s(O)=1$ 且该差的阶大于原极阶。两份 $\omega_d/dt$ 都有阶三，且都是 $t$ 的奇函数：$X$ 是 $t$ 的奇函数，$J_d$ 的幂次为四的倍数，$\omega_d=dJ_d$。设 $h$ 为在特征零以固定标量消去两份三阶项后，剩余微分的首个非零阶。$h$ 有限，因为两原微分在同一分支上正比会给同一球面/非球面向量，违反 R20 以 $137$ 处球面投影得到的独立性。在有限多个素数之外，三阶与 $h$ 阶系数组成的二乘二矩阵在归约下仍可逆。所以任一非零剩余线性组合 $\omega$（允许系数随 $p$ 改变）都有 $\operatorname{ord}_O\omega\le h$，从而
$$
 \operatorname{poleord}_O\big(P_p(t^{-2})\omega\big)\ge2p+2-h .
$$
这说明连选择移动线性组合也不能将这些实际输入放入一个固定的有界极点有理微分空间。这里没有排除扣除正合微分后的固定上同调比较。R20 已经证明 Cartier 后的输出可落入固定维有界极点空间。

**一次 Cartier 在该点的 Laurent 系数。** 令 $P_p(t^{-2})\omega_d=\sum_n a_{d,n}t^n dt$。其指数均为奇数，最低指数 $1-2p$。Cartier 只保留 $n=lp-1$，输出指数为 $l-1$；因 $p$ 奇，所留的 $l$ 为偶数。$l=-2$ 的输入指数低于下界，剩下的 $l\ge0$。因此
$$
 \operatorname{Car}(P_p(t^{-2})\omega_d)=
 D_{p,d}^{1/p}\frac{dt}{t}+
 \sum_{m\ge1}a_{d,2mp-1}^{1/p}\,t^{2m-1}dt .
$$
在原 $O$，原首位为零等价于输出正则，亦等价于其在 $O$ 至少一阶消失。这是标记点上一项的条件。若两读数均零，两个输出都有该一阶零；它们在曲线上其他点、其余 Laurent 系数或原固定联络的 $p$ 曲率不会由此自动消失。R41 的 $\mathcal B_{p,d}$ 是首次除过 $p$ 的 Witt 层等变截面；原首位要求同点再次除 $p$，而 R41 的 Hecke 迹身份不能逐邻点使用。

**适用的外部假设。** 已核 Patel–Shankar–Whang Theorem 1.1 要求 generic curve 上一个固定秩二联络在几乎所有素数处的整个 $p$ 曲率消失。Tang Theorems 2.2.2、6.1.5 也要求几乎所有 $p$ 的整体 $p$ 曲率为零，其余有限处须满足指定收敛假设。R20 的固定曲线 $v^2=1+20u^8$ 在 $p\equiv3\bmod8$ 的二维全纯 Cartier 块已经可逆，但两实际输入是随 $p$ 变化的有理微分，并非该二维空间的两个基向量。Larson–Smith Theorem 1.1 对其整 Fourier 系数、满级模形式给出不分裂 $p\ge5$ 时，$n\ge(m-1)p^2$、$m>1$ 的 CM Taylor 导数被 $p^m$ 整除；本题要求在两个指定深 tame 向量、导数序号 $n=p$ 时至少有一份除过 $p^2$ 后非零。上述结果均未给这一剩余取值的无限性。[Patel–Shankar–Whang](https://doi.org/10.1016/j.aim.2021.107800)；[Tang](https://web.math.princeton.edu/~yunqingt/p-curv.pdf)；[Larson–Smith](https://arxiv.org/pdf/1406.2999)
