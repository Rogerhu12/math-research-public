# R2060：整六级指定点的统一本原性与原曲线上的有界次严格 Selmer 类

日期：2026-12-07（台北 UTC+8）。状态：**已证明；得到同一原曲线的必要类，尚未排除全部异常素数。**

本结果不另选一个可自由变化的 Mordell–Weil 点。输入始终是原整数不变量 $J$ 指定的点，再由同一个原模 $p$ 表示转移至给定的 $E$。它同时处理 $K=\mathbf Q(\sqrt{-3})$ 的所有整数 $J$，不要求原二挠号域也等于 $K$，不要求原三次商相等，也不预先更换 $E$ 的二次扭。

## 1. 结论及量词

对 $J\in\mathbf Z\setminus\{0,1728\}$，选择
$$
 J=ah^3,\qquad 1-\frac J{1728}=db^2,\qquad
 B_J:\ y^2=x^3+a^2d^3,\qquad
 P_J=\left(-\frac{adh}{12},ad^2b\right).
 \tag{2060.1}
$$
可取 $a$ 为非零立方自由整数、$h\in\mathbf Z$，$d$ 为非零平方自由整数、$b\in\mathbf Q^\times$。改变代表只作有理同构，及可能改变点的正负号。

**定理 A。** 存在绝对常数 $n_0$，使任意 (2060.1) 中的非扭点满足
$$
 P_J\notin[n]B_J(\mathbf Q)\qquad(n>n_0).
 \tag{2060.2}
$$
它与 $a,d,J$ 及这些数的素因子均无关。全部扭点参数恰为
$$
 J=0,\ 1728,\ 6912,\ -13824
 \tag{2060.3}
$$
（前两个是将定义延至相应非奇异 Mordell 曲线时的退化不变量）。

**定理 B。** 设 $E/\mathbf Q$ 非 CM，$J=j(E)\in\mathbf Z$，$p>\max(37,n_0)$ 是实际非裂 Cartan 正规化子异常素数，且其实际商二次域为
$$
 K=M=\mathbf Q(\sqrt{-3}).
$$
则存在由原表示明确构造的域 $F$ 和类
$$
 [F:\mathbf Q]=d_0\mid\gcd(12,p+1),\qquad
 0\ne\mathfrak s_J\in\operatorname{Sel}_p(E/F).
 \tag{2060.4}
$$
若 $d_0>1$，则该类对 $\mathbf Q$ 的 corestriction 为零，且不属于从 $\mathbf Q$ 限制来的类。

若进一步满足任一个实际深度条件
$$
 v_pJ\ge4\quad\text{或}\quad v_p(J-1728)\ge3,
 \tag{2060.5}
$$
则 $\mathfrak s_J$ 在 $F$ 的每个 $p$ 进位均为零。令 $D=F(E[p])$，$S$ 为其所有 $p$ 进位，则存在一个 $\operatorname{Gal}(D/F)$ 等变满射
$$
 \operatorname{Cl}(\mathcal O_{D,S})/p
 \twoheadrightarrow E[p].
 \tag{2060.6}
$$
等价地，$D$ 有一座处处不分歧的初等阿贝尔 $p^2$ 次扩张，全部 $p$ 进位完全分裂，且其共轭作用就是给定 $E[p]$。这里不是任意选出的二次扭，也不是扩大到一个次数随 $p$ 无界的域。

该结论不声称右边的类群必为零。仅有非零 Selmer 类或类群商，不能推出不存在原异常素数。

## 2. 固定曲线上的分母与所有复嵌入

令 $\alpha=\sqrt[3]a$，在
$$
 F_0=\mathbf Q(\alpha,\sqrt d),\qquad [F_0:\mathbf Q]\le6
$$
上以 $(x,y)\mapsto(x/(\alpha^2d),y/(a(\sqrt d)^3))$ 把 $B_J$ 变为固定曲线
$$
 E_1:\ y^2=x^3+1.
$$
指定点成为
$$
 P'=\left(-\frac{\sqrt[3]J}{12},
                   \sqrt{1-\frac J{1728}}\right).
 \tag{2060.7}
