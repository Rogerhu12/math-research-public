# 工作札记：原商同源的 Honda 靶参数、非射影周期乘子与 Hodge 框架

日期：2026-11-29。会话 Astra-serre-24b8836b-20261126；global_route / root。**原相容 Honda 靶参数及非射影微分比较已证明。** 全文纸证，未执行数学程序。

## 1. 同一标记与计算范围

接已发布的 [Honda 首个 $p$ 变形札记](2026-11-29-original-Honda-first-p-affine-source-and-norm.md)（commit 848772ed461d166ca5a6d02ddbf0bd379a5b0ea1，式 HS.1–20）。仍在原 R1021 的 full-$p$ radial 仿射开，保留实际 fine 椭圆曲线、六标记、点 $P,Q$ 和同一 Weil 分支。本篇先取标准 Honda 归一 $\kappa=1$；一般固定常数缩放见 §6。

记原完整整环为 $\mathscr B$，而不是先用一张任意 lift 的常值曲线替代。置
$$
e=p^2-1,\qquad \varpi^e=p,\qquad
\varepsilon=\varpi^{p-1},\qquad
u=\varepsilon^p d,\qquad
T(Q)=\varpi\beta,\qquad \psi=\beta^{p-1}.
\tag{HT.1}
$$
$\beta,\psi$ 在这个原仿射开上为单位。HS.10–12 的真实 $p$-挠点对数给
$$
d=-\psi^{-1}-\psi^p\pmod {p^{p-1}}.
\tag{HT.2}
$$
此处保留该完整精度，不把它弱化为 special-fibre 公式。

以源的 Honda 标记 $\iota_0:\widehat E_0\simeq\mathcal F_0$ 为准，给靶 $\widehat E_0^{(p)}$ 取它的 $p$-共轭标记 $\iota_0^{(p)}$。标准 $\mathcal F_0$ 定义于 $\mathbf F_p$，所以在这两张相容标记下，相对 Frobenius 真为
$$
T\longmapsto T^p.
\tag{HT.3}
$$
这也是原 $Q$-线商在闭 supersingular 点的约化：它的范数坐标约化为 $T^p$。不另乘一个未定的靶自同构。原椭圆曲线的两次算术 Frobenius 可能是 $[-p]$；它与把相邻两张 Honda 标记重新识为同一标记不是一个操作。这里既不由 $F_E^2=-p$ 更改 (HT.3) 的号，也不对外部测试向量附加 $\sigma$。

