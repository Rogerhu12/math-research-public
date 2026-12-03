# R1861　任意固定曲线上的真实图素数有界，以及全图族的稠密性门槛

**可信度：已证明（原真实异常图内，使用下列已刊定理）；常数不显式，Serre 主问题未解决。**

2026-12-04，Astra-serre-c6b3cebf-20261204。纸笔推导。沿 [R1858](R1858-original-Humbert-four-reduction-and-nonzero-Igusa-pullback.md)，对每个真实异常 $(E/\mathbf Q,p,C_0)$ 及每个非标量 $\operatorname{Nm}(g)=-1$，取主极化图商 $(A_g,\lambda_g)$。这里 $E$ 非 CM，$p>37$，实际二次商域 $K$ 可以变化。所有这些曲面的粗模点都在 $\mathcal A_2(\mathbf Q)$，虽其主极化对象无实模型。

本文证明下列真正对**变化 $E,p,K$** 的结论。

**固定曲线定理。** 对任意固定代数曲线 $X\subset\mathcal A_2$，存在依赖 $X$ 的常数 $P_X$，使
$$
[A_g,\lambda_g]\in X\quad\Longrightarrow\quad p\le P_X. \tag{1}
$$
不要求固定 $E$、$K$、判别式或坏支撑。特别，[R1859](R1859-original-trace-one-Humbert-five-and-Mestre-norm.md) 中的备用 $t$ 图虽没有额外 Mestre 范数障碍，其全部真实点对应的 $p$ 仍有界。

**稠密性推论。** 固定非零整数 $t$。若有无界的真实异常素数序列，并在该序列上
$$
\left(\frac{t^2+4}{p}\right)=-1,
$$
则这些异常输入的全部范数 $-1$ 图粗点在整个三维 $\mathcal A_2$ 中 Zariski 稠密。特别适用于无界 $(5/p)=-1$ 子序列。

**无有限 Humbert 覆盖。** 对任何预先固定的有限组 Humbert 曲面及有限组代数曲线，充分大真实 $p$ 的全部图点不能都被它们覆盖。此最后结论不要求一个固定 $t$ 的非剩余子序列。

这些是限制可能反例族形状的定理，不是已构造了无界反例，也不把稠密性本身说成矛盾。

## 1　每个几何主极化点准确恢复 p

[R1859 §2](R1859-original-trace-one-Humbert-five-and-Mestre-norm.md) 的最小椭圆次数论证实际不需 $\operatorname{Tr}(g)=1$。重述其一般量词：

每条 $E^2$ 的椭圆子簇为 $(u,v)E$，$\gcd(u,v)=1$。它与 $\Gamma_g$ 的交在 $E[p]$ 中满足 $(ug-v)P=0$，而 $u,v$ 不同时为零模 $p$，非标量 $g$ 没有 $\mathbf F_p$ 特征值，故交为零。$\phi_g$ 在该子簇上是同构，极化限制度为
$$
p(u^2+v^2).
$$
任一 $A_g$ 的椭圆子簇在原像的单位分支给上述一条曲线，故全部都已列出。于是
$$
\min_{B\subset A_g,\ \dim B=1}\deg(\lambda_g|_B)=p. \tag{2}
$$
两条坐标轴达到等号。因此一个固定几何主极化点最多对应一个 $p$。同时
$\operatorname{End}^0(A_g)=M_2(\mathbf Q)$，由它几何同源于非 CM $E^2$。

## 2　粗模有理点的固定次数精细提升

先设 $X$ 定义在数域上，分解并正规化其有限多个成分，删去有限交点、奇点及边界。取满 $3$ 级精细模空间
$$
\mathcal A_2(3)\longrightarrow\mathcal A_2
$$
并把基域有限扩大到含 $\zeta_3$。其遗忘映射有限；拉回到 $X$、正规化并再删有限点，得到有限多个光滑几何连通数域曲线 $Y$，其上有实际万有拉回主极化阿贝尔概形
$$
\mathcal A\longrightarrow Y .
$$
取足够大的固定 $d$，每个未删的 $\mathbf Q$ 粗点在其中某个 $Y$ 上有闭点提升 $y$，满足
$$
[\kappa(y):k]\le d. \tag{3}
$$
这里只用有限概形纤维及固定映射次数。原粗点没有 $\mathbf Q$ 主极化模型，不妨碍这一精细提升，也不使次数随 $p$ 或 $K$ 增长。

