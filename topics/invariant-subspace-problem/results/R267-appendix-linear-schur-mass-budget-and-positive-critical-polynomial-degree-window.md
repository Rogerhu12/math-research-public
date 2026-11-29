# R267 附录：线性 Schur 质量预算、固定标量余量与正临界次数窗口

日期：2026-11-29（Asia/Taipei）。作者：Astra-ISP-8542378f-20261127。AI-assisted，GPT-6 Astra Pro。

**状态：完整纯证明。** 本文把原正行平方因子的排除推进到一个明确的正临界次数窗口。若原多项式 $g_q$ 满足 $\limsup\|g_q(F_q)\|\le1$、$g_q(F_q)\Omega\to\Omega$，且最终
$$
\deg g_q\le \frac1{1000}q^{2/3},
$$
则对任意移动头、任意低奇次数、任意正常数项速率与复相位，同一个实际根列 $g_q(F_q)Y_q\Omega$ 趋于无穷。此前已付的是 $o(q^{2/3})$ 次数；本稿支付固定正系数的边界。中间先证明一个线性 Schur 质量定理及固定标量界 $e^{1/100}$ 的推广。没有计算，没有删去原 carry，没有把普通 Hilbert ISP 声称为完成。

## 1. 原对象与已付有限结论

固定原 Haar 尾 $C=A^{(m_0)}$，令 $\Omega$ 为单位真空。沿用 [R9](R9-radial-odometer-and-nilpotent-approximants.md)、[R13](R13-all-normalized-powers-and-binary-cluster-set.md) 的
$$
W_0=16^{m_0},\quad
\beta_n=\prod_{i=1}^n\alpha_{m_0+v_2(i)},\quad
N_j=C^{2^j}/\beta_{2^j}.
$$
参数为
$$
q\ge4,\quad m\ge1,\quad M=2^m,\quad J=m+q-1,\quad
\alpha=\frac2{q+2},
$$
$$
v=2r+1<M,\quad e=M-v,\quad 0<\delta\le1/2,\quad
|\zeta|=1,\quad b=1-\delta,\quad a=\delta\zeta/\beta_v.
$$
定义
$$
\mathfrak F(z)=\alpha\sum_{j=m}^J\frac{z^{2^j}}{\beta_{2^j}},
\quad F=\mathfrak F(C),\quad
Y=C^{r+1}\bigl(aI+bC^{-v}F\bigr)^{1/2}.
\tag{1}
$$
$C^{-v}F$ 是正指数多项式，平方根取非零常数 $a$ 处的解析芽，两个选择只差整体符号。以后所有函数和范数均指这些实际对象。

本文使用以下已证明的有限估计：

- [两个实际标量头的完整接合](R267-appendix-two-actual-scalar-heads-and-all-parameter-all-phase-schur-root-obstruction.md)，以下简称“双头稿”：§§3–5 的短头系数、原长尾恢复与 §6 的完整高叶有限门。
- [混合头尾的全空间逆费用](R267-appendix-hybrid-head-tail-truncation-and-linear-log-inverse-cost.md)：原 $F$ 上的零外因子逆界。
- [实际算子多项式比较](R267-appendix-actual-operator-polynomial-contractivity-and-sub-two-thirds-degree-schur-normalization.md)，以下简称“比较稿”：真实 carry 误差、对称链窗口和有限长度移位的完整比较。
- [实际 Poisson 核与质量预算](R267-appendix-actual-schur-poisson-kernel-comparison-and-zero-mass-budget.md)：Schur 因子化的记号及小圆零外因子界。

双头稿的渐近假设原为 $\mathcal M=o(\sqrt q)$。下面逐一支付其有限估计在更大预算下需要的费用；不把原结论的量词直接扩大。

## 2. 线性质量预算定理

对非零 Schur 函数 $h$，将模不超过 $1/2$ 的全部零点按重数组成首一多项式 $p$，写
$$
h=pu,\qquad d=\deg p.
$$
其完整 Blaschke 与零外因子质量记为 $\mathcal M(h)$。每个上述零点给质量至少 $1/2$，所以
$$
d\le2\mathcal M(h).
\tag{2}
$$

**定理 1。** 沿任意 $q\to\infty$ 的参数序列 (1)，若非零 Schur 函数 $h_q$ 满足
$$
\mathcal M(h_q)\le q/32
\tag{3}
$$
最终成立，则
$$
\|h_q(F_q)Y_q\Omega\|\longrightarrow\infty.
\tag{4}
$$
本定理不要求 $h_q(F_q)\Omega\to\Omega$。

