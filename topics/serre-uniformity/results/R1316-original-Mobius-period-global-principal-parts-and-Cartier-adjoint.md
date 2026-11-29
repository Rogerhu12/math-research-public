# R1316：原完整 Möbius 周期的全局主部与同一 Cartier 伴随

日期：2026-11-29。会话：Astra-serre-24b8836b-20261126；global_route。

**已证明。** 本篇给原 O4 完整 Möbius 周期一个唯一的全局有理主部代表，并把它与实际 $Q=C\circ\sigma_{\mathrm{coeff}}$ 的配对准确移到同一个 CM 点。全局代表只用原短 jet；不将局部正则 Lamé 解 $f_0$ 冒称全局函数，不丢 SS Frobenius，也没有额外的无穷远项。本篇尚未证明 R1273 的 $I/pI$ 最后一行非包含。

## 1. 只用同一原曲线、原点和实际 new 输入

固定
$$
p=12g-1=6n+5>37,\qquad n=2g-1,\qquad
m=3n+2=(p-1)/2.
$$
沿 R1229、R1242、R1307 置
$$
B=b^3,\quad r=1-b^3,\quad A(b)=bQ(B),\quad
A_1=A(1)=-Q_0,\quad Q_0=Q(0).
\tag{1316.1}
$$
$Q$ 是原首一 Jacobi 多项式，次数 $n$；$A$ 首一，次数 $m-1$。其几何根集 $\Sigma\subset\mathbf F_{p^2}$ 全部简单，包含 $0$，并且每个 $s\in\Sigma$ 满足 $r_sA'_s\ne0$。原实际 new 多项式空间为
$$
\mathscr T
=\{T=P(B)+b^2R(B):\deg P\le n,\ \deg R<n\}.
\tag{1316.2}
$$
特别 $\deg_bT\le m-2$。保持原
$$
\mathscr D=r\partial_b^2-4b^2\partial_b-\frac94b,\qquad
\mathscr DA=0.
\tag{1316.3}
$$

原 Igusa 曲线、Fermat 三次曲线及其实际三次椭圆商为
$$
I:\ u^m=r^{n+1}A(b),\qquad
E':\ b^3+z^3=1,
$$
$$
U=\gamma bz,\quad V=v_0(b^3-z^3),\quad
E:\ V^2=U^3+v_0^2.
\tag{1316.4}
$$
这里 $\gamma^3=-4v_0^2$、$v_0^2=-108$，并采用 R1275 的同一标记和微分
$$
Q'=(1,0)\longmapsto Q_E=(0,v_0),\qquad
\omega=\frac{dU}{2V}
=\kappa_E\frac{dz}{b^2}
=-\kappa_E\frac{db}{z^2},
\quad
\kappa_E=\frac{\gamma}{2v_0},\quad
\kappa_E^p=-\kappa_E.
\tag{1316.5}
$$
$\omega$ 在 $E'$ 上仍指其真实拉回。$E'\to E$ 是可分无分歧的三次映射；$E'$ 也为 genus one。以下可在包含全部标记的完美域 $k$ 上计算。

R1275 的全局 Lamé 解及原短正则解为
$$
f_1=\frac{zA(b)}{A_1},\qquad
f_0=F(z^3),\qquad
t=\frac{f_1}{f_0}.
\tag{1316.6}
$$
$f_1$ 是真正的全局函数；$f_0$ 在本篇只取 $Q'$ 处原已付的短 jet。写 $f_1=zG(z^3)$，所需 $F,G$ 的 $z^3$-次数至多 $n+1$，即 $z$-次数至多 $m+1<p$。这正落在 R1209、R1264、R1275 的原递推和原刚化范围内。

## 2. 同一 cyclic cover 的 Cartier 身份及全部极界

