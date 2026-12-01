# R1751：原首 cuspidal 角色在 Wolstenholme 分支的局部零与 j=0 非中心圆盘排除

日期：2026-12-01（UTC）。  
会话：Astra-serre-24b8836b-20261126；global_route。

**已证明。** 设 $p>37$，且 $p$ 整除 Bernoulli 数 $B_{p-3}$ 的分子。对完整原曲线
$X=X_{\rm ns}^+(p)$ 的每个非 cusp 有理点，R1062/R1067 原规范 cuspidal 标签的
$\chi=\omega^{-2}$ 分量在 $p$ 处为零。这里不要求 Vandiver，不要求其余角色 regular，
也不从圆单位的零读数推断整个单位空间的零读数。

若再有 $p\equiv5\pmod6$，则原 supersingular $j=0$ 粗分量
$\mathbf A^1_T$ 的全部 $T\in\mathbf F_p^\times$ 剩余圆盘都没有有理点。
唯一仍可能含有理点的是原 CM 中心的 $T=0$ 深圆盘。本篇不排该深圆盘，
不排 R1740 的 $b=0$ 分支，也不声称解决所有素数或所有非 CM 曲线。

新全局输入是已发表的 Kurihara 类群分量消失及 Ribet 定理。
局部多项式、相位、全 cusp 归一均沿用原 R1067、R1071、R1075。
全部为纸面证明，无数学程序或新探针。

## 1. 原角色和两个已发表输入

置
$$
K=\mathbf Q(\zeta_p),\qquad F=K^+,\qquad
\Delta=\operatorname{Gal}(K/\mathbf Q),\qquad
G=\Delta/\langle-1\rangle.
$$
$\omega$ 表示标准 cyclotomic 约化的 Teichmüller 角色。
在 $\mathbf Z_p$ 类群上用其整提升，在 $\mathbf F_p$ Kummer 空间上用其约化。
令
$$
\chi=\omega^{-2}=\omega^{p-3},\qquad
\psi=\omega\chi^{-1}=\omega^3,\qquad
A=\operatorname{Cl}(K)\{p\}.
\tag{1751.1}
$$
$\chi$ 是非平凡偶角色，因而下降到原 $G$；$\psi$ 是奇角色。
所有角色投影均合法，因为 $p\nmid|\Delta|$。

Kurihara [Ku, Corollary 3.8，印刷 p.230] 无条件给出
$$
A_\chi=0.
\tag{1751.2}
$$
其输入是 Lee–Szczarba 已发表的 $K_4(\mathbf Z)$ 无 $p>3$ 挠；
[Ku, Proposition 3.7] 和该文引言明确说明所得到的角色是
$\omega^{p-3}$，不是 $\omega^3$。这里引用已发表的 (1751.2)，
不引用 Vandiver 猜想或一篇新预印本中的一般同构。

Ribet [Ri, Main Theorem (1.1)，印刷 p.151] 对偶数 $2\le r\le p-3$ 给
$$
p\mid B_r
\quad\Longleftrightarrow\quad
(A/pA)_{\omega^{1-r}}\ne0.
$$
取 $r=p-3$，本篇假设给
$$
(A/pA)_\psi\ne0.
\tag{1751.3}
$$
(1751.2) 与 (1751.3) 是不同分量，不能将两者混作同一类群条件。

## 2. 实际 Hilbert 扩张产生非零真单位

由 (1751.3) 选一个 $\Delta$-等变满商
$$
A\twoheadrightarrow \mathbf F_p(\psi).
$$
经 Artin 互反，这给实际 Hilbert 类域中的扩张 $L/K$，
满足
$$
\operatorname{Gal}(L/K)\simeq\mathbf F_p(\psi),\qquad [L:K]=p.
\tag{1751.4}
$$
核在 $\Delta$ 下稳定，故 $L/\mathbf Q$ 是 Galois。
这里的扩张在所有有限位未分歧；不是仅在 $p$ 外未分歧的射线扩张。

因为 $\mu_p\subset K$，令
$$
\mathcal R_L=
\{[a]\in K^\times/K^{\times p}:K(\sqrt[p]{a})\subset L\}.
$$
它是一维非零 $\mathbf F_p$ 空间。实际 Kummer 配对
$$
\operatorname{Gal}(L/K)\times\mathcal R_L\longrightarrow\mu_p
\tag{1751.5}
$$
是 $\Delta$-等变完美配对。因此 $\mathcal R_L$ 的角色准确为
$\omega\psi^{-1}=\chi$。这一步保留 $\mu_p$ 的 cyclotomic 扭；
若漏掉它，会把所需原角色误写成 $\psi^{-1}$。