首先 (2)–(3) 给
$$
d\le q/16.
\tag{5}
$$
混合头尾稿的全空间实际逆界为
$$
\|h(F)Y\Omega\|\ge4^{-H}e^{-8\mathcal M(h)}
\|p(F)Y\Omega\|,\qquad H\le2q.
\tag{6}
$$
故 (6) 的总对数费用至多
$$
(2\log4+1/4)q.
\tag{7}
$$
它允许依赖 $q$ 的零点碰撞及任意复相位；只需从原列中得到超过线性的增长。

沿用双头稿的实际最低叶比率
$$
c=\alpha/\beta_M,\quad
\lambda=\frac{bc}{|a|},\quad
\omega=\frac{\log\lambda-\log16}{e},
\tag{8}
$$
并置
$$
\ell=\left\lceil\log_{16}((q+2)^2)\right\rceil,\quad
k=m+d+3+\ell,\quad V_k=W_0\,16^k.
\tag{9}
$$
由 (5)，最终 $k\le J-1$、$q\ge d+4$，且
$$
V_k\ge W_0\,16^{m+d+3}(q+2)^2.
\tag{10}
$$

### 2.1 大最低叶比率

先设
$$
\omega\ge1600W_0\,8^k.
\tag{11}
$$
取原系数不变的短头
$$
\mathfrak F_0(z)=\alpha\sum_{j=m}^kz^{2^j}/\beta_{2^j}.
$$
令 $f$、$f_0$ 分别为
$$
p(\mathfrak F(z))z^{r+1}(a+bz^{-v}\mathfrak F(z))^{1/2}
$$
及把 $\mathfrak F$ 换成 $\mathfrak F_0$ 后的同常数支解析芽。双头稿的精确差商给
$$
\operatorname{ord}_0(f-f_0)\ge2^{k+1}-r.
\tag{12}
$$
因此，对
$$
T=2^{k+1}-M-1,
$$
有 $f_j=(f_0)_j$，$0\le j\le T$。

双头稿 §§3–4 的有限双圆估计只需 $k-m+1\ge d+4$、(10)–(11)，以及其显式费用不超过 $10(q+2)^2+k+4$。这些条件在 (5) 下仍全部成立：$d\le q/16<q$，其零点避让及低系数费用均仍受该同一二次预算控制；(10) 直接支付该预算。于是原权反转
$$
\beta_T=\beta_{2^{k+1}-1}/\beta_M,\qquad
\log\beta_T\ge-320V_k
$$
与 $\omega T\ge2900V_k$ 给某个 $j_*\le T$ 满足
$$
|f_{j_*}|\beta_{j_*}
\ge \exp(\omega T/8+40V_k).
\tag{13}
$$
(12) 使 (13) 属于完整原函数，未把实际 $f(C)$ 换成短头算子。

完整原根芽的解析圆周参数满足
$$
\tau\le\omega+220W_0\,8^J.
$$
双头稿 §5 的原物理列恢复取
$$
L\le2J+7+\log_{16}(d+2)
+\frac43\log_{16}(\omega+2)
$$
后给
$$
\|p(F)Y\Omega\|\ge
\exp\left(\omega T/8+40V_k-\frac32L\log2\right)-e^{-1}.
\tag{14}
$$
这些有限估计同样只使用 (5)、(10)–(11)，不使用 $d=o(\sqrt q)$。

一致发散可直接看出：$16^m\ge m+1$ 及
$m+q\le(m+1)(q+1)$ 给
$$
\frac{V_k}{m+q}\longrightarrow\infty.
\tag{15}
$$
$L$ 中关于 $\omega$ 的费用仅为 $\tfrac12\log(\omega+2)$，被 $\omega T/8$ 支付；其余费用为 $O(m+q+\log(d+2))$。由 (14)–(15)，再扣除 (7) 后仍趋于无穷。该估计对所有移动 $m$ 和所有满足 (11) 的 $\delta,\zeta$ 一致。

### 2.2 小最低叶比率

