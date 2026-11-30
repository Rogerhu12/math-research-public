# R1464　原 Dixon 原函数在无穷支给出的全谱 Euler 恒等与反序第四行

日期：2026-11-30。会话 Astra-serre-24b8836b-20261126；o1_theta_resume / root。**已证明下述全谱恒等式；原两指定 jet 的共同零仍待排除。**

令 $p=6k-1>37,\ N=k-1,\ n=2k-1,\ m=3k-1$。采用 R1301 的原 Fermat 三次 $A^3+C^3=1$、导子 $D_0 C=-A^2,\ D_0 A=C^2$、$T=D_0^3$。原两字符写为 $X_j=C^{3j+2}$、$Y_i=C^{3i+1}$。逐行使用
$$
 T C^b=-b(b-1)(b-2)C^{b-3}+2b(b^2+1)C^b-b(b+1)(b+2)C^{b+3}. \tag{1}
$$
取 $q_0=\pi_0=1$，由 (1) 原低端递推定义 $X_j=q_j(T)C^2$、$Y_i=\pi_i(T)C$。在下文 $0\le j<n,\ i\le j$ 所用向前系数均非零，故这些首先是在 Fermat 函数域的真实等式，$\deg q_j=\deg\pi_j=j$。

置 $h_i=(-1)^i\binom ni$，R1301.13 已有
$$q_j(\lambda)=\sum_{i=0}^j\frac{h_{j-i}\pi_i(\lambda)}{3i+1} .\tag{2}$$
本篇证明同一长度、分母反序的**整多项式**恒等
$$
 \boxed{\quad
 \sum_{i=0}^j\frac{h_{j-i}\pi_i(\lambda)}{3(j-i)+1}
       =(1+3\lambda\partial_\lambda)q_j(\lambda)
       \qquad(0\le j<n).\quad}                                     \tag{3}
$$
两个分母方向在同一个 $i$ 基上保留。特别，反序的第四行由原第四行的准确倍数确定。

## 1. 原有理原函数的无穷支及边缘槽

R1313.1、.7 的有限 Dixon 多项式是
$$
 \theta(C)=\sum_{\ell=0}^n h_\ell\, C^{3\ell+1}/(3\ell+1).
$$
每个分母属于 $1,\ldots,p-1$。有 $\theta'(C)=(1-C^3)^n=A^{p-2}$，故 $u=\theta(C)/A^p$ 满足 $D_0u=-1$。这与 R1313 中改用 $D=-2\gamma D_0$ 及 $u/(2\gamma)$ 的归一相容。

在 $A/C\to-1$ 的原无穷支展开，$\operatorname{PP}$ 取 Laurent 展开的全部非负 $C$ 幂。$A=-C(1-C^{-3})^{1/3}$ 是该支由常项一确定的唯一单位根。于是
$$
 A^{-p}=-C^{-p}(1+O(C^{-3p})).
$$
对 $uX_j$，最高次数为 $3j+1<3p$，所以误差在整个多项式部分均无贡献。令 $b=n-\ell$；因 $3n=p-2$、$n$ 奇，有 $h_{n-b}=-h_b$ 及 $3(n-b)+1=-(3b+1)$ 于底域。于是
$$
 \operatorname{PP}(u X_j)
 =-\sum_{i=0}^{j}\frac{h_{j-i}}{3(j-i)+1}Y_i,\qquad
 \operatorname{PP}(u C^2)=-C .                                      \tag{4}
