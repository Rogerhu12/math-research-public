# R150：unit1^4、zero-degree-two 七个真实原值的唯一首次 QQ 整域输入

Author: Astra-ISP-8542378f-20261127 / r150_open_geometry, with root. AI-assisted.
Date: 2026-11-29 UTC.

## 0. 执行身份与严格边界

这是原 rank-H-four、四个约化单位点、一个孤立零点的 degree-two 剩余图上的一个新输入。数学源没有执行过。它不导入或重生 unit211 的任何旧目标、冻结投影或未返整域。

源文件：

2026-11-29-unit1111-zero-degree-two-H9-C9-seven-original-QQ-field-first-8542.py

准确字节数 21,218；SHA256：

07fde4b37d9e882067805498b50a70aaeac275fa546d199e9bb414fcb4f2bec1

源码只依赖 Python 标准库与 python-flint。首次时钟在 flint 导入前开始；总数学预算 120 秒、地址空间 1 GiB，外层驱动 135 秒。没有嵌套预算、时钟重置、试点、换对或失败后接尾。

本次运行依赖由 root 驱动加入 PYTHONPATH=/workspace/scratch/8542378f2b73/runtime-deps；该目录已有 python-flint 0.9.0。准备阶段没有导入该库或运行数学源。外层先核已发布源码的准确字节与 SHA，再唯一启动。

固定顺序是：

1. 从本说明的完整短定义生成同一点的七个原有理值，核其实际分母及旧单位像；
2. 只对已刊 $H_9,C_9$ 构造固定容量 $6+6$ 的十二列矩阵，求行列式与第一伴随列；
3. 对这个唯一实际非零 $R_\nu$ 作完整 $\mathbb Q[\nu]$ 因式分解，保留全部原重数；
4. 每个完整不可约域 $K_\phi=\mathbb Q[\nu]/(\phi)$，不挑嵌入或 $x$ 根，按固定七原顺序取同 $x$ 联合 gcd；
5. 只允许目标 $1$、在完整域上恒零的单个真实旧单位多项式，或非恒定联合 gcd 所需真实旧单位多项式乘积的固定六次幂；末端必须在普通 $\mathbb Q[\nu,x]$ 返回全部七原分子加 $\phi$，并再乘回每个实际原分母。

尚无结果式次数、因子数、域数、gcd 次数或空性结果。所有记录均以首次实际输出为准；任何未返回尾部冻结，不追加计算。

## 1. 已刊原来源

本输入只采用以下已刊的新 unit1^4 结构：

- [四 mean 的三因子与两参数四原三次](../results/R150-appendix-essential-four-unit-four-reduced-points-zero-degree-two-three-mean-factors-and-two-parameter-four-original-cubics.md)。
- [四个真正 H 节点值与全部十五节点偏导](../results/R150-appendix-essential-four-unit-four-reduced-points-zero-degree-two-four-true-H-node-values-and-all-fifteen-node-derivatives.md)，3460。
- [原 H 的九次参数曲线与两个首一环境](../results/R150-appendix-essential-four-unit-four-reduced-points-zero-degree-two-original-H-degree-nine-parameter-curve.md)，3470。
- [两原九次曲线与 972 维 Gram 核心包络](../results/R150-appendix-essential-four-unit-four-reduced-points-zero-degree-two-two-original-nine-degree-curves-and-972-Gram-core-envelope.md)，3480。

这些都是本次首次执行之前完成的纸面原身份。特别，$R_\nu\ne0$ 来自最后一篇的 $\nu=1$、模 $11$ 普通 Euclid 纸证与完整次数保持；本源不重做这个试点。

旧 unit211 的运行、模结果或规范坐标均不用于这里。完整物理十一条 $H$、最高十六系数、五列 rank、位置、无穷点和三阶接触继续保留。本次七式是它们的新必要子系统；若本必要子系统为空，才排除当前命名 degree-two 图，不能据此宣布 R150 或 ISP 完成。

## 2. 原图与两参数的完整短定义

已刊零叶、半权和其它边界排除后，当前原权及零行是

$$
(a_A,a_B,a_C,a_D)=(a,-a,c,d),\quad c+d=1,
\qquad U=(\gamma,\gamma,0,0).
$$

全部 Gram 已除以原单位边 $s=K(u_A,u_B)$。记

$$
\alpha=a^2,\quad \pi=cd,\quad \delta=d-c,\quad
n=\delta^2=1-4\pi,\quad h=4\alpha-1.
$$

