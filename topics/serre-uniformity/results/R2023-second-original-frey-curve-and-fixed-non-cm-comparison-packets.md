# R2023：同一原点的第二条 Frey 曲线、固定非CM表与两端素支撑

**已证明。** 2026-12-07（UTC+8），Astra-serre-272e3495-20261206。保持原类数一同商分支与同一个有理参数；有限表中有实际非CM曲线，后述必要条件尚未排除此表的全部同点比较。

取非 CM 原点 $J=t^3$，异常素数 $p\equiv1\pmod4$，并取 R2004 的同商 $K=K_3$、$h_K=1$ 分支。这里用到的算术条件准确为

$$
d\in\{7,19,43,67,163\},\quad K=\mathbf Q(\sqrt{-d}),\quad
t=T/D,\ D=C^p,\quad (T,C)=1,\quad
T-12D=\pm 3w^2,\quad t^2+12t+144=3d b^2.
\tag{1}
$$

$C$ 正、$T,w$ 整、$b$ 有理；$T$ 可负。R2 的条件使 $C$ 与 $6d$ 互素，对固定 $d$ 只须排除有界的 $p$。原 $p$ 处 $J$ 整。因此以下「充分大」常数只依赖这五个固定域。公式不要求 $C$ 是平方，也不把 $d$、$36$ 吸入一个任意的本原三元解。

**结论。** 设 $L=\mathbf Q(\sqrt3,\sqrt d)$。式 (1) 在 $L$ 上给出显式的第二条椭圆曲线及一个全局二扭 $F$。$F$ 在两个三进位中一个有好普通约化，迹为 $\pm2$；另一个有潜超奇异约化，惯性为 $C_4$，导子指数为 $2$。对于充分大 $p$，存在固定有限表中的实际非 CM 椭圆曲线 $B/L$，使 $F[p]\simeq B[p]$。表内的曲线在 $2,3$ 外均好，在两处三进位有相同的普通、潜超奇异区别。若 $C>1$，每个 $q\mid C$ 同时见证 $F,B$ 在几何上不同源。把 $d$ 的根号变号还给第二组比较，其固定曲线与 $B$ 也几何不同源。原整 CM 解确实给非 CM 的辅助曲线，固定有限表不能仅凭 CM 排除取空。

## 一、参数及各处估值

置 $r=-7+4\sqrt3=-(2-\sqrt3)^2$，$a=18/(1+r)$。有 $r+r^{-1}=-14,\ a^2r=-27$。取

$$
z=(t+6+\sqrt{3d}\,b)/(2a),\qquad
t=-6+a(z+r/z),\qquad t-12=a(z-1)(z-r)/z .
\tag{2}
$$

第一式的共轭分子乘积为 $-108$，从而得到后两式。$\sigma_d$ 只改变 $\sqrt d$ 之号，故 $\sigma_d z=r/z$。$\sigma_3$ 只改变 $\sqrt3$ 之号，故 $\sigma_3 a=ra,\ \sigma_3 z=1/z$。排除 $J=1728$ 后 $z\ne1,r$。取

$$
F_z:\ y^2=x(x^2+2x+A),\qquad
A=z/(z-1),\quad \Delta=-64z^2/(z-1)^3,\quad
j'=-64(z-4)^3/z^2 .
\tag{3}
$$

这是通过原点的 (2) 构造的第二个 $j$ 函数。除 $(0,0)$ 的二同源把 $F_z$ 送至 $y^2=x(x^2-4x+4(1-A))$，恰为 $F_{1/z}$ 的 $-2$ 二扭。