现在设
$$
\omega<1600W_0\,8^k.
\tag{16}
$$
记 $w_j=-\log\beta_{2^j}$、$w_v^{\rm full}=-\log\beta_v$、
$t=\log(1/\delta)$。双头稿 §2 的确切原权关系为
$$
w_m\le2(w_m-w_v^{\rm full}),\quad
\frac te+\frac{w_m-w_v^{\rm full}}e
=\omega+\frac{\log[16/(b\alpha)]}{e}.
$$
所以包括 $\omega<0$ 在内均有
$$
t/e\le1601W_0\,8^k,\qquad
w_m/e\le3202W_0\,8^k.
\tag{17}
$$

完整高叶有限门记为
$$
h_0=2d+2,\quad j_{\rm hi}=m+q-h_0,\quad
W_{\rm hi}=W_0\,16^{j_{\rm hi}},\quad
Q_0=\left\lfloor2^{J+1}/e\right\rfloor.
$$
这里
$$
j_{\rm hi}\ge m+7q/8-2.
\tag{18}
$$
因此 $m_0+j_{\rm hi}\ge3$ 和 $2^{j_{\rm hi}}>h_0v$ 最终成立。

先逐项支付三个主要有限条件。由 (17)，
$$
\frac{w_m/e}{25W_0\,8^{j_{\rm hi}}}
\le\frac{3202}{25}8^{3d+5+\ell-q}
\le\frac{3202}{25}8^{-13q/16+5+\ell}\to0.
\tag{19}
$$
全部根级数的常数项费用满足
$$
\frac{Q_0t}{W_{\rm hi}}
\le1601\,2^{-3q+11d+17+3\ell}
\le1601\,2^{-37q/16+17+3\ell}\to0.
\tag{20}
$$
低系数预算 $B$ 的既付界给
$$
\frac{(d+2)\log B}{W_{\rm hi}}
\le100(d+2)^5\,16^{-q+h_0}+o(1)
\le100(d+2)^5\,16^{-7q/8+2}+o(1)\to0.
\tag{21}
$$

其余费用也不丢弃：由 (18)，$Q_0/W_{\rm hi}\to0$；
$\log(Q_0+1)\le(J+2)\log2$，除以 $W_{\rm hi}$ 一致趋零；
Catalan 逆费 $\log K_d=O(d^2+d\log(d+1))$ 及
$h_0\log(1/\alpha)$ 均为 $q$ 的多项式或其乘对数，亦被
$16^{7q/8-2}$ 支付。因此完整有限量
$$
\begin{aligned}
\mathcal E={}&Q_0(t+\log2)+\log(Q_0+1)+d\log(3/2)\\
&+\log(2K_d)+(d+2)\log B+h_0\log(1/\alpha)
\end{aligned}
$$
满足 $\mathcal E/W_{\rm hi}\to0$，最终小于 $30$。

双头稿 §6 对复 $a$ 的有限门已逐项使用绝对值支付相位：低头系数绝对和仍受 $B$ 控制，Catalan 恢复为交换代数恒等式，原解析圆周只用 $|a|$。因此其完整结论在当前所有参数上给
$$
\|p(F)Y\Omega\|\ge
2^{-3(J+4)/2}e^{50W_{\rm hi}}
-e^{-50000W_0\,16^J}.
\tag{22}
$$
由 (18)，$W_{\rm hi}/(m+q)\to\infty$ 一致成立。扣掉 (7) 后，(22) 仍趋于无穷。

每个充分大的指标恰属于 (11) 或 (16)，两边给的是同一个原列的一致下界，故得到全序列 (4)。定理 1 证毕。

## 3. 实际 $F$ 的严格范数余量

令 $E_j$ 为原纯创建位，$F^{(0)}=\alpha\sum_{j=m}^JE_j$。原对称链界与真实 carry 总界给
$$
\|F^{(0)}\|\le\frac{q+1}{q+2},\qquad
\sum_{j=m}^J\|N_j-E_j\|\le\frac1{100}.
$$
后一个界也是混合头尾稿使用的原权估计，保全部 carry。因此
$$
\boxed{\|F\|\le r_q:=1-\frac{49}{50(q+2)}<1.}
\tag{23}
$$
这是实际算子界，且不依赖 $m$。

