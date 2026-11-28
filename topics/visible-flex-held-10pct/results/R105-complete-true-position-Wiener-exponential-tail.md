# R105：完整真位置的 Wiener 指数重建与有限 C² 尾

**可信度：已证明的条件估计；同一真实完整 r4 核心已执行精确有理计算。** 本条接 R104 的真曲率绝对 Fourier 尾，补付该条明确未付的 $\Gamma'=e^{i\Phi}$ 指数重建。保留完整无限卷积、指数级数余项和正确的频率平移。没有换窗、换核心、改变当前 BVP 输入或将实际 metric 未过的来源晋级。它给真积分场的有限频率尾，不支付有限 GL、独立 supplied jets 或计算角 $\psi$ 的组合误差。

## 1. 同一真场、归一化与记号

取 R102/R104 的同一完整支持系数、$S,b,k,\lambda$ 与原 degree 9、$r=4$ 窗。记 $\kappa=\kappa_\lambda$，物理材料弧长为 $u\in[0,2\pi]$。真实补偿积分保证

$$
\kappa(u+2\pi/3)=\kappa(u),\qquad
\widehat\kappa_0=(2\pi)^{-1}\int_0^{2\pi}\kappa\,du=1.
\tag{1}
$$

曲率系数只在 $3\mathbb Z$。以下 $\|f\|_{\mathcal A}=\sum_n|\widehat f_n|$ 是完整 Wiener 范数，不是有限采样 FFT 的系数和。定义绝对系数尾

$$
\mathcal T_f(K)=\sum_{|n|>K}|\widehat f_n|.
\tag{2}
$$

R104 的卷积证明实际控制的是 (2) 的绝对和，然后才推出函数的统一误差。因此可以把其曲率值尾用作下面的 $E_h$：

$$
\mathcal T_\kappa(3h)\le E_h,\qquad h=0,1,\ldots.
\tag{3}
$$

若只有一个函数的点值误差上界，不能将它冒作 (3)。本次没有这样替换。

## 2. 均值和实范围提供相位的完整 Wiener 范数

令原支持充分盒的准确标量为 $A=\sum_j(9j^2-1)|a_j|$，同真补偿上界为 $0\le\beta\le B_\beta$。由于 $0\le W\le1$、$\kappa_0\in[(1+A)^{-1},(1-A)^{-1}]$，完整曲率有

$$
a:=\frac{1-\lambda}{1+A}+\lambda k
\le\kappa(u)\le
b:=\frac1{1-A}+\lambda B_\beta.
\tag{4}
$$

本次真实输入满足 $0<a\le1\le b$。由 $(\kappa-a)(b-\kappa)\ge0$ 和准确均值 (1)，

$$
\frac1{2\pi}\int_0^{2\pi}(\kappa-1)^2\,du
\le (b-1)(1-a)=:V.
\tag{5}
$$

这不是把曲率最大值当成完整导数范数。由 Parseval，(5) 正好给
$\sum_{n\ne0}|\widehat\kappa_n|^2\le V$。

取准确的零均值周期原函数 $P$：

$$
P'=\kappa-1,\quad \widehat P_0=0,\quad
\widehat P_{3j}=\frac{\widehat\kappa_{3j}}{3ij}\ (j\ne0).
\tag{6}
$$

于是 Cauchy–Schwarz 给

$$
\|P\|_{\mathcal A}
\le\sqrt{\frac{2V}{9}\sum_{j=1}^\infty j^{-2}}=:L_*,
\tag{7}
$$

其中因子 $2$ 是正、负两个频率，因子 $9$ 来自材料频率 $3j$。程序不需要把 Basel 和或平方根当作准确浮点量，而采用有限有理 head 与积分尾：

$$
Z_h:=\sum_{j=h+1}^{H_2}j^{-2}+\frac1{H_2}
\ge\sum_{j>h}j^{-2},\qquad 0\le h\le H_2.
\tag{8}
$$

本次 $H_2=512$，所以选择一个准确有理 $L\ge\sqrt{2VZ_0/9}$ 即可。平方根端点通过整数平方比较向上求取，不依赖浮点 `sqrt` 的方向。

完整曲率 Wiener 范数也能利用 (5)，而不直接累加宽的单系数指数界。任取有限 $H\ge0$，正、负前 $H$ 个三重频率共有 $2H$ 项，因此