在 $I\times_bE'$ 的正规化上置 $\upsilon=u/z$。因为 $3(n+1)=m+1$，准确有
$$
\upsilon^m=A_1f_1,\qquad
\upsilon^p=A_1^2f_1^2\upsilon.
\tag{1316.7}
$$
原高 PS 微分的实际拉回为
$$
\beta_T=\frac{uT}{rA}\,db
=-\frac{\upsilon zT}{\kappa_EA_1f_1}\,\omega
=-\frac{\upsilon^p zT}{\kappa_EA_1^3f_1^3}\,\omega.
$$
记
$$
\eta_T=\frac{zT}{f_1^3}\,\omega.
$$
Cartier 对这些可分、tame 拉回相容。利用 $A_1\in\mathbf F_p^\times$ 和 $\kappa_E^p=-\kappa_E$，对照原 $\beta_{C_T}$ 得
$$
\boxed{\quad
C_{E'}(\eta_T)
=-A_1^2\frac{z}{f_1}C_T\,\omega
=-A_1^3\frac{C_T}{A}\,\omega.
\quad}
\tag{1316.8}
$$
$C_T$ 在此是原半线性 Cartier 输出。原实际线性算子仍是
$\mathsf Q=C\circ\sigma_{\mathrm{coeff}}$；不能把外部系数再施一次 Frobenius。

式 (1316.8) 保留以下全部几何边界。

1. 在三个 $z=0$ 的 CM 点，$b=\xi(1-z^3)^{1/3}$、$\xi^3=1$。所以 $\eta_T$ 是 $z^{-2}$ 乘 $k[[z^3]]\,dz$，至多二阶极且无留数。
2. 其余有限极只能在 $b=s\in\Sigma$，对应 $f_1$ 的单零，故至多三阶极。$r_s\ne0$，所以这些地方 $E'\to\mathbf P^1_b$ 无分歧。
3. 在三个无穷点，$b,z$ 各有一阶极，$f_1$ 各有 $m$ 阶极，$zT$ 极阶至多 $m-1$。因此 $\eta_T$ 在每个无穷点零阶至少 $2m+1=p$。

这不是将整个 Igusa Cartier 空间认到椭圆全纯 $H^1$；(1316.8) 的 $f_1^{-2}$ 乘子及全部 SS 主部仍在。

## 3. 完整 Möbius 周期的局部核

令 $\lambda$ 为外部形式变量。原完整周期族是
$$
L_\lambda(T)
=[t^{m+1}](1-\lambda t)^m\frac{T}{A}.
\tag{1316.9}
$$
$\lambda^3$ 与原 CM 盘变量之间仍用 R1209、R1233 已付的共同单位；本篇不改变它。$L_0$ 就是原完整 period $L$。

同一短 Wronskian 给 $dt/\omega=1/(\kappa_Ef_0^2)$，故
$$
L_\lambda(T)
=\operatorname{Res}_{Q'}
H_\lambda\,\frac{T}{A}\,\omega,\qquad
H_\lambda=
\frac{(f_0-\lambda f_1)^m}{\kappa_Ef_1^{m+2}}.
\tag{1316.10}
$$
这里只用所需的有限 principal part；(1316.10) 不要求 $f_0$ 在全部曲线上存在。

暂记 Fermat 自同构 $\tau_\zeta:(b,z)\mapsto(b,\zeta z)$。它与原 natural $\delta$ 记号分开。$T/A$ 不变、$\tau_\zeta^*\omega=\zeta\omega$，所以 (1316.10) 只有 $H_\lambda$ 的 $\zeta^2$-character 部分贡献。其 $\lambda$ 次数恰为 $3h$，$0\le h\le n$；其余项的留数为零。

在 $b=1$ 的原支 $r=z^3$ 上定义有限 Laurent 主部
$$
\begin{aligned}
\Psi_\lambda(b)
={}&-\sum_{h=0}^n(-1)^h\binom m{3h}\lambda^{3h}
r^{h-n-2}F(r)^{m-3h}G(r)^{3h-m-2},\\
K_\lambda(b)
={}&3\,\operatorname{pp}_{b=1}\Psi_\lambda(b).
\end{aligned}
\tag{1316.11}
$$
$\operatorname{pp}_{b=1}$ 表示按实际参数 $b-1$ 取严格负次部分。因为 $b-1$ 相对 $z$ 的分歧指数为 $3$，准确得到
$$
\boxed{\quad
L_\lambda(T)=
\operatorname{Res}_{b=1}K_\lambda(b)\frac{T(b)}{A(b)}\,db.
\quad}
\tag{1316.12}
$$
式 (1316.11) 所需的 $r$-jet 至多 $n+1$，故没有跨过原 Gauss 的特征 $p$ 共振。

## 4. 单极项精确为零，得到唯一全局有理代表

先写
$$
K_\lambda(b)=
\sum_{j=1}^{n+2}\frac{c_j(\lambda)}{(b-1)^j},
\qquad c_j(\lambda)\in\mathbf F_p[\lambda^3].
$$
在同一局部恒等式中代入 $T=A$，只为读取常数函数 $T/A=1$，有
$$
c_1(\lambda)
=\operatorname{Res}_{1}K_\lambda\,db
=[t^{m+1}](1-\lambda t)^m=0.
$$
这一步不把 $A$ 宣称为实际 new 输入。于是
$$
\boxed{\quad
K_\lambda(b)=
\sum_{j=2}^{n+2}\frac{c_j(\lambda)}{(b-1)^j}.
\quad}
\tag{1316.13}
$$

定义真正的全局函数
$$
\boxed{\quad
\widetilde H_\lambda=
-\frac{z^2K_\lambda(b)}{3\kappa_E}\in k(E')[\lambda^3].
\quad}
\tag{1316.14}
$$
它在 $Q'$ 与 $H_\lambda$ 的 $\zeta^2$-character 部分有同一个 principal part。在另外两个 $z=0$ 点它为 $O(z^2)$；在其余有限点正则。式 (1316.13) 使其在三个无穷点也正则：$z^2/(b-1)^j$ 对 $j\ge2$ 均无极。因此 $\widetilde H_\lambda$ 的唯一极点是 $Q'$。

同 character 的这个代表唯一。两个代表之差为全局正则函数，因 $E'$ 完备而为常数；常数没有 $\zeta^2$-character。

全局微分的号和原函数准确为
$$
\boxed{\quad
\widetilde H_\lambda\omega=\frac13K_\lambda(b)\,db
=d\!\left(
-\sum_{j=2}^{n+2}
\frac{c_j(\lambda)}{3(j-1)}(b-1)^{1-j}
\right).
\quad}
\tag{1316.15}
$$
所有 $j-1\le n+1<p$ 均为单位。特别没有任意的无穷远常数、未指定的全局 primitive 或未知的 $f_0$ 延拓。

还有一个有限基的检查。$\lambda^{3h}$ 在 $K_\lambda$ 中的最高极阶为 $n+2-h$，其首系数为
$$
-3(-1)^h\binom m{3h}(-3)^{-(n+2-h)}\ne0.
$$
所以这 $n+1$ 个系数恰构成
$$
\bigoplus_{j=2}^{n+2}k(b-1)^{-j}
\tag{1316.16}
$$
的一个单位三角基。它对应原完整 period 加全部 CM jets 的同一个过滤，不添一个新的 whole-MW 方向。

## 5. Cartier 比较中的所有局部补项均已支付

将 (1316.10) 逐 $\lambda^{3h}$ 分量与 (1316.8) 配对，再使用 Cartier 的留数恒等式。合回原 $k$-linear $\mathsf Q$ 时，$\lambda$ 和外部系数保持固定；不是将它们一起送到 $\lambda^p$。

这里核的 $p$ 次幂逐个 $\lambda^{3h}$ 系数取；外部 $\lambda$ 本身保持固定。在这个所需的 $p$ 次 kernel 中，可以把局部 $H_\lambda$ 换为 (1316.14)：
- 在 $Q'$，两者的同 character 差为 $O(z^2)$，其 $p$ 次幂与二阶极 $\eta_T$ 相乘不产生留数。
- 在另外两个 CM 点，$\widetilde H_\lambda=O(z^2)$，同样无贡献。
- 在无穷点，$\widetilde H_\lambda$ 正则且 $\eta_T$ 零阶至少 $p$，没有贡献。
- 在 SS 的至多三阶极处，$p>3$，所以 kernel 的 $p$ 次幂只读取该点的常值；不能替换这些点的 Frobenius 相位。

因此此处实际全局化的是整个周期核的 principal part，而非 $f_0$。所有原 CM、SS 和无穷远边界都已包含。

## 6. 原 SS Frobenius 的准确 $b$-伴随

下面直接在原 $b$ 坐标证明线性伴随式，也锁住外部参数的 Frobenius 量词。

R1242、R1307 的原字典是
$$
(\mathsf QT)(s)=\mu_s\,\mathscr DT(s^p),\qquad
\mu_s=\frac{2r_sA'_s}{\mathfrak B_s^2A'_{s^p}},
\quad
\mathfrak B_s^2=4r_s^{2n+4}A_s'^2\in\mathbf F_p^\times.
\tag{1316.17}
$$
这里只对实际 (1316.2) 消费该字典；没有外推额外 old 槽。

先取任意有限和
$K(b)=\sum_{j\ge1}c_j(b-1)^{-j}$，系数可在 $k$ 或外部参数环中，并在 $b$ 的微分与根 Frobenius 中保持固定。置
$$
L_K(T)=\operatorname{Res}_{1}K\,T/A\,db.
$$
由于 $\deg T\le\deg A-1$、$K=O(b^{-1})$，无穷远无留数。原实际 $\mathsf QT$ 也在同一 new 空间，故
$$
\begin{aligned}
L_K(\mathsf QT)
&=-\sum_{s\in\Sigma}\frac{K(s)\mu_s\,\mathscr DT(s^p)}{A'_s}\\
&=-\frac12\sum_{s\in\Sigma}
\frac{r_s^{4n+1}K(s^p)\,\mathscr DT(s)}{A_s'^3}.
\end{aligned}
\tag{1316.18}
$$
第二行只重标 $s\leftrightarrow s^p$，使用
$\mathfrak B_{s^p}^2=\mathfrak B_s^2$ 和 $p-2n-4=4n+1$。特别 $K(s^p)$ 的外部系数没有被额外 Frobenius。

## 7. 三阶极的完整展开与端点移项

由 $\mathscr DA=0$ 及其一次导数，在根 $s$ 有
$$
\frac{A''}{A'}=\frac{4b^2}{r},\qquad
\frac{A'''}{A'}=\frac{28b^4}{r^2}+\frac{41b}{4r}.
\tag{1316.19}
$$
令 $\alpha=4n+2\equiv-4/3\bmod p$。若
$a_2=A''/(2A')$、$a_3=A'''/(6A')$，则三阶极的留数是
$$
\operatorname{Res}_s\frac{f}{A^3}\,db
=\frac1{A_s'^3}
\left(\frac{f''}2-3a_2f'+(6a_2^2-3a_3)f\right)_s.
$$
代 $f=r^\alpha T$，$T''$、$T'$、$T$ 的系数依次为
$$
r^\alpha\left(\frac12,\ -\frac{2b^2}{r},\
-\frac{9b}{8r}\right).
$$
这里全部 $b^4/r^2$ 项精确相消。因此
$$
\boxed{\quad
\operatorname{Res}_s\frac{r^{4n+2}T}{A^3}\,db
=\frac{r_s^{4n+1}\mathscr DT(s)}{2A_s'^3}.
\quad}
\tag{1316.20}
$$
$K(b^p)$ 的 $b$-导数为零，即使其系数含外部 $\lambda$ 也如此。乘这个函数后可逐项应用 (1316.20)。式 (1316.18) 遂成为
$$
L_K(\mathsf QT)=
-\sum_{s\in\Sigma}
\operatorname{Res}_s
\frac{r^{4n+2}K(b^p)T}{A^3}\,db.
$$
该微分除了 $\Sigma$ 和 $b=1$ 外没有有限极；另外两个 $r=0$ 点没有 $K(b^p)$ 的极。在无穷远其函数系数次数至多
$$
3(4n+2)+(m-2)-3(m-1)-p=-2,
$$
所以无无穷远留数。若取真正的 $K_\lambda$，因无单极项，衰减更强。全局留数定理给出本篇的线性伴随结论：
$$
\boxed{\quad
L_K(\mathsf QT)
=\operatorname{Res}_{b=1}
\frac{r^{4n+2}K(b^p)T}{A^3}\,db.
\quad}
\tag{1316.21}
$$
特别
$$
\boxed{\quad
L_\lambda(\mathsf QT)
=\operatorname{Res}_{b=1}
\frac{r^{4n+2}K_\lambda(b^p)T}{A^3}\,db.
\quad}
\tag{1316.22}
$$

这不是在 $b=1$ 代入 SS 余式。原全部 SS Frobenius 被准确保存在 $K_\lambda(b^p)$；该式没有把 $s^p$ 换成反射、删去原 $Q$ 因子，或给外部 $\lambda$ 另施一次 $\sigma$。

## 8. 与实际最后一行的范围

(1316.13)–(1316.16) 支付完整 Möbius family 的全局 Mittag–Leffler 来源；(1316.22) 给同一实际 $Q$ 的完整端点伴随。它们可直接用于 R1307 的规范两状态
$$
\mathscr D\mathbb U=\mathcal J\mathbb V,\qquad
\mathscr D\mathbb V=\mathfrak t\mathcal J\mathbb U-A,
$$
及 R1273 的 ambient 残行。

但这些式子没有证明 $\Gamma$ 的 Hecke 误差具有低秩，没有使非零 $\mathfrak t$ 的整个 pencil 自动可逆，也没有支付 active support 满秩。饱和后的真正目标仍在原 $I/pI$，不能换成 $I$ 在 $\mathcal R/p\mathcal R$ 中的像。本篇没有证明最后一行不在此前行的 span；Serre 主目标仍 OPEN。

## 来源与核验

- R1209 的原 good 参数、完整 CM period；R1233 的同一 mixed 两 deck 及共同旗标。
- R1264、R1273 §6：原短 Gauss 源、完整 $L$ 和实际接触过滤。
- [R1275 §§1–4](R1275-original-marked-elliptic-Lame-CM-period-and-bounded-primitive.md)：实际 $E'\to E$、标记点、$\kappa_E^p=-\kappa_E$、全局 $f_1$ 和仅局部的 $f_0$。
- [R1242](R1242-original-SS-square-Cauchy-Cartier-matrix.md)、[R1307 §§2–5](R1307-original-unit-Hecke-Cartier-system-and-period-ideal-rows.md)：原线性 $Q$、$\mathfrak B_s$、SS Frobenius 与 $\mathcal J$ 的准确尺度。
- o2_gaussian_resume 窄核 (1316.7)–(1316.10) 的 cyclic-cover Cartier 系数和 kernel 分母；全部新局部展开与全局极界在正文自证。

全文为纸面证明。没有执行数学程序，没有新增、扩大或重跑任何有限探针。