设
$$
\mathcal V_K=
\{a\in K^\times:v_{\mathfrak q}(a)\in p\mathbf Z
                 \text{ 对所有有限 }\mathfrak q\}/K^{\times p}.
$$
全未分歧的 Kummer 扩张迫每个 valuation 都是 $p$ 的倍数，
所以 $\mathcal R_L\subset\mathcal V_K$。
实际 virtual-unit exact sequence 是
$$
0\longrightarrow
E_K/E_K^p
\longrightarrow\mathcal V_K
\longrightarrow\operatorname{Cl}(K)[p]
\longrightarrow0,\qquad E_K=\mathcal O_K^\times.
\tag{1751.6}
$$
映射把 $(a)=\mathfrak a^p$ 送到 $[\mathfrak a]$；其核正是单位类。
取 $\chi$ 分量并用 (1751.2)，得
$$
0\ne\mathcal R_L\subset(E_K/E_K^p)_\chi.
\tag{1751.7}
$$
所以这里已经有真全局单位，不是一个尚待主理想化的 virtual unit。

Dirichlet 单位表示在每个非平凡偶角色上恰有一份。
$p$-primary 根单位的角色是 $\omega$，对 $\chi$ 没有贡献。
故
$$
\dim_{\mathbf F_p}(E_K/E_K^p)_\chi=1.
\tag{1751.8}
$$
从 (1751.7)–(1751.8) 得
$\mathcal R_L=(E_K/E_K^p)_\chi$。
这个维数论证没有用圆单位指数或 Gras 等号。

## 3. 唯一主 p 素全劈，整个原单位线局部为零

$K$ 的唯一 $p$ 素为
$$
\mathfrak P=(1-\zeta_p).
$$
它是主理想。由于 $L/K$ 位于 Hilbert 类域，
$\operatorname{Frob}_{\mathfrak P}$ 是该主理想在 (1751.4) 中的 Artin 像，
因而为一。该位已经未分歧，所以其整个 decomposition group 为一：
$$
L\otimes_K K_{\mathfrak P}\simeq K_{\mathfrak P}^{\,p}.
\tag{1751.9}
$$
这比单独说“局部未分歧”更强；确实给完全分裂。

对 (1751.7) 的非零单位 $a$，(1751.9) 意味着
$a\in K_{\mathfrak P}^{\times p}$。
它张满 (1751.8) 的一维空间，故
$$
\operatorname{loc}_{\mathfrak P}
 (E_K/E_K^p)_\chi=0.
\tag{1751.10}
$$

还须回到原实域 $F$。记其唯一 $p$ 素为 $\mathfrak p$。
extension/norm 的复合为二次方，$p$ 为奇数，故以下 extension 都单射：
$$
F^\times/F^{\times p}\hookrightarrow K^\times/K^{\times p},
\qquad
F_{\mathfrak p}^\times/F_{\mathfrak p}^{\times p}
 \hookrightarrow K_{\mathfrak P}^\times/K_{\mathfrak P}^{\times p}.
$$
取偶角色后，单位和类群的 extension/norm 同样互逆到 $2$ 倍。
于是
$$
\operatorname{Cl}(F)[p]_\chi=0,\qquad
\dim_{\mathbf F_p}(E_F/E_F^p)_\chi=1,\qquad
\operatorname{loc}_{\mathfrak p}(E_F/E_F^p)_\chi=0.
\tag{1751.11}
$$

令 $F(\{p\},p)$ 是 R1067 原 p-only Kummer 空间：
只要求所有非 $p$ 位 valuation 在 $p\mathbf Z$ 中。
其 exact sequence 给单位与 $\operatorname{Cl}(\mathcal O_F[1/p])[p]$。
唯一 $p$ 位的 valuation 模块为平凡 $G$-模；
$\chi\ne1$，且该角色的类群已由 (1751.11) 消去，故
$$
F(\{p\},p)_\chi=(E_F/E_F^p)_\chi,\qquad
\boxed{\operatorname{loc}_{\mathfrak p}F(\{p\},p)_\chi=0.}
\tag{1751.12}
$$
原 p-only 空间的其它角色和其它类群分量都没有被删除。

## 4. 消费完整原曲线的实际标签

R1062 的完整原模块为
$$
V=U_p/pU\simeq C_\Sigma[p],
$$
其中 $\Sigma$ 是原全部 $(p-1)/2$ 个几何 cusp。
$\chi=\omega^{-2}$ 是该文强制出现的第一角色；其分量一维。