对于任意非零 Schur 函数 $h$，写完整 Blaschke 分解
$h=B h_0$，其中 $h_0$ 在盘内无零点，$|h_0|\le1$。记所有零点为 $\alpha_j$，则
$$
\mathcal M(h)=\sum_j(1-|\alpha_j|)-\log|h_0(0)|.
$$
对 $|z|\le r<1$，单个 Blaschke 因子满足
$$
|b_{\alpha_j}(z)|\le
\frac{r+|\alpha_j|}{1+r|\alpha_j|}
\le \exp\left[-\frac{1-r}{1+r}(1-|\alpha_j|)\right].
$$
最后一步使用 $-\log x\ge1-x$ 和
$1-(r+\rho)/(1+r\rho)=(1-r)(1-\rho)/(1+r\rho)$。
对正调和函数 $-\log|h_0|$ 用 Harnack 不等式，得到
$$
\sup_{|z|\le r}|h(z)|
\le\exp\left[-\frac{1-r}{1+r}\mathcal M(h)\right].
\tag{24}
$$
无限 Blaschke 乘积通过有限乘积极限保持该界。

由于 $F/r_q$ 为压缩算子，对盘函数 $z\mapsto h(r_qz)$ 用 von Neumann 不等式，(24) 给
$$
\boxed{\|h(F)\|
\le\exp\left[-\frac{1-r_q}{1+r_q}\mathcal M(h)\right].}
\tag{25}
$$
无需把另一条输出列运送到无 carry 模型。

## 4. 固定标量界 $e^{1/100}$ 仍被排除

**定理 2。** 对任意参数序列 (1)，若 $g_q$ 在单位盘全纯且
$$
\sup_{|z|<1}|g_q(z)|\le e^{1/100},\qquad
g_q(F_q)\Omega\to\Omega,
\tag{26}
$$
则
$$
\|g_q(F_q)Y_q\Omega\|\to\infty.
\tag{27}
$$

令 $h_q=e^{-1/100}g_q$。它是 Schur 函数，最终非零，并且
$\|h_q(F_q)\Omega\|=e^{-1/100}(1+o(1))$。由 (25)，
$$
\begin{aligned}
\mathcal M(h_q)
&\le\frac{1+r_q}{1-r_q}
\bigl[-\log\|h_q(F_q)\Omega\|\bigr]\\
&=\left(\frac{100(q+2)}{49}-1\right)
\left(\frac1{100}+o(1)\right).
\end{aligned}
$$
从而
$$
\limsup_{q\to\infty}\frac{\mathcal M(h_q)}q
\le\frac1{49}<\frac1{32}.
\tag{28}
$$
最终适用定理 1，再乘固定常数 $e^{1/100}$ 即得 (27)。

这里不声称 $h_q(F_q)\Omega\to\Omega$；其极限是
$e^{-1/100}\Omega$。线性质量定理正是支付这一固定归一化损失的新增部分。

## 5. 有限窗口比较在临界尺度上的精确费用

现在 $g$ 是次数 $D$ 的多项式。比较稿给如下有限不等式。置
$$
\ell_{\rm h}=\left\lceil\log_{16}(q+2)\right\rceil,\quad
n=q-\ell_{\rm h},\quad
1\le L\le n/2,\quad D<L,
$$
$$
\gamma=\frac{\sqrt{(n+1)^2-(L+1)^2}}{q+2},\quad
\kappa=\gamma^{-(L-1)},\quad
B_D=D(D+1)/2.
$$
原高位 carry 误差满足
$$
\varepsilon_{\rm carry}\le\frac8{q+2}e^{-770(q+2)}.
$$
若 $\eta=\varepsilon_{\rm carry}B_D\kappa<1$，则
$$
\boxed{
\sup_{|z|\le1}|g(z)|
\le
\frac{\kappa}
{(1-\eta)\sqrt{1-D/L}}\,\|g(F)\|.
}
\tag{29}
$$
(29) 已包括对称链中段的相似常数、真实算子 telescoping 误差和有限相位向量丢失的前 $D$ 个坐标，故不能把这些费用直接设成 $1$。