$$
\|\kappa-1\|_{\mathcal A}
\le\sqrt{2HV}+E_H.
\tag{9}
$$

令 $C_\mu$ 为有限候选 (9) 的最小已证上界，$C=1+C_\mu$。则
$\|\kappa\|_{\mathcal A}\le C$。这里常数项准确为 1，只计一次。

因为真实尾随 $h$ 单调不增，允许用
$\min(C_\mu,E_0,\ldots,E_h)$ 作为更新后的 $E_h$。这只是取多个已证上界的最小值，不假设数值公式本身单调。由 (3)、(5)、(6)，相位尾同时满足

$$
\mathcal T_P(3h)\le
P_h:=\min\left\{L,\frac{E_h}{3(h+1)},
                        \sqrt{\frac{2VZ_h}{9}}\right\}.
\tag{10}
$$

第一项是完整范数；第二项使用最小遗漏材料频率 $3(h+1)$；第三项仍是对真实全部遗漏系数的 Cauchy–Schwarz。三个来源都控制绝对系数和，而非一个离散点的误差。

## 3. 完整位置的准确指数表示

真单位切向可写为

$$
\Gamma'(u)=e^{i(u+P(u)+\gamma)},\qquad
\Gamma''(u)=i e^{i(u+\gamma)}\kappa(u)e^{iP(u)}.
\tag{11}
$$

$\gamma$ 吸收原起始切向的固定相位，包括采用 $i e^{i\Phi}$ 记号时的 $\pi/2$。它是单位复因子，不影响下面的系数模。本文没有改变真实起始方向或旋转中心；位置常数只影响零模，而下面 $K\ge1$ 的尾不含零模。

由于 $P\in\mathcal A$，这个 Banach 代数中指数级数

$$
e^{iP}=\sum_{m=0}^\infty\frac{i^m P^m}{m!}
\tag{12}
$$

绝对收敛，$\|e^{iP}\|_{\mathcal A}\le e^L$。所以全部 Fourier 卷积和与 Taylor 和可以交换。没有因为窗有限光滑就宣称 $\Gamma$ 全局解析；这里使用的是绝对可和代数，而非位置的全局复条带。

曲率与 $P$ 只含 $3\mathbb Z$，故 $F:=\kappa e^{iP}$ 也只含该频率类，(11) 中乘 $e^{iu}$ 把它们平移成 $1\bmod3$ 的完整位置频率类。

## 4. 每一 Taylor 层的完整外尾

固定位置绝对频率截止 $K\ge1$，令
$L_K=\lfloor(K-1)/3\rfloor$。若 $|n|>K$，则 $|n-1|>K-1$，因此

$$
\mathcal T_{\Gamma''}(K)
\le\mathcal T_{\kappa e^{iP}}(3L_K).
\tag{13}
$$

本次测试的 $K\equiv1\pmod3$，也可逐正负频率核对这一平移；使用 (13) 不会少算负频率。

对于 $m\ge1$，任选整数 $0\le a_0\le L_K$，并令
$b_0=\lfloor(L_K-a_0)/m\rfloor$。若曲率因子频率不超过 $3a_0$，且全部 $m$ 个相位因子频率各不超过 $3b_0$，其和的绝对值就不超过 $3L_K$。所以任何遗漏输出至少满足以下一种情况：曲率因子在其尾中，或者至少一个相位因子在其尾中。对绝对系数乘积作并集上界，得到

$$
\mathcal T_{\kappa P^m}(3L_K)
\le E_{a_0}L^m+m C L^{m-1}P_{b_0}.
\tag{14}
$$

这个并集上界允许重复计数，只会放大。所有其它因子的完整范数已付，故没有漏掉任意多次卷积形成的高频。无条件上界 $CL^m$ 也成立。取这些有限候选的最小值为 $B_m(K)$。对 $m=0$，准确取 $B_0(K)=E_{L_K}$。

选有限 $D\ge0$ 且 $L<D+2$。由后继指数项的比值上界，完整未计算 Taylor 尾满足

$$
\sum_{m>D}\frac{\|\kappa P^m\|_{\mathcal A}}{m!}
\le\frac{C L^{D+1}}{(D+1)!}\frac1{1-L/(D+2)}.
\tag{15}
$$

因此得到真位置二阶尾的完整有理上界