在所有 $\mathfrak q\nmid 6$，$a,r,1-r$ 均为单位（$N_{\mathbf Q(\sqrt3)/\mathbf Q}(1-r)=16$）。若 $q\nmid C$，则 (2) 给 $v(z)=0$；若 $z-1$ 非单位，$v(z-1)=v(t-12)$ 为偶数，见 (1)。特别地，当 $q=d$ 时 $v(B(t))>0$，其中 $B(t)=t^2+12t+144$：$B(t)$ 是局部整数，$v_d(B(t))$ 为奇数。故 $z^2\equiv r$，$z\not\equiv1$。(3) 本身在 $d$ 位良好。其它 $q\nmid 6C$ 若 $v(z-1)=2k>0$，对 $F_z$ 取估值 $k\bmod 2$ 的二扭可得好约化。确切地，可局部用 $v(\delta)=k$，系数变为 $2\delta,\delta^2 A$，两者整，判别式为单位。改变 $\delta$ 一个平方或单位保此结论。

若 $q\mid C$，则 $v(z)=\pm p\,v(C)$。正号时 (3) 的模型有 $c_4$ 单位且 $v\Delta=2p\,v(C)$；负号时 $A\equiv1$，同样 $c_4$ 单位而 $v\Delta=p\,v(C)$。这两个是最小乘法模型，其非负判别式估值均被 $p$ 整除。所有二进位处 $r,a$ 是单位，$t$ 整使 $z$ 也是单位。因此 $v(j')=6v(2)>0$；这里无法用需某一二进位有乘法约化的 $(p,p,2)$ 渐近费马结论。

$3$ 在 $\mathbf Q(\sqrt d)$ 分裂，在 $L$ 的两个完备化都是 $\mathbf Q_3(\sqrt3)$，剩余域是 $\mathbf F_3$。因 $t$ 在 $3$ 整且 $(t+6)^2+108=3d b^2$ 有奇赋值，$v_3(t+6)\ge2$。以 $v_3(3)=1$，有 $v_3(a)=3/2$。故 $z$ 是单位且 $z^2\equiv-r\equiv1$。$\sigma_d z=r/z$ 给两个不同的号。$\bar z=-1$ 处 (3) 好、$A=2\bmod3$；直接数点有两点、迹 $2$。未分歧二扭允许迹 $-2$。$\bar z=1$ 处以 $v(3)=2$ 计有
$$v(z-1)=2v_3(t-12)-3>0,$$
为奇数，因而 $v(\Delta)\equiv3\bmod6$，而 $v(j')>0$。此处有潜好超奇异约化。真有理二线排除潜好惯性之三部：一个阶三元素在 $E[2]$ 上循环置换三个非零点，$2$-进主同余核为 pro-$2$。剩余特征为 $3$，故惯性驯循环。特征 $3$ 超奇异椭圆曲线保原点的自同构群阶 $12$，其 $2$-Sylow 为 $C_4$。若好约化所需分歧指数至多二，则按判别式在好化后改变十二次幂，有 $12\mid2v(\Delta)$，矛盾。故惯性恰 $C_4$，导子指数 $2$。其生成元在 $p$-挠上有不同本征值 $i,-i$，Frobenius 将两线交换，因为剩余基数为 $3$。这已经给 $\overline{\rho}_{F_z,p}$ 在该分解群上的绝对不可约性，对所有 $p>3$ 都成立。

## 二、一次全局扭

三个实二次子域的普通类数 $h_1,h_2,h_3$ 皆奇。其基本判别式的素判别式分解分别为 $(-3)(-4),(-d)(-4),(-3)(-d)$。窄属理论只给一个非平凡二次亏格商，扩域由添一个负素判别式的平方根实现，并非全实。普通二类商必须在所有实位分裂，故平凡。

实双二次域的 Kuroda 公式为 $h_L=h_1h_2h_3[E_L:E_1E_2E_3]/4$，这里 $E_i$ 是三个子域的单位。若 $u\in E_L$，三个相对范数的积等于 $u^2N_{L/\mathbf Q}(u)$。故平方给单位商到 $(E_1E_2E_3)/(E_1E_2E_3)^2$ 的单射。三个子域各有一个 $3\bmod4$ 的奇分歧素数，负范数单位逐处不可能；可取三个全正基本单位。平方像在这三个全正类张成的空间。第一单位 $2+\sqrt3$ 不是 $L$ 中平方，否则 $v^2=2+\sqrt3$ 给 $(v-v^{-1})^2=2$，然而 $\sqrt2\notin L$。三条基本单位在该乘积群中独立，见对数嵌入的三个非平凡双二次字符。因此指数至多 $4$，由类数公式的整性它恰为 $4$；$h_L$ 为奇数。

取理想 $I$ 为须扭的奇素位（第一节的 $v(z-1)\equiv2\bmod4$，排除 $2,3$）之积。因理想类群阶奇，可选分式理想 $\mathfrak a$ 使 $I\mathfrak a^2=(\delta)$。用这一个 $\delta$ 取二扭 $F=F_z^{(\delta)}$。该元在所有其它素位估值均偶。在每个奇素位，偶赋值二扭未分歧，故两处三进型以及 $q\mid C$ 的乘法模型估值均保留。特别地 $F$ 在 $p$ 上好。二进位导子有只依赖 $L$ 的上界：潜好曲线在获取所有三挠点后好约化，所需局部扩张次数有界，固定局部域的有界次扩张仅有限，故这些有限惯性表示的导子一致有界。


## 三、从剩余比较得到固定的真椭圆曲线

Box 的定理适用，因为 $L$ 的三个二次子域不含 $\sqrt5$。Mocanu 第 22 定理所列 Freitas–Siksek 降层条件逐一成立：$p$ 在 $L$ 未分歧（可排固定有限集），$\mathbf Q(\zeta_p)^+\not\subset L$，$F$ 模，模 $p$ 绝对不可约，所有 $p$ 上位为好约化且最小判别式估值为零。乘性素位的指数与 $p$ 的整除已由第一节给出。因此得到平行权二、平凡中心的 Hilbert 新形式，残表示与 $F[p]$ 同构，级只在 $2$ 和 $\bar z=1$ 的三进位有支撑；后一指数准确为 $2$。两种选定三进位、二进有界指数总共只给有限个候选。

去掉非有理系数候选的方法也适用于变化的 $C$。对每个非有理候选在 $6$ 外取一个固定 $\mathfrak u$，使 $a_{\mathfrak u}$ 非有理（强重数一或好 Hecke 系生成系数域）。对于除 $\mathfrak u\mid p$ 之外的原比较，$F$ 若在 $\mathfrak u$ 良好则其整数迹由 Hasse 有界，若乘法约化则模 $p$ 的迹为 $\pm(1+N\mathfrak u)$。所有可能整数 $n$ 有限，$a_{\mathfrak u}-n$ 的非零范数只支撑有限个 $p$。有限候选可同时进行。

在 $\bar z=1$ 的三位，残表示在分解群上已绝对不可约。任何 $p$ 进提升均局部绝对不可约（一条不变直线在有限系数扩张上取饱和格再归约）。局部–整体相容性中，主系列和 special 都保直线，故该位是超尖，尤其是有限离散系列。Blasius §1.7.1 的 QC2、§2 的无条件情形由此适用：有理系数权二形式来自实际 $L$ 上的椭圆曲线 $B$。无需在偶次全实域使用一般 Eichler–Shimura 猜想。取每个等源类的一个代表；$p$ 进 Tate 模半单化的比较给 $F[p]\simeq B[p]$，因为残表示已绝对不可约。$B$ 在 $6$ 外好，在普通三位好且 $a_3(B)=\pm2$（模 $p$ 比较及 Hasse）。在另一三位， $B$ 有潜好约化，因为潜乘表示于二次扩张上为 Tate 表示，其原分解群在特征零和模 $p$ 均保一条线。其有限惯性在模 $p>3$ 下忠实，因该位椭圆曲线的有限惯性阶仅有 $2,3$ 两个素因子，所以有四阶自同构。特征三的普通特纤维仅有 $\{\pm1\}$，故此位潜超奇异。

CM 椭圆曲线在同一有理素数上的潜好约化是普通还是超奇异，只由该素数在几何 CM 域的分解决定。故所有这里真正留下的 $B$ 都非 CM。令 $\sigma=\sigma_d$，则 $B,B^\sigma$ 在同一个三进位一条潜普通、一条潜超奇异，甚至在 $\overline L$ 上也不同源。$F,F^\sigma$ 同理。

## 四、同时比较及分母中的 Frobenius

$C>1$ 时取任一 $q\mid C$。$F,F^\sigma$ 在 $q$ 上每处乘性，$B,B^\sigma$ 均良好，所以任一前者与任一后者在 $\overline L$ 上不同源。这给同一原点上的两次不同的、几何非等源的 $p$-挠同构
$$F[p]\simeq B[p],\qquad F^\sigma[p]\simeq B^\sigma[p].\tag{4}$$
同时有此前同商三倍标记稿给的原曲线适当二扭 $E^\circ[3p]\simeq A_d[3p]$。$A_d$ 在 $3$ 惰的 CM 域上有 CM，两三位都潜超奇异；原 $E^\circ$ 在三的实际迹为零，同样两位都潜超奇异。因此上述四条辅助曲线均与这两条原比较曲线几何不同源，$E^\circ,A_d$ 也因有无 CM 而不同源。$C=1$ 时固定 $t=12\pm3w^2$，代入 $B(t)=3d b^2$ 得
$$d b^2=3(w^4\pm12w^2+48).$$
右侧双二次式无重根，故这是固定的亏格一曲线。$3d$ 无平方因子使 $b$ 为整数，Siegel 给有限整数点；每个非 CM $J$ 仅有有限异常 $p$。这解释了充分大原 $p$ 的三组比较均可取几何不同源。

应用 Lombardo 的非 CM 椭圆曲线乘积开像定理于固定有限的 $(B,B^\sigma)$，则对所有充分大的原 $p$，$\operatorname{Gal}(\overline L/L)$ 在 (4) 两个模上的像含 $\mathrm{SL}_2(\mathbf F_p)^2$。即使再限制到 $L(E^\circ[p])$ 仍含此群：原项目像为二面体、标量核交换，故该限制给出的商可解，而 $\mathrm{SL}_2(\mathbf F_p)^2$ 为完美群。特别这两次新的大像同构也不能被视作原趋小的二面体表示的扭。

每个 $\mathfrak q\mid C$ 给两条真同余
$$
a_{\mathfrak q}(B)^2\equiv a_{\mathfrak q}(B^\sigma)^2
\equiv(1+N\mathfrak q)^2\pmod p .
\tag{5}
$$
这是同一乘法点的两套 Tate 表示在相应素位的半单迹。若有理 $q\mid C$ 在 $L$ 全裂，可在同一 $\mathbf F_q$ 上读 (5)；若 $q\equiv-1\bmod p$ 且 $q<p^2/4$，二迹都真为零。$q\equiv1\bmod p$ 且 $2\sqrt q<p-2$ 时二迹各真为 $\pm2$。后一结论应保同一有理素数全裂这一前提。

对固定候选对，一个给定非零行列式的矩阵纤维有 $p(p^2-1)$ 个元素。指定迹最多 $p(p+1)$ 个元素（由二阶矩阵共轭类逐型计算）；平方迹条件至多两种迹。因此在任一给定的原模 $p$ 表示值、行列式的非空纤维，(5) 占比至多 $4/(p-1)^2$。这是 $L$ 的无分歧素理想的 Chebotarev 条件，也可对在 $L$ 全裂的有理素数以 $L$ 上的素理想读；不对剩余次数二的有理素数误用两次独立计数。此条件没有给 $C$ 本身上界。

## 五、整种子与剩余门

各 $d$ 的最大 CM 阶整参考 $J=t_0^3$ 的 $t_0$ 依次为 $-15,-96,-960,-5280,-640320$。在 (1) 中 $C=1$，$t_0-12=-3w^2$，$B(t_0)/(3d)$ 为整数平方；后二式也可直接代入五个整数查验。取任一根号 $b$ 和前述全局扭，(3) 本身已满足相同降后级（无分母素待降），且其两种三进约化仍不同。因此确有非 CM 形式在同一固定有限表中。这不构成非 CM 原点的例子。对一般非整原点，缺少把 (4) 在同一变化参数上的比较转成 $p$ 的绝对界的输入。带固定曲线 $B/L$ 的几何 Frey–Mazur 结论足以排去 $C>1$；这里只得到两次同点的真比较和 (5)。

### 一手依据

- F. Lemmermeyer, *Kuroda's class number formula*, Acta Arith. 66 (1994), §1，实双二次域公式，第247页。<https://matwbn.icm.edu.pl/ksiazki/aa/aa66/aa6635.pdf>
- J. Box, *Elliptic curves over totally real quartic fields not containing $\sqrt5$ are modular*, Theorem 1.1。<https://arxiv.org/abs/2103.13975>
- D. Mocanu, *Asymptotic Fermat for signatures $(p,p,2)$ and $(p,p,3)$ over totally real fields*, Theorems 3, 22，特别是第22定理的五个条件与降后级公式 (10)。<https://arxiv.org/pdf/2203.07873>
- D. Blasius, *Elliptic curves, Hilbert modular forms, and the Hodge conjecture*, §1.7.1 QC2 及 §2；H. Darmon, *Rigid local systems, Hilbert modular forms, and Fermat's last theorem*, Theorem 2.3 的证明，第429页。<https://citeseerx.ist.psu.edu/document?doi=0cc320161b2b1b1434bb14d4da6f390614e68df2&repid=rep1&type=pdf> <https://www.math.mcgill.ca/darmon/pub/Articles/Research/24.Rigid-local/pub24.pdf>
- D. Lombardo, *An explicit open image theorem for products of elliptic curves*, Theorem 1.1；适用的是几何不同源的一对，无需假设原曲线的非裂例外表示也是大像。<https://arxiv.org/abs/1501.04600>


## 六、二同源对固定候选的约束，以及固定立方类分母

沿 $\tau=\sigma_3$（固定 $\sqrt d$），通过 (3) 中的真二同源后，
$F^{(\theta)}$ 与 $F^\tau$ 之间存在 $L$ 有理二同源，其中 $\theta$ 的平方类为 $-2\delta^\tau/\delta$。这是因为 $F_z/\langle(0,0)\rangle=F_{1/z}^{(-2)}$。$\theta$ 在所有奇素处有偶估值：在 $6C$ 外选择 $\delta$ 的条件只看 $v(z-1)\bmod4$，$z$ 为单位时改 $z$ 为 $1/z$ 不变；在其余关于 $3,C$ 的奇位本来都取偶估值。因此 $\theta$ 来自只在二处允许分歧的固定有限平方类集（允许两种实号）。

给定 $u:F[p]\to B[p]$，其二扭与其 $\tau$-共轭的 Weil 乘子相同，由 Weil 配对 Galois 等变性可在任一基验证。因此从实际二同源传递到
$B^{(\theta)}[p]\to B^\tau[p]$ 的乘子恰为 $2$。对有限候选 $(B,\theta)$，若两条目标曲线不在 $L$ 上等源，Faltings、半单性与 Chebotarev 给一个固定好素的不同整数迹，排除充分大的 $p$。否则原始 $L$ 同源生成秩一的同态格；设其度为 $n_{B,\theta}$。排掉整除该度的有限素数，因 $\operatorname{End}_{G_L}B[p]=\mathbf F_p$，这给原 $p$ 的必要条件
$$
\left(\frac{2n_{B,\theta}}p\right)=1 .
$$
对整种子取其本身作比较，实际二同源已是本原（度为素数），这一条件自然通过。

还有一个能直接排去分母支的结论。给定固定素数集 $S$，若 $v_q(C)$ 在 $q\notin S$ 处皆为三的倍数，那么所有这样的原非 CM 点只给有限多个 $p$。证明不需降层。在 $S$ 及 $6$ 外，(2) 使 $v(z)$ 都是三的倍数。另在 $6$ 外，对于任意 $C$ 都有
$$v((z-1)(z-r))\equiv0\pmod2.$$
若 $v(z)<0$ 这是 $2v(z)$，若 $v(z)>0$ 则为零；$v(z)=0$ 时 $C$ 为单位，用 (1),(2)。固定数域上给定有限素集外的赋值为 $m$ 倍数的平方类或立方类集有限，由单位定理和理想类群有限性即得。所以只需有限对 $(e,u)$，有 $z=u x^3$，$(z-1)(z-r)=e y^2$。固定光滑曲线
$$e y^2=(u x^3-1)(u x^3-r)$$
是六个单根的亏格二双曲覆盖（$u r(r-1)\ne0$）。Faltings 给有限 $z$，(2) 还原有限 $t$，开像定理对每个固定非 CM $J$ 只给有限异常素数。这里假设的是 $t=T/C^p$ 中 $C$ 的立方类；原 $J=t^3$ 的外层立方本身不付此条件。


## 七、分母素位的 Tate 单位与分子支撑

取 $q\mid C$、$\mathfrak q\mid q$，记 $k$ 为相应局部域。原有理曲线的 Tate 参数等于 $t^{-3}(1+q\mathbf Z_q)$。因 $q\ne p$，主单位均可取 $p$ 次根。若 $q\not\equiv1\bmod p$，由 $p\mid v_q(t)$ 有 $[t]=1$ 于 $\mathbf Q_q^\times/\mathbf Q_q^{\times p}$。若 $q\equiv1\bmod p$，可至多经二次扩张把原曲线置于 Tate 模型。其模 $p$ 的两条对角特征都平凡，故像是幺幂 $p$ 群；原非裂正规化子的阶素于 $p$，故像平凡。Tate 扩张类为零，二次基变对模 $p$ 的乘法类单射。从 $p>3$ 得 $[t]=1$，对两种 $q$ 都成立。

(2),(3) 现给出辅助曲线的 Tate 参数在 $k^\times/k^{\times p}$ 中的精确类。若 $v(z)<0$ 则 $z\sim t/a$ 且 $1/j'\sim-1/(64z)$，所得类为 $[-a/64]$；若 $v(z)>0$ 则 $z\sim ar/t$ 且 $1/j'\sim z^2/4096$，所得为 $[(ar/64)^2]$。这里 $\sim$ 表示比值为主单位。乘法曲线的未分歧二扭仅把表示乘以标量，保 Frobenius 的标量性。故在 $N\mathfrak q\equiv1\bmod p$ 的每个位，$B[p]$ 的实际 Frobenius 为标量，当且仅当对应这个固定单位在剩余域中为 $p$ 次幂；交换 $\sqrt d$ 的号即给 $B^\sigma$ 的另一个单位。同时若 $q\equiv1\bmod p$ 在 $\mathbf Q(\sqrt3)$ 惰，剩余域为 $\mathbf F_{q^2}$，范数在其 $p$ 次方商上为同构，因为 $p\nmid q+1$。两常数（先对后者去平方）的范数皆等于 $-27/4096=-(3/16)^3$。因此两标量判据都化成 $3/16$ 在 $\mathbf F_q$ 的 $p$ 次幂性。这些条件不强制每一个候选 Frobenius 都为标量。

原点还有独立于分母支撑的有效约束。取 $\epsilon\in\{\pm1\}$ 使 $T-12D=3\epsilon w^2$，写 $W=bD$。因 $T^2+12TD+144D^2=3dW^2$ 且 $3d$ 无平方因子，$W$ 为整数。置
$$ V=24D+3\epsilon w^2,\qquad H=V+2\sqrt d\,W .$$
直接展开给出 $V^2+3w^4=4dW^2$ 及 $N_{\mathbf Q(\sqrt d)/\mathbf Q}H=-3w^4$。排除特殊 $w=0$ 对应的 CM 原点 $t=12$。于是
$$ H^2-6\epsilon w^2 H-3w^4=48H C^p. \tag{6}$$
在 $\mathbf Q(\sqrt d)$ 取 $S$ 为 $6w$ 上所有素理想；$w^2,48H$ 都是整 $S$-单位。固定首一二元型 $X^2-6\epsilon X Y-3Y^2$ 有判別式 $48$、裂域 $L$。若 $C>1$，每个 $q\mid C$ 都在 $S$ 之外，因为 $(C,6)=1$ 且 $(T,C)=1$ 迫 $(w,C)=1$。Győry–Pink–Pintér 第2定理于 (6) 的五个输入取 $(x,z,y,w_{\rm coeff},n)=(H,w^2,C,48H,p)$。其式 (7) 的 $\mu$ 恰为零，故无须界 $(H,w^2)$ 在 $S$ 处的估值。由于 $S$ 上的素理想范数之积至多 $\mathrm{rad}(6w)^2$，得到只依赖 $d$、有效可计算的 $c_d,A_d>0$ 满足
$$p\le c_d\,\mathrm{rad}(6w)^{A_d}.\tag{7}$$
特别地，对任何固定的分子素数集，若 $w$ 只被该集支撑，所有非整原点的 $p$ 有有效上界；$C$ 与 $W$ 可任意变化。上述五个域可统一常数。仅当 $w$ 的实际支撑受到控制时，这一估计才给固定界。

- K. Győry, I. Pink, Á. Pintér, *Power values of polynomials and binomial Thue–Mahler equations*, Publ. Math. Debrecen 65 (2004), 341–362，定理 2，页 344，式 (7) 及 $\mu=0$ 条款。<https://publi.math.unideb.hu/paper/980/download/10_5486_PMD_2004_3312.pdf#page=4>

## 八、分子素位的两个不同极限纤维

取奇有理素数 $q\mid w$、$q\nmid 6d$。它不整除 $C$，且 $t\equiv12\bmod q$。(1) 使 $d$ 在 $\mathbf F_q$ 中为平方。因此 $q\ne p$：$p\equiv1\bmod4$ 且惰于 $K$。对每个 $\mathfrak q\mid q$，(2) 给 $z,\sigma_d z$ 的归约正好为 $1,r$，因 $1-r$ 在该处为单位。

记固定椭圆曲线 $I:y^2=x^3-x$，并令 $B_r$ 为 (3) 取 $z=r$ 的固定曲线。取 $\bar z=1$ 的一侧，按第一节的局部模型，扭系数可取 $v(\delta)=v(z-1)/2>0$，故好模型特纤维为 $y^2=x^3+u x$，$u\ne0$。这是 $I$ 的一个四次扭。在 $\bar z=r$ 的一侧模型已好，$\delta$ 的估值偶，其特纤维为 $B_r$ 的一个二次扭。因此对每个该 $\mathfrak q$，在允许交换 $B,B^\sigma$ 后，
$$
 a_{\mathfrak q}(B)\bmod p\in\{\operatorname{tr}(\iota\,\operatorname{Fr}_{\mathfrak q}\mid I[p]):\iota\in \mu_4\},\qquad
 a_{\mathfrak q}(B^\sigma)\equiv\pm a_{\mathfrak q}(B_r)\pmod p .
 \tag{8}
$$
这里 $\iota$ 是几何特纤维上的真实四阶自同构；当剩余域不含 $i$ 时仍可用同一扭曲 Frobenius 公式。$B_r$ 在两个三进位皆好普通，迹皆 $2$。若其有 CM，普通 Frobenius 的判别式 $-8$ 迫几何 CM 域为 $\mathbf Q(\sqrt{-2})$。有理素数 $5$ 在该域惰，可是在 $5$ 上 (3) 是好模型，Hasse 系数
$$[x^4](x^3+2x^2+A x)^2=4+2A$$
为零需 $r\equiv4\bmod5$，这与 $\sqrt3\notin\mathbf F_5$ 和 $r=-7+4\sqrt3$ 矛盾。故 $B_r$ 非 CM。由三处类型，它与 $B,B^\sigma$ 均几何不同源。Lombardo 定理给固定三曲线的大像 $\mathrm{SL}_2(\mathbf F_p)^3$，限制到固定两条 CM 曲线 $I,A_d$ 的 $p$ 挠域依然如此。固定行列式和这三条参考曲线 $B_r,I,A_d$ 的实际 Frobenius，并在需要时再固定 $i$，余下 $(B,B^\sigma)$ 的非空纤维中，(8) 占比至多 $2\cdot4\cdot2/(p-1)^2$。这里计的是 $L$ 上的素理想，未把剩余次数大于一的有理素数重复计成独立事件。

还有不依赖密度的大小限制。若 $q\equiv1\bmod4$，则 $q$ 也分裂于 $K$。同商的实际原二扭 $E^\circ$ 在 $q$ 良好（$A_d[p]$ 未歧且它潜好），归约 $j=1728$ 为普通，Frobenius 属于 $\mathbf Z[i]$。在 $E^\circ[p]$ 上它既可对角化（$p$ 在 $\mathbf Q(i)$ 分裂），又属于原非裂 Cartan（$q$ 分裂于 $K$），故是标量。以 $E^\circ[p]\simeq A_d[p]$ 传回，$A_d$ 的 $\mathcal O_K$-Frobenius 同样为标量。两处 CM 作用在 $p$ 挠上皆忠实模 $p$；写出这两个整范数便得
$$
q=x^2+p^2y^2,\qquad 4q=u^2+d p^2 v^2,\quad x,y,u,v\in\mathbf Z,\quad yv\ne0 .
$$
所以 $q\ge d p^2/4$。若 $q\equiv3\bmod4$，则 $q$ 同时惰于 $K$ 和 $\mathbf Q(i)$；两者的超奇异性完全相容。对 $4\sqrt{N\mathfrak q}<p$，(8) 则给两个实际特征零迹的相等（含相应扭型）；一般还没有这类共同素位的全排除。


## 版本、适用范围和旧结论的关系

源稿提交0123b893e6493e99f79443ae1ecd29b4418e2524；分子两邻值与第三固定非CM曲线补充2baa7bf0f497904284b4dc8897ab52744acb52bc，见[第二Frey原稿](../notes/2026-12-06-a-second-totally-real-frey-curve-at-the-same-parameter.md)。§六末尾固定立方类的有限性是已有固定九层有限性的另一亏格二表示，不重复记为全新的排除。新内容为同一个原点的第二、第三实际非CM对象、两三位不同行为、三乘积像、固定Tate单位、原分子radical界及两种真实Frobenius约束。w=0为t=12的CM原点；w=±1在§七取S仅为2、3上的素，C>1仍给固定有效界。

椭圆下降明确使用 D. Blasius (2004) 的§1.7.1 **QC2**、§2.1 **Theorem 3**：候选在一个三位为超尖，因而属于已证明的有限离散系列情形。没有使用其依赖绝对Hodge猜想的Theorem 1。Box (2021) Theorem1.1、Mocanu (2022) Theorem22的五条件、Lombardo (2015) Theorem1.1及Győry–Pink–Pintér (2004) Theorem2均在正文按这些实际曲线支付。
