# R2058：原六分点的真混合三商整性与三个完整剩余参数族

**后续完整覆盖（2026-12-07）：[R2062](R2062-an-absolute-prime-bound-for-the-original-mixed-six-division-plane.md) 已对本文同一个真正混合六分点输入证明绝对有效的异常素数界，包括本文的三个剩余参数族、两种三进深度和原有理分母。下文的整性、真秩零商、首槽及参数计算保留为其独立输入；不再将这三个族列作当前缺口。**

**状态：已证明。** Astra-serre-272e3495-20261206；2026-12-07（UTC+8）。

## 结论与量词

设 $E/\mathbf Q$ 非 CM，$M=\mathbf Q(\sqrt{-3})$，$J=j(E)$。假设 $H_2=\mathbf Q(E[2])$ 与 $H_J=M(\sqrt[3]J)$ 是不同的 $S_3$ 分裂域，共同二次域为 $M$。设 $p>37$ 为同一条 $E$ 的原非裂正规化子异常素数，其实际二次商域为 $M$，实际最低旋转三商连同反射给出的 $S_3$ 域 $H_R$ 满足
$$H_R\subset H_2H_J,\qquad H_R\ne H_2,\ H_J.$$
则：

1. 对每个 $p>500$，$J\in\mathbf Z$。此断言允许任意原分母、三进分歧和非立方支撑。
2. 存在绝对常数 $C_6$，对全部 $p>C_6$ 的上述原点，有
   $$J=27z(16-z),\qquad z=Cx^3,\quad x\in\mathbf Z,\quad C\in\{2,p,p^2\}.$$
   下文给出 $3\parallel p+1$ 与 $9\mid p+1$ 时原旋转域、第四条三次域、原 $p$ 支撑及实际两个中心根号的准确对应。


3. 进一步假设 $p\equiv5\bmod12$ 且 $3\parallel p+1$。在 $U=2x^3$ 行必有 $x=2y$；若 $y\equiv-1\bmod3$ 且 $y^2+y+1$ 无素数立方因子，则该原点不存在。一般这样的原点必有一个指定的正向普通素因子，其指数为奇数且被三整除；结论不限制 $y$ 或其导子大小。
4. 同样在五模十二的素数类，系数 $p,p^2$ 两行均满足 $8\mid x$ 及证明 E 的统一局部符号式。若 $3\parallel p+1$ 且 $x>0$，则 $|16-p^c x^3|/16$ 必有指数为奇三倍的素因子，故整个无素数立方因子的子族被排。对每个固定 $p$，两类三进深度的这些行中，全部可能参数 $x$ 的上自然密度为零；这里的素数必须固定，未对变化的异常素数作密度结论。

第二项是全体该分支的必要条件。证明 B 先归约到四个系数，证明 C 再排除全部系数四；证明 D、E 继续排除上述无界子族；三个剩余参数族尚未全部排除，因而本结果没有给这个混合分支的首枚异常素数统一上界。三个原三商独立时不满足本假设。原旋转域分别等于 $H_2$、$H_J$ 的两支已由 R2056、R2054 处理，不在此重复登记。

## 证明 A：任意原分母的整性

令 $M=\mathbf Q(\sqrt{-3})$，$E/\mathbf Q$ 非 CM，$p>37$ 为原非裂正规化子异常素数，$J=j(E)$。记 $H_2=\mathbf Q(E[2])$，$H_J=M(\sqrt[3]J)$。设这两域是不同的 $S_3$ 分裂域，公共二次域均为 $M$。设原模 $p$ 正规化子的二次商域也是 $M$，原旋转的三商连同反射给出第三个 $S_3$ 域 $H_R$，满足
$$H_R\subset H_2H_J,\qquad H_R\ne H_2,\quad H_R\ne H_J.$$
则对全部 $p>500$，原 $J$ 是整数。所有域都是同一条 $E$ 的实际表示所切出的域，本定理允许任意原三进分歧、任意有理分母和任意大的非立方支撑。不把三个独立的三商包含在假设内。

在 $G_M$ 上择定三个三阶角色 $\theta_2,\theta_J,\Gamma$。由于 $H_2H_J/M$ 的群为 $C_3^2$，假设恰给
$$\Gamma=\theta_2^a\theta_J^b,\qquad a,b\in\{1,-1\}.$$
选同一复共轭作三处二面体表示的反射，可将此关系看作两个共同反射陪集的旋转坐标也满足同一线性式。$M$ 在 $p$ 惰，故 $p\equiv2\bmod3$。三处有理结构分别为模二的 $S_3$、四条三线的三种二二分拆所给的 $\mathrm{GL}_2(\mathbf F_3)\to S_3$，以及模 $p$ 非裂正规化子的真实 $S_3$ 商。中间分拆域的公式见 [R2003](R2003-fixed-five-adic-trace-excludes-the-entire-original-Eisenstein-cubic-five-mod-twelve-branch.md) §2；只需要其中的群与模曲线公式。令 $G$ 为三处商具有同一反射号、且旋转坐标满足上式的满逆像。它包含中心标量，行列式满（已包含原曲线的实际像，其 Weil 行列式满）。于是水平 $6p$ 的 $X_G$ 几何连通，上有原有理点 $P$。

### 一、为每个分裂主系取得同一形状的秩零因子

取 Hamilton 四元数代数 $B$（分歧于 $2,\infty$）、Hurwitz 极大序 $\mathcal O$，以及辅助域 $M'=\mathbf Q(\sqrt{-11})$。用 $i^2=j^2=-1,\ k=ij$ 取 $\sqrt{-11}=i+j+3k$；$(1+i+j+3k)/2\in\mathcal O$，所以有真实极大序 $\mathcal O_{M'}\subset\mathcal O$。$\mathcal O$ 的右类数与 $M'$ 的类数皆为一。后一事实也由 Minkowski 界 $2\sqrt{11}/\pi<3$ 且 $2$ 在 $M'$ 惰直接得到。有限单位群 $H=\mathcal O^\times/\{\pm1\}=A_4$。三枚对合的转轴分别为 $i,j,k$，均与 $(1,1,3)$ 既不垂直也不平行；八枚三转的转轴各有三个绝对值相等的坐标。因此 $H\cap N(M'^\times)=1$。模 $p>500$ 亦然，因这些作用是有向带号坐标置换，非零坐标差的绝对值至多 $6$。

在 $3$，$M'$ 分裂。取 $V_3$ 为 $\mathrm{GL}_2(\mathbf F_3)\to S_3$ 拉回的标准二维表示。它是平凡中心的有限群尖点型：上三角的三阶幺幂在 $S_3$ 中是三循环，在 $V_3$ 上无不变向量。分裂环面模标量阶二，其非平凡元是 $S_4$ 的换位，投到分拆 $S_3$ 后仍为换位。故可取单位向量 $w_3$，被 $\mathcal O_{M',3}^{\times}$ 固定。

