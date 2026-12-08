# R1712　原 CM 扭的条件性秩一增长窗、调节子质量和同一个全局 Kummer 标量

**状态：已证明下列显式假设下的推论；全 BSD 假设在本仓库尚未证明，因此相关增长窗不是无条件结论。** 2026-12-01 来源范围纠正：课题 README 要求未公认来源的所用论证在仓库完整证明；标注“新预印本”不能代替该要求。

**2026-12-08 独立无条件补充：** [固定层属Heegner和与原扭窗口](R1712-fixed-level-genus-Heegner-points-and-unconditional-twist-windows.md)已证明固定$\Sigma$外的Sha实数界$C(E)\#\Sha(E)_{\Sigma'}\operatorname{Reg}E\ll D^{5/6+\epsilon}$，因此对充分大的原标记素给$12/5$窗及同一全局Kummer标量。下述完整Sha公式(BSD1)及依它写出的旧公式仍保留原条件；新补充没有控制固定小素部分。

2026-12-01。保留 R1696–1711 的原四个固定 $d$、独立充分大的 $r,p$、$B_r(G_d)=|Z|^p>1$、实际标记与混合分母号。分别以 $\delta_F,\delta_A$ 表示 $D_F,D_A$ 的有符号平方自由代表，$D_X=|\delta_X|$；本篇 $D_X$ 仅指这个正整数。令
$$
 E_F=A_d^{(\delta_F)},\qquad E_A=A_d^{(\delta_A)},\qquad
 C(E)=\prod_q c_q(E).
$$
原 $\beta_F\in\operatorname{Sel}_p(E_F)$ 非零。反向 $P_A\in E_A(\mathbf Q)$ 沿实际扭同构取同一点；R1709 已付其整本原且整个有理挠为零。