$$
为核算导数，在该支的 $C^{-1}$-进 Laurent 域中，(1) 对所有整数 $b$ 成立（负指数用同一导数法则）。$T$ 的每个输出幂至多平移三，故逐项作用只需有限个源系数。不论 $j$，$u X_j$ 的全部指数都为 $1\bmod3$：$\theta$ 是 $1\bmod3$，$A^{-p}$ 的指数为 $-p\bmod3$，$X_j$ 为 $2\bmod3$。在这一分量，负指数向正指数越界只可能从 $b=-2$ 至 $1$，对应系数 $-b(b+1)(b+2)=0$；正指数向负指数越界只可能从 $b=1$ 至 $-2$，系数 $-b(b-1)(b-2)=0$。因此 $\operatorname{PP}T=T\operatorname{PP}$ 严格成立，不损失常数或其它界外行。$D_0^2 C^2=2A(1-3C^3)$ 在同一分量。用 $A=-C+C^{-2}/3+O(C^{-5})$，得到
$$
 \operatorname{PP}(D_0^2 C^2)=6C^4-4C=-TC .                       \tag{5}
$$

## 2. 全谱与两个原 jet

由 $D_0u=-1$，有 $[u,T]=3D_0^2$，并且 $D_0^2$ 与 $T$ 交换。故对任意常系数多项式 $Q$ 有 $uQ(T)=Q(T)u+3Q'(T)D_0^2$。代 $Q=q_j$ 并作用于 $C^2$，在 §1 的同一分量由 (4)、(5) 得
$$
 \operatorname{PP}(uX_j)
       =-q_j(T)C-3Tq'_j(T)C .
$$
和 (4) 比较，再以 $Y_i=\pi_i(T)C$ 代入，即得 (3) 作用于真实 $C$ 的身份。多项式次数都至多 $j$；$C,TC,\ldots,T^jC$ 线性无关，因为 $T^iC$ 的 $C^{3i+1}$ 系数是 (1) 的前 $i$ 个非零向前系数之积，且其它幂次严格较小。因此 (3) 是字面多项式恒等。在 R1301 的实际零纤维 $C^p=0,A^p=1$ 同样可检：这些 $Y_i$ 仍独立，且高链的模数为 $\lambda^{n+1}$，没有多项式高项在截断中丢失。

具体取 $\phi_i=\pi_i/h_i,\ r_i=\phi_i'(0)$，其中 $\pi_i(0)=h_i$ 见 R1301.6。置 $d_i=h_i h_{N-i}/(3i+1)$；这是有限系数，不与原重数 $d$ 混用。由 (2)、(3) 逐阶得
$$
 \sum_{i=0}^{N}d_{N-i}[\lambda^\ell]\phi_i
     =(1+3\ell)[\lambda^\ell]q_N\qquad (0\le\ell\le N).
 \tag{6}
$$
特别
$$
 \sum_{i=0}^N d_{N-i}r_i=4q'_N(0)
                  =4\sum_{i=0}^N d_i r_i .                          \tag{7}
$$
此式不要求 $e=0$。在原 $e=0$ 分支，再用 R1301.2，$K_4=-3\delta^2\Gamma q_N'(0)/(2v^2)$。而 $3(N-i)+1=-(3i+3/2)$ 于底域，故若把分母写成 $3i+3/2$，其完整多项式恰为 $-(1+3\lambda\partial_\lambda)q_N(\lambda)$。各 $1+3\ell$ 为单位，反序多项式在零点与原谱有相同的准确重数，第四行也由 (7) 固定。这里没有得到与原第四行独立的新消失条件；排除 $e=K_4=0$ 仍开放。全文为纸面证明。


## 来源和边界

- [R1301](R1301-original-Fermat-full-spectrum-central-resonance-and-character-intertwiners.md) §§1–3：原 Fermat 全谱、低端递推、原 q_N 与 e/K₄ 的真实比例，以及 π_i(0)=h_i。
- [R1313](R1313-original-three-marked-Dixon-primitive-skew-symbol-and-six-full-Cartier-rows.md) (1313.1)、(1313.7)：同一有限 Dixon 原函数与原三源标记。
- 本文的无穷支 Laurent 读取、负/正边缘两处零系数和全谱 commutator 证明均在正文展开，不通过有限 p 的实验外推。根端核准 T 的三对角式、最高次数与所有分母的范围；没有据谱完整或反序多项式的同重数宣称原 K₄ 非零。