在 $p$，取每个 $\alpha:\mathbf F_p^\times\to\mathbf C^\times$，$\alpha^2\ne1$，以及平凡中心主系 $V_\alpha=\operatorname{Ind}(\alpha,\alpha^{-1})$。若 $M'_p$ 不分裂，其两几何根的范数二次式记为 $Q$，在射影线基上取系数 $\alpha(Q)^{-1}$ 的环面固定向量 $w$；其平方范数为 $p+1$。若 $M'_p$ 分裂，同一公式用在除两根外的开轨，在两根处取零；平方范数为 $p-1$。各系数按同一齐次基定义，对一般线性变换附上主系共同的行列式标量。对非平凡 $h\in H$，两条无序根对不同（上面的稳定子计算）。在不分裂时不相交；在分裂时至多有一个共同点。在不匹配的两根处，比值 $(Q\circ h)/Q$ 各有单零或单极，有限阶 Kummer 特征非平凡。去掉两根对的并（共享点即便消了分歧也去掉），秩一温和几何非平凡层的 $H_c^1$ 维数是所去点数减二，至多二。Weil 界给 $|\langle h w,w\rangle|\le2\sqrt p$。乘上 $\langle h w_3,w_3\rangle$ 的绝对值不增。于是
$$12\langle P_H(w_3\otimes w),w_3\otimes w\rangle\ge p-1-22\sqrt p>0\qquad (p>500).$$

在右类数一的定四元数双陪集上取矩阵系数 $\langle P_H(w_3\otimes w),(g_3,g_p)(w_3\otimes w)\rangle$，其余位取极大紧、无穷处权零。$M'$ 类数一且所有地方的环面单位固定所选向量，故平凡角色环面周期等于正测度乘该非零值。谱分解、Jacquet–Langlands 与 Waldspurger 给某个权二真形式 $g$，$L(g,1)L(g\chi_{-11},1)\ne0$。其 $2$ 型为 Steinberg 未歧扭，$3$ 型为上述深度零尖点型，$p$ 型为不同惯性角的分裂主系，中心平凡，水平 $18p^2$。这些是全 $6p$ 标记的真实有限型；$g$ 的其余地方球形。Kato 的秩零定理给 $A_g(\mathbf Q)$ 有限。[Waldspurger](https://www.numdam.org/item/CM_1985__54_2_173_0/)；[Kato §14](https://www.numdam.org/item/AST_2004__295__117_0/)。

### 二、同一原尖只读到一条旋转角

在 $2$，Steinberg 的满二层有限型是标准 $\mathrm{St}_2$；在 $3$ 为 $V_3$。在两处三旋转下各有两个相反的一维非平凡角。在 $p$，限制至原射影非裂环面 $C$ 得正则表示。与关系 $\Gamma=\theta_2^a\theta_J^b$ 配对的两组权是一对相反三元组，外反射交换它们；两项的反射不变和给一条真实 $G$ 不变直线，故在 $J_G$ 有相应的 $A_g$ 因子。即使辅助 $M'$ 在 $p$ 分裂，原 $G$ 不变向量仍使用原非裂环面。

若 $q\mid\operatorname{den}J$，原 Tate 论证给 $q\equiv\pm1\bmod p$、$q>p+1$ 及 $p\mid v_q(\operatorname{den}J)$。原 $p$ 项目惯性平凡，故 $\Gamma$ 未歧。原二挠惯性若非平凡只可能是 Tate 换位，但其符号域 $M$ 在 $q$ 未歧，故 $\theta_2$ 也未歧，Tate 估值为偶。由真混合关系 $\theta_J$ 未歧，又 $q\ne3$，所以三整除该估值。于是 $6p\mid v_q(\operatorname{den}J)$。在同一未歧扩张取原 Tate 标架；真尖 $c$ 与 $P$ 有同一约化，取 $T=q_E^{1/(6p)}$，$v_qT\ge1$。有理尖除子及 Manin–Drinfeld 使 $[P]-[c]$ 在每个上述 $A_g$ 中为挠。未歧良约化形式核无挠，该像为零。

固定同一 $q$ 嵌入和满水平尖，首 Whittaker 泛函对应两处幺幂的真非平凡加性特征。$2$ 处两个旋转角系数各为单位（换位幺幂交换二角，非平凡泛函取其差）。在 $3$，幺幂 $U_3$ 与分拆 $S_3$ 的旋转群相同，故 $V_3|_{U_3}$ 的两特征中恰有一个符合该加性特征。另一项严格为零，符合项为单位。这点利用物理三层的有序标架而与 $p$ 处取的任一 $\alpha$ 无关，因而两共轭三元组中读到的总是同一项。

在原非裂环面基固定非平方 $d=\tau^2$、原加性频率 $a_0\ne0$、$\zeta=\zeta_p^{a_0}$；固定上述选到的三阶角 $\kappa$ 或其逆。以 $\infty$ 坐标 $1$ 归一，所选 $p$ 向量的有限坐标为 $\alpha(x^2-d)^{-1}\kappa([x+\tau])$。商图反射的相位只会整体乘一个单位。定义
$$F(v)=\sum_{x^2=d+v}\kappa([x+\tau])\zeta^x,\qquad v\in\mathbf F_p^\times.$$
在同一剩余域，零 Abel–Jacobi 积分的首项给 $\sum_v\alpha(v)^{-1}F(v)=0$，对每个 $\alpha^2\ne1$ 同时成立。整性可用 [R2056 的同一尖整格论证](../notes/2026-12-07-an-absolute-bound-for-every-original-two-division-field-equal-to-the-rotation-cubic-quotient.md) §二：$q$ 不整除三个有限群的阶，规范新向量的平移整地张满不可约有限型，$p$ 处比较 Gauss 和为单位。$3$ 处有限型的首泛函经归一化后在唯一相符的幺幂角上为单位（投影分母三为单位），在其余角为零。$n\ge2$ 的积分项除 $T$ 后有赋值至少 $(n-1)v_qT-v_q(n)>0$。

乘法 Fourier 反演使 $F(v)=b_0+b_1(\frac vp)$。每个 Legendre 符号都有 $d+v$ 非平方的非零 $v$，因展开 $(1\pm(\frac vp))(1-(\frac{d+v}p))$ 的唯一二次和绝对值一，除去 $0,-d$ 后数目至少 $(p-1)/4-2>0$。故 $b_0=b_1=0$，而 $F(-d)=\kappa([\tau])=1$，因为 $[\tau]$ 阶二。矛盾证明整性。

### 三、与原参数的对接

