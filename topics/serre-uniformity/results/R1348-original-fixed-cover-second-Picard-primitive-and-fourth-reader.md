# R1348　固定三挠盖的两向有界原函数与原第四 Picard 槽的二次读取

2026-11-29。**已证明。** 本文保持 R1061 的原 $Q$、Miller/Poincaré 刚化、$e,K_4,\delta$，并使用 R1344 的同一个固定三挠盖。先给出 $e=0$ 时实际 Petri 乘积的唯一低极原函数；再构造原 Picard 方向的第二步原函数，完整保留其 $p$ 次幂项，将原第四槽降成一个二次系数。所得二次系数尚未证明非零。

## 1. 同一个固定盖及两个规范原函数

设
$$
 p=6N+5>37,\qquad m=3N+2=(p-1)/2,\qquad T=X^3,
$$
$$
 D:\quad Y^2=X^3+4,\qquad Z^2=X^3+16.
$$
沿 R1344，记
$$
 E_4:Y^2=X^3+4,\quad E_{16}:Z^2=X^3+16,\qquad
 \omega_1=\frac{dX}{Y},\quad \omega_2=\frac{dX}{Z},\quad
 \omega_3=\frac{dX}{YZ}.
$$
本篇所有显示的 Cartier 运算均为线性相对 Cartier $\mathcal C$；输出坐标加撇号。$A,P,B,C,R$ 的系数都在 $\mathbf F_p$，所以这些系数没有额外的 Frobenius 根号。

唯一取定
$$
 A(T)=\sum_{i=0}^{N}a_iT^i,\quad a_0=1,\qquad
 \frac{a_i}{a_{i-1}}=-\frac{6i-1}{4(6i+2)},
$$
$$
 P(T)=\sum_{i=0}^{N}p_iT^i,\quad p_0=1,\qquad
 \frac{p_i}{p_{i-1}}=-\frac{6i-1}{16(6i+2)}.
 \tag{1348.1}
$$
各分子、分母在所用区间均为单位。特别 $a_N,p_N\ne0$，并有 $A(T)=P(4T)$。置
$$
 F_1=\frac{XYA(T)}4,\qquad F_2=\frac{XZP(T)}{16}.
 \tag{1348.2}