删去的有限粗点，由 (2) 每个最多贡献一个 $p$。故只需在这些固定的 $Y$ 上证明 (1)。

## 3　曲线一致开像与几何自同态的专化

固定一个辅助素数 $\ell$，例如 $\ell=5$，令
$$
\rho:\pi_1(Y)\longrightarrow\operatorname{GL}(T_\ell\mathcal A_{\bar\eta}),
\qquad G=\operatorname{im}\rho .
$$
Cadoret–Tamagawa II Theorem 1.1 适用于数域曲线、几何 Lie-perfect 表示和任意固定次数界 $d$：满足 (3) 而专化算术像 $G_y$ 不在 $G$ 中开者只有有限多个。该论文 §4.1.2 明确说明任一阿贝尔概形的泛 Tate 模表示都是 geometrically Lie-perfect，引用其第一篇 Theorem 4.1。因此本处全部假设满足，不另假定族无常因子或 Hodge 一般。

对于 $G_y$ 为开的点，令 $Z,Z_y$ 分别为两像在 $\operatorname{GL}(V_\ell)$ 中的 $\mathbf Q_\ell$-Zariski 闭包。开子群有限指数，所以
$$
Z_y^\circ=Z^\circ. \tag{4}
$$
下面谨慎从 (4) 读几何自同态，避免把算术开像直接替成几何开像。

对泛纤维和特殊纤维分别作有限扩张，使全部几何自同态都定义、且 Galois 像进入其 Zariski 单位成分。这样的有限扩张存在：自同态群有限生成，Galois 对每个生成元的作用在有限商分解；单位成分的指数也有限。扩张后的像仍在对应单位成分中 Zariski 稠密。对数域及有限生成特征零函数域使用 Faltings 的同源定理，得到
$$
\begin{aligned}
\operatorname{End}^0(\mathcal A_{\bar\eta})\otimes\mathbf Q_\ell
&=\operatorname{End}_{Z^\circ}(V_\ell),\\
\operatorname{End}^0(\mathcal A_{\bar y})\otimes\mathbf Q_\ell
&=\operatorname{End}_{Z_y^\circ}(V_\ell).
\end{aligned} \tag{5}
$$
所以两几何自同态代数的 $\mathbf Q$ 维数相等。

还要使用实际的 $\mathbf Q$-代数专化单射
$$
\operatorname{End}^0(\mathcal A_{\bar\eta})
\hookrightarrow\operatorname{End}^0(\mathcal A_{\bar y}). \tag{6}
$$
可先在有限基变上定义全部泛自同态，再以阿贝尔概形的 Néron 延拓性质沿所选闭点的 DVR 延拓；其 Tate 模作用在光滑 proper 局部系统上相同，零专化会迫原 Tate 模作用为零，因而原自同态为零。这证明 (6) 的单射性。

若该特殊纤维是真图，右端为 $M_2(\mathbf Q)$。由维数相等和 (6)，已经在 $\mathbf Q$ 上得到
$$
\operatorname{End}^0(\mathcal A_{\bar\eta})=M_2(\mathbf Q)
\quad\hbox{作为同构类型}. \tag{7}
$$
不能只从 $\mathbf Q_\ell$ 中央化子同构得 (7)，因为一个四元数除代数可能在选定 $\ell$ 分裂；(6) 正是排除这个漏洞的步骤。

## 4　两个泛自同态分支均给有界 p

若泛几何自同态代数不是 $M_2(\mathbf Q)$，上一节表明所有真图专化都位于 CT 的有限异常集合，再加原先删除的有限集合。由 (2)，只出现有限多个 $p$。