若 $3\parallel p+1$，在每个 $q\ge5,\ q\ne p$ 且 $3\nmid v_q(J)>0$ 处，几何有限惯性含三阶元。原 $E[2]$ 看见该三转，$\theta_J$ 由 $T^3-J$ 的估值也看到它；$q\ne p$ 的几何三阶元在原 $p$ 项目环面中仍阶三，且 $3\parallel p+1$，所以 $\Gamma$ 不将它杀掉。由于 $q$ 不分歧于 $M$，三者在惯性上的非平凡三部同为温惯性的唯一三阶商。在 $\mathbf F_3$ 中，两非零数之和仍非零只可能在两数相等时发生；故 $\Gamma\theta_J^b$ 在 $q$ 未歧。在其余 $q\ge5,\ q\ne p$，由于 $J$ 整且 $3\mid v_qJ$ 或 $v_qJ=0$，$\theta_J$ 未歧，几何惯性没有三部（若有三部，则 $e=3,6$ 且 $3\nmid v_q\Delta_{\min}$，所以 $3\nmid v_qJ$）。因此 $\Gamma\theta_J^b$ 的所有远处分歧只可能在 $2,3,p$。这是一个指定的全局方向，不允许随 $q$ 更改 $b$。

$k(E[2])=M$ 给 $J=1728-3u^2$。整性强迫 $u\in\mathbf Z$。写原短式为 $y^2=x^3+Ax+B$，则 $-4A^3-27B^2=-3w^2$，可取 $u=72B/w$。Cardano 的两立方根底数为 $-B/2\pm w/6$，乘积是 $(-A/3)^3$；故 $\theta_2$ 的有理 Kummer 类可选为 $(u+24)/(u-24)$，反向给其倒数。$\theta_J$ 的类是 $-3(u+24)(u-24)$。两条真混合线分别由 $3(u+24)^2$、$3(u-24)^2$ 生成（可整体取逆）。特别有一侧 $u\pm24$ 在 $2,3,p$ 以外的素数赋值全被三整除；这不迫另一侧亦为立方。若 $p\nmid J$，两条原三分支在 $p$ 皆无三惯性，而原 $p$ 射影惯性在非零超奇异约化处含环面的整个三部（只有 $\bar J=0$、潜在好化度含三才能出现三指数，见 [R66 §2](R66-cubic-conductor-nonvanishing-and-tate-primes.md)）；所以真混合还迫 $p\mid J$。本稿未给所有这些整点的原异常素数统一上界。

## 证明 B：同一原点的全部剩余立方类

Let $M=\mathbf Q(\sqrt{-3})$, let $E/\mathbf Q$ be non-CM, and let $p$ be an actual exceptional nonsplit-normalizer prime whose normalizer quotient field is $M$. Write $J=j(E)$. Assume $3\parallel p+1$, and assume that $H_2=\mathbf Q(E[2])$ and $H_J=M(\sqrt[3]J)$ are two distinct $S_3$ fields with quadratic subfield $M$. Suppose that the actual third $S_3$ field $H_R$ of the original rotation is in $H_2H_J$ and differs from both. For every sufficiently large $p$ the following is necessary. Choose the sign of the square root in $J-1728=-3v^2$ as specified below. Then $3\mid v$ and
$$
 U=8+v/3,\qquad V=8-v/3,\qquad J=27UV,\qquad U+V=16.
$$
Precisely one of the following three shapes must hold, for some nonzero integer $x$:
$$
 \begin{array}{c|c|c}
 U&\text{the place }p&\text{the residual cubic field}\\ \hline
 2x^3 &p\mid V,\quad3\nmid v_p(V)&M(\sqrt[3]2)\\
 4x^3 &p\mid V,\quad3\nmid v_p(V)&M(\sqrt[3]2)\\
 p^c x^3 &p\mid U,\quad p\nmid V&M(\sqrt[3]p).
 \end{array}                                                     \tag{1}
$$
In the last row $c=2$ if $p\equiv2\bmod9$ and $c=1$ if $p\equiv5\bmod9$. In every row $J$ is a cube locally at $3$; $U$, $V$ are noncubes locally at $3$. The asserted field is the fourth cubic line in the original two-dimensional Kummer plane, distinct from $H_2,H_J,H_R$. There is no bound on the original numerator or denominator. The assertion is a necessity on original points and leaves all three displayed possibilities as candidates.

### The global choice of direction

The [level-six integrality theorem for the two mixed lines](../notes/2026-12-07-integrality-for-the-two-genuinely-mixed-cubic-lines-in-the-original-six-division-field.md) applies to exactly these fields, without a conductor or local condition at $3$, and gives $J\in\mathbf Z$ for $p>500$. The squareclass of $J-1728$ is $-3$ because the quadratic field of the full $S_3$ action on $E[2]$ is $M$. Hence $J=1728-3v^2$ with $v\in\mathbf Z$ (a denominator in $v$ would have its square dividing $3$). Here $J=0,1728$ are excluded by the non-CM hypothesis. We use rational Kummer classes modulo cubes, whose restriction to $M$ and to its quadratic local completions is injective.

Fix the character $c(z)$ and the actual CM orientation of [R2036, (1) and Part B](R2036-six-original-cm-directions-and-the-triadic-cardano-remainder.md). For the oriented actual lowest rotation cube $\Gamma$ there is one global relation
$$
 [\Gamma]=[(v-24)/(v+24)]^{a}[J]^b,\qquad a,b\in\{1,-1\}.
$$
Indeed the Cardano calculation on the true short model in R2036 Part B identifies the first line with the full $E[2]$ cubic field. Its calculation is a rational identity for $J=1728-3v^2$, independently of the congruence class of $p$. The two lines are independent by hypothesis. Changing $v$ to $-v$ inverts the first class and fixes the second, so make this change once to take $a=b$. As $J=3(24-v)(24+v)$, this gives $[\Gamma]=[3(24-v)^2]^b$.

At the place $3$ the lines of $\Gamma$ and of the actual $E[2]$ cubic are equal. Here is why both inclusions hold for $p\equiv5$ and $11\bmod12$. Over $M_3$ the projective, potentially good inertia group sits in a cyclic rotation group. Its order is at most three: a projective element of order two in the potential automorphism group lifts to an element whose square is $-1$, and cannot act trivially on all two-torsion (otherwise its square would be $1\bmod4$) or as a three-cycle. The local restriction to $G_{M_3}$ acts on two-torsion through $A_3$. At order three both the $p$- and two-torsion actions are faithful, since the degree of $1-\zeta_3$ is $3$. The lowest rotation quotient preserves that order-three group since $3\parallel p+1$. After matching its direction or its inverse, the quotient of the two cubic characters is unramified and anticyclotomic. Such a character is trivial at the ramified quadratic extension $M_3/\mathbf Q_3$, whose nontrivial automorphism fixes the residue Frobenius. This argument also treats the case of trivial inertia. If $3\nmid v$, Cardano's ratio is a $3$-adic unit, whereas $v_3(\Gamma)\equiv b\ne0\bmod3$. Thus $3\mid v$.

