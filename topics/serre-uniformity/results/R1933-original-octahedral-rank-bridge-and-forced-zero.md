# R1933：原八面体投影的任意系数秩零与模四强制零

2026-12-06（UTC+8），Astra-serre-272e3495-20261206。以下带明确非零前提的秩零蕴含及强制零分支均已证明。全体变化曲线上所需的中心值非零仍未证。下文的秩零结论只指 Mordell–Weil 的指定分量。

## 1. 原几何表示与既有文档的关系

设原非 CM 曲线 $E/\mathbf Q$ 在 $p>37$ 异常。Lemos 排除有理二同源，因此原三个非零二挠点上的像传递。设 $\delta$ 是这三个点的置换符号，$\varepsilon_p$ 是原模 $p$ 的 Cartan 商号，$\eta=\chi_{-4}$。在六条循环四阶子群的置换模中，取各 $\bmod 2$ 纤维的两点之差所张的三维有理子模
$$
 W=\mathbf Q[\mathbf P^1(\mathbf Z/4)]^-
   \simeq \mathbf Q[\mathbf P^1(\mathbf Z/4)]/
           \mathbf Q[\mathbf P^1(\mathbf F_2)].
$$
商中分母通过拉回嵌入。固定一条原二线，令 $F$ 是它的三次定义域，$\psi$ 是 $G_F$ 在两条四阶提升上的交换号。相应的单项基直接给 $W=\operatorname{Ind}_{G_F}^{G_{\mathbf Q}}\psi$。任何原点的这一对提升差产生的 Galois 子模是 $W$ 的商。因此 $A(H)_{\mathbf Q}$ 的相应等型消失即给该有理投影有挠，$H$ 可取含原四阶循环子群的有限正规域。

满射影群 $\mathrm{GL}_2(\mathbf Z/4)/\{\pm I\}$ 忠实作用于这六条线，为阶 48 的带号置换群 $2^3\rtimes S_3$。$W$ 是它的自然带号三维表示。其表示行列式为 $\eta$。一种验证是在生成元上计算。上幺幂 $x=\left(\begin{smallmatrix}1&1\\0&1\end{smallmatrix}\right)$ 在六线上固定两条、轮换其余四条，在三对上作换位，故 $W$ 上符号为正；交换基向量的矩阵在六线上作两次换位，在三对上作一次换位；$\mathrm{diag}(1,-1)$ 只交换一对中的两线。后两者在 $W$ 上均为负。它们与上幺幂生成全群。行列式一的旋转表示为 $W\eta$。在 [R1321 §1](R1321-original-projective-four-torsion-sextic-and-entangled-discriminant.md) 的同构 $S_4\times C_2$ 中，记 $T$ 为 $S_4$ 的标准三维表示，则
$$
                  W=\eta\,\delta\,T.
$$
这里旋转表示为 $\delta T$，而 $S_4$ 符号就是 $\delta$。[R1325 §5](R1325-original-virtual-Artin-witness-and-superquadratic-discriminant.md) 已把 $T,\delta T$ 写为 $D_8$ 上二次特征的诱导，并用于 Artin 素数见证。本文使用六线差、因子 $\eta$ 以及与几何 Hecke 因子的张量积。

当 $j>1728$，复共轭在整二进模上共轭于 $\mathrm{diag}(1,-1)$，只翻一对。原模二像传递，其共轭给三枚独立单翻，故射影像含全部 $2^3$。一般传递的 $C_3$ 也足以使 $W$ 不可约；有 $S_3$ 时射影像满。[R1327 §1](R1327-original-fixed-two-division-sign-and-cube-class-genus-two.md) 对所有 $p>37$、二挠符号域为真正实二次的原曲线证明模四满。若欲从射影满另证模四满，模二主核若仅为维三，则会给 $M_2(\mathbf F_2)$ 中与标量 $I$ 互补的 $S_3$-不变超平面。迹配对与自然模的绝对不可约性给不变泛函仅有迹，而 $\operatorname{tr} I=0$，矛盾。当 $j<1728$，复共轭可写为交换基向量矩阵；两种实型在 $W$ 上都有特征值 $1,1,-1$。以标准分类 $\mathrm{SO}_3(\mathbf C)\simeq\mathrm{PGL}_2(\mathbf C)$，旋转投影 $W\eta$ 在复共轭处是非平凡对合。

## 2. 双中心值蕴含实际 Mordell–Weil 投影有挠

取几何层上实际承载该四线差的有理 Hecke 简单因子 $A_f$，$f$ 为平凡特征、准确水平 $p^2$、$w_{p^2}=+$ 的非 CM 权二新形式。令 $K_f$ 为其全实系数域，$d=[K_f:\mathbf Q]=\dim A_f$。假定原 $W$ 在 $p$ 未分歧。在 $p\equiv1\bmod12$ 的原全部异常曲线，这个条件自动成立：潜在超奇异好约化的特殊 $j$ 不为 $0,1728$，故可去掉标量二次扭取得好约化，标量对循环四线平凡。