$$
故 $12x(P')$ 是代数整数。假设 $P_J=[n]Q$，$Q\in B_J(\mathbf Q)$，并令 $Q'$ 为同一变换的像。

在任一有限位，若 $x(Q')$ 非整，则 $Q'$ 位于这条固定整 Weierstrass 方程的无穷远形式群。参数 $t=-x/y$ 满足 $v(x)=-2v(t)$。形式乘法 $[n](t)\in t\mathcal O_{F_{0,w}}[[t]]$ 给
$$
 v(x(P'))\le v(x(Q')).
$$
这也适用于该方程的坏约化素数 $2,3$：所用的是无穷远的光滑形式邻域，并未声称整个模型在此处好约化。因此 $12x(Q')$ 亦整，所有有限位的绝对高度贡献至多 $\log12$。

另一方面，$x(Q')=x(Q)/(\alpha^2d)$。所有复嵌入只把 $\alpha$ 乘三次单位，不改变 $d$ 或有理的 $x(Q)$，故各复嵌入的 $|x(Q')|$ 相同；$P'$ 也有同一性质。固定曲线的规范高度比较于是给
$$
 2\widehat h(S)=\log^+|x(S)|+O(1),\qquad S=P',Q',
 \tag{2060.8}
$$
常数绝对。固定 $E_1$ 上次数至多六的非扭点由 Northcott 有绝对正的规范高度下界
$$
 \widehat h(S)\ge c_6>0.
 \tag{2060.9}
$$
例如先将有界规范高度换为有界 Weil 高度；该范围只有有限个次数至多六的点，再取其中非零规范高度的最小值。没有在变化的 Mordell 曲线上使用一个并不存在的统一高度比较常数。

## 3. 除数的高度与椭圆对数

固定 $E_1(\mathbf C)$ 的周期格及以零为中心的基本平行四边形。记 $z$ 为 $Q'$ 的代表对数。若
$$
 |x(Q')|>C n^2
$$
且绝对常数 $C$ 足够大，则 $\wp$ 在零点的二阶极点给 $|z|\asymp|x(Q')|^{-1/2}$，并使 $nz$ 落入一个固定的小圆盘。这里无需减去任何非零周期。因而
$$
 |x(P')|\ll |x(Q')|/n^2.
$$
结合 (2060.8) 及 $\widehat h(P')=n^2\widehat h(Q')$，得到
$$
 n^2\widehat h(Q')\le \widehat h(Q')+O(1),
$$
这与 (2060.9) 在大 $n$ 时冲突。因此
$$
 |x(Q')|\ll n^2,\qquad \widehat h(Q')\ll\log(2n).
 \tag{2060.10}
$$

写 $P'$ 的基本对数为
$$
 L=nz+m_1\omega_1+m_2\omega_2,\qquad |m_1|+|m_2|\ll n.
 \tag{2060.11}
$$
它非零，因为 $P'$ 非扭。对这个固定曲线、次数至多六的点和两个固定周期应用 David 的椭圆对数下界。用 Bosser–Surroca 定理 4.2 的表述，取一个非扭输入 $Q'$，并可添一个系数为零的固定有理扭点；所需输入点数固定，不依赖 $E_1(F_0)$ 的秩。由 (2060.10)，系数对数为 $O(\log n)$，唯一变化的规范高度也是 $O(\log n)$。故一个足够宽的直接界为
$$
 -\log|L|\ll
 (\log(2n))^2(1+\log\log(3n))^7.
 \tag{2060.12}
$$
这里只需此数量级，无需优化其对数幂；所有隐常数只属于固定 $E_1$ 和次数上界六。原定理的依赖量没有数域判别式或一组 Mordell–Weil 基的高度。见 [Bosser–Surroca，定理 4.2 及式 (8)–(9)](https://arxiv.org/pdf/1208.2693#page=6)，其原始输入为 [David，定理 2.1](https://smf.emath.fr/system/files/filepdf/MSMF_1995_2_62__1_0.pdf#page=11)。

在整个固定基本平行四边形上 $|\wp(L)|\ll|L|^{-2}$，故 (2060.8)–(2060.9) 另给
$$
 -\log|L|\ge n^2\widehat h(Q')-O(1)
                  \ge c_6n^2-O(1).
 \tag{2060.13}
$$
(2060.12) 与 (2060.13) 对充分大 $n$ 不相容，定理 A 的统一本原界得证。此处不是将“积分倍点的个数有限”误换成“倍数的大小统一有界”。

## 4. 全部扭点参数及实际 $K=M$ 的直接排除

对任意有理 Mordell 曲线 $B:y^2=x^3+B_0$，每个充分大的好素数 $q\equiv2\bmod3$ 都满足
$$
 \#B(\mathbf F_q)=q+1,
$$
因为立方映射是 $\mathbf F_q$ 上的双射。给定 $\ell\ne2,3$，用 CRT 和 Dirichlet 选无穷多个这样的 $q\ne\ell$ 且 $q\not\equiv-1\bmod\ell$，就排除有理 $\ell$ 初扭。对二、三初部取 $q\equiv5\bmod36$，使 $v_2(q+1)=v_3(q+1)=1$。素于 $q$ 的扭在好约化下注入，所以
$$
 \#B(\mathbf Q)_{\rm tors}\mid6.
$$

由指定点关系 $J=-1728x(P_J)^3/B_0$，二挠给 $J=1728$。三除法多项式 $3x(x^3+4B_0)$ 给 $J=0$ 或 $6912$。若点的阶为六，则有理二挠迫 $B_0$ 为有理立方，故 $-4B_0$ 非立方，非零三挠倍点必有 $x(2P_J)=0$。用
$$
 x(2P)=\frac{x(P)(x(P)^3-8B_0)}
                    {4(x(P)^3+B_0)}
$$
即得 $x(P_J)^3=8B_0$，所以 $J=-13824$。四个值依次由
$$
 (E_1,(0,1)),\quad (E_1,(-1,0)),\quad
 (y^2=x^3-432,(12,36)),\quad (E_1,(2,3))
$$
实现。这证明完整表 (2060.3)，无需预先调用有理扭分类。

在定理 B 的原输入中 $J\ne0,1728$。剩余两个值在 $5$ 约化为 $2,1$，均不同于 $0,1728\bmod5$。标准同 $j$ 模型
$$
 E_*:\ y^2=x^3-3kx-2k,\qquad k=J/(J-1728)
$$
在 $5$ 好约化，并且其特征五 Hasse 系数 $2(-3k)$ 非零，故普通。它与给定 $E$ 相差一个有理二次扭，保留原射影商域 $M$。但 $5$ 在 $M$ 惰性，故好 Frobenius 属于外陪集，迹 $a_5\equiv0\bmod p$。由 $|a_5|\le4$ 及 $p>37$ 得 $a_5=0$，与普通性矛盾。因此定理 B 的指定 $P_J$ 始终非扭，(2060.2) 使其有非零有理 Kummer 类。

## 5. 指定点在两个深圆盘的严格局部条件

所有本节赋值归一化为 $v_p(p)=1$。在次数素于 $p$ 的局部扩张中解开 (2060.1) 的六次扭，并在需要时加入三次单位根。固定 $E_1$ 在 $p>37$ 好约化；这些域的绝对分歧指数至多六。

若 $v_pJ\ge4$，则 (2060.7) 靠近真三挠点 $(0,\pm1)$。$x$ 是该点的 étale 参数，平移到无穷远后形式参数的深度恰为 $v_pJ/3\ge4/3$。

若 $v_p(J-1728)\ge3$，则它靠近某个真二挠点 $(\xi,0)$，$\xi^3=-1$。此时 $y$ 为 étale 参数，平移后的深度是 $v_p(J-1728)/2\ge3/2$。

好形式群的对数、指数在深度 $>1/(p-1)$ 互逆。两种深度除以 $p$ 后仍严格超过这个界，因此平移后的点可被 $p$ 整除。相应二挠或三挠点也可被 $p$ 整除。局部 restriction/corestriction 的次数素于 $p$，故
$$
 P_J\in pB_J(\mathbf Q_p).
 \tag{2060.14}
$$
这里没有将模 $p$ 群概形同构当成模 $p^2$ 同构，也没有由一般正赋值擅自推出严格零。

## 6. 原曲线的同一有界次比较域

由 [R5、R21](R21-twelfth-power-signature-and-cm-twists.md)，实际 $p$ 在 $M$ 惰性，所以 $p\equiv2\bmod3$。令 $\lambda$ 为原 $E[p]$ 在 $G_M$ 上的一个非裂本征特征。选择固定 $E_1[p]$ 的方向 $\psi_1$，使 R21 的类数一比较给
$$
 (\lambda/\psi_1)^{12}=1.
$$
令 $\psi$ 是 $B_J[p]$ 的相应特征。六次扭给 $\psi/\psi_1$ 的阶整除六，故
$$
 \varepsilon=\lambda/\psi,\qquad
 \varepsilon^{12}=\varepsilon^{p+1}=1,\qquad
 \varepsilon^c=\varepsilon^{-1}.
 \tag{2060.15}
$$
后两式来自双方相同的圆分行列式，以及实际复共轭的非裂 Cartan 作用。

取 $H/M$ 为 $\ker\varepsilon$ 所切的循环扩张，$d_0=|\operatorname{im}\varepsilon|$，并令
$$
 F=H^{\langle c\rangle}.
$$
$H/\mathbf Q$ 的群是以反演作用形成的二面体群，$[F:\mathbf Q]=d_0$，$F\cap M=\mathbf Q$，$FM=H$。

在双方 $G_M$ 模上取 $\mathbf F_{p^2}$ 标架，复共轭分别形如 $v\mapsto a_Ev^p$、$v\mapsto a_Bv^p$，两系数范数均为一。有限域 Hilbert 90 给一个固定标量同框 $T$，使
$$
 \rho_E(g)T\rho_B(g)^{-1}=m_{\varepsilon(g)}T
       \quad(g\in G_M),\qquad
 \rho_E(c)T=T\rho_B(c).
 \tag{2060.16}
$$
所以 $T:B_J[p]\simeq E[p]$ 是真正的 $G_F$ 同构。取
$$
 \mathfrak s_J=T_*\operatorname{res}_{F/\mathbf Q}\delta_p(P_J).
 \tag{2060.17}
$$
$[F:\mathbf Q]\mid12$ 素于 $p$，restriction/corestriction 保其非零。后续各位都使用这个 $T$，不重新匹配局部本征方向。

## 7. 所有局部 Selmer 条件与真正迹零

在每个 $q\ne p$，$E$ 与 $B_J$ 都潜在好约化，因为它们的 $j$ 均整。双方模 $p$ 像的阶素于 $p$；有限几何惯性在模 $p>37$ 上忠实。因此在它们的 $p$ 除法域的合成内可取次数素于 $p$ 的共同好约化局部扩张。在那里，$p$ Kummer 条件都是未分歧条件，并由 $T$ 保持。对局部 Weil–Châtelet 群作 restriction/corestriction，乘子为素于 $p$ 的局部次数，故条件精确下降至 $F$ 的原位。

在 $p$，$\varepsilon$ 的阶整除十二，而 $M_p/\mathbf Q_p$ 未分歧，故 $F$ 的每个完成域的绝对分歧指数整除十二。两曲线潜在好约化的温和缺陷都整除十二。于是可在
$$
 L_w=F_w(\mu_{12},p^{1/12})
$$
及必要的未分歧扩张上同时取得好约化，绝对分歧指数为十二，相对次数素于 $p$。这个指数取最小公倍数而非乘积：严格未分歧底上的温和惯性是 procyclic。因为 $12<p-1$，Raynaud 全忠实性将同一个 $T$ 及其逆延拓为两个有限平坦 $p$ 核的同构。好阿贝尔概形的局部 Kummer 子群等于整数环上该核的平坦 $H^1$ 像；阿贝尔概形的 torsor 由有限剩余域上的 Lang 定理及 Hensel 性为平凡。故局部条件也由 $T$ 保持，并再经 restriction/corestriction 下降。实、复位在奇 $p$ 没有障碍。这证明 (2060.4)，在 (2060.5) 下由 (2060.14) 更为严格零。

对 trace，$G_M\backslash G_{\mathbf Q}/G_F$ 只有一个双陪集，Mackey 给
$$
 \operatorname{res}_{M/\mathbf Q}\operatorname{cor}_{F/\mathbf Q}
         \mathfrak s_J
 =\operatorname{cor}_{H/M}
       \bigl(T_*\operatorname{res}_{H/\mathbf Q}\delta_p(P_J)\bigr).
$$
再限制至 $H$。原 $B_J$ 上的类来自有理点，故它的共轭不变；由 (2060.16)，比较映射的共轭是 $m_{\varepsilon(\sigma)}T$，$\sigma\in\operatorname{Gal}(H/M)$。当 $d_0>1$ 时，其和为零。$M/\mathbf Q$ 与 $H/M$ 的次数都素于 $p$，两个限制都是单射，故 $\operatorname{cor}_{F/\mathbf Q}\mathfrak s_J=0$。从 $\mathbf Q$ 限制来的类，其 corestriction 是乘 $d_0$，因此与这个非零 trace 核类不同。

## 8. 原 $p^2$ 平移商与精确覆盖

令 $D_B=\mathbf Q(B_J[p])$。CM 表示使其次数素于 $p$，所以非零有理 Kummer 类限制至 $D_B$ 仍非零，成为 $G_{D_B}\to B_J[p]$ 的同态。其像在整个 $\operatorname{Gal}(D_B/\mathbf Q)$ 下稳定。对大惰素 $p$，$B_J[p]$ 不可约：在分歧指数至多六的好超奇异扩张之后，二层基本特征给非标量非裂惯性元素，其射影阶至少 $(p+1)/6>1$。故该同态的像为整个 $B_J[p]$。

同一个 $G_F$ 同构给
$$
 D=F(E[p])=FD_B.
$$
$[D:D_B]$ 素于 $p$；限制到 $G_D$ 不降低这个初等 $p$ 群的满像。每个非 $p$ 位上，$B_J$ 已在 $D_B$ 好约化，Kummer 类因而未分歧。满足 (2060.5) 时所有 $p$ 位的类已为零。由类域论即得 (2060.6)，含其真实共轭模结构。

在 [R2058](R2058-integrality-and-four-residual-families-on-the-original-mixed-six-division-plane.md) 的浅层 $U=2x^3$、$p\mid V=16-U$ 行，原 $v_pJ$ 不被三整除；[R294 的 (294.8)](R294-cartan-scalars-hasse-vanishing-and-exact-inertia.md) 给 $v_pJ\ge3$，故实际已落入 $v_pJ\ge4$。在该更窄的 $k(E[2])=M$ 输入，利用已付全局二扭比较，还可将相应二扭上的相对域明确取为 $\mathbf Q(\sqrt[3]{2p^e})$，见[最初三次相对类证明](../notes/2026-12-07-uniform-primitivity-of-the-integral-six-level-point-and-an-original-strict-relative-selmer-class.md)。本定理 (2060.4) 的优势是无需这个二号与混合图前提，且保留给定的 $E$。

本证明给出指定类的非零性、同一比较域、所有有限局部条件、trace 及普通类群商。仍需一个作用于这些同一原对象的消去或上界，才能从必要类走向异常素数排除。无界导子下的类群可能含这样的模；有界扩张次数本身没有消除它。

## 9. 来源与核验

原始推导：[固定曲线本原性与严格三次相对类](../notes/2026-12-07-uniform-primitivity-of-the-integral-six-level-point-and-an-original-strict-relative-selmer-class.md)，0a92c7a162d5449d9d3c0d9cf831f27aeb1d9dc5；[原曲线上的有界次类](../notes/2026-12-07-the-bounded-degree-selmer-class-of-the-rational-six-level-point-on-the-original-curve.md)，3a9b52cd38ba8e8b8e1ac64e040be612339ada37，扭点表补证 ab866450123490cc641a521389c982910993913f。root 全文独核固定分母、同模共轭、David 参数依赖、四个扭值、两处形式深度、实际 Hilbert 90 标架及 Mackey 单双陪集。R21、R294 为原已登记结论，不重计其十二次幂与 Hasse 消失。

有限平坦输入准确为 [Raynaud (1974)，Corollaire 3.3.6(1)](https://www.numdam.org/article/BSMF_1974__102__241_0.pdf#page=28) 的 $e<p-1$ 全忠实性；本文处处保留此严格不等式。本原性只使用固定点数的椭圆对数定理，没有使用变化数域上的秩、调节子或 Mordell–Weil 基的统一界。