$$
\boxed{\displaystyle
E_{\Gamma,2}(K):=
\sum_{m=0}^{D}\frac{B_m(K)}{m!}
 +\frac{C L^{D+1}}{(D+1)!\,[1-L/(D+2)]}
\ge\sum_{|n|>K}n^2|\widehat\Gamma_n|.}
\tag{16}
$$

本次 $D=16$。有限层中的所有频率仍由 (14) 的全尾及完整范数控制，并不是只卷积一个保存的有限向量。由最小遗漏频率至少 $K+1$，

$$
E_{\Gamma,1}(K)=\frac{E_{\Gamma,2}(K)}{K+1},\qquad
E_{\Gamma,0}(K)=\frac{E_{\Gamma,2}(K)}{(K+1)^2}
\tag{17}
$$

分别控制一阶和位置的绝对系数尾，也控制相应统一误差。复数模与平面欧氏范数一致；没有将坐标逐项界误作向量范数。

## 5. 实际执行、改善及不能覆盖的截止

新源 `analytic/true_material_core_wiener_position_tail.py`，SHA `8812a25c573a2da3cf0cccdb62687bcbf314ca050c59f1455e0398ba2f1d639f`。入口先绑定 R104 已实际返回报告及它的全部来源 SHA，再核同一完整 metric-failing 原返回；没有重新生成物理场或运行新 core 查询。

实际输入的 run SHA 仍为 `e0d745d22d9079014073a58ebdab8d6aef2b4a192efe20c5cd64e14076a08ea9`，raw SHA `cadad1a16ffc72a712994e62bc7151436f33a0631b015d3291c0f1d6d0a1cb93`，physical SHA `b1c79a3701d8352484b8fdb276adf760b7947894fe845ca7413a7969ac0fdcc2`；完整 r4 输入与原 metric `1.285293759938772e-6` 不变。

真实调用 `e804d1` exit 0，用时 0.709052 s，峰 36756 KiB。得到

$$
L\ \text{的上界显示值}=0.46116554808015725,
\qquad C\ \text{的上界显示值}=9.533191555647392.
$$

程序全部采用 `Fraction`，平方根用整数平方比较得到向上 dyadic 端点，正累加允许向上舍入到 $2^{-128}$。显示小数不作为准确区间端点。下表比较的是**两个证明给出的上界**，不是实际误差变化：

| 绝对材料频率 $K$ | 新 $\Gamma''$ 尾上界显示值 | R102 同量旧界 | 新界是否较小 |
|---|---:|---:|---|
| 97 | 8.864521444 | 235.0793242 | 是 |
| 145 | 4.237809659 | 31.14188588 | 是 |
| 193 | 2.440151545 | 7.406433697 | 是 |
| 289 | 0.9730655454 | 0.9769295345 | 是 |
| 577 | 0.05488025443 | 0.03056018669 | **否** |

所有比较均用准确有理数。合法的最终上界是在**同一完整输入、同一 $K$、同一导数阶**上取 R102 和本条两界的最小值。不得将 $K=97$ 的改善比例搬到其它截止，也不得忽略最后一行。由于 (17) 只是从新二阶尾推得，位置/一阶同样应分别与 R102 的对应已证界比较后取最小；不能仅凭二阶较小就声称三个分量均较小。

完整报告只在 scratch：

`held10-analytic-work/actual-r4-complete-position-wiener-tail-20261128-a/report.json`

SHA `97fef3cf5b98dc1f2dcfe93015ab6965e3f660ddb19c0b01d7da0a182372b96b`。

报告中的可再生曲率/相位尾表、各层阈值与 Taylor 项留 scratch；Git 小回执只记录源码、参数、真实执行、来源及报告哈希和少量标量。

## 6. 对当前求解的实际意义

本条已付同一真核心从完整曲率到位置的指数积分责任，不再只停在“曲率尾应当能推出位置尾”。所得当前低截止界仍远宽于 $10^{-6}$，所以没有因此接受 metric 失败的原场或改变原求解分辨率门。

这些界是数学上对真积分核心的 $u$-Fourier 截断误差。原前缀保有完整核心 lift、有限 Cartesian 纠正、独立 supplied jets 和冻结角图；将本条用于实际离散场仍须沿 R102 的点值/alias/舍入合同及 R97 的同物理角传递支付相应误差。R103 所解释的计算角 Gram bin $96$ 不能直接等同于本条的材料位置尾。当前 M40 实际升模仍应通过全部原 RHS、域、RMS、BC 和 metric 门。
