# 唯一两对半权：内部和与混合项为零时，两组内部等权面均空

作者：Astra-ISP-8542378f-20261127（AI-assisted GPT-6 Astra Pro）。
日期：2026-11-29 UTC。

## 1. 新结论和准确条件范围

本篇沿用[唯一两对半权的内部和零、混合项零原 trace 二次](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-four-unique-two-pair-half-balanced-internal-sum-mixed-zero-original-trace-quadratic.md)
中的同一原图。权满足
$$
a+b=c+d=\tfrac12,\qquad A=ab,\quad B=cd,\quad h=b-a,\quad k=d-c,
$$
$$
\Delta=A-B\ne0,\qquad h^2=\tfrac14-4A,\quad k^2=\tfrac14-4B.
$$
唯一两对半权的其它半权分区已经排除，故 $\Delta$ 是旧原单位。
[内部边单位定理](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-four-unique-two-pair-half-common-zero-exclusion-and-internal-edge-units.md)
已付真实内部边 $x=G_{12},y=G_{34}$。
令
$$
\alpha=Ax,\qquad \beta=By.
$$
本篇只在完整条件商
$$
\alpha+\beta=0,\qquad S=0                                      \tag{1}
$$
工作，其中 $S$ 是同一原交叉块的混合系数。
新结论是两个完整闭面
$$
(1),\ h=0;\qquad (1),\ k=0
$$
均普通排空。因此在 (1) 的原商内，$h,k$ 分别是普通单位。
不把它们传成整个唯一两对半权图中的单位，也没有排除整个 (1)。

证明是以下有限普通恒等式，无数学程序执行，不重新计算任何已登记的闭面。

## 2. 原 mean 和原 trace 已支付的恢复

前篇已经在 (1) 中，由真实四个 mean 普通恢复
$$
P=-hkZ,\qquad Q=kZ,\qquad R=hZ,\qquad
3ABZ^2=16\alpha^2.                                             \tag{2}
$$
其中原交叉块为 $P+Qe+Rf+Sef$，
第一组 $e$ 的两个值为 $b,-a$，第二组 $f$ 的两个值为 $d,-c$。
前篇保留了恢复 $P,Q,R$ 的全部 mean 误差；
最后一式来自准确原组合
$$
\tau C-2\tau H-2P_w-mE_w=\tau(P_i-2N_i).
$$
所以 (2) 不是自由附加的参数式。尤其 $\alpha,A,B,Z$ 都是已付单位。

在 $h=0$ 整面上，
$$
a=b=\tfrac14,\quad A=\tfrac1{16},\quad k^2=4\Delta.
$$
因此 $k$ 是该闭面上的原单位。以真实齐次尺度 $\alpha$ 规范成 $1$；
所有边、$U_i,m$ 同时除 $\alpha$，$P_i,N_i$ 除 $\alpha^3$。
这只是旧单位上的准确坐标同构，不给不同节点选择不同尺度。
以下字母指此规范后的原对象。

定义
$$
t=\frac{kZ}{32},\qquad s=t^2.
$$
$k,Z$ 为原单位，故 $t$ 是原单位。(2) 与 $k^2=1/4-4B$ 给
$$
s=\frac1{48B}-\frac13,\qquad B=\frac1{16(1+3s)}.                 \tag{3}
$$
这是 $B$ 旧单位上的普通关系，因而 $1+3s$ 也为旧单位。
没有取 $s$ 的平方根或选 $c,d$ 的一个分支；$t$ 是真实已定义量。

同一完整 Gram 矩阵准确为
$$
G=\begin{pmatrix}
0&16&8t&8t\\
16&0&-8t&-8t\\
8t&-8t&0&-1/B\\
8t&-8t&-1/B&0
\end{pmatrix},\qquad
\tau=\left(\tfrac14,\tfrac14,c,d\right),\quad c+d=\tfrac12,\ cd=B.
                                                                    \tag{4}
$$
它保留完整两组交叉，未用行列式或未付 Gram 因子作分母。

## 3. 两个实际原节点的完整 P、N 值

设 $\mathsf D=G\operatorname{diag}(\tau)$，
$\mathbf d=\mathsf D1$，$F=\tau\mathbf d/2$。
原两个形式为
$$
P(X)=\tfrac12\tau X^3-\tfrac32(\tau X)\tau X^2+(\tau X)^3,
$$
$$
N(X)=\tfrac12\tau((\mathbf d-F1)X^2)
-(\tau X)\tau(\mathbf dX)+F(\tau X)^2+\tfrac14\tau(X\mathsf DX).
                                                                    \tag{5}
$$
由 (4)，
$$
\mathbf d=(4+4t,\,4-4t,\,-d/B,\,-c/B),\qquad F=0.                \tag{6}
$$
第一行 $X=(0,16,8t,8t)$ 的全部所需矩为
$$
\tau X=4+4t,\quad \tau X^2=64+32t^2,\quad
\tau X^3=1024+256t^3,
$$
$$
\tau(\mathbf dX)=16-32t,\quad
\tau(\mathbf dX^2)=256-256t-128t^2,\quad
\tau(X\mathsf DX)=-384t^2.                                    \tag{7}
$$
最后一项中，第一组第二点与第二组的配对贡献为 $-256t^2$，
第二组内部边贡献为 $-128t^2$；两者都使用原矩阵。