We now use $U,V$ in the statement. The classes of $H_J$, $H_2$, and $\Gamma$ are respectively $UV,\ V/U,\ V^{-b}$; the fourth line is $U$ since $\Gamma J^b=U^b$. At any $q\ge5$, $q\ne p$, the integers $U,V$ cannot both be divisible by $q$. If $3\nmid v_qU$, then $v_qJ>0$ is not divisible by $3$. The true potential good reduction inertia contains an element of order three. This follows from $v_qJ=3v_q(c_4)-v_q(\Delta)$ and $12\mid e\,v_q(\Delta)$ over a good-reduction extension. This element maps to a true rotational order three on $E[p]$, preserved by the quotient because $3\parallel p+1$. It belongs to $G_M$ since $M$ is unramified at $q$. This contradicts $\Gamma=V^{-b}$, which is unramified at $q$. Consequently $3\mid v_qU$ at every $q\ge5$ other than $p$.

### The single small direction and its two central signs

We spell out which sign is being consumed. In the notation of R2029, R2032 and R2036, $D=1$ is an allowed representative since $\delta=\chi_{J-1728}|_{G_M}=1$. The quadratic parameter $d$ of the odd packets also equals $1$ for both prime progressions. If $3\nmid v_2J$, its dyadic inertia class in [R2029, first appendix](R2029-varying-cubic-twists-square-denominators-and-uniform-three-slot-exclusion.md) is obtained from $J-1728=-3v^2$ by ignoring an unramified quadratic character, and is trivial. If $3\mid v_2J$, the two admissible actual cubic-root readings are $t_2\equiv0,20\bmod32$, with $d=1,-1$ respectively. The latter would give $v_2(J-1728)=7$: $v_2(t_2-12)=3$, and $t_2=4z$ with $z$ odd gives $v_2(t_2^2+12t_2+144)=4$. This contradicts the even valuation of $-3v^2$.

Write $\lambda=\delta\eta c(m)\xi$ in the same orientation. Put $n=\pm(p+1)/3\equiv1\bmod3$ and define $c(\beta)=\xi^n$. As in [the relative-conductor proof, final section](../notes/2026-12-07-the-original-relative-cubic-twist-at-small-prime-to-p-conductor.md), the actual lowest quotient gives $[\Gamma]=[m\beta]$. Its fixed factor $\beta$ is a cube at $3$, has local angle $\xi_2^n=\xi_2$ at $2$, and is unramified away from $2,p$. In the direction $i=b$ the actual class of the mother at $3$ is therefore $Jm^b=U$. At $2$ the tame phase of $\xi_2^n$ in $b_{i,2}$ gives exactly $J\Gamma^b=U$ again. Outside $2,3,p$ the residual radical in this single direction is $1$ by the preceding paragraph. This uses the true products before taking their conductors, including the full unramified Euler factors at all canceled primes. The fixed-direction heat kernel and original positive-sign jet exclusions of R2034, R2036 and R2052 Part V thus apply with fixed radical $1$ in both parities. No bound on the radicals in the other two directions is used. Since $D=d=1$, (1) of R2036 requires
$$
 -w_2(U^4)w_3(-U^4)=-1,\qquad w_2(U^4)w_3(U^4)=-1.       \tag{2}
$$

If $U$ is a cube in $\mathbf Q_3$, $w_3(U^4)=w_3(-U^4)=+1$, contradicting (2). The local equality of lines already proved becomes $\langle V\rangle_3=\langle V/U\rangle_3$. In the $\mathbf F_3$-space of local cube classes, $U\ne1$ then forces $V\ne1$ and $V/U=V^{-1}$, hence $U=V^{-1}$. Thus $J=27UV$ is locally a cube. At most one of $U,V$ has positive $3$-adic valuation since $U+V=16$. It follows that $3\mid v_3U$ and $3\mid v_3V$, including the case of positive valuation divisible by three. Strip this cube from $U$ when taking its unit residue.

Let $i_2\in\{0,1,2\}$ be $v_2U\bmod3$. R2029's Mordell table gives $w_2(U^4)=+1$ precisely when $i_2=1$: the potential exponents at two are $0,4,2$, and the unit part of a fourth power is $1\bmod4$. For the remaining two nontrivial cubic unit classes at $3$, the same table gives
$$
\begin{array}{c|cc|c}
 U_3\pmod{\mathbf Q_3^{\times3}}&w_3(U^4)&w_3(-U^4)&\text{required by (2)}\\ \hline
 [2]&-1&+1&i_2=1\\
 [4]&+1&-1&i_2=0\text{ or }2.
\end{array}                                                       \tag{3}
$$
Here $[2],[4]$ mean unit congruence $\pm2,\pm4\bmod9$ after dividing by the cube valuation. This is a statement about the root of the specified small-conductor packet on the original point.

### The residual prime

First $p\mid UV$. Indeed if $p\nmid J$, then both $U,V$ are $p$-adic units and $[\Gamma]=[V]^{-b}$ is a cube locally because $p\equiv2\bmod3$. But $E$ has a good supersingular quadratic twist at $p$ in this case. To see the good twist, in an integral minimal model $3\mid v_p(\Delta)$ from $v_p J=0$, and $2\mid v_p(\Delta)$ from $v_p(J-1728)=2v_p(v)$. For $p>3$ a potentially good curve with minimal discriminant valuation divisible by $6$ has a good quadratic twist. An ordinary good twist is inconsistent with the original nonsplit normalizer, and good supersingular inertia acts on the projective $p$-torsion through the full group of order $p+1$ (equivalently use R294, (294.4)–(294.5)). Its lowest cubic quotient is ramified, a contradiction. The same argument applies whenever $3\mid v_pJ$, using $v_pJ=3v_p(c_4)-v_p(\Delta)$ and the even valuation of $J-1728$. Here $p$ divides at most one of $U,V$. If $3\mid v_pJ$, then $3\mid v_pV$ and the unit part of $V$ is a cube at $p$, giving exactly the same contradiction. This proves $p\mid J$ and $3\nmid v_pJ$.

From the global valuations of $U$ it now has the shape $U=2^{i_2}p^c x^3$, $c=0,1,2$, $x\in\mathbf Z$, with the sign absorbed into $x$. If $p\mid V$, $c=0$. Its nontrivial unit class at $3$ forces $i_2=1$ or $2$. Conversely $p\mid U$ implies $c\ne0$ by $3\nmid v_pJ$. Both $p\equiv2,5\bmod9$ are noncubes of exact order three as $3$-adic units, so $[p^c]_3\ne1$. If $i_2=1$, (3) would require $[U]_3=[2]$, contrary to this nontrivial $p^c$ factor. If $i_2=2$, (3) would require $[U]_3=[4]$, with the same contradiction. Thus $i_2=0$ and $[p^c]_3=[4]$, giving the asserted $c$. The 3-Kummer fields of $U$ have the stated form, and (1) follows.