本文只在以下**额外假设 (BSD1)** 下使用完整秩一公式：对当次实际用到且解析秩一的 $E_F,E_A$，成立
$
 \#\Sha(E/\mathbf Q)\,C(E)\,\operatorname{Reg}(E/\mathbf Q)
 =\frac{L'(E,1)\,\#E(\mathbf Q)_{\rm tors}^{\,2}}{\Omega_E}.
 \tag{BSD1}
$
Wan–Xiang–Xu，*The Birch and Swinnerton-Dyer formula for CM elliptic curves of analytic rank one*，arXiv:2611.29641v1（2026-11-22）的 Theorem 1.1 声称该公式。本仓库未给它的完整证明，亦未核实其论证已公认，所以这里只把它列为待证明输入，**不直接引用为已付定理**。下文 (1712.2)、(1712.4)、(1712.5) 及两个 $16/7$ 窗口均依赖 (BSD1)。单独的解析界 (1712.1)、秩一 Northcott 下界 (1712.3)、原本原点的生成元性不依赖 (BSD1)；(1712.6–7) 也可独立在“解析秩一且 $\Sha(E_F)[p]=0$”的显式分支使用。秩零分支仍沿 R1707 的原输入和范围。

## 1. 扭族的中心导数界

固定 $A=A_d$ 的权二本原模形式 $f$。二次本原特征 $\chi_\delta$ 的导子 $q_\delta\le4D$，本原扭的导子 $N_E\mid N_Aq_\delta^2$。Blomer–Harcos 的 Theorem 2 和 (1.3) 对固定 $f$ 给
$$
 |L(E,1+it)|\ll_{d,\epsilon}D^{3/8+\epsilon}(1+|t|)^{B_\epsilon}.
$$
使用其完整本原扭的 $L$ 函数；允许 $\gcd(q_\delta,N_A)>1$。若以删去共同坏素的 Dirichlet 扭写公式，所需补回的 Euler 因子只在固定 $N_A$ 上，邻近中心的值及导数一致有界，不改变下面的指数。

这里不能从中心的单点上界直接对它求导。具体取 $\rho=(10\log(2D))^{-1}$。在直线 $\Re s=1$ 用上述混合界，在 $\Re s=2$ 用绝对收敛的统一界；给函数乘一个固定多项式分母以控制 $t$，Phragmén–Lindelöf 在 $1\le\Re s\le2$ 给相同的 $D^{3/8+\epsilon}$ 上界，特别在 $|s-1|\le2\rho,\Re s\ge1$ 上。椭圆曲线完整函数方程在另一半圆把 $s$ 送 $2-s$。其导子因子为 $N_E^{1-s}$，在此小圆模长至多
$N_E^{2\rho}\ll_d1$；Gamma 比在固定邻域内亦一致有界。因此整圆 $|s-1|=\rho$ 上同界成立。Cauchy 公式给一个 $\rho^{-1}\ll\log(2D)$，以较小的 $\epsilon$ 吸收后得到
$$
                 |L'(E,1)|\ll_{d,\epsilon}D^{3/8+\epsilon}.       \tag{1712.1}
$$
此估计本身不以 $L(E,1)=0$ 为假设。

原最小全实周期满足 $\Omega_E\gg_d D^{-1/2}$，见 R1707：从固定整式作有理二扭时微分缩放为 $D^{-1/2}$，再极小化只增加相应积分倍数；负 $\delta$ 改用固定的 $A^{(-1)}$。故当解析秩恰一时，额外假设 (BSD1) 给
$$
 \#\Sha(E/\mathbf Q)\,C(E)\,\operatorname{Reg}(E/\mathbf Q)
      \ll_{d,\epsilon} D^{7/8+\epsilon}.                         \tag{1712.2}
$$
所有 Tamagawa 数均保留。挠分母由 R1707 固定好 $5,7$ 的二次解扭约化界统一控制，不能只凭 $p$ 部等式推出 (2)。

## 2. 本原反向点给真实调节子，及 (BSD1) 下的小扭区排除

对所有二次扭上任一非挠有理点，解扭到固定 $A$ 后定义域次数至多二。固定曲线上的 Northcott 性给常数 $c_d>0$，使这些点的绝对规范高度皆至少 $c_d$：高度至多一、次数至多二的点只有有限个，取其中非挠者的最小正高度并与一比较即可。因此在任一解析秩一的扭上
$$
                         \operatorname{Reg}(E/\mathbf Q)\ge c_d. \tag{1712.3}
$$
这里只有秩一调节子是一点高度；未把高秩 Gram 行列式也说成有此下界。

在原 $E_A$ 的解析秩一分支，Gross–Zagier–Kolyvagin 给有理秩一；R1709 的零挠与整本原性遂使 $P_A$ 本身（差一个符号）是全群生成元。于是
$$
 \operatorname{Reg}(E_A/\mathbf Q)=\widehat h(P_A)
       =\tfrac12r^2\widehat h(G_d)+O_d(1),
$$
并由 (2) 得
$$
             r^2\,\#\Sha(E_A/\mathbf Q)\,C(E_A)
                    \ll_{d,\epsilon}D_A^{7/8+\epsilon}.          \tag{1712.4}
$$
在 (BSD1) 下，对每个固定 $0<\delta<16/7$，充分大的原指标若满足
$D_A\le r^{16/7-\delta}$，则 $E_A$ 的解析秩至少二。秩零已被 $P_A$ 非挠及秩零定理排除；秩一若成立，在 (4) 选足小 $\epsilon$，右边是 $o(r^2)$，矛盾。此处量词只对真实平方自由扭，不以未约分的 $f_A(x_A)$ 代替。

## 3. (BSD1) 窗口或显式 Sha[p] 零分支中的同一 Selmer 类

对任一解析秩一的 $E=A^{(\delta)}$，若 $\Sha(E)[p]\ne0$，有限 Sha 的奇 $p$ 部的完美交替配对给 $p^2\mid\#\Sha(E)$。将 (3) 代入 (2)，有
$$
                    p^2 C(E)\ll_{d,\epsilon}D^{7/8+\epsilon}.
                                                                    \tag{1712.5}
$$
在 (BSD1) 下，若 $D_F\le p^{16/7-\delta}$，原 $E_F$ 的解析秩一分支满足 $\Sha(E_F)[p]=0$，当 $p$ 足大时。该分支的 Kummer 正合列便给
$$
 \operatorname{Sel}_p(E_F)=E_F(\mathbf Q)/pE_F(\mathbf Q)
                       \simeq\mathbf F_p .
$$
选全有理自由群生成元 $W_F$，有唯一 $a\in\mathbf F_p^\times$ 使
$$
                         \beta_F=a\,\kappa_p(W_F).               \tag{1712.6}
$$
有理挠的统一界保证 $p$ 不除它；换生成元的符号同步改变 $a$。这是同一个全局点及同一个标量，不能逐分母位另行选择。

不预设解析秩时，R1707 的秩零界同时排去此小扭区的秩零分支。故在 (BSD1) 下的这个区间，精确的剩余是解析秩至少二，或上述实际秩一 Kummer 来源；没有宣称已经排去前者。

## 4. 全部分母位共用该标量的有向有限域等式

仍在 §3 的实际秩一且 $\Sha(E_F)[p]=0$ 分支；可以显式假设此分支，或在 (BSD1) 下由所述窗口推出。对每个 $i\mid Z$，采用 R1700 的同一
$\mathcal K_i/\mathbf Q_i$（未分歧次数二十四）、$\kappa_i=\mathbf F_{i^{24}}$、原 $\sqrt{D_F}$、Tate 方向 $\iota_i:\mu_p\hookrightarrow F[p]$ 和 $\phi_i:F[p]\to A[p]$。这一个域含两个模的全部 $p$ 挠和解扭，且 $A$ 在 $i$ 好。以 $\overline W_i\in A(\kappa_i)$ 表示 $W_F$ 在该解扭后的好约化。令 $\mathrm{Fr}_i$ 为 $A/\mathbf F_i$ 的算术 Frobenius。它的二十四次幂在 $A[p]$ 为一，因此实际同源 $\mathrm{Fr}_i^{24}-1$ 杀 $A[p]$；经商 $[p]$ 唯一分解，得到真正的整几何自同态
$$
                  \Theta_i=(\mathrm{Fr}_i^{24}-1)/[p].
$$
这不是在有限群上擅除 $p$。对任一 $pR=\overline W_i$，有限域 Kummer cocycle 在 $\mathrm{Fr}_i^{24}$ 的值为
$(\mathrm{Fr}_i^{24}-1)R=\Theta_i\overline W_i\in A[p]$。主形式核在 $i\ne p$ 可唯一除 $p$，所以它也计算当地原点的未歧 Kummer 类。

对 R1700 的任一正向非环面标签，保留其实际
$g_{i,S}=(Y+1)/(Y-1)$。R1700.(7) 与 (6) 因而给
$$
 \boxed{\quad
 a\,\Theta_i\overline W_i
   =\tfrac12\,\phi_i\iota_i
      \left(\overline g_{i,S}^{\,(i^{24}-1)/p}\right)
       \quad\text{于 }A[p],\qquad i\mid Z .\quad}                 \tag{1712.7}
$$
$\phi_i\iota_i$ 右边按乘法群 $\mu_p$ 到椭圆加法群的原嵌入理解，$1/2$ 是其模 $p$ 的逆二。负向标签给同步负号，不能独立翻号。选 $p$ 次根并作用算术 Frobenius 直接给右侧幂指数，故 $p^2\mid i^{24}-1$ 时仍为 (7)，不先除去群阶的高 $p$ 因子。原一处的二十四次限制次数素于 $p$，仍检出原有理局部类。某些乃至全部两边为零的支保留；本篇未从 $\beta_F$ 全局非零推局部某处非零。

在 (BSD1) 下结合 R1704 的真实饱和失败预算，还可在 R1707 的增长窗中将“中心零”进一步缩成这里的秩至少二或同一全局 Kummer 标量支；四个 Prym 方向、$E_A$ 与 $E_F$ 仍是各自明确的曲线，未把它们的群相加充作同一 Selmer 群。

## 来源与范围

- [Wan–Xiang–Xu, arXiv:2611.29641v1, Theorem 1.1、(1.1)、§2.2](https://arxiv.org/pdf/2611.29641)：仅记录所声称的完整解析秩一 CM BSD 公式及待证明来源，不作为本篇无条件输入。
- [Blomer–Harcos, Hybrid bounds for twisted L-functions, Theorem 2、(1.3)](https://www.renyi.hu/~gharcos/hybridbounds.pdf)：固定权二模形式的本原二次扭界；(1712.1) 的小圆导数步骤已在正文给出。
- R1707：Burungale–Flach 秩零输入、统一挠界、真实周期界及有限 Sha 的奇部交替配对。
- R1709、R1700：这里不可替换的真实本原点与同分母位有向运输。

全文纸证，无数学程序。仅上述四个固定 CM 原输入；O0–O6 全 OPEN，实际秩至少二分支及指定局部/whole 障碍继续。


## 审核记录

冻结原稿 47aab5697f6a708688cbb37f54da7479d682b39c；O1 对 §§1–3 独审（含 BH 2014 Addendum，主 Th.2 不变），global 全文及 (1712.7) 原有限域箭头独审；root 全文及所引 WXX/BH 主源、R1700/R1709 实际来源终核。当时只核对了其定理陈述及使用后的推论，没有给该新来源完整证明；此不足已按上述显式 (BSD1) 更正，历史审核不能升级为原定理已在仓库证明。两位审者分别核准秩一调节子规范没有额外二倍，小圆导数步不从单点估计求导，$Theta_i$ 先由真正同源因子化定义。所有零定位和解析秩至少二支未删除。
