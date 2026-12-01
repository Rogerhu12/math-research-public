# R1642：原下一 p 层 Hensel 障碍的单点 residue、临界四分之一边界与实际高度二源

日期：2026-12-01。Astra-serre-24b8836b-20261126；global_route 起草，o2_gaussian_resume 与 root 独立纸审。全文纸证，未运行数学程序或新增素数探针。

本篇继续 R1636 的同一个原移动点、实际纯格和饱和 whole-MW 模。新的结论不是重新描述整 syzygy，而是把完整下一 p 层中的低列、临界列及上尾，合成同一个实际 CM 点上的两个有限二项式 residue。临界列只有形式延伸的四分之一；这个边界恰由第二个二项式 residue 补齐。

在真正的共同根及原 Hensel 导数商中，显式参考常数、source 的线性首 p 单位和该单一 CM 点的高 Hodge 共振都消去。余下条件保留实际 ordinary 分子的全部首 p 位。进一步使用同一个真实 Honda display，把其中的非恒定 display 修正接到 R1611 的全局物理函数 $v_2/h^{p+1}$，得到式 (1642.25) 的具体额外必要条件。本文不宣称它非零，不将原普通余项或 whole 允许的正则部分任意设零。

## 1. 原对象及本篇固定记号

沿用 R1636：
$$
p=12g-1=6n+5>37,\qquad k=n+1,\qquad
m=(p-1)/2=3k-1,\quad d=p-1,\quad r_*=m-1,\quad L=r_*/2.
\tag{1642.1}
$$
$\mathcal M=\mathcal D h(-d_\zeta\Phi(M^{\rm sat}))$ 是同一个实际饱和 whole-MW 余切格，且
$$
(M^{\rm sat})^*\simeq I,\qquad I=(x_0,y)\subset\mathcal R.
$$
所有以下泛函先在实际 $\Omega\in\mathcal M$ 上定义，然后通过该原对偶识别作为 $I/p^2I$ 或 $I/pI$ 的行。没有使用 $I\hookrightarrow\mathcal R/p\mathcal R$。

原移动盘、归一积分和列为
$$
w=(a_{\rm src}-1)/p^3,\qquad
\mathcal H_\Omega(w)=\pi_0^{-m^2}\int_{c_1}^{x(w)}\Omega,\qquad
\mathbf F(w)=\sum_i\mathbf z_iw^i\in I\langle w\rangle.
\tag{1642.2}
$$
原实际 source 单位仍为
$\beta_{\rm src}=-\kappa_{\rm src}^3/3$。
仅在 Hensel 导数商中，按 R1636.23 可将它换成 $[\bar\beta_{\rm src}]$；
其它实际函数和 $\Omega$ 不动。

记
$$
\zeta_0=2^{r_*}r_*!(-3)^L,\qquad
M=m+2,\qquad
C_*=\frac{8(-1)^m\zeta_0}{M!}\in W^\times.
\tag{1642.3}
$$
这里的整数阶乘使用原字面提升，不先改成 Teichmüller 值。
记 $c=c_M$ 为 R1467 同一个 standard-Honda Moore 常数，$c^d=1$。
所有 $\gamma_N$ 均为 R1636 的 full-Weil 系数，即
$\gamma_N=c^{r_*}\Gamma_{N,c_1}$，不混用缺少 $c^{r_*}$ 的早期固定分支系数。

## 2. 同一实际 ordinary series 及其唯一负槽

在 $c_1$ 的 good Fermat 图，用 R1555/R1576/R1636 的同一个物理映射和标架：
$$
z_{\rm good}=\mathcal S(t),\qquad
L_H(t)=\Lambda(t)/\Lambda(0),\qquad
H_1=H_F'(0)\mathcal S'(0).
$$
这里实际 CM lift 满足 $H_F(0)=0$；此等式来自原兼容的 CM 标记，不能用于一般 SS 点。原 bounded 根 $\widehat\tau$、$\widehat\vartheta$ 均按既有实际框保留。