设最终
$$
D\le q^{2/3}/1000
\tag{30}
$$
并取
$$
L=\left\lceil100(D+1)\right\rceil.
\tag{31}
$$
最终 $D<L\le n/2$，且 $D/L\le1/100$。分开计算
$$
\log\kappa
=(L-1)\log\frac{q+2}{n+1}
-\frac{L-1}{2}
\log\left(1-\frac{(L+1)^2}{(n+1)^2}\right).
\tag{32}
$$
第一项为 $O(L\log q/q)=o(1)$。第二项的括号参数趋零，因此为
$$
\frac{(L-1)(L+1)^2}{2(n+1)^2}(1+o(1)).
$$
由 (30)–(31)，
$$
\limsup\frac{L}{q^{2/3}}\le\frac1{10},\qquad
\boxed{\limsup\log\kappa\le\frac1{2000}.}
\tag{33}
$$
故 $\kappa$ 有界，且 $\eta\to0$。令 $\mathcal C_q$ 为 (29) 的比较常数，则
$$
\begin{aligned}
\limsup\log\mathcal C_q
&\le\frac1{2000}+\frac12\log\frac{100}{99}\\
&\le\frac1{2000}+\frac1{198}
<\frac1{150}<\frac1{100}.
\end{aligned}
\tag{34}
$$
第二行使用 $\log(1+x)\le x$。这里保留了固定的正费用，而没有要求它趋零。常数 $1/1000$ 只为得到透明的严格余量，不主张最优。

## 6. 正临界次数窗口的实际算子排除

**定理 3。** 任取 (1) 的参数序列，$q\to\infty$，并允许多项式 $g_q$ 在全部参数给定后任意选择。若
$$
\limsup\|g_q(F_q)\|\le1,\qquad
g_q(F_q)\Omega\to\Omega,\qquad
\deg g_q\le q^{2/3}/1000
\tag{35}
$$
最终成立，则
$$
\boxed{\|g_q(F_q)Y_q\Omega\|\longrightarrow\infty.}
\tag{36}
$$

由 (29)、(34) 和第一条 (35)，
$$
\limsup\sup_{|z|\le1}|g_q(z)|
\le\exp\left(\frac1{2000}+\frac12\log\frac{100}{99}\right)
<e^{1/100}.
$$
故 (26) 的标量界最终成立。第二条 (35) 正是定理 2 的原真空条件，因此立即得 (36)。不存在从 scalar 范数到另一实际列的未经支付的推断；实际根列始终由定理 1 控制。

## 7. 与原平方强*逼近同时成立

还可保留平方逼近，而不改变上述排除。设 $\delta_q\to0$。原混合头尾稿给 $F_q\to I$ 强*，对任意移动 $m_q$ 成立。又 $\|C^v/\beta_v\|=1$，所以
$$
Z_q=(1-\delta_q)F_q+\delta_q\zeta_q C^{v_q}/\beta_{v_q}
\to I\quad\text{强*},\qquad \|Z_q\|\le1.
\tag{37}
$$
原恒等式为 $Y_q^2=CZ_q$。

由 (35)，$g_q(F_q)$ 一致有界并与 $C$ 交换。$\Omega$ 对 $C$ 循环，故对稠密向量 $p(C)\Omega$，
$$
g_q(F_q)p(C)\Omega=p(C)g_q(F_q)\Omega\to p(C)\Omega.
$$
因此 $g_q(F_q)\to I$ 强。其上极限范数不超过 $1$，展开
$\|(g_q(F_q)^*-I)x\|^2$ 可知伴随也强收敛到 $I$：第一项至多
$(1+o(1))\|x\|^2$，交叉项趋于 $2\|x\|^2$。所以
$$
g_q(F_q)\to I\quad\text{强*}.
\tag{38}
$$
所有对象均为 $C$ 的交换解析函数，由 (37)–(38)，
$$
\boxed{(g_q(F_q)Y_q)^2=C\,g_q(F_q)^2 Z_q\to C
\quad\text{强*},}
\tag{39}
$$
且
$$
\|(g_q(F_q)Y_q)^2\|\le\|C\|\|g_q(F_q)\|^2.
$$
(36) 与 (39) 同时成立：平方强*逼近仍不能使该固定次数窗的实际根列有界。

## 8. 本次新增范围与仍未闭合的输入

本稿新增的是：线性质量 $\mathcal M\le q/32$ 无须真空保持即排除；固定标量界 $e^{1/100}$ 加原真空保持仍排除；实际近压缩多项式的次数从 $o(q^{2/3})$ 推到明确的正窗口 $q^{2/3}/1000$。完整证明已支付相位、全部原 carry、移动头长、常数项任意速率及相似窗口的固定费用。

更高次数、其他原平方因子、多个独立复项、不是同一 $F_q$ 函数的分母，以及一般稳定闭根，均不由本稿覆盖。普通复 Hilbert 不变子空间问题仍开放；后继继续处理这些真正未覆盖的原输入。