还有以下完全带条件的结论，不限制 $F$ 的签名：
$$
 L(f\otimes\eta,1)L(f\otimes W,1)\ne0
 \quad\Longrightarrow\quad
 \operatorname{Hom}_{G_{\mathbf Q}}(W,A_f(\overline{\mathbf Q})_{\mathbf Q})=0.
 \tag{1}
$$
由于权二 $f$ 的全局号为负，$\eta(-p^2)=-1$，第一因子的全局号为正。互素导子给第二因子号 $w(f)^3\det W(-p^2)=+$。可约时这不保证子因子符号，见 §3。

**权一提升。** $W\eta$ 的射影像包含在八面体 $S_4$，并有非循环像。若原模二像为 $S_3$，旋转商仍满射至 $S_3$。若原模二像为 $C_3$，则 $j>1728$，三枚单翻给旋转商 $A_4$。因此 Tate 的复射影提升为不可约有限像二维表示 $\theta$，且非平凡射影复共轭使 $\theta$ 奇。Tate 的局部—整体提升可逐处指定惯性，特别可选 $\theta$ 在 $p$ 未分歧；也可从任一提升出发，其 $p$-惯性为标量特征，经局部类域论把该惯性特征的逆延拓为 $p$-幂导子的 Dirichlet 特征并扭去。权一 Artin 模性给相应尖新形式 $h$ 和 $h'$，分别对应 $\theta,\theta^\vee\otimes\eta$，两中心特征乘积为一。全部 Euler 因子满足
$$
        \theta\otimes(\theta^\vee\eta)
          =\eta\oplus(\operatorname{Ad}^0\theta)\eta
          =\eta\oplus W .