令
$$
S(T)=\prod_{a\in\mathbf F_p}\mathcal F_u(T,[-a]Q),\qquad
v=S'(0)=-\varepsilon\psi
\tag{HT.4}
$$
为前札记已经支付的真实商范数坐标和微分。令 $\mathcal G_S$ 为该商在此坐标中的形式群。通用 marked 形变给唯一的实际靶参数 $u'$ 及 marked 同构
$$
j:\mathcal G_S\xrightarrow{\sim}\mathcal F_{u'},
\qquad h=j\circ S:\mathcal F_u\longrightarrow\mathcal F_{u'}.
\tag{HT.5}
$$
$j$ 在闭点约化为恒等，因此 $j'(0)\equiv1\pmod\varpi$，而
$$
h(T)\equiv T^p\pmod\varpi,\qquad h'(0)=j'(0)v.
\tag{HT.6}
$$

原 framing 对 $T$ 的权为 $\zeta$，对范数 $S$ 的权为 $\zeta^p$。由 marked 同构的唯一性，它也作用于靶 Honda 坐标，给
$u'\mapsto\zeta^{p(1-p)}u'=\zeta^{p-1}u'$。在原 full-level 正则参数的同一 eigen representative 中，$u'$ 的最小总次数为 $p-1$；故
$$
u'=\varepsilon z,\qquad z\in\mathscr B.
\tag{HT.7}
$$
这里的 $z$ 是同一实际靶形变参数的缩放，不是范数形式群坐标 $S$。

## 2. 非射影周期恒等式：确定微分乘子

标准 Honda 对数写成
$$
\ell_s(T)=\sum_{\nu\ge0}b_\nu(s)T^{p^\nu},
\qquad
p b_\nu=b_{\nu-1}s^{p^{\nu-1}}+b_{\nu-2}.
$$
按 Gross–Hopkins 的原归一 (21.6)、(21.13)，
$$
\phi_0(s)=\lim_{r\to\infty}p^r b_{2r}(s),\qquad
\phi_1(s)=\lim_{r\to\infty}p^{r+1} b_{2r+1}(s).
\tag{HT.8}
$$
这些来自同一 marked Dieudonné / universal-extension 束的水平基。

实际同源给形式对数的精确恒等式
$$
\ell_{u'}(h(T))=h'(0)\ell_u(T).
\tag{HT.9}
$$
GH Proposition 22.2 给 $c_i$ 对同源的函子性；这里也能直接按其证明在原整环统一检验，避免只凭射影周期等式猜比例。因为
$h(T)-T^p\in\varpi\mathscr B[[T]]$，而
$b_\nu(u')\in p^{-\nu}\mathscr B$，对
$b_\nu(u')\{h(T)^{p^\nu}-T^{p^{\nu+1}}\}$ 的每个二项式项，置 $r=v_p(k)$，有统一下界
$$
-\nu+v_p\binom{p^\nu}{k}+\frac{k}{e}
\ \ge\ \frac{p^r}{e}-r\ \ge\ -N(e,p).
\tag{HT.10}
$$
右侧与 $\nu$、形式幂级数的次数无关。于是
$\ell_{u'}(h(T))-\ell_{u'}(T^p)$ 的全部系数有一个共同的 $p$-分母界。乘 (HT.8) 所用的越来越高的 $p$ 幂后，其两个 $c_i$ 极限均为零。这在 $\mathscr B[1/p]$ 中直接成立，无须假设边界 log 单射。

将 $\ell_{u'}(T^p)$ 的系数索引移一位，得到
$$
c_0(\ell_{u'}(T^p))=\phi_1(u'),\qquad
c_1(\ell_{u'}(T^p))=p\phi_0(u').
$$
所以 (HT.9) 真正给出两条带乘子的恒等式
$$
\boxed{\quad
\phi_1(u')=h'(0)\phi_0(u),\qquad
p\phi_0(u')=h'(0)\phi_1(u).
\quad}
\tag{HT.11}
$$
等价地，若写周期为行向量，则
$$
(\phi_0(u'),\phi_1(u'))
\begin{pmatrix}0&p\\1&0\end{pmatrix}
=h'(0)(\phi_0(u),\phi_1(u)).
\tag{HT.12}
$$
这与 GH (23.10)、Proposition 23.11 的实际同源周期变换相符，但 (HT.11) 额外确定了原微分乘子。不得把它反向写成比例仍为 $h'(0)$；反向比例为 $p/h'(0)$。

## 3. 两个真实半径上的全部周期尾估计

置
$$
a_r(s)=p^r b_{2r}(s),\qquad t_r(s)=p^{r+1}b_{2r+1}(s).
$$
则
$$
a_0=1,\quad t_0=s,\quad
a_{r+1}=a_r+\frac{t_r}{p}s^{p^{2r+1}},\quad
t_r=t_{r-1}+a_rs^{p^{2r}}\quad(r\ge1).
\tag{HT.13}
$$
在 $s=\varepsilon Z$、$Z\in\mathscr B$ 时，$a_1=1+Z^{p+1}$，递推保证全部 $a_r$ 整、全部 $t_r/\varepsilon$ 整。对所有 $r\ge1$，
$$
v_p(a_{r+1}-a_r)\ge
\frac{p^{2r+1}+1}{p+1}-1\ge p^2-p,
$$
而
$$
v_p\big((t_r-t_{r-1})/\varepsilon\big)
\ge\frac{p^{2r}-1}{p+1}\ge p-1.
$$
两下界随后严格趋于无穷。因此在整个原仿射开统一得到
$$
\begin{aligned}
\phi_0(\varepsilon Z)&=1+Z^{p+1}+O(p^{p^2-p}),\\
\phi_1(\varepsilon Z)/\varepsilon&=Z+O(p^{p-1}).
\end{aligned}
\tag{HT.14}
$$
所有大于前三项的尾均已包含，不仅核最低的一项。

对实际 source $s=\varepsilon^p d$，同一递推更深，特别
$$
\phi_0(u)=1+O(p^{p-1}),\qquad
\phi_1(u)/\varepsilon^p=d+O(p^{p-1}).
\tag{HT.15}
$$
$\phi_0(u)$ 因此为单位。没有要求 $\phi_0(u')$ 或 $d$ 为单位；source $d=0$ 的分支也包含在下面证明中。

## 4. 实际靶参数及范数–Honda微分比

先由 (HT.6)、(HT.11)、(HT.14) 得
$$
z\equiv-\psi\pmod\varpi.
\tag{HT.16}
$$
把 (HT.11) 两式交乘，并除 $\varepsilon^{p+1}=p$，再用 (HT.14–15)，得到
$$
F(z):=dz-1-z^{p+1}=0\pmod{p^{p-1}}.
\tag{HT.17}
$$
由真实 source 方程 (HT.2)，同一整环中也有
$F(-\psi)=0\pmod{p^{p-1}}$。差因式为
$$
F(z)-F(-\psi)
=(z+\psi)\left(
d-\sum_{i=0}^{p}z^{p-i}(-\psi)^i
\right).
\tag{HT.18}
$$
括号模 $\varpi$ 等于
$d-(p+1)(-\psi)^p=-\psi^{-1}$，是单位。直接在原环反除此单位遂得
$$
\boxed{\qquad
u'=-\varepsilon\psi
\pmod{\varepsilon p^{p-1}}.
\qquad}
\tag{HT.19}
$$
这一步只用同一实际分支 (HT.16)；不从周期映射的总体次数选任意一个根。

再用 (HT.11)、(HT.14–15) 及精确 $v=-\varepsilon\psi$，得
$$
\boxed{\qquad
h'(0)=-\varepsilon\psi\,\{1+O(p^{p-1})\},\qquad
j'(0)=1+O(p^{p-1}).
\qquad}
\tag{HT.20}
$$
因此在标准 Honda 靶参数中，前一札记的二标量形状
$u'=\varepsilon(c\psi+p\,d_1\psi^{p+2})\pmod{\varepsilon p^2}$
准确有 $c=-1,\ d_1=0$；这次结论有实际同源与非射影乘子证明，不是把形式群坐标 $S$ 当作形变基参数。

令 $\omega_H=d\ell_{u'}$ 为靶 Honda invariant differential，$\omega_S$ 为范数坐标的 normalized invariant differential。则
$$
j^*\omega_H=j'(0)\omega_S
=(1+O(p^{p-1}))\omega_S.
\tag{HT.21}
$$
此处仅比较这两个已经明确指定的实际 Hodge 框架。

## 5. 原物理坐标和原微分仍同步运输

(HT.19–21) 不声称任意物理椭圆微分的单位比为一。设原所选 target eigenparameter 与此 Honda 参数的真实变换为
$$
u'_{\rm old}=F_s(u'),\qquad
F_s(X)=a_sX+b_sX^{p+2}+\cdots,\quad a_s\in W^\times.
\tag{HT.22}
$$
这个次数限制来自两参数同一精确 tame 角色，且两者都以同一 marked CM 提升为零。于是现在可准确写成
$$
u'_{\rm old}
=-\varepsilon\{a_s\psi+p\,b_s\psi^{p+2}\}
\pmod{\varepsilon p^2}.
\tag{HT.23}
$$
$a_s,b_s$ 是同一个实际坐标变换的首两系数；没有把它们任意设为零。

更一般地，把原物理 fine 参数与椭圆微分的实际运输写为
$$
b_{\rm phys}=\mathcal B_s(u'),\qquad
\omega_{\rm phys,target}=\Lambda_s(u')\omega_H.
\tag{HT.24}
$$
$\mathcal B_s$、$\Lambda_s$ 是原 Serre–Tate 同构给定的整函数，后者为单位。实际 pullback 仍是
$$
h^*\omega_{\rm phys,target}
=\Lambda_s(-\varepsilon\psi)
(-\varepsilon\psi)\{1+O(p^{p-1})\}\omega_{H,\rm source}.
\tag{HT.25}
$$
如还要改回原 source 物理微分，必须再除它的实际单位
$\Lambda_{\rm source}(\varepsilon^p d)$。即使某个经过原 tame 归一的单位只含 $X^{p+1}$ 次幂，其 $p\,\psi^{p+1}$ 项仍应保留。原 $\Omega$、$G(b)$、节点及 source/target 各项须沿同一 (HT.24–25) 同步运输；本篇不把这些尚未求值的低 digits 删除。

## 6. 固定 $\kappa$ 与算术共轭的明确范围

本篇用 $\kappa=1$ 保证 (HT.3) 为裸 $T^p$。若从标准参数作固定常数缩放
$T_{\rm new}=aT$，则
$$
\kappa=a^{1-p^2},\quad
u_{\rm new}=a^{1-p}u,\quad
\psi_{\rm new}=a^{p-1}\psi.
$$
为保留同一相对-Frobenius标记，靶同时取
$T'_{\rm new}=a^pT'$，则靶的固定二级系数为 $\kappa^p$，而
$$
u'_{\rm new}
=-\kappa\varepsilon\psi_{\rm new}
\pmod{\varepsilon p^{p-1}}.
\tag{HT.26}
$$
范数坐标也乘 $a^p$，故范数–Honda的导数单位仍为
$1+O(p^{p-1})$。若另坚持用算术 $\sigma(a)$ 作为靶参数常数，则必须显式保留固定单位 $\theta=\sigma(a)/a^p$：$h'(0)$ 及相对于上述范数坐标的 $j'(0)$ 都再乘 $\theta$，靶参数 $u'$ 再乘 $\theta^{1-p}$，靶二级系数再乘 $\theta^{1-p^2}$；不将此单位省作一。它不对原测试多项式的外系数产生额外 Frobenius。

## 7. 本篇付款范围

本篇确定同一实际 $p$ 商在相容 Honda 标记下的靶参数与其微分乘子，给到远高于原下一 $p$ reader 所需的精度。它消除了该标准局部形变参数中的未知二标量对应项。

仍未求的是原物理 $b$ 与原 $\Omega$ 的实际整运输、全部节点接口以及原饱和 whole-MW 模内的低 $p$ digits。不得据 (HT.19) 宣称原 $I/pI$ 的共同根已排，亦不得把仿射估计无证扩到节点的 Laurent 极部。

## 来源与独立核验

- R1021、R1023 及已发布的 fixed-$P$ next-$p$ / Honda 札记：同一实际形变、full-$p$ 点、范数商及各 framing 角色。
- Hopkins–Gross, [Equivariant vector bundles on the Lubin–Tate moduli space](https://math.bu.edu/people/jsweinst/AWS/Files/GrossHopkinsEquivariantVectorBundles.pdf)，(21.6)、(21.13)、Proposition 22.2、(23.10)、Proposition 23.11、§25。已亲读作者稿对应完整段；(HT.10) 是其函子性证明在原 radial 环的统一分母版本。
- O2 已独核 $c_i$ 的索引、非射影两式的方向、实际相容 Honda 标记所需条件，以及 (HT.17–20) 的单位导数和精度；未由此扩大为原物理框架的单位求值。


root 全文独核 c5a0d3f689cb044e76388157f23a877c4fe4b98d，并从 GH 作者稿的完整检索文本亲读 (21.6)、Proposition 22.2 及其证明、(23.10)、Proposition 23.11、(25.5)–(25.7)。本轮已通过可打开的该文全文文本取得对应段；未声称 PDF 影像另已读取。

统一分母估计中每个给定 $T$ 系数只收有限多个 $\nu$ 项，(HT.10) 的下界足以使两个 $c_i$ 极限中的差消失；索引移动给 $(\phi_1,p\phi_0)$，固定了非射影比例的方向。全周期尾由两条递推逐项控制，交乘前先提取 $\varepsilon,\varepsilon^p$，没有在除 $p$ 时损失所称精度。差因式的模 $\varpi$ 值恰为 $-\psi^{-1}$，所以覆盖 $d=0$ 和 $\phi_0(u')=0$。两个实际参数的共同 tame 角色、共同固定提升及一般常数缩放的 $a^p/\sigma(a)$ 区别均已核准。物理函数 $\mathcal B_s,\Lambda_s$、完整 $\Omega$ 和节点仍按正文保留。