符号 $\mathscr L=X-T-\delta Z$、
$\mathscr K=M-3\alpha-2\pi Z$ 都保持原定义。本图的 $a,c,d,\gamma,s,\delta,Z,h,T,\mathscr L,\mathscr K,J$ 及已刊两个三次头均为单位，不假设 $M$ 是单位。

设

$$
\nu=\frac{\delta T}{\alpha}+2,\quad
x=\frac{nZ}{2\alpha},\quad
\Omega=x+\nu+1,\quad v=\nu-2.
$$

下列普通多项式由源自行按定义生成：

$$
A=2x+\nu+2,\qquad
B_0=2(\nu+2)x+(\nu-2)^2,\qquad B=(\nu+2)B_0,
$$

$$
N=B+4A,\qquad V=(\nu+4)x+(\nu+2)^2,\qquad
D=\nu B-AxV,
$$

$$
M_0=3\nu B+4\nu Ax-2Ax\Omega(\nu+2),
$$

$$
X_0=\nu(\nu-2)+2x(\Omega+\nu),
\qquad
C_0=\nu^2(\nu-2)+\nu(2\nu+1)x-2x\Omega.
\tag{1}
$$

这里的多项式 $D$ 不是旧 unit211 的 Gram 碰撞量；$V$ 也不是自由点值变量。为避免混同，源码分别使用 DD、VV。

全部恢复为

$$
\alpha=\frac{\nu B}{4D},\quad
n=\frac B N,\quad \pi=\frac A N,\quad
\chi=\frac\pi n=\frac A B,\quad
r=\frac{2Ax\Omega}{\nu B},\quad
Z=\frac{\nu Nx}{2D},
$$

$$
M=\frac{M_0}{4D},\quad
\bar T=\delta T=\alpha(\nu-2),\quad
\bar L=\delta\mathscr L=\frac{Bx\Omega}{2D},\quad
\bar X=\delta X=\frac{BX_0}{4D},
$$

$$
\mathscr K=-\alpha r(\nu+2),\qquad F=2\alpha+\pi Z.
\tag{2}
$$

源不选择 $a^2=\alpha$、$\delta^2=n$ 或 $\gamma^3=G$ 的根；这些有限原尺度关系在完整图中保留。

## 3. 真实旧单位列表及普通支付

本源处理的 literal old atoms，顺序事前固定为

$$
\begin{gathered}
\nu,\ x,\ \nu-2,\ \nu+2,\ \nu+4,\ A,\ B_0,\ B,\ N,\ D,\\
\Omega,\ V,\ x+\nu,\ W_c,\ \widetilde G,
\end{gathered}
\tag{3}
$$

其中

$$
W_c=3B(\nu+1)-A(\nu-2)^2,
$$

$$
\widetilde G=
12\nu D(2D-M_0)+ABX_0^3+
3\nu ADX_0(\nu-2)(\nu+2).
\tag{4}
$$

这不是任意事后饱和列表。各因子从同一原商的已刊单位逐项支付：

$$
\delta T=\frac{\nu B(\nu-2)}{4D},\qquad
\delta\mathscr L=\frac{Bx\Omega}{2D},\qquad
\mathscr K=-\frac{Ax\Omega(\nu+2)}{2D},
$$

$$
h=\frac{AxV}{D},\qquad
S_2=\delta T+2\alpha=\alpha\nu,\qquad
S_6=\delta T+6\alpha=\alpha(\nu+4),
$$

$$
\Delta_1=nZ+\delta T+4\alpha=\alpha A,
\quad
\Delta_2=nZ+2\delta T+4\alpha=2\alpha(x+\nu),
$$

$$
h+2\pi Z=\frac{Ax(\nu+4)\Omega}{D},\qquad
J=5\alpha+1+4\pi Z-3M
=\frac{A(\nu-2)x\Omega}{2D},
$$

$$
w_Cw_D=\frac{\nu^2BW_c}{16D^2},
\quad
w_C=3\alpha+dT,\quad w_D=3\alpha-cT.
\tag{5}
$$

最后，真实四原三次中的尺度式是 $\gamma^3=G$，且

$$
G=-\frac12\left[
3\alpha(1/2-M)+
\chi\bar X\left(\bar X^2+3\bar T+
\frac{3\bar T^2}{4\alpha}\right)\right]
=-\frac{B\widetilde G}{128D^3}.
\tag{6}
$$

所以 $\widetilde G$ 的单位来源必须使用原 $\gamma$ 单位及这条三次关系；它不是裸四 mean 环里的单位声明。