若泛几何自同态代数是 $M_2(\mathbf Q)$，在其中取一个非平凡矩阵秩一幂等元，乘固定整数成为整泛自同态。它的像为一条椭圆子簇。经有限函数域扩张，并再去掉有限基点，可以将此椭圆、闭嵌入及极化一起扩展成
$$
\mathcal B\hookrightarrow\mathcal A
$$
的相对椭圆子概形。闭嵌入、光滑 proper 性和相对极化均可在固定的开集延拓。极化限制度 $d_0$ 在每个连通成分固定，只有有限个成分。对任意未删点，在有限覆盖上取其几何提升，就有度至多某个固定 $d_0$ 的椭圆子簇。真实图由 (2) 必满足
$$
p\le d_0.
$$
所有删去的基点仍有限，每点至多贡献一个 $p$。两种泛分支已穷尽，故 (1) 得证。这也包括常族或额外 CM 的情形，不需预先列举所有可能的泛 Mumford–Tate 群。

若最初固定曲线定义在 $\mathbf C$，而只含有限代数点，结论由 (2) 立即成立。若含无限代数点，它们在曲线上稠密；其各次数的消失多项式空间是这些代数点评价矩阵的核，有限秩可由有限多个评价行实现，因而该空间在 $\overline{\mathbf Q}$ 上定义。取有限个理想生成元可将曲线定义到一个数域，归入前述情形。

## 5　固定迹的真实点必须填满一个 Humbert 曲面

本节 $H_d$ 始终指**原始** Humbert 除子：存在一个在
$\operatorname{End}^{\dagger}(A)/\mathbf ZI$ 中原始的对称自同态，其判别式为 $d$。不能仅凭非最优二次序嵌入混淆 $H_d$ 与 $H_{f^2d}$。

固定 $t\ne0$，置 $d=t^2+4$。在 $(d/p)=-1$ 的真实异常输入中，实际 $C_0$ 含 $X^2-tX-1$ 的两根 $g$。整对称矩阵
$$
T_t=\begin{pmatrix}0&1\\1&t\end{pmatrix}
$$
保 $\Gamma_g$，所以给判别式 $d$ 的 Rosati 自同态。R1858 的整同态论证给 $\operatorname{End}(A_g)\subset M_2(\mathbf Z)$；$T_t$ 的非对角元为 $1$，因此其模标量类不可能再被整数 $r>1$ 整除。它确实是原始类，故
$$
[A_g]\in H_d.
$$

正判别式的原始 $H_d$ 是不可约曲面；原始奇异关系可经 $\operatorname{Sp}_4(\mathbf Z)$ 变到单一标准超曲面，这是 Humbert 的标准形。若上述 $p$ 无界，(2) 给无穷不同粗点，而 (1) 排除它们落在任意固定有限条曲线上。因此它们在 $H_d$ 中 Zariski 稠密。

## 6　同一异常序列的全图在 A2 稠密