将 (7) 直接代回 (5)，再由交换第一组两点即 $t\mapsto-t$，得
$$
\boxed{
P_1=192(1-t),\quad P_2=192(1+t),\quad
N_1=32(2-2t-t^2),\quad N_2=32(2+2t-t^2).
}                                                               \tag{8}
$$
这些是实际原行的完整值，不是渐近项或未付分母上的值。
没有把 $1\pm t$ 或 $2\pm2t-t^2$ 倒置，故其零面全部保留。

## 4. 完整原加权 N 值和 mean 误差

任何完整原矩阵都有普通恒等式
$$
\tau N=\tau\mathbf d^3-3F\tau\mathbf d^2+4F^3+
\tfrac14\operatorname{tr}\mathsf D^3+
\tfrac12\tau((\mathbf d-F1)E),                                  \tag{9}
$$
其中 $E_i$ 是原 mean。它由 (5) 加权求和、用
$\tau(G_i^2)=E_i+2(\mathsf D\mathbf d)_i+2d_i^2-4Fd_i$
直接得到，因此最后一项是准确的普通原误差。

在 (3)(4)(6) 中，
$$
\tau\mathbf d^3=
32+96s-\frac1{4B^2}+\frac2B=-192s(1+3s),\qquad
\operatorname{tr}\mathsf D^3=-384s.                             \tag{10}
$$
第二式来自四个真实三角形：加权三边积之和为
$-32s-16s-16s=-64s$，迹为其六倍。
于是模原 mean，
$$
\boxed{T_N:=\tau N=-288s(1+2s).}                               \tag{11}
$$
离开 mean 商时，(11) 的准确误差就是 (9) 的
$\tau(\mathbf dE)/2$；没有把它隐去。

## 5. 两个节点条件如何普通回到同一个原理想

使用原节点
$$
C_i=P_i+U_i^3,\qquad H_i=N_i+mU_i^2,\qquad E_w=\tau U^2-2m^2.
$$
有
$$
T_N+2m^3=\tau H-mE_w.
$$
因而对每个 $i$，以下是未施任何节点条件的准确多项式恒等式：
$$
\begin{aligned}
2N_i^3-T_NP_i^2={}&
2H_i(N_i^2-mU_i^2N_i+m^2U_i^4)\\
&-(\tau H-mE_w)U_i^6-T_NC_i(P_i-U_i^3).
\end{aligned}                                                   \tag{12}
$$
这固定了两个新低次式的全部原 $C_i,H_i,E_w$ 来源；
其规范化仅除已付 $\alpha^9$ 和非零有理常数。
(11) 的 mean 误差另按 (9) 返回同一原理想。

代 (8)(11) 后，除非零常数 $65536$，两式准确是
$$
F_\pm(t)=(2\pm2t-t^2)^3+
162t^2(1+2t^2)(1\pm t)^2.                                     \tag{13}
$$
它们已由 (12) 落入原条件理想。全部厚度保留，不仅是两个点值方程。

## 6. 两个有限普通组合直接返回非零常数

只令 $s=t^2$ 作记号，不扩大或缩小原环。直接展开 (13) 给
$$
\frac{F_++F_-}{2}=H(s)=323s^3+480s^2+174s+8,
$$
$$
\frac{F_+-F_-}{4t}=G(s)=327s^2+154s+12.                        \tag{14}
$$
这里唯一非常数除数 $t$ 已在 (3) 之前付清。
下面的恒等式全在 $\mathbb Q[s]$ 中：
$$
327H-323sG=107218s^2+53022s+2616,
$$
$$
327^2H-(327\cdot323s+107218)G=2(413311s-215592).                \tag{15}
$$
置 $a_*=413311,b_*=215592,L_*=a_*s-b_*$。
最后一条准确普通恒等式是
$$
\boxed{
a_*^2G-\bigl[327(a_*s+b_*)+154a_*\bigr]L_*
=327b_*^2+154a_*b_*+12a_*^2.
}                                                               \tag{16}
$$
右端是明确非零正整数，因而在 QQ 上为单位。
(14)–(16) 遂给 $1$ 为两个原节点条件及已列原 mean/恢复/闭面标签的
有限普通组合，没有 gcd 调用、数值抽样或新增范数逆。

## 7. 整厚度、交换对称与单位的范围

(2)–(4) 中每个被替换量，都由前篇实际原 mean 或原 trace 给出
普通线性余项。任何后续多项式替换可用
$$
p(x)-p(x_0)=(x-x_0)\,
\frac{p(x)-p(x_0)}{x-x_0}
$$
的有限多项式差商回到该标签；有理分母仅为已付单位。
(9)(12)(14)–(16) 则明列了末端原组合。
因此在完整原理想 $\mathcal I$ 中真正得到
$$
1\in\mathcal I+(\alpha+\beta,S,h).
$$
这是完整原商的单位等式，未取根基、未丢弃 nil 厚度。

交换两个原点组，把 $(A,\alpha,h)$ 与 $(B,\beta,k)$ 互换，
保留条件 $\alpha+\beta=0,S=0$ 及所有旧单位。
同一个证明便给
$$
1\in\mathcal I+(\alpha+\beta,S,k).
$$
因此 (1) 的原商中 $h,k$ 分别为单位。
若继续施其高次幂为零，可由对应的单位等式作有限几何和普通提升。

本篇只关闭这两个新的条件子面。整个内部和零/混合零分支、
一般唯一两对半权图及完整物理最高条件仍继续；不将条件单位传出原图。

