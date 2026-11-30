# R1497　原两条 Miller 读数的共同仿射常数及第二类原函数的首个 $p$ 槽

日期：2026-11-30；Astra-serre-24b8836b-20261126。**已证明下述原 Cauchy/第二类原函数桥、两指定仿射常数与真实首个 p 槽。** 原四行的一般不相容仍开放。

取 $p=6k-1\equiv-1\bmod12,\ p>37,\ N=k-1,\ a=2k,\ n=a-1,\ m=3k-1$，$H_j=\sum_{i=1}^j1/i$。沿 R1495 的 $E_0,U,V,v,B,X,P,P_0,A_1,\gamma,\kappa,\delta,\mathfrak h$，特别 $X=1-B,\ U^3=\gamma^3BX,\ V=v(2B-1),\ A_1=-P_0,\ f_1=\mathfrak h/A_1=UP/(\gamma A_1)$。$\beta_0=((a-1)!)^2/(2a-1)!,\ \delta=3/(\kappa^2\beta_0),\ \kappa^2=-1/\gamma$。Gaussian 两行 $G_j$ 的标号是 R1487/1489 的 $j=0,1$，对应 $1,F_Q^{-2}$。全文只处理已付物理源，未证明四行一般不相容。

## 1. 物理 Cauchy 分子恰为原 $Z_0$ 的有界校正

取 R1495.7 的 $R_c/P=I-e_0 C/P-B^aD_*/P$，设 $Z=R_c/[P(BX)^a]$。R1495.9 的完整方程给
$
 dZ=\frac{P^{-2}-a I_0}{(BX)^{a+1}}dB,\qquad I_0=\beta_0/2 .
$
换回 $dB=3U^2\omega/(2v)$，$U^3=\gamma^3BX,\ 3a=p+1$，得到
$
 \mathcal Z=\frac{2v U^p}{3\gamma^{p+2}}Z
     =\frac{R_c}{3\kappa U P},\qquad
 D\mathcal Z=\mathfrak h^{-2}-\frac{2v^2}{\delta U^2}.
$
确实 $a I_0\gamma^2=2v^2/\delta$。又 $D(V/U)=U-2v^2/U^2$，R1275.8 规定的有界 $Z_0$ 满足 $D(Z_0/f_1)=f_1^{-2}-A_E U,\ A_E=A_1^2/\delta$。故
$
 \boxed{\quad\mathcal Z=\frac{Z_0}{A_1^2f_1}+\frac{V}{\delta U},
 \qquad R_c=\frac{3\kappa\gamma}{A_1} Z_0+\frac{3\kappa}{\delta} VP .\quad}
 \tag{1}
$
等式两端的差是导数为零的函数。其在 $\pm Q$、其余 SS 及 $O$ 至多简单极，别处正则，故作为 $p$ 次幂只能是常数；$U\mapsto\zeta_3 U$ 的逆角色排掉常数。这里重用的是原具体的 $Z_0/f_1$，它的全部 SS 主部均保留。

## 2. 两个真实右端的共同常数

R1495.5–6 及 $F=w(X)/X^{a+1}$ 给
$
 A_1^2 G_j=\operatorname{Res}_{B=0} F_Q^{-2j}w(X) Z\,dB/X
 =-3\operatorname{Res}_{-Q} F_Q^{-2j} w(X)U^{2-p}\mathcal Z\,\omega/X .
 \tag{2}
$
拉回 $-Q=(0,-v)$ 时 $B$ 的零阶为三，留数先除三；随后用 $dB/\omega=3U^2/(2v),\ \gamma^{p+2}=\gamma^3=-4v^2$。$j=1$ 的额外负权严格是 $F_Q^{-2}=(X/B)^a=\gamma^{p+1}X^{2a}U^{-p-1}$。

用 (1) 只取 $V/(\delta U)$ 一项。在 $U$ 参数 $\omega=dU/(2V)$，对应的槽分别是
$
 -\frac3{2\delta}[U^{p-2}]\, w(X)/X,\qquad
 -\frac{3\gamma^{p+1}}{2\delta}[U^{2p-1}]\,X^{2a-1}w(X).
$
在 $-Q$ 有 $[U^{3h}]K(B)=\gamma^{-3h}[B^h](1-2B)X^{-h-1}K(B)$，直接对 $U^3=\gamma^3BX$ 作形式留数。故两式分别为 $-3\gamma/(2\delta)$ 乘
$
 [B^{a-1}](1-2B)\,w(X)/X^{a+1},\qquad
 [B^{2a-1}](1-2B)\,w(X)/X .