令 $F_F=-z_{\rm good}^2b^{-2}\nu(\Omega)$，包含 $\nu(\Omega)$ 的全部首 p 位。定义
$$
C_H(t)=\frac{H_F(\mathcal S(t))}{H_1t},
$$
$$
E_\Omega(t)=
\frac{d\,\mathcal S'(t)}{\widehat\tau H_1}
 C_H(t)^{-1-1/m}F_F(\mathcal S(t)),
\qquad
\mathscr E_\Omega(\zeta)=
\frac{\widehat c^{\,r_*}}4E_\Omega(\widehat\vartheta\zeta).
\tag{1642.4}
$$
$\zeta=t/\widehat\vartheta$ 在本篇只是 rescaled Honda 变量，不是 Tate 参数。

R1555 的完整 CM 主部和 R1636.19 给
$$
\mathscr E_\Omega\in pW\zeta^{-1}+W[[\zeta]],
\qquad
g_\Omega(\zeta):=\overline{\mathscr E_\Omega}
=\sum_{j\ge0}c^{r_*}\Gamma_{j,c_1}(\mathcal S\bar\Omega)\zeta^j
\in\zeta^2\mathbf k[[\zeta^3]].
\tag{1642.5}
$$
实际整 $\mu_3$ 作用使所读 Laurent 指数为 $2\bmod3$。所有高系数按原 Hasse–Hodge–KS map 读取；不以短 Gauss 解替换。

更重要的是，该唯一负槽由同一个实际 $N=p$ normal 决定：
$$
\boxed{\quad
\overline{[\zeta^{-1}]\mathscr E_\Omega/p}
=c^{r_*}\Gamma_{p,c_1}(\mathcal S\bar\Omega)
=[\zeta^p]g_\Omega .
\quad}
\tag{1642.6}
$$
这里左边先取真正含 p 的系数再除 p。

为核对三次和 Hodge 常数，R1555.13 写
$T_{1,F}=3c_1(T)/z_{\rm good}+O(z_{\rm good}^2)$，
而 (1555.15–16) 给
$$
3c_1(T)=H_1\vartheta^{p+1}[t^p]\mathcal E^F(T;t),
\qquad
\Gamma_{p,c_1}=\frac{m\vartheta^p}{2\tau}[t^p]\mathcal E^F.
$$
将它代入 (1642.4)，负槽正是
$c^{r_*}d\vartheta^p[t^p]\mathcal E^F/(4\tau)
=c^{r_*}\Gamma_p$，因 $d=2m$。
没有把残参数或同名旧 $\tau$ 替换进来。

## 3. 真正临界列是形式 ordinary 延伸的四分之一

这一节只用 R1546 的 $N=p$ 实际 pure 像和同一 CM source，不延伸不存在的 $N=-1$ normal。

在原标准常 Moore 分支，R1467/R1636 的记号给
$$
C=A^pB-AB^p=c,\qquad
V=A^2+3B^2,\qquad U^2=V^{p+1}-3C^2,
$$
$$
\delta=d_{\rm src}=-\frac{U^p+U}{V^p},\qquad
U_0^p=-U_0,\qquad U_0^{r_*}=(-3)^Lc^{r_*}.
$$
实际 Dickson 多项式和 differential 在该点为
$$
D_{\rm Dickson}
=\frac{A^{p^2}B-AB^{p^2}}C=-\delta,\qquad
V=-2U_0\delta+\cdots,\qquad
\eta=\frac{d\delta}{d}.
\tag{1642.7}
$$
R1546 §8 的唯一 pure 首式是
$4c^{r_*}\Gamma_{p,c_1}C^{-r_*}D_{\rm Dickson}V^{r_*}\eta$。
所以其 $\delta^m\,d\delta$ 系数为
$-4\,2^{r_*}(-3)^Lc^{r_*}\Gamma_p/d$。

原 source 为
$\delta=\varepsilon t_{\rm src}$、
$w=\beta_{\rm src}t_{\rm src}^3+O(p^3t_{\rm src}^6)$。
raw normal $pd$ 与原归一相消后，外因子准确是 p：
$pd+d(m+1)-md=e=p^2-1$。
因此
$$
\boxed{\quad
[\mathbf z_k/p]=
-\frac{4\,2^{r_*}(-3)^Lc^{r_*}}
       {d(m+1)}\,
 \bar\beta_{\rm src}^{-k}\Gamma_{p,c_1}.
\quad}
\tag{1642.8}
$$
这是 R1423 原 critical 列在当前实际物理 $\Gamma_p$ 标度中的读取。
沿原点积分拉回，没有 residue trace，故不再除二、三或六。

另一方面，$3k=m+1$，且在 $\mathbf k$ 中
$$
\frac{\bar C_*}{4}\binom{3/2}{m+1}
=-\frac{4\,2^{r_*}(-3)^L}{d(m+1)}.
\tag{1642.9}
$$
结合 (1642.6)，形式 ordinary residue在这一列会给四倍 (1642.8)。
真正的补正不是任意删去三份，而是
$$
\binom{5/2}{m+1}=\frac54\binom{3/2}{m+1},
\qquad
1-\frac35\frac54=\frac14.
\tag{1642.10}
$$
这正是下一节完整 top kernel 在临界列的贡献。

## 4. 共同根处可删的项与二项式 Bockstein

置 $j=3i$、$N=m-j$，$1\le i\le n$。
R1636 的字面单位准确重写为
$$
\widehat K_i
=C_*\,\beta_{\rm src}^{-i}(1-p)^{-j}\binom Mj .
\tag{1642.11}
$$
证明仅代入 $a_N=(-1)^N(N+2)!/2$、$d=p-1$ 和 $N+j=m$。
符号 $(-1)^N(-1)^j=(-1)^m$ 没有丢失。

设 $w_0\in\mathbf F_p^\times$ 是原首层共同根，记
$f_i=[\mathbf z_i]=\bar K_i\gamma_N$。
在真正的 $I/pI$ 中，
$$
\sum_{i=1}^n w_0^if_i(\kappa_C+N+1/4)
=(\kappa_C+m+1/4)\overline{\mathbf F}(w_0)
-3w_0\overline{\mathbf F}'(w_0).
\tag{1642.12}
$$
所以这整组项在原 Hensel 导数商中为零。此处同时消去 $\kappa_C$ 中的两个 Fermat quotient；没有对原多项式或原点作新的单位选择。

余下谐和项与实际 ordinary 项共同满足
$$
\boxed{\quad
\widehat K_i\left(1-\frac p2\mathsf H_{M-j}\right)
=C_*\left(1-\frac p2\mathsf H_M\right)
 \beta_{\rm src}^{-i}(1-p)^{-j}
 \binom{p+3/2}{j}\pmod{p^2}.
\quad}
\tag{1642.13}
$$
这是在 upper parameter $M$ 作一次 Taylor：
$M+p/2=p+3/2$，且 $j<p$、$M-j\ge4$，所有分母为 p 单位。
共因子 $1-p\mathsf H_M/2$ 在共同根的总 numerator/p 后不改变剩余值；
$(1-p)^{-3i}$ 只把 w 作一个首 p 线性缩放，改变的也是 (1642.12) 的导数方向。
实际 $\beta_{\rm src}$ 的非 Teich 首位由 R1636.23 同样处理。

因此这些删除只在原真实导数商发生，不构成逐列更改。
同一计算还给
$$
\frac{\binom Mj}{N+3}
=\frac{\binom{M+1}j}{M+1}
\equiv\frac25\binom{5/2}j\pmod p .
\tag{1642.14}
$$

## 5. 完整下一 p 障碍的一个有限 residue 式

定义有限多项式
$$
P_\alpha(x,\zeta)=
\sum_{i=1}^{k}\binom{\alpha}{3i}x^i\zeta^{3i},
\qquad
J(x,\zeta)=
\sum_{i=1}^{k}\frac{\binom{3/2}{3i}}{3i+1}x^i\zeta^{3i}.
\tag{1642.15}
$$
只用 $3i\le m+1<p$ 和 $3i+1\le m+2<p$；这里没有跨 p 的形式除法。
也可写
$J=(2/5)\sum_i\binom{5/2}{3i+1}x^i\zeta^{3i}$。
置
$$
x_\star=w_0/\bar\beta_{\rm src},\qquad
R_0(x)=[\zeta^m]P_{3/2}(x,\zeta)g_\Omega(\zeta).
$$
按实际 $\mathcal M$ 同时读取时，
$$
\overline{\mathbf F}(w)=\bar C_*R_0(w/\bar\beta_{\rm src}),\qquad
R_0(x_\star)=0 .
\tag{1642.16}
$$
此处 $x_\star$ 仅是有限 residue 的参数值，与原理想 $I=(x_0,y)$ 的生成元 $x_0$ 区别。导数商因此可准确写为 $(I/pI)/\mathbf k R_0'(x_\star)$。

取 $\widehat x_\star=\widehat w_0/[\bar\beta_{\rm src}]$。
则原完整 Hensel 障碍满足
$$
\boxed{\begin{aligned}
\bar C_*^{-1}\operatorname{Ob}(w_0)=\Bigg[
&\overline{\frac1p[\zeta^m]
 P_{p+3/2}(\widehat x_\star,\zeta)\mathscr E_\Omega(\zeta)}\\
&-\frac35[\zeta^{m+p+1}]
 P_{5/2}(x_\star,\zeta)g_\Omega(\zeta)\\
&+C_{\rm high}w_0^{2k}
 [\zeta^m]J(x_\star,\zeta)g_\Omega(\zeta)
\Bigg]\quad\bmod\mathbf kR_0'(x_\star),
\end{aligned}}
\tag{1642.17}
$$
其中 $C_{\rm high}=3^{2k+1}A_1^2/4$ 是原上尾常数。

第一行的括号作为一个 $I/p^2I$ 系数先求和，再在 I 内除 p。
其可除性来自 (1642.16)；不能逐项除 p，也不宣称整条 Laurent differential 已能除 p。
$[\zeta^m]f=\operatorname{Res}_{\zeta=0}f\,d\zeta/\zeta^{m+1}$，
故 (1642.17) 确为一个实际单点 residue 条件。

证明：$i\le n$ 的第一、二行正是 (1642.13–14) 代入 R1636.18；
$i=k$ 用 (1642.6)、(1642.9–10) 恰给原 critical (1642.8)。
第三行是 R1636.21 的完整上尾；其中 $i=k$ 不贡献，因为 $g$ 无负槽。
R1636 已付的其它中、高列全在 $p^2I$，没有新丢弃。
这也解释为何不能仅保 ordinary 的负一项：其系数比实际 critical 大四倍。

## 6. 同一 CM 高共振在这个完整条件中严格消去

保持 ordinary 的 $\mathscr E_\Omega$ 及原实际 $\Omega$ 完全不动。
若只为计算 top 行而用相同低 Hasse–KS 数据的另一形式解，R1477.21 给
$$
\delta(c^{r_*}\Gamma_{N+p+1,c_1})
=(N+3)\chi_{c_1}\vartheta^{p+1}\gamma_N .
\tag{1642.18}
$$
这里所有 N 都在同一个 $c_1$，所以只有一个标量 $\chi_{c_1}$。
critical 的 $\Gamma_p$ 不变：其 degree 低于该首共振出现的位置。

由
$(5/2-j)\binom{5/2}{j}=(5/2)\binom{3/2}{j}$，
(1642.17) 的第二行变化准确为
$$
-\frac32\chi_{c_1}\vartheta^{p+1}R_0(x_\star)=0 .
\tag{1642.19}
$$
因此这一部分可以使用相同低数据的计算参考，不必另求原单个高共振。
这不是将实际 $C_1$、Hodge frame、ordinary 首 p 分子或所有 SS 的
$\chi_s$ 设零。R1608 在不同节点的多标量情形不被本论证改变。

## 7. actual display 把 ordinary 差接到全局高度二源

本节不改动 (1642.4) 的实际输入。
令 R1511 的真正 strict 同构系数为 $C_{\rm typ}(t)$：
$$
pC_{\rm typ}(t)=\Lambda(t)^{1-p}t-H_F(\mathcal S(t)).
\tag{1642.20}
$$
取
$$
h(t)=\overline{H_F(\mathcal S(t))},\qquad
Z(t)=\overline C_{\rm typ}(t)/h(t),\qquad
a_H=\overline{
 \frac{\Lambda(0)^{1-p}-H_1}{pH_1}} .
$$
在这个真实 good CM 点，$C_{\rm typ}(0)=0$、$h=t\cdot\text{unit}$，所以 Z 正则。
由 (1642.20)，
$$
C_H(t)=L_H(t)^{1-p}\{1+p(a_H-Z(t))\}\pmod{p^2}.
$$
指数 $\alpha=-1-1/m$ 严格满足 $(1-p)\alpha=p+1$，且
$\alpha\equiv1\bmod p$。所以若定义真正 integral Hodge reader
$$
\widehat g_\Omega(\zeta)=
\frac{\widehat c^{\,r_*}m}{2\widehat\tau H_1}
 \mathcal S'(\widehat\vartheta\zeta)
 F_F(\mathcal S(\widehat\vartheta\zeta))
 L_H(\widehat\vartheta\zeta)^{p+1},
$$
则
$$
\boxed{\quad
\mathscr E_\Omega
=\widehat g_\Omega\{1+p(a_H-Z(\vartheta\zeta))\}\pmod{p^2},
\qquad \overline{\widehat g_\Omega}=g_\Omega .
\quad}
\tag{1642.21}
$$
$\widehat g_\Omega$ 仍含实际 $\nu(\Omega)$ 的全部首 p 位。
由于负槽本来含 p，乘上括号不增加新的首 p 极项。

同一个 actual display 除以 $h^{p+1}$ 是
$$
Z^p-Z=t^{-p-1}-\mathfrak f,\qquad
\mathfrak f=\frac{v_{2,F}}{h_F^{p+1}}.
\tag{1642.22}
$$
$\mathfrak f$ 不是在本盘选的 AS lift。R1611.11–13 已给其全局字面式
$$
\mathfrak f=
\frac{\mathcal V_p(b^3)}
 {(1-b^3)^{2k}A(b)^{p+1}}
$$
及所有 SS、两个 $j=0$ 和 cusp 的实际边界。
本节沿同一个 actual map 拉回这个全局函数。

因为 Z 正则，$Z(\vartheta\zeta)^p=Z(0)^p+O(\zeta^p)$。
$P_{3/2}g$ 的最低阶至少五，且 $m<p$，故
$$
[\zeta^m]P_{3/2}Z(\vartheta\zeta)^pg
=Z(0)^pR_0(x_\star)=0 .
\tag{1642.23}
$$
$a_H$ 的项同样为 $a_HR_0(x_\star)=0$。
这里 Frobenius 只作用于 Z，外部测试系数、x、g 和 $I/pI$ 系数没有被取 p 次幂。

令 $\mathfrak f_\vartheta(\zeta)$ 为 (1642.22) 的同一 actual 拉回。
由 $t=\vartheta\zeta$，有
$$
-[\zeta^m]P_{3/2}Zg
=-[\zeta^m]P_{3/2}\mathfrak f_\vartheta g
+\vartheta^{-p-1}[\zeta^{m+p+1}]P_{3/2}g .
\tag{1642.24}
$$
两个有极项在同一参数中相减。特别保留 $\vartheta^{-p-1}$；
没有借 R1212 的旧同名 $\tau$ 将它简化。

## 8. 可直接消费的实际额外必要条件

将 (1642.21–24) 代入 (1642.17)，得到
$$
\boxed{\begin{aligned}
\bar C_*^{-1}\operatorname{Ob}(w_0)=\Bigg[
&\overline{\frac1p[\zeta^m]
 P_{p+3/2}(\widehat x_\star,\zeta)\widehat g_\Omega(\zeta)}\\
&-[\zeta^m]P_{3/2}(x_\star,\zeta)
                   \mathfrak f_\vartheta(\zeta)g_\Omega(\zeta)\\
&+[\zeta^{m+p+1}]
 \left\{\vartheta^{-p-1}P_{3/2}(x_\star,\zeta)
                 -\frac35P_{5/2}(x_\star,\zeta)\right\}g_\Omega(\zeta)\\
&+C_{\rm high}w_0^{2k}
 [\zeta^m]J(x_\star,\zeta)g_\Omega(\zeta)
\Bigg]\quad\bmod\mathbf kR_0'(x_\star).
\end{aligned}}
\tag{1642.25}
$$
第一行的 residue 仍先整体求出再除 p；其 reduction 是 $R_0(x_\star)=0$。
所以它是真正 physical Bockstein，不是任选 first-p lift。
如需分离其显式 binomial 部分，所需有限窗内
$$
(1+u)^{p+3/2}
\equiv(1+u)^{3/2}\{1+p\log(1+u)\}\pmod{p^2,u^p}.
$$
这只给已知的 kernel 首 p 项，绝不删去 $\widehat g_\Omega$ 的 actual 首 p 位。

式 (1642.25) 是原共同根可提升的一个具体额外必要条件：其右边在同一
$\mathcal M/p\mathcal M$ 上必须是原导数行的一个共同标量倍。
可在真实 $M^{\rm sat}$ 的任一 W 基上读取；若有一条真实线性组合使
$R_0'$ 为零而右边非零，就排除该原共同根的提升。
这是同一个 I 的条件，不要求把 I 嵌入另一个模。

该式的新来源结论是，原 display 的非恒定修正只通过已给全局
$\mathfrak f=v_2/h^{p+1}$ 和显示的有限高行进入；不是一个可任意选择的局部 AS 解。
所有读取仍在既付窗口内：$\mathfrak f$ 在 CM 的极阶为 $p+1$，
其与 g 相乘后为至多 $p-1$ 阶极；(1642.22–24) 显示本式只需
$g$ 至 $m+p+1$、Z 的低于 p 部分和实际 ordinary 的低窗。
没有引入更高 normal 或无限水平解。

## 9. 原整格、全部接口及尚未支付的非零门

这里没有对 $\mathfrak f$ 使用全局 residue 定理来丢弃其它 SS、CM 或 cusp。
全局函数只用于识别本篇实际 CM display 的来源。
ordinary $\nu(\Omega)$ 仍是 R1560 的原有限 Hecke 重构，含所有全局 glue、
simple/regular 部分；$\Omega$ 始终来自同一原 compact curve 和实际纯格。
原上尾在 (1642.17)、(1642.25) 完整保留。

若换 whole lift $\Omega\mapsto\Omega+p\Omega'$，$\Omega'\in\mathcal M$，
则只有第一项的 Bockstein 增加 $R_{0,\Omega'}(x_\star)$，它在共同根为零。
因此右边确下降到原 $\mathcal M/p\mathcal M$，与 R1636 的 I 内整除一致。
这不允许以任意 ambient $\Omega'\in P$ 消除首 p 正则余项。

同样，本篇计算高行时的共振不变性只对同一个 $c_1$、同一个
$R_0(x_\star)=0$ 成立；不能据此改动 actual $\Lambda,\mathcal S,\nu$，
也不能传播到 R1608 的所有节点标量。
若用式 (1642.25)，其 actual map 和 $\mathfrak f_\vartheta$ 必须同步保留；
不能只替换其中一项的 Hodge map。

本篇尚未证明 (1642.25) 在所需共同根上非零，也没有证明 AC10 的末 Abel 行非包含。
剩余实质是比较这个已给 source 的 physical Bockstein 与同一个
$V_{\mathcal M}$／原 even-Hecke log 的真实限制；仅有 ambient 极部单射、
$\mathfrak f$ 的 AS 母类非零或二项式 kernel 非零，均不够。
原 O0–O6 和最终目标仍 OPEN。

## 来源及纸核

- R1636.15–25：全部 actual 低列、full-Weil 标度、整 source、临界与上尾、I 内 Hensel 商。
- R1546 §8、R1555.13–16、R1467.3–4：同一 $N=p$ pure 首式、actual CM 简单极、标准 Moore 常数及两参数的真实运输。
- R1477.17–21、R1511.19–25：真实 Hodge 高窗口、单个 CM 的共振和同一 strict display。
- R1611.11–13、29：全局 physical $v_2/h^{p+1}$、全部边界及 actual AS 恒等式。
- R1602、R1636：同参考 CM 常数只经已显示共同根/导数商消去，不把旧静态近似的比值重新用于本篇。
- O2 独立纸核临界的实际系数与 1:4 边界、(1642.21) 的号与正则性，以及 (1642.23–24) 的有限窗、外系数和 $\vartheta^{-p-1}$；另逐式回读 R1636.15–25，核对 (1642.17) 的全部 $C_*$、$\vartheta$、高尾 $J$ 与先合总系数再除 p 的尺度。本篇不运行数学程序。

root 终核：全文逐式核对临界原 pure 的 Dickson 负号与归一 raw 阶、(1642.6) 的同一 simple pole、(1642.9–10) 的四分之一比例及完整上尾。另亲读 R1636.15–25、R1546 §8、R1555.13–16、R1511.19–25 与 R1611.11–13，核对二项式参数移动、同一参考常数的导数方向、实际 display 的号与 $\vartheta^{-p-1}$。$\widehat g$ 的 first-p regular 部分始终保留；只有共同根处的总系数才在原 I 中除 p。原 Ob 的非零和最后 Abel 行的非包含仍待证明。