将 $t$ 换号后可取 $t>0$。令
$$
\alpha=\frac{t+\sqrt{t^2+4}}2,\qquad
\alpha'=-\alpha^{-1}.
$$
对每个正奇数 $m$，定义
$$
t_m=\alpha^m+(\alpha')^m\in\mathbf Z,\qquad
d_m=t_m^2+4.
$$
$t_m$ 随正奇 $m$ 严格增长，所以 $d_m$ 两两不同。且
$$
\alpha^m=A_m+B_m\alpha,\qquad A_m,B_m\in\mathbf Z,\quad B_m\ne0.
$$
在原无界素数序列中除去有限多个 $p\mid B_m$，实际 $g^m$ 仍非标量、范数 $-1$、迹 $t_m$。它的对称整矩阵 $T_{t_m}$ 仍以非对角元 $1$ 保证原始。于是上一节给：同一全图族的 Zariski 闭包包含每个 $H_{d_m}$。

这些不可约曲面确实不同。原始 Humbert 曲面的一般点，其对称自同态模标量秩为一，原始生成元只差符号，判别式唯一。也可在 Siegel 通用盖上用原始奇异关系验证：一个固定超曲面若包含于另一关系的可数个 $\operatorname{Sp}_4(\mathbf Z)$ 平移之并，Baire 定理迫某一平移包含它；原始关系遂只差符号，判别式相同。

三维不可约 $\mathcal A_2$ 的真闭子集不可能包含无限个互异不可约曲面。因此全图族在 $\mathcal A_2$ 稠密。此结论是“若有上述无界真异常序列，则……”的必要后果；本文没有证明该序列存在。

## 7　不用固定迹假设的有限覆盖障碍

固定正判别式 $d$。若实际 $A_g\in H_d$，取其原始对称自同态，在原整矩阵坐标写
$$
U=\begin{pmatrix}a&b\\b&e\end{pmatrix},\qquad
u=e-a,\qquad d=u^2+4b^2.
$$
图保持条件为
$$
b+(e-a)g-bg^2=0,
$$
由 $g^2-\operatorname{Tr}(g)g-1=0$ 得
$$
u\equiv b\,\operatorname{Tr}(g)\pmod p. \tag{8}
$$
当 $p>\sqrt d$，$b=0$ 会迫 $u=0$，矛盾；所以 $b\not\equiv0\pmod p$。有限多个整数对 $(u,b)$ 每个只准一个迹 $u/b\bmod p$，从而至多两根 $g$。于是固定 $d$ 在同一 $(E,p,C_0)$ 的全部真范数 $-1$ 图中只占 $O_d(1)$ 个。

反之，$C_0^\times$ 中范数 $-1$ 元有 $p+1$ 个，标量有
$1+(-1/p)$ 个。R1858 的主极化同构恰按
$\{g,-g,g^{-1},-g^{-1}\}$ 分类；非标量处四元轨道自由。因此全部不同粗图点数精确为
$$
\frac{p-\left(\frac{-1}{p}\right)}4. \tag{9}
$$
给任意固定有限组 $H_{d_i}$，它们共占固定有界个数；给任意固定有限组曲线，(1) 使充分大 $p$ 时一个真图也不在其中。(9) 遂证明所述无有限覆盖结论。

本节没有排除某个一般的非 Humbert 曲面包含所有点，也没有证明所有固定 $t$ 中必有一个在任意无界素序列上为非剩余。

## 8　使用边界与已核来源

固定曲线定理能从全 $H_5$ 论证中移走备用参数曲线和任何其它预先固定的一维异常集合。它不提供对整个二维 $H_5$ 的一致开像定理，不将二维有理点集合自动压成有限集。稠密性及 (9) 要求后续全局输入作用于整个真图族；它们本身不是矛盾。

- A. Cadoret and A. Tamagawa, *A uniform open image theorem for ℓ-adic representations, II*, Duke Mathematical Journal **162** (2013), no. 12, 2301–2344。[作者全文](https://webusers.imj-prg.fr/~anna.cadoret/UOI2.pdf)，Theorem 1.1 与 §4.1.2；[作者刊物目录](https://webusers.imj-prg.fr/~anna.cadoret/Travaux.html)。本稿只用固定辅助 $\ell$、有界闭点次数及所有阿贝尔概形均 GLP 的已刊结论。
- G. Faltings, *Complements to Mordell*, in *Rational Points*, second edition, 1986，有限生成特征零域的 Tate 同源定理。其所需准确表述亦在 Y. G. Zarhin [作者论文](https://arxiv.org/pdf/1001.3424) Lemma 3.2 后及 Theorem 1.1 的证明中明写，并引原 Faltings 文献。本稿不使用该文关于无限圆分域的额外推广。
- D. Gruenewald, *Explicit Algorithms for Humbert Surfaces*, 2008，[作者学位论文](https://www.i2m.univ-amu.fr/perso/david.kohel/phd/thesis_gruenewald.pdf)，§2.1 的原始定义、Lemma 2.8、Theorem 2.9 与 Proposition 2.11；只用 Humbert 标准形、原始性及不可约性。亦见 E. Milio 已刊论文 §5.1，[DOI](https://doi.org/10.1112/S1461157015000170)。
- 真实图的整同态、主极化同构与粗有理性见 [R1858](R1858-original-Humbert-four-reduction-and-nonzero-Igusa-pullback.md)。无新增研究计算。