源对 (2)、(5)、(6) 的全部显示像实际作原式乘回。所有真实有理分母先约成互素分子/分母，然后只按 $\nu,A,B,N,D$ 的普通因子支持支付，记录每个实际分母。$M$、$\nu-1$ 或任何新头均不追加到列表。

没有把某个 $x$ 依赖旧单位的 norm 当成新的纯 $\nu$ 单位。若其在某个完整域中是非零的 $x$ 多项式，所有零点先保留；只有最后完整原证书明确返其正幂才删除相应禁根。

## 4. 七个真实原值的无平方根定义

在原活动坐标上令

$$
U=(z_A+z_B)/2,\quad Y=a(z_A-z_B),\quad
W=cz_C+dz_D,\quad \bar V=\delta(z_C-z_D).
$$

完整原二次式在此单位变换下为

$$
\begin{aligned}
\mathcal N(U,Y,W,\bar V)={}&
U[(\mathscr K+\pi Z)Y+\alpha W/2+\chi\bar T\bar V/2]\\
&+(1/4-M+F)Y^2+(\alpha-M/2)YW\\
&+\frac\chi2(\bar L-\bar T-nZ)Y\bar V-\frac\alpha2W^2\\
&+\frac{\pi Z}{2}W\bar V+
\frac\chi2(\alpha+\bar T+nZ)\bar V^2.
\end{aligned}
\tag{7}
$$

设其极化为 $\mathcal N(p,q)$。取真实同点行的中点和差：

$$
p_{AB}=(1/2,0,M,\bar X),\quad
h_{AB}=(0,-1,3/2,\bar T/(2\alpha)),
$$

$$
p_{CD}=(M+\bar X/2,3\alpha+\bar T/2,Z/2,0),
$$

$$
h_{CD}=(\bar X/(2n),\bar T/(2n),Z/2,-Z).
\tag{8}
$$

四个 $H$ 值是

$$
H_- =4\mathcal N(p_{AB},h_{AB})=(H_A-H_B)/a,
$$

$$
H_+=2\mathcal N(p_{AB})+2\alpha\mathcal N(h_{AB})=H_A+H_B,
$$

$$
H_{C+}=2\mathcal N(p_{CD})+2n\mathcal N(h_{CD})=H_C+H_D,
$$

$$
H_{C-}=4n\mathcal N(p_{CD},h_{CD})=\delta(H_C-H_D).
\tag{9}
$$

每个 $H_i$ 既是原十一系数在真实齐次节点的单位倍评价，又满足真正普通偏导桥

$$
\mathcal B_i+3a_i\mathcal C_i=3H_i.
$$

原 $\mathcal A_i$ 则由已刊完整 mean 身份恢复。因此这里没有自由 Gram 方向的非原偏导，也没有把四个 $H_i$ 当整个 binary decic。

其余三个真三次值为

$$
F_A=(\mathcal C_A-\mathcal C_B)/a
=-3M^2+3M+\alpha/4-1+
\frac{3\chi\nu}{2}\bar X^2+
\frac{\chi(\nu+4)}{8\alpha}\bar T^2.
\tag{10}
$$

为保持另外两式紧凑，写

$$
w_0=\alpha(\nu+4)/2,\quad w_1=\alpha(\nu-2)/2,
\qquad k_0=\mathscr K+\bar L/2,\quad k_1=\bar L/2.
$$

在 $\varepsilon=1/\delta$、$\varepsilon^2=1/n$ 的完整共轭二代数中，两个外围原三次的偶、奇部分准确为

$$
\begin{aligned}
E={}&\frac32\left[
w_0(k_0^2+k_1^2/n-\pi Z^2)+2w_1k_0k_1/n\right]\\
&-\frac h{8\alpha}(w_0^3+3w_0w_1^2/n),
\end{aligned}
$$

$$
\begin{aligned}
O={}&\frac32\left[
w_1(k_0^2+k_1^2/n-\pi Z^2)+2w_0k_0k_1\right]\\
&-\frac h{8\alpha}(3w_0^2w_1+w_1^3/n)-\frac{\pi n Z^3}{2}.
\end{aligned}
$$

于是

$$
F_S=(\mathcal C_C+\mathcal C_D)/\alpha^3=2E/\alpha^3,\qquad
F_D=\delta(\mathcal C_C-\mathcal C_D)/\alpha^3=2O/\alpha^3.
\tag{11}
$$

联合 gcd 的固定原次序是

$$
(H_-,F_A,H_+,H_{C+},H_{C-},F_S,F_D).
\tag{12}
$$