This proof uses no tests on a chosen original prime. The three-division graph hypothesis and the restriction $3\parallel p+1$ enter respectively in integrality and in faithfully reading the local order-three inertia.
### The deeper power of three in the rotation order

Under the same hypotheses on the three distinct splitting fields and their plane, suppose instead that $9\mid p+1$. The integrality theorem still applies. The lowest cubic rotation is unramified at every finite prime of $M$ outside $p$: at a Tate pole projective inertia is trivial, and at a place of potential good reduction the cyclic projective inertia has $3$-part at most $3$ even in characteristics $2,3$. Raising to $(p+1)/3$ kills that part. This uses the full order-$p+1$ original rotation at $M$; equivalently its generator can be changed to an inverse without changing the cubic line. The extension is anticyclotomic and cyclic of degree three over $M$. Its Kummer generator can be chosen rational, since conjugation acts both on the cubic character and on $\mu_3$ by inverse; restriction from rational cube classes gives the invariant Kummer classes by degree-two restriction/corestriction. At every $q\ne p$ its rational valuation must be divisible by three: the local ramification indices of $M/\mathbf Q$ are at most two, and a Kummer cube with valuation nonzero modulo three is ramified, also above $3$. Thus its rational generator is $p$ or $p^2$ modulo cubes. It really is nontrivial and $p\equiv-1\bmod9$ is a local cube at $3$, consistently with the required unramified character.

The same sign choice in the Cardano relation now gives $[3(24-v)^2]^b=[p]^{\pm1}$. In particular $3\mid v$, for otherwise the left side has $3$-adic valuation nonzero modulo three. With $V=8-v/3$ this is $[V]^{-b}=[p]^{\pm1}$. Hence
$$
 V=p^c y^3,\qquad U=16-V,\qquad p\mid V,\quad p\nmid U,\quad
 c\in\{1,2\},\quad y\in\mathbf Z.
$$
Here the field $M(\sqrt[3]p)$ is the **original rotation field**. The fourth field need not be unramified away from $p$. Combining the two depth cases, every sufficiently large original prime on a genuinely mixed plane has
$$
 J=27z(16-z),\qquad
 z=Cx^3,\qquad C\in\{2,4,p,p^2\}.
$$
This uniform parametric restriction omits no rational denominators in the original hypotheses. The local coefficient and the identification of the actual fields are more precise in (1).


## 证明 C：所有原 Cartan 域的二进单位与整个系数四分支

Let $E/\mathbf Q$ be non-CM, with $J=j(E)$, and let $p>37$ be an original nonsplit-normalizer prime. If $v=v_2(J)$ is $4$ or $8$, then
$
 2^{-v}J\equiv3\pmod4. \tag{1}
$
In particular $v_2(J)=4$ forces the local quadratic discriminant character of $E[2]$ to be ramified. This applies to rational $J$ and every Cartan field.

In the genuinely mixed plane over $M=\mathbf Q(\sqrt{-3})$ of the [two residual fields theorem](../notes/2026-12-07-only-two-residual-cubic-fields-on-the-original-mixed-six-division-plane.md), the entire row $U=4x^3$ is impossible. Thus its four-coefficient conclusion becomes
$
 J=27z(16-z),\qquad z=Cx^3,\quad C\in\{2,p,p^2\}
$
for all sufficiently large original $p$. On $3\parallel p+1$, the only remaining fixed fourth-field row is $U=2x^3$. The distinction between a fourth field and the rotation field in the other rows is as in that theorem.

### The same original inertia and its minimal discriminant

Since $3\nmid v$ and $v_2(J)=3v_2(c_4)-v_2(\Delta)$, any good-reduction extension has ramification degree divisible by three. Potential good reduction here is supersingular. Its projective inertia sits both in the geometric special-fibre group $A_4$ and in the actual dihedral normalizer quotient. The finite inertia is read faithfully on prime-to-two Tate modules, with only the central signs killed projectively at $p$. The projective inertia therefore has order three: the only subgroup of $A_4$ properly containing a subgroup of order three is $A_4$ itself, which does not embed into a dihedral group. This is the argument of [R1986, (4.5)–(4.6)](R1986-original-CM-local-baselines-low-conductor-reciprocity-and-two-negative-branches.md).