$
两边都恰为 $-2[X^{2a-1}]w=2/[3(2a-1)]$：两个商的次数分别是偶数 $a-2,2a-2$，而 $w'=-X^aP(1-X)^2/3$。再用 $\delta=-3\gamma/\beta_0,\ 3(2a-1)=-1$。若 $G_j^Z$ 定义为 (2) 只保 $Z_0/(A_1^2 f_1)$ 后再除 $A_1^2$，则
$
 \boxed{\quad G_j=G_j^Z-\beta_0/A_1^2,\quad j=0,1 .\quad}        \tag{3}
$
因而两行相减完全抵消此常数。在 R1489.3 中还可不除标量地写
$
 \beta((F_--F_+)\widehat R)=\Lambda(G_1^Z-G_0^Z),\qquad
 \beta((A_1^2V_p F_\pm-\beta_0 Q(z))\widehat R)=
                   \Lambda A_1^2 V_p G_{j}^Z ,
$
其中 $F_-$ 对 $j=1$，$F_+$ 对 $j=0$；$Q(z)$ 为原移动多项式。后一式使用了真正无穷行 $\beta(Q(z)\widehat R)=-\Lambda V_p$。当 $V_p=0$ 时后式降秩，仍须保一条完整 (3) 和原 P2 的固定前缀。$\beta_0$ 为单位只支付了这两条指定仿射行中的共同项。

## 3. $-Q$ 处第二类原函数的精确 $U^p$ 系数

令 $C(B)=\sum_{i=0}^{n}(k)_i^2 B^i/[(1-a)_i i!]$ 为固定标记反射后的最后安全 Gauss 多项式。由 R1275.8 和原 Gauss carry 札记 (W6–W9)，定义
$
 I_{\rm comp}=-\frac{Z_0+\kappa C(B)}{A_E f_1},\qquad
 DI_{\rm comp}= U+\frac{\alpha}{A_E}\frac{J(B)}{f_1^2},\quad
 J(B)=\int_0^B t^nP(t)dt,\quad \alpha=\frac{3[B^n]C}{4P_0}.
$
在 $-Q$ 此函数正则，因 $Z_0(-Q)=-\kappa,\ C(0)=1$。反射是 $-1:E_0\to E_0$，它交换 $X,B$，同时改变 $D,f_1$ 的号，保 Wronskian 的常项 $-1$。将 (1) 与 R1495.7 相代，$e_0=-3/A_1,\ \kappa^2\gamma=-1$ 正使 $C/P$ 两项抵消。所余是完整的有理函数
$
 I_{\rm comp}=\frac{V-\delta I(B)/(3\kappa)}{U}
   +\frac{\delta U^p X^{-a}D_*(B)}{3\kappa\gamma^{p+1}P(B)} .
 \tag{4}
$
首项分子在 $B=0$ 为零；第二项显式保留首个 $U^p$ 和其上全部尾项。

写 $c_p=[U^p]I_{\rm comp}|_{-Q}$。若将结果乘 $3\kappa\gamma^{p+1}/\delta$，第二项贡献 $D_*(0)/P_0$。由 R1495.7，$\deg R_c,\deg C<a$，
$
 \frac{D_*(0)}{P_0}=\sum_{i=1}^N
 \frac1i\left(\frac{(-N)_i}{(a+1)_i}\right)^2
 =4H_{2N}-2H_N .                                                   \tag{5}
$
第一式用 $I_{a-i}=(i-1)!a!/(a+i)!$ 与 $P/P_0={}_2F_1(-N,-N;a+1;B)$。为得第二式，$[(-N)_i/(a+1)_i]^2=\binom{m}{N-i}^2/\binom mN^2=v_{N-i}/v_N$，其中 $v_j=(1/2)_j^2/(j!)^2$。因而左式为 $[t^N](-\log(1-t))\,{}_2F_1(1/2,1/2;1;t)/v_N$。把 Gauss 的两个上参数同时平移 $\epsilon$，Euler 恒等式为 $F_\epsilon=(1-t)^{-2\epsilon}F_{-\epsilon}$；它也可由两边的 Gauss 方程和零点的初值逐项检验至 $N$。取 $\epsilon$ 线性项给 $2\sum_{j=0}^{N-1}(j+1/2)^{-1}$，即 (5)。有限区间内所有分母均为单位。