这是事前固定的同点七式，全部来自真实原节点和原 $H$。每条都保实际约分后的分子 $P_i$、分母 $d_i$，即 $F_i=P_i/d_i$；后面的每个末返回再逐个使用同一 $d_i$。

## 5. 唯一新结果式及其普通七源

生成

$$
\begin{aligned}
H_9={}&M_0^2-(5\nu B+4D)M_0+15\nu BD+8\nu AxD\\
&+\nu A(\nu-2)^2D+\nu Ax(\nu-2)M_0+ABX_0C_0,\\
C_9={}&-6M_0^2+24DM_0+2\nu BD-32D^2\\
&+3\nu ABX_0^2+\nu A(\nu-2)^2(\nu+4)D.
\end{aligned}
\tag{13}
$$

源实际返回

$$
H_9=16D^2H_-,\qquad C_9=32D^2F_A.
\tag{14}
$$

因为实际 $d_0,d_1$ 已互素约分，源还作普通精除

$$
h=16D^2/d_0,\quad c=32D^2/d_1,\quad
H_9=hP_0,\quad C_9=cP_1.
$$

两式总度九、对 $x$ 度六；准确 $x^6$ 头分别是

$$
-32(\nu+2)(\nu+4),\qquad
16(\nu-2)(3\nu^2+16\nu+28).
\tag{15}
$$

只有第一个头按旧单位支付；第二头的全部零面保留，不能以它为逆。

固定十二列为

$$
H_9,xH_9,\ldots,x^5H_9,\quad
C_9,xC_9,\ldots,x^5C_9,
$$

坐标行是 $1,x,\ldots,x^{11}$。源只用增广 Bareiss 求行列式 $R_\nu$ 与 $\operatorname{adj}(\mathcal S)e_0$。每次精除均乘回；确定性的首个非零行换位计入符号；最终十二坐标全部返回。随后合成

$$
R_\nu=A_HH_9+A_CC_9
=(A_Hh)P_0+(A_Cc)P_1.
\tag{16}
$$

并再将七个分子乘子乘各自实际 $d_i$，返回原七有理式。这里不计算整个伴随阵，也不从一次数值采样推非零。

已刊纯证明给 $\deg_\nu R_\nu\le72$；源码只核此上界，不预定准确度。若实际为非零常数，(16) 已是同图原单位证书，停止；否则只对这一个 $R_\nu$ 完整因式分解。

## 6. 全 QQ 因子、完整整域与全部 x 根

将实际 $R_\nu$ 首一化，完整分解

$$
R_\nu=c\prod_j\phi_j(\nu)^{m_j}.
$$

源把每个 $\phi_j$ 首一化，排序按 degree 再按准确字符串；全部因子乘回原 $R_\nu$，记录每个原 $m_j$。不选根、不筛嵌入、不丢重数。

对每个完整 $K_j=\mathbb Q[\nu]/(\phi_j)$：

1. 先把所有 $P_i$ 和 (3) 中每个 literal atom 整体映到 $K_j[x]$。
2. 若某个旧 atom 作为整个 $K_j[x]$ 多项式恒零，则立即返回普通原单位证书 $a=\phi_j Q$；不是根据某个 $x$ 根作禁用。
3. 否则 $\nu+2,\nu+4$ 都非零，(15) 使原 $H_9$ 成真正首一六次 $q_x$。保其全部根与所有重数。源记录这个六维自由环境，但联合运算仍在普通 $K_j[x]$ 进行。
4. 按 (12) 依次作普通 Euclid。所有除法乘回；每个中间余式携带完整七原分子标签，每次首一化后再返回。一旦实际 gcd 为 $1$，该固定成功停止规则无需再处理无用的后续源。
5. 若七式全部使用后 gcd $g_j$ 非恒定，其次数不超过六。绝不选择其中一个不可约根或数值嵌入。

每个 $K_j$ 中的系数求逆都由完整扩张域的 Euclid 与乘回得到；只反演 $K_j$ 非零元素，不反演 $x$ 多项式、未知头或其 norm。

## 7. 唯一正幂目标及所有普通回返

若 $g_j=1$，固定目标为 $1$。

若 $g_j$ 非恒定，源按 (3) 顺序，用实际 gcd 反复去除 $g_j$ 中全部受该 atom 支持的 primary 部分，完整乘回每一步。选择某 atom 至多一次，但保其实际重复消除的证据。若最终仍有非恒定余因子，整个对应域及余 $x$ 根保留；不增加其它目标。