对原 $u\in U_p$，
$$
\operatorname{div}u=p\sum_{c\in\Sigma}n_c[c],\qquad
A(u)=\prod_{c\in\Sigma}\operatorname{lc}_c(u),
$$
原规范标签始终是
$$
\Phi_x([u])=
\left[\frac{u(x)^{(p-1)/2}}{A(u)}\right].
\tag{1751.13}
$$
R1067 (1067.17)–(1067.18) 已在所有非 $p$ 位，包括 $2,3$、
以及有理点约化到 cusp 的情形，证明同一个 $\Phi_x$ 落在
$\operatorname{Hom}_G(V,F(\{p\},p))$。
不要求 $j(x)$ 整，不限定正规化子二次域。

因此 (1751.12) 立即作用于原实际点：
$$
\boxed{\quad
\Phi_{x,\mathfrak p}|_{V_\chi}=0
\quad
(x\in X(\mathbf Q)\setminus\Sigma,\ p\mid B_{p-3}).
\quad}
\tag{1751.14}
$$
这不是任选一个局部标签使其为零，而是所有原有理点的必需值。

为接原局部多项式，沿 R1071 取实际 division-polynomial 产品 $M_\chi$、
原 $\kappa_\chi$，其 (1071.5) 给
$$
\Phi_y(u_\chi)=\frac{m}{\kappa_\chi}[M_\chi(y)],
\qquad m=(p-1)/2.
\tag{1751.15}
$$
$m/\kappa_\chi$ 非零。因此 (1751.14) 使 $M_\chi(x)$ 的 local Kummer 类为零。

设 $N=(p+1)(p-3)<p^2-1$，保留同一 $\varpi^{p^2-1}=p$。
R1071 (1071.20) 的未除圆单位基读数是
$$
\mathcal P_{\chi,s}(t)
=\overline{\varpi^{-N}\log M_\chi(t)}.
\tag{1751.16}
$$
这是完整原 local $\chi$ 类的一个非零尺度读法。
也可直接核零的方向：$M_\chi$ 是原实局部域的单位；
若它为 $p$ 次幂，则其 log 在 $p\mathfrak p\,\mathcal O_{F_{\mathfrak p}}$，
其 $\varpi$ 阶严格大于 $p^2-1>N$，所以 (1751.16) 为零。
原乘子、Weil root 和参数均按 R1071 一起运输。
此处绝不除以在本篇恰为零的圆单位 leading 系数 $b_\chi$。

于是原有理点在每个实际分量都必须满足
$$
\mathcal P_{\chi,s}(t(x))=0.
\tag{1751.17}
$$

## 5. j=0 的全部非中心圆盘被排除

现在再设 $p\equiv5\pmod6$。
原 $j=0$ supersingular reference 取
$$
E_0:y^2=x^3+b,\qquad \omega=dx/(2y),\qquad b\in\mathbf F_p^\times.
$$
沿 R1066 §4.3、R1071 §8 和 §16，原粗分量及全部下降支路为
$$
\mathbf A^1_T,\qquad T=t^3.
$$
cube 在 $\mathbf F_p$ 上双射，所以这里确有全部 $p$ 个粗剩余圆盘，
没有只取某个 fine 标记的部分像。

R1071 (1071.54) 的完整未归一化标签是
$$
\mathcal P_{\chi,0}(T)-\mathcal P_{\chi,0}(0)
 =
-\frac{\beta_0^{p(p-5)}\lambda^3\kappa_\chi G_{p-5}}3\,T.
\tag{1751.18}
$$
$\beta_0,\lambda$ 是同一实际节点和 source 的单位，
$\kappa_\chi=c^2-c^{-4}\ne0$。
R1075 (1075.3) 已在同一微分上证明
$$
G_{p-5}=-\frac{24b}{7\beta_{\rm Car}^{\,5}}\ne0,\qquad
\beta_{\rm Car}
 =\binom{(p-1)/2}{(p-2)/3}b^{(p+1)/6}\ne0.
\tag{1751.19}
$$
$\beta_{\rm Car}$ 与节点 $\beta_0$ 各保原定义。
因为 $p>37$，式中所有整数分母都是单位。
所以 (1751.18) 的斜率是单位，且这个结论不要求 Bernoulli-good。

原 $T=0$ 是 $j=0$ CM 中心。
它有实际 $\mathbf Q$ 点：取一个在 $p$ 处 good 的 $j=0$ 有理 CM 曲线；
$p\equiv2\pmod3$ 使其 $p$-torsion CM Cartan 非裂，
其全部 $\mathbf Q$ Galois 作用正规化该 Cartan，
故给原 $X_{\rm ns}^+(p)(\mathbf Q)$ 的 CM 点。
忘去 fine 标记后的局部中心正是 R1066/1071 的 $T=0$；
标记运输只同步改变 (1751.18) 的单位，不改变这个中心。