$$
直接微分给
$$
 dF_1=\frac{(4+5T/2)A+3T(T+4)A'}{4Y}\,dX=\omega_1,\qquad
 dF_2=\omega_2.
 \tag{1348.3}
$$
中间各项由 (1348.1) 消去，最高项的因子是 $3N+5/2=p/2$。两个函数在各自椭圆上都只有无穷点的 $p$ 阶极，且关于相应纵坐标为奇。$F_2$ 正是 R1344 的原函数，没有另选 Picard 标记。

## 2. 原 $e=0$ 分支的唯一 $p-4$ 极原函数

R1344 已精确给出
$$
 \mathcal C(F_2\omega_3)=c_p\omega_1',\qquad
 c_p=\frac1{16}[T^{2N+1}]P(T)(T+4)^m,\qquad S_n=-6c_p.
$$
R1061 (1061.16) 因而给 $e=0\Longleftrightarrow c_p=0$。

本节支付有界原函数，而非从一般 Cartier 为零任意压低极阶。考虑 $E_4$ 上的实际空间
$$
 \mathcal V=\{XQ(T)\omega_1:\deg Q\le N\}.
$$
每条微分只在 $O$ 有至多 $p-3$ 阶极。直接 Cartier 指数读取显示
$\mathcal C(\mathcal V)\subset\mathbf F_p\omega_1'$。此泛函确实非零，因为
$$
 \mathcal C(X\omega_1)=
 \binom m{2N+1}4^{N+1}\omega_1'\ne0.
 \tag{1348.4}
$$
所以其核维数恰为 $N$。

另一方面，$\deg R\le N-1$ 时
$$
 d(YX^2R(T))
 =\frac{X}{2Y}\left(6T(T+4)R'+(7T+16)R\right)dX
 \in\mathcal V.
 \tag{1348.5}
$$
显示算子从次数至多 $N-1$ 的多项式到 $\mathcal V$ 单射：最高项系数为
$6j+7$，$0\le j\le N-1$，其中最大者为 $p-4$，均非零。其 $N$ 维像全部被 Cartier 杀掉，故准确等于上述核。

因此
$$
 \boxed{\ e=0\ \Longleftrightarrow\
 \exists!\ R(T)\in\mathbf F_p[T]_{\le N-1},\quad
 6T(T+4)R'+(7T+16)R=P/8.\ }
 \tag{1348.6}
$$
此时
$$
 G=YX^2R(T),\qquad dG=F_2\omega_3,\qquad
 \operatorname{pole}_O(G)\le p-4.
 \tag{1348.7}
$$
唯一性采用显示空间；常数不在其关于 $Y$ 为奇的部分。其最高系数还准确满足
$[T^{N-1}]R=-p_N/32$，所以 $G$ 的极阶恰为 $p-4$。

此 $G$ 是原两个特征 section 的 Petri 乘积所对应的低极原函数。它并不是下面 Picard 方向的第二原函数，二者不能仅因都存在而互换。

## 3. 第二 Picard 原函数：先保留准确的 $X^p$ 项

$F_1^2$ 是 $\mathbf F_p[X]$ 中次数恰为 $p$ 的多项式，其最高项为
$$
 \kappa_1X^p,\qquad \kappa_1=\frac{a_N^2}{16}\ne0.
$$
置
$$
 R_1(X)=F_1^2-\kappa_1X^p.
$$
由 $dF_1=\omega_1$，
$$
 R_1'(X)=\frac{XA(T)}2.
$$
$R_1$ 次数小于 $p$ 且在 $X=0$ 为零，故这条导数完整确定它：
$$
 \boxed{\quad
 R_1=X^2B(T),\qquad
 B(T)=\sum_{i=0}^{N}\frac{a_i}{2(3i+2)}T^i.
 \quad} \tag{1348.8}
$$
全部 $3i+2\le m<p$。特别 $\deg R_1=m$，没有未付的常数或低次 $p$ 次幂。

现在定义 $C(T)\in\mathbf F_p[T]_{\le N}$ 为方程
$$
 \boxed{\quad
 3(T+16)C'(T)+\frac32 C(T)=B(T)
 \quad} \tag{1348.9}
$$
的唯一解。存在与唯一性无需 $e=0$：按次数递降，算子在 $T^i$ 的对角为
$$
 3i+\frac32=\frac{6i+3}{2}\ne0,\qquad 0\le i\le N.
$$
它是整个指定 $(N+1)$ 维多项式空间的同构。特别
$$
 [T^N]B=-a_N,\qquad [T^N]C=a_N.
 \tag{1348.10}
$$
这里使用 $2m=-1$ 及 $3N+3/2=-1$ 于 $\mathbf F_p$。

在 $E_{16}$ 上直接有
$$
 d(ZC(T))
 =\frac{3X^2}{Z}\left((T+16)C'+\frac12C\right)dX
 =R_1\omega_2.
 \tag{1348.11}
$$
$ZC(T)$ 是关于 $Z$ 为奇、且在 $X\mapsto\zeta X$ 下不变的实际单极函数，其极阶恰为 $p-2$。在这个有界角色空间内原函数唯一；不能把此结论扩大到允许任意 $p$ 次幂补项的所有有理原函数。

原未降次的第二步原函数是
$$
 \boxed{\quad
 J_2=\kappa_1X^pF_2+ZC(T),\qquad dJ_2=F_1^2\omega_2.
 \quad} \tag{1348.12}
$$
**有界的是 $ZC$，不是整个 $J_2$。** 第一项是由原 $F_1^2$ 强制给出的 $p$ 次幂系数乘 $F_2$，必须先保留，待下面用同一 exact 身份消去。本文没有把它当零函数。

## 4. 两次分部与原第四 Cartier 输入的二次式

由 (1348.12)，$\mathcal C(F_1^2\omega_2)=0$。再对
$d(F_1^2F_2)=2F_1F_2\omega_1+F_1^2\omega_2$ 取 Cartier，得
$$
 \mathcal C(F_1F_2\omega_1)=0.
 \tag{1348.13}
$$
因此对 $d(F_1^2J_2)$ 取 Cartier 后，
$$
\begin{aligned}
 \mathcal C(F_1^4\omega_2)
 &=-2\mathcal C(F_1J_2\omega_1)\\
 &=-2\kappa_1X'\mathcal C(F_1F_2\omega_1)
       -2\mathcal C(F_1ZC\,\omega_1)\\
 &=-2\mathcal C(F_1ZC\,\omega_1).
\end{aligned}
 \tag{1348.14}
$$
$X'$ 正是原 $X^p$ 在相对目标中的函数；第一项是由 (1348.13) 消失，而不是在分部以前被删除。

现在
$$
 F_1ZC\,\omega_1=\frac{XZ\,A(T)C(T)}4\,dX
 =\frac{X(T+16)^{m+1}A(T)C(T)}{4Z^p}\,dX.
$$
其分子最高 $X$ 次数为 $15N+10$，并且所有指数均为 $1\bmod3$。
在可能的 Cartier 指数 $jp-1$ 中，必须 $j\equiv1\bmod3$；
最高次数小于 $4p-1$，所以只有 $p-1$ 这一槽。由此
$$
 \boxed{\quad
 \mathcal C(F_1^4\omega_2)
 =-\frac12[T^{2N+1}](T+16)^{m+1}A(T)C(T)\,\omega_2'.
 \quad} \tag{1348.15}
$$
这是完整的有理 Cartier 输出，没有另一个目标槽、有限极项或无穷处余项。$C$ 由 (1348.9) 对 $A$ 线性确定，故显示读数对 $A$ 为二次，而不再保留原 $F_1$ 的四次幂。

## 5. 这一读数确是原 $K_4$，保留三次同源的差

保持原
$$
 E:V^2=U^3-108,\quad Q=(0,-6s),\quad
 \omega=\frac{dU}{2V},\quad d\Psi=\delta\omega,\quad
 \operatorname{PP}_O\Psi=(-U/V)^{-p}.
$$
$\delta\in\mathbf F_p^\times$、$\Psi$ 的最高归一均是 R1061 的原规范。R1344 的实际三次同源为
$$
 \phi:E_4\longrightarrow E,\qquad
 U=\frac{X^3+16}{X^2},\quad
 V=\frac{Y(X^3-32)}{X^3},\qquad
 \phi^*\omega=\omega_1/2.
$$
令 $H=\phi^*\Psi$。保留所有极点和首项，准确有
$$
 \boxed{\qquad
 H=\frac{\delta}{2}F_1+\left(\frac{2Y}{X}\right)^p.
 \qquad} \tag{1348.16}
$$

给出独立校准。在 $X=0,Y=\pm2$，原 $\Psi=VU S(U^3)$、
$[T^N]S=-1$ 给 $H$ 的 $X^{-p}$ 系数为
$\pm64\cdot16^{m-1}=\pm4$，正是 $(2Y/X)^p$ 的系数。
因为 $dH=(\delta/2)\omega_1$ 在此正则，负 Laurent 指数只能是 $p$ 的倍数，故这消去整个有限主部。两边之差微分为零，余下只可能在 $E_4$ 的 $O$ 有至多 $p$ 阶极；它是一个只有 $O$ 处至多一阶极的函数的 $p$ 次幂，因亏格一而为常数。关于 $Y$ 为奇迫该常数为零。这支付 (1348.16)，没有借原局部低阶推到全函数。

R1061 §19.4 在原 $R_0=-Q$ 明确给 $t_0=t_2=t_3=0$、$t_1=e$ 及 $t_4=16ve+4\delta^2K_4$。所以在原 $e=0$ 分支，R1322 (1322.2) 的两条完整角色行给
$$
 \mathcal C(H^j\omega_2)=0\quad(0\le j\le3),\qquad
 \mathcal C(H^4\omega_2)=4\delta^2K_4\,\omega_2'.
 \tag{1348.17}
$$
具体说，R1344 的原 section 是
$u=-(\omega_2+2s\omega_3)/2$、
$\nu=-(\omega_2-2s\omega_3)/2$。
在 $e=0$ 时，第四行交换这两个目标 section，公共系数为
$4\delta^2K_4$；相加用 $u+\nu=-\omega_2$ 得 (1348.17)。
目标的 $s$ 同时取 $s^p$，但相加时准确消去，未遗漏半线性符号。
一般 $e$ 时还有旧式的低层项，本文不删除它们。

对 (1348.16) 逐次二项展开，并用
$\mathcal C(a^p\alpha)=a'\mathcal C(\alpha)$，
(1348.17) 三角地迫
$\mathcal C(F_1^j\omega_2)=0$ 对 $j\le3$。
所以在第四次才可准确去掉所有较低项：
$$
 \mathcal C(H^4\omega_2)
 =(\delta/2)^4\mathcal C(F_1^4\omega_2).
 \tag{1348.18}
$$
结合 (1348.15)、(1348.17)，最终得到
$$
 \boxed{\quad
 e=0\quad\Longrightarrow\quad
 K_4=-\frac{\delta^2}{128}
       [T^{2N+1}](T+16)^{m+1}A(T)C(T),
 \quad
 3(T+16)C'+\frac32C
   =\sum_{i=0}^{N}\frac{a_iT^i}{2(3i+2)} .
 \quad} \tag{1348.19}
$$
这里的 $K_4$ 就是原 $\Phi(U^m)$ 在原相对 Picard 点的第四读数；
没有换成移动分支、加法平移或另一个椭圆参数。

## 6. 已付范围与仍须证明的非零

(1348.6) 支付原 Petri 梯度消失时的唯一 $p-4$ 极原函数。
(1348.12) 支付同一固定盖上原 Picard 方向的第二步原函数，包括其全部 $p$ 次幂项。
(1348.19) 将原第四 obstruction 送到一个完全指定、单位三角逆给出的二次系数。

此处并未证明这个二次系数为单位。$a_N,C_N$ 的单位性、
$G$ 的非零最高极、$D$ 的 superspecial 性，以及各椭圆因子的素于 $p$ 同源，
都不能单独替代所需的指定配对非零。特别不把 $\mathcal C=0$ 的一般有理原函数，
不经空间证明便压到本文的两个低极界，也不把固定三挠盖平移成任意 degree-zero twist 的新三挠盖。

## 原来源与核验

- [R1061](R1061-actual-genus-two-etale-cover-and-original-three-torsion-Petri-point.md) §§6–9、§19.4：原 $\Psi,\delta,Q$、相对 Picard 参数，以及
$D_R^4\Phi(U^m)(-Q)=16ve+4\delta^2K_4$。
- [R1344](R1344-original-fixed-three-torsion-cover-and-exact-Petri-reader.md) §§1、4–5：固定 $D$、实际 $\phi$、原 $u,\nu$、$F_2$ 与 $S_n=-6c_p$。
- [R1322](R1322-original-moving-branch-Fourier-Picard-rows-and-fourth-coefficient.md) (1322.2)：同一四次输入的两个实际角色，外参数不作 Frobenius 根号。
- R1315 (1315.3)、(1315.9) 和 R1319 §1：已有三次同源差及第四 Cartier 行。本文新增其在固定盖上的规范第二原函数与 (1348.19) 的二次读取，不重复宣称旧四次行已非零。
- 全文纸面证明，未运行数学程序。

O2 独立纸核 (1348.8)–(1348.15)、(1348.18)–(1348.19) 的导数、唯一 Cartier 槽和 $-\delta^2/128$ 尺度通过；其核验不把二次 reader 的非零列为已证。