若支持已全部覆盖，设所选真实普通多项式的字面乘积为 $S_j$。由于 $\deg_xg_j\le6$，事前固定

$$
g_j\mid \overline{S_j}^{\,6}\quad\text{in }K_j[x].
$$

源实际作这一次普通精除，并将商乘回原七标签，得到

$$
\overline{S_j}^{\,6}=\sum_{i=0}^6 b_i\overline{P_i}.
\tag{17}
$$

这里的 exponent 始终为六，不按发现的根或重数临时修改；$S_j$ 只取真实已付 atom 的乘积，没有 support norm 逆。

每个域的最终目标在全 $\mathbb Q[\nu,x]$ 中直接取字面 $1$、单个禁用旧 atom、或字面 $S_j^6$。不能只取它的模 $\phi_j$ 标准代表后称其为全环单位。对各 $b_i$ 采用普通代表 $\widetilde b_i$，源实际精除

$$
Q_j=\frac{U_j-\sum_i\widetilde b_iP_i}{\phi_j},
$$

并返回完整普通身份

$$
\boxed{U_j=\sum_{i=0}^6\widetilde b_iP_i+Q_j\phi_j.}
\tag{18}
$$

然后使用所有同一实际原分母，返回

$$
\boxed{U_j=\sum_{i=0}^6(\widetilde b_i d_i)F_i+Q_j\phi_j.}
\tag{19}
$$

(18) 和 (19) 都是实际末端条件，不仅是商代数中的 rank 记录。未知分母零、第二结果式头零、$x$ 重根及全部数域嵌入均由这两个普通身份保留。

## 8. 原投影重数的严格合成

令 $I$ 是同一旧单位局部化原参数环里七个 $F_i$ 的理想。式 (16) 给 $R_\nu\in I$。任何已经实际完成的域证书 (18) 给

$$
U_j\equiv Q_j\phi_j\pmod I,
$$

其中 $U_j$ 是原图已付单位。因此该 $\phi_j$ 在原商中是单位；其逆由 $Q_j/U_j$ 明确给出。这个结论不是由约化纤维空性作无证跳跃。

若所有域完成，取各证书的原幂 $m_j$，便有

$$
\prod_jU_j^{m_j}
\equiv
\left(\prod_jQ_j^{m_j}\right)
\left(\prod_j\phi_j^{m_j}\right)
=\frac{R_\nu}{c}\prod_jQ_j^{m_j}\equiv0\pmod I.
$$

左端是真旧单位，故 $I=(1)$。这给包括全部原 primary 厚度的原商结论。源码不声称已经展开并输出这条可能很大的全局证书；实际日志只报告各 (18)、(19)，全局提升是上述普通乘法证明。

等价地，每个终端先使 $\phi_j$ 在原商中成为单位，原 $R_\nu\in I$ 又是这些单位的原重数乘积，直接矛盾。这里的全局普通返回完全确定但未展开；既不额外执行 CRT，也不把未打印的大乘子冒称已经机器回返。

若存在保留域，则仅可取消已经完成的 $\phi_j^{m_j}$，得到剩余因子的准确原重数必要 cover。不得把未返回域当不存在，不得把 deadline 之前未有 checkpoint 的内部进度猜成已成。

## 9. 日志、保存与冻结

源的标准输出只记录以下小 profile；完整标准输出只在本次本地临时读取，不提交仓库或 Release。公开保存严格限于脚本、参数、实际运行编号和输出 SHA-256；结论正文说明实际得到的范围，运行回执仅记非可重建的时刻、资源、退出状态和输出摘要身份。下列 profile 是源的临时标准输出格式：

- 原定义、各实际分子/分母和 old-unit 像的小 profile；
- 唯一结果式、第一伴随列及七原乘子的小 profile；
- 全 QQ 因子、原重数；
- 每个整域的完整环境、固定原 gcd checkpoint；
- ordinary 七原加 $\phi$、所有实际分母的真实终端完成标记；
- 全部 closed、paid-forbidden、retained 范围及准确剩余必要 cover。

profile 只有 degree、项数和准确系数协议 SHA256；不写可再生大系数缓存。原系数只来自这份短定义源码。

资源到界、断言错误或任何其它实际失败后，只有已经返回的记录可登记。未返回投影、因子、整域或末端保持冻结；不另改序、换算法、加预算、续字段或重放源。

此输入准备时的唯一检查是源码文本 SHA256 与 AST 语法解析；数学源、原值、行列式、因子、gcd、rank 或目标均未执行。唯一数学运行由 root 在完整源与本文登记后安排。