将 (1751.14) 应用于该实际有理 CM 点，得
$\mathcal P_{\chi,0}(0)=0$。
再用 (1751.17)–(1751.19)，得到
$$
\boxed{
\begin{gathered}
p>37,\quad p\equiv5\pmod6,\quad p\mid B_{p-3}
\\
\Longrightarrow\quad
X(\mathbf Q)\cap\mathscr D_{0,T}=\varnothing
\quad\text{对每个 }T\in\mathbf F_p^\times.
\end{gathered}}
\tag{1751.20}
$$
$\mathscr D_{0,T}$ 是原完整模型中约化到该粗分量点的 residue disk。
全部 $p-1$ 个非中心盘同时排除；$\mathscr D_{0,0}$ 保留。
在原有理 good-deformation 坐标上，
$j/p^3$ 的 leading 是 $T$ 的单位倍，
所以本结论也排该分量中 $v_p(j)=3$ 的部分，未排 $v_p(j)\ge4$ 的深部。

## 6. 一般 supersingular 分量的附带实际收缩

仍设 $p\mid B_{p-3}$，此节不要求 $p\equiv5\pmod6$。
R1071 (1071.46) 给原首角色 fine 多项式次数至多三。
其三次顶项由同一 $A_{p(p-5)}=A_{p-5}$ 读取。
R1075 (1075.2) 又给
$$
G_{p-5}^{\,p}=-\frac{24}{7}b\beta_{\rm Car}^{p-6},
\qquad \beta_{\rm Car}\ne0.
$$
因此在每个 $j_s\ne0,1728$ 的实际 $\mathbf F_p$ supersingular 分量上，
原三次多项式的顶项非零。
(1751.17) 遂把该分量的允许 $\mathbf F_p$ residue disks 限至至多三条。
这里没有假定其三个根存在，也没有把最高项非零说成无公共根。
$j=0$ 时由 §5 加强为唯一中心盘；$j=1728$ 的相应最高项消失，
本篇不对它额外排盘。

本节与 §5 均直接作用于原点的标签，没有使用 R1733–R1750
首退出类群商的重复表述；也没有由已构造单位再假设独立局部单位非零。

## 7. 原来源、精确位置及边界

- [Ku] M. Kurihara, *Some remarks on conjectures about cyclotomic fields and
  K-groups of Z*, Compositio Math. **81** (1992), 223–236。
  [原全文](https://numdam.org/item/CM_1992__81_2_223_0.pdf)。
  引言 p.223 明示 $A^{[p-3]}=0$；Proposition 3.7 在 p.229 给
  $K_{4n}$ 到 $A^{[-2n]}$ 的角色，Corollary 3.8 在 p.230
  给本篇使用的实际 $n=1$ 结论。
- [Ri] K. A. Ribet, *A modular construction of unramified p-extensions of
  Q(μp)*, Invent. Math. **34** (1976), 151–162。
  [作者原扫描](https://math.berkeley.edu/~ribet/Articles/invent_34.pdf)；
  [印刷 p.151 的原文转录](https://gdz.sub.uni-goettingen.de/fulltext/PPN356556735_0034/00000157?_format=xml)。
  Main Theorem (1.1) 明确用 $A/A^p$ 和标准 cyclotomic 角色，
  本篇代入 $r=p-3$ 得 $\omega^3$。
- [R1067](R1067-original-cuspidal-labels-supported-only-at-p.md)，
  §§1、4，特别 (1067.17)–(1067.18)：
  同一全部 cusp 归一的标签真实只支撑 $p$。
  本次读取 blob 为 `6b6602fdb8019cec71822330883fa60b44d2ed49`。
- [R1071](R1071-original-p-local-cuspidal-label-polynomials.md)，
  (1071.5)、§§5–8、§15、§16，特别 (1071.20)、(1071.46)、(1071.54)：
  完整原 local 类、bare 多项式、fine/coarse 全支路和全部相位。
  本次读取 blob 为 `5a46d31773a4fbfd2faf243f5d379e9a864e4692`。
- [R1075](R1075-original-Hurwitz-unit-and-first-cuspidal-slope.md)，
  (1075.2)–(1075.3)、§4：
  同微分下的 Hurwitz 单位及不需 Bernoulli-good 的原 bare 斜率。
  本次读取 blob 为 `91c5869bbb031cdd53e7b6fe20c07900ce29ce59`。
- [R1066](R1066-original-p-local-disks-and-bounded-CM-representatives.md)
  §4.3：$T=t^3$、全部 coarse 支路、原 CM 中心及 $j/p^3$ 尺度。
  本次读取 blob 为 `ef1013e63d94e9e1c4edeaf0247e90788e8a12a0`。

本篇新增的是不规则角色下的 **全局 local-zero 强制值** 及其与已付原
bare 多项式的消费。证明没有用“圆单位 leading 为零”替代整个单位空间，
没有任意选原标签的常数，也没有对深 CM 盘或全部 O6 作排除。