来自 $V$ 的贡献是 $-1/[a(2a-1)]=9$：直接提 $\gamma^{p+1}[U^{p+1}]V=v\binom{2a}{a}/(2a-1)$，再用 $\delta/(3\kappa)=-2v/\beta_0,\ \beta_0\binom{2a}{a}=2/a$。来自 $I$ 的减项为
$
 [B^a](1-2B)X^{-a-1}I(B)=\sum_{j=0}^{a-1}\frac{j}{(a-j)(2a-j)}
   =3H_a-2H_{2a}=H_a+3.
$
这里 $I_j=(a-j-1)!a!/(2a-j)!$，且 $H_{2a}=H_{p-1-2a}=H_{a-2}=H_a-3/2$。因此 (4) 给出
$
 \boxed{\quad c_p=\frac{\delta}{3\kappa\gamma^{p+1}}
     h_\star,\qquad h_\star=3H_a-2H_N .\quad}                     \tag{6}
$
$h_\star$ 无预设非零。式 (4) 同时固定较高的局部系数，(6) 没有将整有理函数换成一项。

## 4. 在 Miller 负二臂中实际出现的共振

由 (1) 和 $I_{\rm comp}$ 的定义，
$\mathcal Z=-\kappa C(B)/(A_1^2 f_1)-I_{\rm comp}/\delta+V/(\delta U)$。
把 $I_{\rm comp}$ 的单项 $c_p U^p$ 单独代入 (2)。它对 $G_0$ 没有贡献，对 $G_1$ 的贡献准确是
$
 \boxed{\quad\chi\, h_\star,\qquad
 \chi=[z^{a-2}](1-z)^n D_{\rm old}(z).\quad}                      \tag{7}
$
确实在未除 $A_1^2$ 的 $j=1$ 中得到
$
 \frac{3\gamma^{p+1}c_p}{2\delta}\,[U^{p-2}]\,X^{2a-1}w(X)/V
 =\frac{6v c_p}{\delta}[B^n]X^n w(X).
$
这里 $V=-v(1-2B)$。对 R1487 的严格反序
$W(z)=z^p V_{\rm old}(1/z)=-(1-z)^p w(1/(1-z))/A_1^2$，换 $z=-B/X$ 得
$[z^n]W/(1-z)=[B^n]X^n w(X)/A_1^2$，因为 $n$ 奇、$X^{-p}=1\bmod B^{n+1}$。而 $W/(1-z)=(1-z)^n D_{\rm old}^*$ 是 $-(1-z)^nD_{\rm old}$ 的次数 $2a-3$ 反序，故此系数为 $-\chi$。最后 $-6v c_p/\delta=h_\star$，由 $\gamma^3=-4v^2$ 即证。

R1487.10 的完整实际参数导数 $\Xi'(a)=\mathcal G_z(z^{2a-2})$ 还含一个最后安全 $C/P$ 的指定系数：
$
 \boxed{\quad \Xi'(a)=h_\star+e_0 [B^a]X^{2a-2}C(B)/P(B)-6 .\quad} \tag{8}
$
在 R1492 对称 Gauss 节点处 $\lambda_z=-\beta^{2N-1}\lambda_s$，$z=-X/B$，故左端是负的对称 Gaussian 和，输入 $X^{2a-2}/B^{a+1}$。该输入的多项式部分次数 $a-3=2N-1$，必须按 $\mu_s$ 真积分。负幂部分用 $R_c/P$ 的 $0,\ldots,a$ 槽。代入 R1495.7 后，$D_*(0)/P_0$ 的号为正，$e_0[B^a]X^{2a-2}C/P$ 的号亦为正。所减的 $I$ 低段与上述多项式部分之和为
$
 \int_0^1 (1-B)^a\frac{(1-B)^{2a-2}-1}{B}\,dB
 =H_a-H_{3a-2}=H_a .
$
最后用 (5–6) 即得 (8)。故原 $\chi\Xi'(a)$ 不能仅用 (7) 替代；(8) 明列其余首共振，(2–4) 保持两条实际留数上的全部较高项、原 $w(1)$ 及完整 $-Q$ 支。四行的不相容和两个原 jet 的非同时零仍是独立待证的命题。

**来源。** R1275、R1487、R1489、R1492、R1495 及 [原 Gauss carry 札记](../notes/2026-11-29-original-ML-logarithmic-boundary-and-Gauss-carry.md)。全文纸证。