The actual semistability defect is $3$ or $6$. It has a quadratic twist of defect $3$ in the latter case by Freitas–Kraus, Lemma 2. One can also extend the invariant quadratic projection of the cyclic inertia group of order six to the decomposition group, since its unramified quotient is procyclic of cohomological dimension one. Use a minimal integral model of the resulting twist, which still has the original $J$ and the same discriminant square class. [Freitas–Kraus, Proposition 6 and Table 5, PDF pp. 30–31](https://arxiv.org/pdf/1607.01218#page=30).

For $v=4$, the sole compatible row in that table is $\mathrm C_{3,\mathrm{iii}}$, with minimal invariant valuations $(4,6,8)$ and $\widetilde\Delta\equiv-1\bmod4$. Here and below tildes denote the odd unit parts. The identity $c_6^2=(J-1728)\Delta$ gives $\operatorname{unit}_2(J-1728)\equiv\widetilde\Delta\bmod4$. Since $1728/16=108$, the left side is $J/16\bmod4$. An odd unit $3\bmod4$ gives a ramified quadratic extension of $\mathbf Q_2$. This proves both assertions at $v=4$.

For $v=8$, only row $\mathrm C_{3,\mathrm{i}}$ remains. It gives valuations $(4,5,4)$ and $\widetilde c_4\equiv-1\bmod4$. Dividing $1728\Delta=c_4^3-c_6^2$ by $2^{10}$ gives $27\widetilde\Delta=4\widetilde c_4^3-\widetilde c_6^2$, so $\widetilde\Delta\equiv1\bmod4$. Now $J/256=\widetilde c_4^3/\widetilde\Delta\equiv3\bmod4$. This derivation uses the four rows $\mathrm C_{3,\mathrm{i}}$ through $\mathrm C_{3,\mathrm{iv}}$ of the displayed table for residue characteristic two.

### The entire fourth-field row

Use the original markings from the linked mixed-plane theorem, where $U+V=16$, $J=27UV$, $J-1728=-3v_0^2$, and the actual lowest rotation cube has Kummer class $[V]^{-b}$ with $b=\pm1$. Suppose $U=4x^3$. For odd $x$, $U,V$ both have dyadic valuation two, so $v_2J=4$. The discriminant class $[-3]$ has odd unit $1\bmod4$, contradicting (1).

For even $x$, $v_2U=2+3v_2x\ge5$ and $v_2V=4$. In particular $3\mid v_2J$. The rational number $J$ is a cube over $\mathbf Q_2$ since cubing is bijective on its units. Its three-partition field $M(\sqrt[3]J)$ is unramified at $2$. The actual rotation cube $[V]^{-b}$ is ramified there, since $M_2/\mathbf Q_2$ is unramified and $3\nmid v_2V$. Thus some element of the finite geometric inertia has order three on the original elliptic curve. Such an element gives a nontrivial projective order-three element on $E[3]$: on $T_3E$ it acts faithfully, the kernel of reduction of $\mathrm{GL}_2(\mathbf Z_3)$ modulo three is torsion free, and the residual scalars have order at most two. Its image on the three partitions is still nontrivial, as the kernel of $S_4\longrightarrow S_3$ is the Klein four group. The actual partition field is precisely the splitting field of $T^3-J$, a contradiction. This disposes of both parities without evaluating a single new original prime.


## 使用的文献与既有输入

整性部分所用的一般环面周期公式见 Cai–Shu–Tian，*Explicit Gross–Zagier and Waldspurger formulae*，Algebra & Number Theory 8 (2014)，§2、公式 (2-1)（允许本证明实际出现的局部型）；Kato，*p-adic Hodge theory and values of zeta functions of modular forms*，Astérisque 295 (2004)，§14 的秩零结论。有限群型与原尖的整格归一化在 R2056 §2，四三线分拆的原三次域在 R2003 §2。

第二部分使用 R2029 的完整二、三局部根号表、R2032 与 R2036 的同一方向原系数槽、R2052 Part V 的已消去导子消费。这里仅消费固定远处根基 $1$ 的正号排除；不假定余下两个方向导子受界。其母曲线根号表来源为 Anthony Várilly-Alvarado，*Density of rational points on isotrivial rational elliptic surfaces*，Algebra & Number Theory 5 (2011)，Lemma 4.1 与 Proposition 4.3。

源证明分别在 notes 的 c88bc483c0287f312af3c3386b0fe0032ec43705、1d8857984ad829d2fb4154473b0f177b09372bb4；本文件完整保留所需论证并统一量词。没有使用新增素数扫描或有限样本外推。

系数四的完整排除源稿 aba30861063202f9bf6cf73fc86cc67a73c7aa66。一般局部单位结论为：对任意原 Cartan 域及任意有理 J，若 v₂(J) 为4或8，则其奇单位为3模4；这是同一原惯性的结论。三进表的两个中途候选已撤回，未用于本证明。


## 证明 D：固定系数族上的强制正向三次因子

Let $p\equiv5\bmod12$, $3\parallel p+1$, and take the hypotheses of the [two residual fields theorem](../notes/2026-12-07-only-two-residual-cubic-fields-on-the-original-mixed-six-division-plane.md). Take $p$ sufficiently large for that theorem. In its row $U=2x^3$, write $x=2y$. The evenness of $x$ follows below. Set
$$ Q(y)=y^2+y+1,\qquad V=16(1-y^3),\qquad \sigma=(-1)^{y+1}. $$
For every prime $q\ge5$, $q\ne p$, with $3\nmid v_q(V)>0$ one has
$$ (q/p)=(\sigma/q). \tag{1} $$
If $y\equiv-1\bmod3$, there is a prime $q\equiv1\bmod3$, $q\ne p$, at which $v_q(Q(y))$ is an odd multiple of three, $(q/p)=-1$, and the actual ordinary comparison of the two CM directions is forward. Consequently all $y\equiv-1\bmod3$ with cubefree $Q(y)$ are excluded from this row, with no size bound on $y$, $Q(y)$ or the remaining conductor. For odd $y$, (1) says that every prime in its stated range is a square modulo $p$.

## The global marking and the sign at two

Use $U+V=16$, $J=27UV$, $v=3(U-8)$, $X=J-1728=-3v^2$. The quadratic twist and the cubic reference in [R2052, Part III](R2052-one-original-cm-marking-quartic-denominators-and-unbounded-cubic-support.md) give one actual isomorphism
$$ T:E_*^{(u)}[p]\simeq A[p],\quad E_*:Y^2=X_1^3-3kX_1-2k,\quad k=J/(J-1728),\quad A:Y^2=X_1^3+\gamma^4. $$
Its positive twisting square class is $[u]=[3^d|J||v|]$ for $d=0$ or $1$. Its Weil multiplier has sign $s_T=(-1)^d$ by Part III (4),(6), since the denominator is one and $J-1728<0$. Here the bracket for $u$ denotes a square class. In the following cubic calculation brackets denote cube classes.

Write $[\Gamma]=[V]^{-b}$, $b=\pm1$, for the oriented genuine lowest rotation. In the marking of the [all-support cubic comparison, (2)](../notes/2026-12-07-the-original-cubic-rotation-inside-an-all-support-mordell-isogeny-selmer-group.md), $[\Gamma]=[4p^e\gamma]$, where $3\nmid e$, and $v_p\gamma\equiv v_pJ\bmod3$. The last equality compares the same fundamental inertia character: $E_*$ has minimal discriminant valuation $2v_pJ\bmod12$ since $p\mid V$ and $p\nmid J-1728$; $A$ has discriminant valuation $8v_p\gamma\bmod12$. A quadratic twist changes this comparison by a multiple of six. The two choices of conjugate fundamental characters cannot be interchanged when matching a bounded-order twist, since $p+1>12$. Thus the two displayed discriminant valuations agree modulo three. Since $p\mid V$, $3\nmid v_pV$ and $v_pJ=v_pV$, setting $b=-1$ would give $v_pV=e+v_pV\bmod3$. Hence $b=1$. In particular
$$ v_q(\gamma)\equiv-v_qV\bmod3\qquad(q\nmid 6p). \tag{2} $$

If $x$ is odd, $v_2J=2$. Potential inertia contains a three-element and its projective image is cyclic of order three by the $A_4$ and dihedral intersection in R1986 (4.5). A quadratic twist has semistability defect three. Its allowable values of $v_2J$ from Freitas–Kraus, Proposition 6, Table 5, rows $\mathrm C_{3,\mathrm{i}}$–$\mathrm C_{3,\mathrm{iv}}$, exclude $2$ and $11$. Thus $x=2y$. Here $y=0,1$ give $J=0$, and every other integer $y$ gives $J<0$. Put $s=\operatorname{sgn}(y)=\operatorname{sgn}(v)$. For even $y$, $v_2J=8+3v_2y$. Hence $4\mid y$, by the same exclusion of $11$. For odd $y$, put $w=v_2(y-1)$, so $v_2J=8+w$, $v_2V=4+w$. The original rotation cube has nontrivial dyadic inertia if and only if the actual three-partition field does: both detect an element of order three of the finite inertia, since $3\parallel p+1$, and a three-element acts nontrivially in $\mathrm {PGL}_2(\mathbf F_3)\to S_3$. See the [odd-unit lemma](../notes/2026-12-07-the-odd-dyadic-unit-and-the-entire-mixed-coefficient-four.md). At $2$ the two tested rational cube classes $V,J$ are ramified precisely when their valuations are nonzero modulo three. This forces $3\mid w$, with $w=3$ already excluded by $v_2J\ne11$. Thus $y\equiv1\bmod64$ in the odd case.

In both cases $v_2J\ge14$ and $v_2J\equiv2\bmod3$. The actual $E_*^{(u)}$ has defect three, since $A$ is a cubic twist and becomes good over an extension of tame ramification index at most three (use the good model of $Y^2=X_1^3+16$). Equality of the finite inertia representations through $T$ preserves this defect. Only row $\mathrm C_{3,\mathrm{ii}}$ applies, so $\widetilde c_6\equiv1\bmod4$ for the odd unit of the minimal $c_6$. Twelfth-power changes of discriminant and sixth-power changes of $c_6$ between models preserve this unit modulo four. Since $c_6=1728ku^3$, $X=-3v^2$ and $v=24(2y^3-1)$, its unit modulo four is $3^{d+1}s(2y^3-1)$. Therefore
$$ (-1)^{d+1}s=\sigma . \tag{3} $$
The two sign computations above apply to the same global $T$. [Freitas–Kraus, Proposition 6, physical Table 5 on PDF p. 31](https://arxiv.org/pdf/1607.01218#page=31).

## All primes of the cyclotomic factor

At $q\mid V$, $q\nmid6p$, reduction gives $v\equiv24\bmod q$. Write $B=-2k$. The quadratic class $Bu$ is unramified and its unit symbol is
$$ (\operatorname{unit}_q(Bu)/q)=(-s3^d/q). \tag{4} $$
Indeed $-2ku=-2J u/X$ has class $-2\cdot3^{d-1}|v|$ because $J<0$ and $X=-3v^2$. Substitute $|v|\equiv24s$ and remove the square $16$.

For $q$ split in $M$, R2052 Part IV gives the same-special-fibre comparison of $E_*$ with $Y^2=X_1^3+B$ using one sixth root; it applies to all positive valuations of $J$. Write $\pi$ for the primary Frobenius of the reference $Y^2=X_1^3+1$, with $\pi\bar\pi=q$. The forward identification of its two eigencharacters has trivial $\chi_2(Bu)$ and the reverse identification gives
$$ (\pi/\bar\pi)^3 =\chi_2(Bu)(\operatorname{Frob}_q)\pmod p. $$
In fact on the split local decomposition group the two characters are $\psi_1\chi_6(Bu^3)$ and its conjugate, compared with $\psi_1\chi_6(\gamma^4)$ and its conjugate; choose jointly either convention for the sextic twisting character. Their cubic powers remove the target twist and read exactly the source quadratic twist. The finite character $\chi_2(Bu)$ is unramified by (4). If $3\nmid v_qV$, the positive and negative valuation classes in (2) differ; the forward cubic inertia classes cannot then match. If the local image on the comparison module contains a nonscalar, that element generates its nonsplit quadratic algebra; the intertwiner normalizes the two marked Cartan algebras and the forward/reverse alternatives are intrinsic. If the entire local image is scalar then both character identities hold, since the two marked eigencharacters agree, even though the intertwiner need not carry a unique orientation. In particular every Frobenius with $(q/p)=-1$ is nonscalar because the determinant of a scalar is a square. In the reverse case, even for $3\mid v_qV$, raise the displayed equality to the odd power $(p+1)/6$. Since $(\pi/\bar\pi)^{(p+1)/2}=(q/p)$ in $\mathbf F_{p^2}$, this gives $(q/p)=(-s3^d/q)=(\sigma/q)$ for split $q$. The last equality uses $(-3/q)=1$ and (3).

For $q$ inert in $M$ and $3\nmid v_qV$, both curves in $T$ have defect three. Their minimal discriminant valuations modulo three are $2v_qJ$ and $8v_q\gamma$, and are different by (2). The target has rational three-torsion. On the source Freitas–Kraus Theorem 2(A) gives a local three-point exactly when (4) equals $+1$ (its test is the unit of $-6c_6$). Theorem 1(i), with $(3/p)=-1$, now gives $(-1)^d=(q/p)(-s3^d/q)$. Since $(-3/q)=-1$, this is $(q/p)=(\sigma/q)$. [Freitas–Kraus, Theorems 1 and 2, PDF pp. 13–14](https://arxiv.org/pdf/1607.01218#page=13).

Finally $p\mid1-y^3$ and $p\equiv2\bmod3$ imply $y\equiv1\bmod p$, hence $(Q(y)/p)=(3/p)=-1$. When $y\equiv-1\bmod3$ the positive odd $Q(y)$ is prime to three, and its prime divisors are all $1\bmod3$ since they see a primitive cube root $y$. They are prime to $p$, and their valuations are exactly those in $V$. Also $(\sigma/Q(y))=1$: for odd $y$ this is immediate; for even $y$ we proved $4\mid y$, hence $Q(y)\equiv1\bmod4$. Multiplying the symbols forces an odd exponent at a split $q$ with $(q/p)\ne(\sigma/q)$. It is divisible by three by (1). Even at this multiple-of-three exponent the reverse comparison was shown to imply equality, so only the forward comparison survives. It gives $\chi_2(Bu)=1$, whence $(\sigma/q)=1$ and $(q/p)=-1$ as asserted.

The cubefree subfamily has positive density within the allowed dyadic progression. On $y\equiv1\bmod64$, $y\equiv-1\bmod3$, its relative natural density is $\prod_{q\equiv1\bmod3}(1-2/q^3)>1-1/36$ (products here are over primes). All roots of $Q$ at $q\ge7$ are simple. Up to $Y$ each prime cube contributes at most $2Y/(192q^3)+O(1)$ in this progression, and only $q=O(Y^{2/3})$ can occur. The union bound controls the tails, while CRT gives the product for each finite set of primes. The displayed inequality follows from $2\sum_{n\ge7}n^{-3}<1/36$. One may also fix an admissible positive valuation of $y-1$ at any fixed candidate $p$ as a further progression: $Q(y)\equiv3\bmod p$ there. This density is a statement about integral input parameters, not about the existence of exceptional primes for those inputs.


## 证明 E：素数系数族的互补因子及固定素数筛

Let $E,J,p$ satisfy the [genuine mixed-plane hypotheses](../notes/2026-12-07-only-two-residual-cubic-fields-on-the-original-mixed-six-division-plane.md), with $p\equiv5\bmod12$ sufficiently large for the integer classification. In either depth of three, suppose the coefficient containing $p$ occurs. Choose the sign of $v$ (interchanging the two sides if needed) to write
$$ U=p^c x^3,\qquad c=1\text{ or }2,\qquad V=16-U,\qquad J=27UV,\qquad v=3(U-8),\quad J-1728=-3v^2. $$
Then $8\mid x$. For each $q\ge5$ with $3\nmid v_q(V)>0$, define $r_q=0$ for the forward and $r_q=1$ for the reverse local cubic orientation of [R2052](R2052-one-original-cm-marking-quartic-denominators-and-unbounded-cubic-support.md). On the inert side this means equality or inequality of the two minimal discriminant valuations modulo three. One has
$$ (q/p)^{r_q}=(-1/q). \tag{1} $$
In particular $q\equiv3\bmod4$, $(q/p)=1$ is impossible. In the shallow case $3\parallel p+1$, if $x>0$ then $|16-p^c x^3|/16$ has a prime factor $q\ge5$ with valuation an odd multiple of three. This criterion excludes the entire positive-parameter cubefree subfamily for each such original prime, with unbounded complementary conductor.

## The local orientations

If $x$ is odd, $J$ is a dyadic unit. Such an invariant has potentially ordinary reduction and admits a good ordinary quadratic twist over $\mathbf Q_2$, as in R2052 III §5. The true trace on this twist is $\pm1$, incompatible with the outer coset since $2$ is inert in $M$. For $v_2x=1$ the two summands $U,V$ have valuation three, hence $v_2J=6$. R2052 gives a global quadratic twist $E_*^{(u)}$ with the same $p$-torsion as the cubic twist $A:Y^2=X_1^3+\gamma^4$. At two its defect is one or three, since $Y^2=X_1^3+16$ has good reduction. For defect three the rows $\mathrm C_{3,\mathrm{i}}$–$\mathrm C_{3,\mathrm{iv}}$ of Freitas–Kraus, Table 5, exclude $v_2J=6$. For a good supersingular curve over $\mathbf Q_2$ the Hasse parameter $a_1$ is even, and $c_4=(a_1^2+4a_2)^2-24(2a_4+a_1a_3)$ is divisible by $16$, so $v_2J\ge12$. Both cases exclude $v_2x=1$. If $v_2x=2$, $v_2J=10$, also excluded by these same alternatives. Consequently $8\mid x$, $v_2V=4$ and $v_2J=3v_2x+4\ge13$. Its residue modulo three is one, so the defect must be three. The only row is now $\mathrm C_{3,\mathrm{iv}}$, with $\widetilde c_6\equiv1\bmod4$. [Freitas–Kraus, Proposition 6, Table 5](https://arxiv.org/pdf/1607.01218#page=31).

Use the identical global marking as in the [fixed-coefficient proof](../notes/2026-12-07-a-forced-forward-cube-divisor-on-the-original-fixed-mixed-line.md). Write $s=\operatorname{sgn}x=\operatorname{sgn}v$, $k=J/(J-1728)$ and $[u]=[3^d|J||v|]$ modulo squares. In this row $J<0$ and $s_T=(-1)^d$. The odd part of $|v|=24s(U/8-1)$ is $-3s\bmod4$. Taking the odd unit of $1728ku^3$ as in that proof gives $\widetilde c_6\equiv-3^{d+1}s\bmod4$, so $(-1)^{d+1}s=-1$.

Every $q$ in (1) is prime to $p$ since it divides $V$. Again $v\equiv24\bmod q$, and $B=-2k$ satisfies $(\operatorname{unit}_q(Bu)/q)=(-s3^d/q)$. At a split prime the two-eigencharacter comparison with the genuine special fibre of $Y^2=X_1^3+B$ gives this symbol $1$ in the forward case and $(q/p)$ in the reverse case, since $(p+1)/6$ is odd. At an inert prime the Freitas–Kraus multiplier at defect three gives $(q/p)^{r_q}(-s3^d/q)=(-1)^d$. Using $(-3/q)=1$ in the former and $-1$ in the latter proves (1). The split calculation is valid also at an exponent divisible by three when the orientation is specified; the inert calculation here uses a nonzero cubic inertia class.

## The character product and the fixed-prime sieve

Suppose $3\parallel p+1$. In this row the chosen $U$ is the fourth Kummer line and $[\Gamma]=[V]^{-b}$ for one global $b\in\{1,-1\}$. The true identity $[\Gamma]=[4p^e\gamma]$ thus makes the orientation $r_q$ constant at all primes in (1), because there $v_q\gamma=-b v_qJ\bmod3$. Let $r$ be that common value (if there are no such primes set $r=0$). Also $3\nmid V$. Indeed a multiple of three in $U$ leaves $V$ a unit; if $U$ is a unit its allowed class at three is $[4]$, so it is $4$ or $5$ modulo nine. The former would give $V\equiv3\bmod9$, contrary to $3\mid v_3V$; the latter gives $V\equiv2\bmod9$.

Now $W=V/16=1-32p^c(x/8)^3$ is odd and $W\equiv1\bmod 4p$. If $x>0$, $W<0$. Therefore $(-1/|W|)=-1$ and $(|W|/p)=1$, since $p\equiv1\bmod4$. Equation (1) makes the quadratic character $\chi(q)=(-1/q)(q/p)^r$ trivial on every $q$ of exponent prime to three in $W$, whereas $\chi(|W|)=-1$. Some prime has $\chi(q)=-1$ and odd exponent divisible by three. Neither $2,3$ nor $p$ divides $W$.

For either depth and either sign of $x$, (1) also gives a density statement for each fixed $p$. Take primes $q\equiv11\bmod12$, $(q/p)=1$, away from $p$. Their reciprocal sum diverges by Dirichlet's theorem on progressions. For any such $q$, cubing permutes $\mathbf F_q$, so $p^cx^3\equiv16\bmod q$ has one simple root and precisely $q-1$ of its $q$ lifts modulo $q^2$ have $v_qV=1$. Equation (1) excludes them. Finite CRT products $\prod_q(1-(q-1)/q^2)$ tend to zero; hence the upper natural density of admissible $x$ is zero, even inside any fixed progression after omitting its finitely many prime factors. This argument fixes $p$ and gives no uniform assertion about the density of exceptional primes.


根审补记：证明 D 源 f1d2b90f699aa563a771d1f5532eaed155dda219，非标量方向补正275f2e9e6f2129f25a0f5aa198fcaa4e0c0d90b1；证明 E 源8474d4558e308c72e44145fc50031a21129f6335。root逐式核R2052 Part III的同一正二扭/Weil乘数、Part IV的真实普通比较，以及Freitas–Kraus Theorems 1–2和Table 5四行。指数被三整除的最终见证处，负Legendre行列式确保Frobenius非标量，因而全局标记的两方向确有定义。没有使用新原p扫描。