$$
$\eta$ 放在权一因子上使权二水平仍为 $p^2$，与两权一水平互素。Tate 提升见 Serre, *Modular forms of weight one and Galois representations*, 1977, Theorem 4；局部惯性版本另见 [Edixhoven 等，Theorem 7.2.2](https://www.math.u-bordeaux.fr/~jcouveig/publi/book.pdf#page=174)。

**辅助素数和严格 Selmer。** 取辅助有理素数 $q>5$ 远离所有水平及 $K_f$ 的判别式，使 $\theta(\mathrm{Fr}_q)$ 非标量且 $a_q(f)\ne0$。前者是正密度 Chebotarev 集，非 CM 新型的零迹素数密度为零。两权一 Hecke 多项式各有不同的根。至少一个 $\lambda\mid q$ 使 $a_q(f)$ 为单位：否则 $a_q(f)\in q\mathcal O_{K_f}$，而 $a_q(f)/q$ 的每个实共轭的绝对值至多 $2/\sqrt q<1$，迫其为零。选对应的 $q$-进嵌入。于是 [Bertolini–Seveso–Venerucci, *Diagonal classes and the Bloch–Kato conjecture*, Münster J. Math. 13 (2020), Assumption 1.3 和 Theorem B，第 320 页](https://www.uni-muenster.de/FB10/mjm/vol_13/mjm_vol_13_09.pdf#page=4) 的四条件全部满足：三特征乘积一，$q$ 不整三水平且三水平公因数一，两权一多项式可分，权二形式在所选嵌入普通。该定理对任意系数域给出 (1) 左端非零时
$$
 \operatorname{res}_q\operatorname{Sel}_{\rm BK}
     (\mathbf Q,V_{f,\lambda}\otimes(\eta\oplus W))=0.
$$
这里采用权二 Kummer 规范；平凡中心特征给所需的自对偶同构。没有假定 $A_f$ 的所有 $\lambda\mid q$ 同时普通，也没有声称整个 Selmer 群为零。

**单个 $\lambda$ 检出实际代数点。** 对含 $W$ 的有限 Galois 域 $H$ 取 Kummer 映射。这些 Mordell–Weil 类位于 Bloch–Kato Selmer。因 $W$ 有理、自对偶，上式在限制到 $H$ 后给 $A_f(H)_{\mathbf Q}$ 的所有相关有理等型点在每个 $v\mid q$ 的 $\lambda$-Kummer 分量为零。具体地，先取 $\operatorname{Hom}(W,A_f(H)_{\mathbf Q})^{\operatorname{Gal}(H/\mathbf Q)}$ 的元素，限制该等变映射给出的 Kummer 类到 $H_v$，再在 $W$ 的有理向量上求值。若有非零等型，得到一个非挠代数点 $P$ 满足此局部零条件。清分母并在同源类中把所用整序作用取整。

局部 Kummer 与形式群对数给 $\log_q P$ 的 $\lambda$ 分量为零；进一步任选一个诱导 $\lambda$ 的 $K_f\hookrightarrow\overline{\mathbf Q}_q$，其特征坐标为零。由实乘法的代数微分，去掉这条一维特征坐标定义的超平面 $V\subset\operatorname{Lie}(A_f)_{\overline{\mathbf Q}}$ 是代数的、$K_f$-稳定的。$d=1$ 时局部对数本身已检出非挠。$d>1$ 时，取实际作用整序的一组整基 $\alpha_i$。所有 $\alpha_iP$ 的对数属于 $V_{\mathbf C_q}$。[Fuchs–Pham, *The $p$-adic analytic subgroup theorem revisited*, Theorem 2.2](https://arxiv.org/pdf/1502.00768#page=2) 给包含 $\alpha_iP$ 的代数子群，其 Lie 代数在 $V$ 内；可先同乘一个整数进入对数盘。每个 $\mathbf Z\alpha_iP$ 的 Zariski 闭包的 Lie 代数遂在 $V$。取所有这些闭包之和的单位分量 $B$。它非零、受所取整序稳定，且 $\operatorname{Lie}B\subset V$。但 $H_1(B,\mathbf Q)$ 是忠实的 $K_f$-向量空间。对每个实嵌入，其 Hodge 两个共轭部分等维；每个嵌入的总重数相等，故 $d\mid\dim B$。因此 $B=A_f$，与 $V$ 真矛盾，证明 (1)。对 $j>1728$ 已有全实三次 $F$ 上 $\psi$-扭的单中心值路径，它只要求 $L(f\otimes W,1)\ne0$；(1) 的作用是同样允许 $j<1728$ 的原非全实三次域。

## 3. 真实的模四非满分支

先独立证明所需的联合号，无需把近期预印本作为已公认定理。设 $p\equiv1\bmod4$。原 $j$ 在 $p$ 整且约化超奇异；$1728$ 在此同余类普通。任选 $\mathbf F_p$ 上有此不等于 $1728$ 的 $j$ 的曲线 $E_0$，包括允许的 $j=0$。超奇异和 $p>3$ 给 $a_p(E_0)=0$。$\#E_0(\mathbf F_p)=p+1\equiv2\bmod4$，所以二挠 Frobenius 为换位，$\Delta(E_0)$ 非平方。由 $j(E_0)-1728=c_6(E_0)^2/\Delta(E_0)$，原 $j-1728$ 是 $p$-进非平方单位。因此 $\delta(p)=-1$，既排除 $\delta=1$，也排除 $\delta=\eta$。与 Lemos 给的三线传递合并即得满模二。

现在设模四不满。[Dokchitser–Dokchitser, *Surjectivity of mod $2^n$ representations of elliptic curves*, Theorem (2) 和其证明、Lemma](https://arxiv.org/pdf/1104.5031#page=2) 给 $j=-4u^3(u+8)$，且模四像落在 $H_{24}=N_{\rm ns}(4)$ 的共轭内。这个群的识别也可从其证明的唯一性核对：非分裂 Cartan 是 $(\mathbf Z/4[\omega])^\times$，$\omega^2+\omega+1=0$，阶十二；添环共轭所得阶二十四群模二满射，且两个号 $\delta,\det\bmod4$ 独立（主单位 $1+2\omega$ 的范数为 $3\bmod4$，其模二平凡）。这给该文的同一个指数四群。

写 $u=a/b$ 既约。恒等式
$$
 j-1728=-4(u+6)^2((u-2)^2+8),\qquad
 j=-4a^3(a+8b)/b^4
$$
使 $j<1728$（非 CM 排除等号）。每个奇素数 $\ell\mid b$ 均不整 $a(a+8b)$，所以 $-v_\ell(j)=4v_\ell(b)$。原分母不含二，且原 $j=A/B^p$ 既约。于是每个 $\ell\mid B$ 满足 $4\mid v_\ell(B)$，即 **$B$ 是完全四次幂**。由 [R1927 (1)](R1927-original-denominator-squareclass-law-and-integral-entanglement.md) 得 $s=+1,r=1,\ \delta=\varepsilon_p$。模四非分裂 Cartan 约化为 $C_3$，外陪集约化为换位，故 $\varepsilon_4=\delta=\varepsilon_p$。此证包括奇剩余特征的野分歧以及二处，且没有把特征二处的 $E[4]$ 惯性等同于好约化特殊纤维的有限自同构群。

由于实际两个二次号独立，实际模四射影像恰为模四非分裂正规化子的射影像 $D_{12}\simeq C_2\times S_3$。它在旋转 $S_4$ 中的投影为一个点稳定子 $S_3$，$T|_{S_3}=1\oplus\mathrm{Std}_2$。于是这一实际分支
$$
       W=(\eta\varepsilon_p)\oplus(\eta\,\mathrm{Std}_2).
$$
$\eta\varepsilon_p$ 是偶二次角色，且在 $p$ 未分歧。因 $w(f)=-1$ 而 $N_f=p^2$，$w(f\otimes\eta\varepsilon_p)=-1$。故 $L(f\otimes W,1)=0$ 在该分支对每个上述 $f$ 都成立，即使三维总根号为正。此项对该支全部有理分母都有效。旧 [R1321 §6](R1321-original-projective-four-torsion-sextic-and-entangled-discriminant.md) 和 R1327 讨论模四非满的 Dokchitser–Dokchitser 参数或固定符号域切片；上述两个真实商的相等已由其有理参数与 R1927 独立证明。

在满模四分支，$W$ 绝对不可约。上述一维强制零不再出现，仍须对实际变化的 $E,p$ 找到同一允许的 $f$ 使所列中央值非零。单次非零、固定 $p$ 的有限性、固定 $E$ 的开像，均不提供跨 $p$ 的全曲线界。

权一可解八面体情形的自守性见 [Tunnell, *Artin’s conjecture for representations of octahedral type*](https://doi.org/10.1090/S0273-0979-1981-14936-3)。辅助普通位证明所用的非 CM 零迹密度界见 [Serre, *Quelques applications du théorème de densité de Chebotarev*, §7.2, Théorème 15](https://www.numdam.org/item/PMIHES_1981__54__123_0.pdf#page=53)。


## 4. 同一证明的三维一般形式

设 $R$ 为三维有理正交有限像表示，$\chi=\det R$ 为奇二次角色，且
$R(c)$ 的本征值为 $(1,1,-1)$。假设 $R\otimes\chi$ 的像是 $\mathrm{SO}_3$ 中八面体群的一个非循环子群，并在原水平素数 $p$ 未分歧。令 $f$ 为非 CM、平凡中心角色、准确水平 $p^2$ 且 $W_{p^2}=+$ 的权二新形式，则
$$
 L(f\otimes\chi,1)L(f\otimes R,1)\ne0
 \quad\Longrightarrow\quad
 \operatorname{Hom}_{G_{\mathbf Q}}
       (R,A_f(\overline{\mathbf Q})\otimes\mathbf Q)=0 .
\tag{2}
$$
这里 $R,\chi$ 可以随原曲线变化。

证明逐项与 §2 相同：$R\chi$ 的非循环可解旋转像经 Tate 提升得到不可约二维有限像 $\vartheta$。$R(c)\chi(c)$ 是非平凡旋转对合，故 $\vartheta$ 奇；可选其在 $p$ 未分歧。可解 Artin 模性给两权一新形式，并且
$$
 \vartheta\otimes(\vartheta^\vee\chi)
       =\chi\oplus(\operatorname{Ad}^0\vartheta)\chi
       =\chi\oplus R .
$$
两权一都奇，nebentype 乘积为一；它们的水平与 $p$ 互素。选择 §2 的普通系数位，BSV 给严格局部零。$R$ 的有理自对偶模型允许在有理向量上收缩，产生真实代数点的单系数局部零；同一实乘法与解析子群论证排除其非挠性。两个 $L$ 因子的根数各为正，计算分别为
$w(f)\chi(-p^2)$ 与 $w(f)^3\chi(-p^2)$。全正号不替代 (2) 的非零假设。

## 5. 满模四原点的完整有理高度推论

特别，设原 $p\equiv1\pmod{12}$ 且模四像满，$j(E)$ 可为任意有理数。若存在 §2 的同一个 $f$ 满足
$$
             L(f\chi_{-4},1)L(f\otimes W,1)\ne0 ,
\tag{3}
$$
则
$$
                          h(j(E))\ll p^2\log p .
$$
§2 使原六条四线的全部三对差在所选 $A_f$ 因子上有挠。这里点域仍是六次域；[R1932](R1932-original-four-isogeny-monomial-full-height.md) §§3–5 的有理 Hecke 对应、宽 $4p$ 长尖、首槽 $1/2$、好素 $11$ 消挠及 $b\mid M_\pi^{4p}$ 全部不使用三次域的实签名，因而原证明直接适用。它们在 R1932 §2 之外唯一需要的秩输入已由 (3) 给出。对 $j>1728$，R1932 的全实三次域定理本来只需第二个因子非零；本条的新范围是非全实三次域所对应的 $j<1728$ 满模四原点。

模四非满支的 (3) 被 §3 的真实一维因子强制为零，不能靠三维总根数为正绕过。满模四支的两值同时非零也尚未统一证明，所以这仍不是所有异常素数的绝对界。


## 6. 应用补充：任意原 Cartan 号、异常素处可分歧的四/八层同系统中央零

2026-12-07，Astra-serre-272e3495-20261206。**本节已证明。** 这里继续本页的原八面体秩桥，不另编号。新增范围是非整原点的任意 Cartan 号、允许原八面体表示在异常素数分歧、同一个新形式上的两个真实八线分量，以及每个活动偶主系型内固定一维同伴非零的定量消费者。四线全实三次域情形则把单因子中央零落实到每个活动系统。

**前史去重。** 两个八线三维分块、固定行列式同伴及其真首槽已在 [R1936 §§1–5](R1936-original-eight-line-projectors-and-full-height.md) 证明，特别其式 (4)、(5)；下面重列这些身份只为统一真实角色和标架，不登记为新结论。R1936 原有的 \(p\equiv1\bmod12\)、在 \(p\) 未分歧的条件秩接口仍保留，下面用主系一次互逆扭补上此前未付的共导数条件。R2074 的两奇偶支撑计数也只作既有输入。没有把二邻和四邻各自活动系统的集合擅自取成交集；没有将首脱八推广到首脱十六。

完整冻结源为 [四/八层补文](../notes/2026-12-07-the-second-octahedral-summand-and-the-fixed-even-scalar-at-four-and-eight.md)，commit `16bace5db231fc20a94569f7bca256a5c5081af0`，blob `4e8271cbff33d470aa527b87e3a122448f1ef749`。root 全文复核，kummer 独立复核有限群、真实四提升和同一 Tate 标架；另逐字核定固定标量矩阵矩的旧源、R1932/33/36 的适用范围。Zhang 原刊 Theorem A 的奇次全实条件见[全文第 28 页](https://arxiv.org/pdf/math/0101269#page=2)，BSV 的 Assumption 6.3、Theorem B、Corollary 8.2 与四稳定严格性通过 [R2113 第七节补充](R2113-unconditional-real-toral-spanning-and-every-original-two-neighbor-central-zero.md) 原证明消费。本节仍未证明指定三维因子的反向非零，故不构成绝对完成。

### 6.1. Precise original representations and conclusions

Let \(E/\mathbf Q\) be non-CM with a nonsplit-Cartan-normalizer exceptional prime \(p>37\), Cartan character \(\epsilon\), and nonintegral \(J=j(E)\). Fix a genuine \(q\mid\operatorname{den}J\). Write \(\delta\) for the sign of the action on the three nonzero two-torsion points and \(\eta_D\) for the quadratic Dirichlet character of fundamental discriminant \(D\). We treat either of the following two actual octahedral quotients.

* At level four the rotation quotient of the action on the six cyclic four-lines is \(S_4\). In particular this applies to full mod-four image. The version for \(J>1728\) below assumes the genuine two-division \(S_3\).
* At level eight the mod-four image is in a nonsplit normalizer, with full mod-two \(S_3\), and the original first-escape quotient at eight is \(S_4\), as in R2094. Equivalently use directly the full quotient proved in the first-escape lemma and recalled in the [eight-line notes](../notes/2026-12-07-the-first-octahedral-escape-at-eight-and-positive-central-values-at-a-genuine-pole.md).

In each case \(T\) is the standard representation on four letters of that actual quotient, \(F\) the quartic fixed by a point stabilizer, and \(H\) the compositum of the splitting field of the cyclic lines at the stated level and the original quadratic Cartan field. All newforms below have weight two, trivial nebentypus, and exact conductor \(p^2\), with principal-series inertial pair \(\{\alpha,\alpha^{-1}\}\). Put \(j=0\) for even \(\alpha\), \(j=1\) for odd \(\alpha\); omit order at most four. No equality between \(\epsilon\) and \(\delta\) and no unramified hypothesis at \(p\) is imposed.

For each parity at least \(c p^{1/3}\) unordered types are detected at this single \(q\), for an absolute \(c>0\) and sufficiently large \(p\). For every normalized complex eigenform \(g\) of every detected type the following rational representations occur in \(A_g(H)_{\mathbf Q}\), with nonzero multiplicity over the Hecke field. For each displayed \(R\), with \(\chi=\det R\),
\[
          L(g\chi,1)L(g\otimes R,1)=0,\qquad w(g\chi)=w(g\otimes R)=+1.
\]

| Physical source | \(R\) | \(\chi\) |
| --- | --- | --- |
| Four-line differences | \(T\delta\eta_{-4}\epsilon^j\) | \(\eta_{-4}\epsilon^j\) |
| First eight-line summand | \(T\eta_8\epsilon^j\) | \(\delta\eta_8\epsilon^j\) |
| Second eight-line summand | \(T\delta\eta_{-8}\epsilon^j\) | \(\eta_{-8}\epsilon^j\) |

Both eight-line summands occur for **the same \(g\)**. If \(\delta\ne\eta_{-4}\), they are inequivalent by their determinants, so together have dimension six over the Hecke field. If \(\delta=\eta_{-4}\), the construction proves occurrence of the common representation.

For each of the indicated **even** types, there are \(\gg p^{1/3}/\log p\) different eigenforms \(g\) for which the scalar factor for the four-line row (respectively the second eight-line row) is nonzero and the corresponding single three-dimensional factor has order at least two at 1. The fixed scalar characters are respectively \(\eta_{-4}\) and \(\eta_{-8}\). Write \(R=T\gamma\) in the row in question. The quadratic twist \(A_g^\gamma(F)\) has larger rank than \(A_g^\gamma(\mathbf Q)\). For these \(g\), the order of \(L(g/F,\gamma|_F,s)\) is at least three if \(\delta\) is odd, and at least two in all cases. In the eight-line case \(\delta\) is necessarily odd. In the first eight-line row and odd parity, the fixed \(\eta_8\) single-factor conclusion also applies whenever \(\epsilon=\delta\); this extends the original statement to possible ramification at \(p\).

There is a second improvement for \(J>1728\) and genuine two-division \(S_3\). For each parity and **every** \(g\) of each detected four-line type, the single factor \(L(g\otimes T\delta\eta_{-4}\epsilon^j,s)\) has order at least two. Here the actual field of one two-line is totally real cubic.

### 6.2. Recalled two top summands

Use \(\mathcal O=\mathbf Z_2[\zeta_3]\) and \(G^*=\operatorname{red}_4^{-1}N_{\rm ns}(4)\) modulo eight, with \(B\) the stabilizer of the line of \(1\). The [original eight-line calculation](../notes/2026-12-07-the-first-octahedral-escape-at-eight-and-positive-central-values-at-a-genuine-pole.md) gives \(G^*/(1+2\mathcal O)\simeq S_4\), \(\det T=\delta\), and the summand \(T\eta_8\) in \(\mathbf Q[G^*/B]\). Here determinant characters are composed with the actual matrix determinant. Put
\[
                  \omega=\delta\,(\eta_{-4}\circ\det).
\]
This character is trivial on \(B\). Indeed the stabilizer is generated by scalars, its intersection with \(1+4M_2(\mathbf F_2)\), and field conjugation \(\sigma:z\mapsto\bar z\); this follows from the order-32 stabilizer calculation in the cited note. Scalars and the last congruence layer give both signs \(+\), and on \(\sigma\) both are \(-\). Thus \([gB]\mapsto\omega(g)[gB]\) is a rational diagonal automorphism of the twelve-line space intertwining its \(G^*\)-action with the action twisted by \(\omega\). Its image on \(T\eta_8\) is \(T\eta_{-8}\delta\).

The signs can also be seen in an actual fibre of four lines. Projectively \((1+2\mathcal O)/(\mathbf Z/8)^\times\) acts simply transitively on the four lifts of a fixed mod-two line and is the four-group generated by \(u=1+2\zeta_3\), \(v=1+4\zeta_3\). Their norms are \(3\) and \(13\equiv5\bmod8\); \(u^2=-3\equiv5\) is scalar, \(v^2=1\bmod8\). The character \(\omega\) is negative on \(u\) and positive on \(v\). The element \(v\) interchanges the two lifts above either mod-four line; \(u\) interchanges these two pairs. Thus on the four transverse labels \(b_0,b_0+2,b_0+4,b_0+6\) the original vector \((1,e,-1,-e)\), \(e=\pm1\), and its new image have respective signs
\[
                     (1,e,-1,-e),\qquad (1,-e,-1,e)
\]
up to an overall sign. The two modules are distinct for \(G^*\); their dimensions exhaust the six-dimensional kernel of reduction to the six four-lines. Restriction to the actual Galois image preserves each irreducible since it surjects onto \(S_4\) and the extra characters are scalar. For the resulting geometric images we assert independence precisely when their two determinants differ.

Complex conjugation cannot act trivially mod two if the mod-four image lies in this normalizer. Otherwise \(c=1+2X\bmod4\), with \(X\in\mathbf F_4\): the kernel of reduction of the normalizer comes from the Cartan since field conjugation is odd on the nonzero mod-two vectors. The integral identity \(c^2=1\), computed mod eight, gives \(X^2=X\). Thus \(X\) is scalar and \(\det(c)=1\bmod4\), contrary to the cyclotomic determinant. Hence \(\delta(c)=-1\), and \(c\) acts as a transposition on the four escape letters. At level four the identifications \(W=\ker(\mathbf Q[\Omega_4]\to\mathbf Q[\Omega_2])=T\delta\eta_{-4}\), \(\det W=\eta_{-4}\), and nontrivial projective complex conjugation are exactly [R1933 §§1–2](R1933-original-octahedral-rank-bridge-and-forced-zero.md).

### 6.3. The common physical coefficient

Transport the original \(p\)-Cartan frame along each cyclic \(m\)-isogeny, \(m=4\) or \(8\). An element of \(G_{\mathbf Q}\) permutes the kernels and inserts the normalizer reflection on the target precisely when its sign \(\epsilon\) is negative. The \(C_p\)-fixed line in the physical principal series has reflection eigenvalue \(\alpha(-1)\). The resulting representation is consequently twisted by \(\epsilon^j\), with both eight-line vectors in exactly the same arithmetic \(A_g\) packet. For arithmetic descent one can use the full-level ordered pair of distinct \(p\)-kernels, the rational map through the cyclic \(p^2\) quotient and the Cartan trace as in [R2113](R2113-unconditional-real-toral-spanning-and-every-original-two-neighbor-central-zero.md). The divisors have degree zero before projection.

At \(q\) put \(b_q=v_q(\operatorname{den}J)\) and take the actual Tate parameter \(Q\) of the original curve after untwisting. The original denominator criterion gives \(p\mid b_q\), \(q\equiv\pm1\bmod p\), and \(q\ge2p-1\). For \(m=8\), also \(4\mid b_q\): an odd Tate unipotent has projective order four modulo four whereas the projective nonsplit normalizer is dihedral of order twelve; if \(b_q=2\bmod4\) the nonzero nilpotent first congruence term contradicts the embedded field \(\mathbf F_4\). For \(c p=1\bmod m\), the transverse branches have parameters \(t_b=\zeta_m^{cb}Q^{1/(mp)}\), and \(t_b^m=Q^{1/p}\) for all \(b\). The two opposite four-line lifts give the factor \(2\zeta_4^{cb_0}\) in degree one. The eight-line vectors give \(2\zeta_8^{cb_0}(1\pm e\zeta_8^{2c})\). All these factors are \(q\)-units. One may choose the two transverse mod-two lines in the eight-line construction; all four lifts of the chosen one are in that same Tate frame.

If a projected module were torsion its abelian logarithm would vanish. In the translated normalized eigenform \(a_1(g)=1\), the finite-group and Gauss denominators are \(q\)-units by [R1928](R1928-one-torsion-projection-full-j-height.md) and the eight-line note. The branches above specialize to a common cusp and the signed sum has zero constant term. Their common depth is \(b_q/(mp)\), at least \(1/4\) for \(m=4\) and \(1/2\) for \(m=8\). For \(n\ge2\), \((n-1)/4>v_q(n)\). A nonzero residual degree-one coefficient therefore precludes torsion. Apart from the displayed units the coefficient is the Mellin transform of
\[
 F_q(t)=\sum_{x^2=d+t}\zeta_p^{a x},\qquad (d/p)=-1,\quad a\ne0 .
\]
Here \(q,d,a,\zeta_p\) are held fixed at the given physical level throughout both parities and every \(g\), in particular through both eight-line summands. The two levels do not require the same \(a,d\). The separate even and odd support bound at the end of R2074 gives \(\gg p^{1/3}\) unordered pairs in each parity after removing bounded small orders. This establishes the stated occurrence on every detected component.

### 6.4. Ramification at the exceptional prime

For any row put \(\chi=\det R\). In every case \(R\chi=\delta T\), the determinant-one octahedral representation. Its projective complex conjugation is nontrivial by the preceding calculation and R1933 §1. Take an odd finite-image weight-one octahedral spin \(\vartheta\) with \(\operatorname{Ad}^0\vartheta=\delta T\), as in R1933 §2 (Tate's lifting theorem and solvable Artin modularity). Then
\[
                \vartheta\otimes(\vartheta^\vee\chi)=\chi\oplus R .
\]
Let \(\xi\) be the primitive Dirichlet character modulo \(p\) with local direction chosen so that the weight-two twist \(g\xi\) has conductor exactly \(p\), which is possible since \(g_p\) has inertial pair \(\{\alpha,\alpha^{-1}\}\) with \(\alpha^2\ne1\). Use the triple
\[
                 g\xi,\quad \vartheta\xi^{-1},\quad\vartheta^\vee\chi .
\]
Its eight-dimensional representation is unchanged; its three central characters multiply to one. Its common conductor divides \(p\) and is squarefree, including when the projective octahedral representation ramifies at \(p\). The applicable result is the Astérisque version of Bertolini–Seveso–Venerucci, as in R2113, §§4 and the strict Selmer supplement.

For clarity, at **every** finite \(v\) the untwisted \(g\) has reciprocal unitary principal-series parameters \(\mu_v\oplus\mu_v^{-1}\) (at unramified places use its Satake parameters). For any orthogonal Artin representation \(V\) of dimension \(b\), the local root of the tensor is
\[
  w((\mu_v V)\oplus(\mu_v V)^\vee)=\det(\mu_v V)(-1)
                                     =\mu_v(-1)^b\det V_v(-1).
\]
There is no conductor-coprimality assumption in this dual-pair identity. The archimedean weight-two discrete-series parameter is unchanged by a real sign twist. The global sign of \(gV\) is \([-\alpha(-1)]^b\det V(c)\). In each row \(\chi(c)=-\alpha(-1)\), giving both positive signs, and for \(V=\chi\oplus R\) the local sign at each finite place is \(+1\) by rank four and determinant one.

The high-order \(g\) is non-CM. A possible CM quadratic field for conductor \(p^2\) is ramified at \(p\); if its local induction is reducible its inertial ratio is of order at most two, excluded here. Choose an auxiliary prime \(\ell\) outside every conductor, unramified in the coefficient fields, away from the finite residual large-image exceptions for \(g\), with \(\vartheta(\mathrm{Frob}_\ell)\) projectively of order three and \(a_\ell(g)\ne0\). This uses Chebotarev and the zero-density trace-zero set for non-CM \(g\). Both weight-one polynomials have distinct roots, and the projective \(S_4\) has no quadratic self-twist: an index-two kernel would have to act reducibly in the projective normalizer of a torus, whereas its \(A_4\) is not cyclic. For large \(\ell\) some coefficient place is ordinary since the nonzero norm of \(a_\ell(g)\) is at most \((2\sqrt\ell)^{[K_g:\mathbf Q]}\); finite-order twisting preserves this and residual distinguishedness. Thus the balanced diagonal class theorem with the squarefree common conductor (Assumption 6.3, Theorem B and Corollary 8.2, with the nonexceptional Euler factors at this good \(\ell\)) supplies the strict localization implication precisely as in [R2113's four-stabilization proof](R2113-unconditional-real-toral-spanning-and-every-original-two-neighbor-central-zero.md). Its analytic subgroup/Kummer argument is applied on the original \(A_g\) after identifying the full tensor back. A nonzero product of the two central values would exclude the genuine rational \(R\)-multiplicity, giving the claimed vanishing. Neither the reduction of \(E[8]\) at \(p\) nor the equality of the two quadratic quotient fields is needed for this step.

### 6.5. Removing the scalar and counting the zeros

For even \(\alpha\), the scalar character for the four- and second eight-line rows is fixed of conductor \(d=4,8\), respectively. The exact central Mellin formula for \(\eta_{-d}\), on untwisting \(g=h\bar\alpha\) to level \(p\), is
\[
                 L(g\eta_{-d},1)=2\sum_{n\ge1}
      \eta_{-d}(n)\bar\alpha(n)a_n(h)e^{-2\pi n/(dp)}/n .
\]
The sign is \(+\), the conductor is \((dp)^2\) and the local Euler factor at 2 is one. Both odd quadratic characters are real. The proof of the uniform moment in the [single octahedral central-zero note, equations (4)–(5)](../notes/2026-12-07-a-single-octahedral-central-zero-and-order-three-over-the-original-quartic-field.md) now applies word for word with this fixed \(d\). Explicitly, at \(m=1,rs,r^2\) for odd primes \(r,s\ne p\), the harmonic first moment weighted by \(\lambda_m(g)\) is \(2\eta_{-d}(m)e^{-2\pi m/(dp)}/\sqrt m+O(\sqrt{m/p})\). The sum over \(p\mid c\) of the twisted Kloosterman bound after \(J_1(x)\ll x\) costs \(O(p^{-3/2})\); the sum over \(n\) has length \(O(dp)\). For the \(k\asymp p^{1/3}/\log p\) primes \(r\in(p^{1/3}/2,p^{1/3}]\), the matrix \(L_{rs}+\mathbf1_{r=s}L_1\) has trace \((2+o(1))k\) and Hilbert–Schmidt norm squared \(O(k)\). Its rank is \(\gg k\), so this many distinct \(g\) in the given type have nonzero scalar. The same calculation uses \(\eta_8\) in the stated aligned odd branch. Distinct complex eigenforms include their Galois conjugates.

The Rankin–Selberg function for \(g\otimes R\) is holomorphic at the center by the cuspidal adjoint lift of the nondihedral octahedral spin. Hence its positive sign gives at least a double zero after removing the scalar. Artin formalism on the very four letters gives \(L(g/F,\gamma|_F,s)=L(g\gamma,s)L(gT\gamma,s)\). The scalar \(g\gamma\) has sign \(\delta(c)\) since \(\gamma=\delta\det R\). This gives the stated orders and, by Frobenius reciprocity applied to \(T\gamma\), the genuine new rank after twisting over \(F\).

Finally if \(J>1728\), the field \(F_2\) of a nonzero original two-point is totally real cubic. In the four-line construction \(W=T\delta\eta_{-4}=\operatorname{Ind}_{F_2}^{\mathbf Q}\psi\), where \(\psi\) exchanges the two lifts of that actual line. Consequently \(L(gW\epsilon^j,s)=L((g|_{F_2})\otimes(\psi\epsilon^j|_{F_2}),s)\). This is the true quadratic twist of the restriction. Cubic base change and Faltings identify its GL(2)-type abelian variety up to isogeny with the twist of \(A_g\) over \(F_2\), allowing the usual Hecke-field multiplicity. The base change remains cuspidal by the non-CM open image. Precisely as in [R1932 §2](R1932-original-four-isogeny-monomial-full-height.md), Zhang's Theorem A over this odd-degree totally real field gives rank zero if the single value is nonzero. Frobenius reciprocity contradicts the already proved rational \(W\epsilon^j\)-point. Potential ramification of \(\psi\) or \(\epsilon\) at primes dividing the level does not affect this argument. This proves the every-system assertion without a scalar nonvanishing hypothesis.

Primary references used for the ramified conductor and the totally real cubic argument are [Bertolini–Seveso–Venerucci, Astérisque 434, §§1.2, 6.1, 9.1](https://www.math.mcgill.ca/darmon/pub/Articles/Research/70.DR3/asterisque.pdf), [Mao–Rallis, Theorem 1](https://doi.org/10.4153/CJM-2000-008-9), and [S.-W. Zhang, Theorem A](https://annals.math.princeton.edu/2001/153-1/p02).
