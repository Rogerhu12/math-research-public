# R1815 — 原变化 Cartan 二次域与整 j 的一次有理扭完整导子

**状态：已证明下述带明示前提的结论；Serre 一致性主目标仍开放。**

2026-12-04（Asia/Taipei）。全局审查续稿。下述必要条件及其有限范围推论有证明；没有得到全部有理非 CM 曲线的绝对异常素数界。

## 1. 命题

设 $E/\mathbf Q$ 非 CM、$j(E)\in\mathbf Z$，素数 $p>37$、$p\equiv1\pmod {12}$，且 $\bar\rho_{E,p}$ 不满。记 $N=C\rtimes\langle s\rangle$ 为其像所共轭到的非分裂 Cartan 正规化子，$C=\mathbf F_{p^2}^{\times}$。令 $\varepsilon:G_{\mathbf Q}\to N/C=\{\pm1\}$ 为该曲线的商字符，$K$ 为其二次域，$D=|\mathrm{disc}(K)|$。则存在有理二次扭 $F$，使
$$
 N_F=\begin{cases}
 D^2&2\nmid D,\\
 4D^2&2\mid D.
 \end{cases}
 \qquad
 p\le\begin{cases}
 \displaystyle\frac{2D}{\sqrt3}\prod_{q\mid D}\sqrt{\frac{q+1}{2q}}
       &2\nmid D,\\[4pt]
 \displaystyle 2D\prod_{\substack{q\mid D\\q\ {\rm odd}}}
                                     \sqrt{\frac{q+1}{2q}}
       &2\mid D.
 \end{cases}                                                    \tag{1}
$$
特别 $D\ge p/2$。R15 §4 已排本同余类的 $v_2(D)=2$；实际分歧二处只余 $v_2(D)=3$、$f_2=8$，下文仍给完整的局部导子计算。这里未固定 $K$，未假设二挠符号域是 $K$、$D$ 奇、模四像满或类数一。

## 2. 表示素数 $p$ 与商字符

Furio–Lombardo，*Serre’s uniformity question and proper subgroups of $C_{\rm ns}^+(p)$*，定理 1.5 给所用的恰为 $N$ 的像；[修订版 PDF](https://arxiv.org/pdf/2305.17780)。Zywina，*On the surjectivity of mod $\ell$ representations associated to elliptic curves*，引理 2.3 特别说明 $\varepsilon$ 在表示素数不分歧。其假设为无 CM、$p>13$ 且不在该文给定例外对中，这些例外对均有 $p\le37$。[Zywina 原文](https://pi.math.cornell.edu/~zywina/papers/EffectiveModl.pdf)

为确认 $p$ 处的导子贡献可以二次扭去，整 $j$ 先给潜在好约化。约化必潜在超奇异：如潜在普通，在取得好约化后的形式群的 $p$ 挠核给阶 $p$ 的 canonical subgroup，而上述 Furio–Lombardo 定理 3.11 在非 CM、$p\ge19$、$\operatorname{im}\bar\rho_{E,p}\subseteq N$ 的假设下排除此子群（定义 3.8、注 3.6）。在 $p\equiv1\pmod {12}$，几何 $j=0$ 与 $1728$ 两条特殊曲线都普通。这也可用 Hasse 不变量直接看：$(x^3+1)^{(p-1)/2}$ 的 $x^{p-1}$ 系数是 $\binom{(p-1)/2}{(p-1)/3}$，而 $(x^3+x)^{(p-1)/2}$ 的同一系数是 $\binom{(p-1)/2}{(p-1)/4}$，二者均非零模 $p$。因此好特殊纤维的保原点自同构只有 $\pm1$。取辅助 $\ell\ne p,2$；潜在好约化曲线在 $T_\ell$ 的有限惯性忠实作用于好特殊纤维，故该处惯性是标量 $\pm I$ 的子群。下节引理可给一个好约化的二次扭。此处未把 $E[p]$ 的惯性和辅助 $T_\ell$ 的惯性相等处理。

## 3. 任意其他有限处的实际惯性

设 $q\ne p$。因 $j$ 整，$T_pE$ 上的惯性像 $J$ 有限，且忠实作为取得好约化后的几何椭圆曲线的保原点自同构群的子群。模 $p$ 约化在 $J$ 上亦忠实：$1+pM_2(\mathbf Z_p)$ 在奇素数 $p$ 处无挠，可由矩阵 $p$ 进对数证明。行列式是 $p$ 进圆分字符，在 $q$ 惯性上平凡。因而 $J$ 的模 $p$ 像落在 $N\cap\mathrm{SL}_2(\mathbf F_p)$。以上各句也适用于 $q=2,3$。[Serre–Tate，*Good reduction of abelian varieties*（1968）](https://doi.org/10.2307/1970722)

每个单独的几何椭圆曲线有限阶自同构的阶属于 $1,2,3,4,6$，所有剩余特征都适用。确实，其在辅助 Tate 模上行列式为一，且迹是整数 $2-\deg(1-u)$，因为 $\deg(1-u)=\det(1-u)$。有限阶给两根互逆单位根，故迹只能是 $-2,-1,0,1,2$，依次比较特征多项式并用特征零半单性即可得阶。这里不要求整个几何自同构群循环。

在 $J$ 中落入 Cartan 的元素落在阶 $p+1$ 的范数一群。由 $\gcd(p+1,12)=2$ 与上段的元素阶，其模 $p$ 像仅能是 $\pm I$，在真 Tate 模上亦为标量：非平凡阶二且行列式一的特征零矩阵必为 $-I$。若 $q\nmid D$，所有惯性在 Cartan 中，故惯性就是这些标量的子群。若 $q\mid D$，取 $g\in J$ 在外陪集；它在 $\mathbf F_{p^2}$ 上作用为 $x\mapsto ux^p$，迹零，行列式一，故它模 $p$ 的平方为 $-I$。由忠实性，它在特征零亦有阶四。由于 $J$ 在 Cartan 中的部分至多为二阶，外陪集只有一个陪集，$J=\langle g\rangle\simeq C_4$。此处的 $\varepsilon$ 在惯性上即该 $C_4$ 的唯一非平凡二次商。

在每个分歧奇素数 $q$（包括 $q=3$），这个四阶群驯，且生成元无不动向量，Artin 导子指数为二。二次扭将 $g$ 换为其正负，不能消去阶四；任意奇处二次字符都驯或未分歧，故这种扭后导子指数仍为二。

对任何标量惯性处使用如下事实。若 $I_q$ 上的表示为 $\xi\cdot I$、$\xi:I_q\to\{\pm1\}$，共轭不改变 $\xi$。商 $G_q/I_q=\widehat{\mathbf Z}$ 有连续截面：任取 Frobenius 提升，从 $\widehat{\mathbf Z}$ 到它所生成的 procyclic 闭包的自然满射，复合到商上为恒等。于是在该截面取值一便延拓 $\xi$ 为整个 $G_q$ 上的二次字符。以之扭后，辅助 Tate 模的惯性平凡，Néron–Ogg–Shafarevich 判据给真好约化。该证明不需要在 $q=2$ 假定唯一的分歧二次字符。

## 4. $2\mid D$ 时的野导子

设 $c=v_2(D)$，故 $c=2$ 或 $3$。此处用上一节得到的 $J=C_4$。设 $L/\mathbf Q_2$ 是未分歧二次扩张。因 $\operatorname{Aut}(C_4)$ 阶二，$G_L$ 在惯性像上共轭平凡（惯性像已交换，且 Frobenius 的平方在自同构群中平凡）。在 $V_pE\otimes\overline{\mathbf Q}_p$ 上，惯性生成元有两个不同的四阶本征值；两本征线各被 $G_L$ 保持，故得到两个一维字符 $\theta_1,\theta_2$。它们各自的平方在惯性上均等于 $\varepsilon|_{I_L}$。对任一局部二次扭，$\theta_i$ 换为其与二次字符的乘积，平方不变。

由一维局部类域论，把这些字符视为 $L^\times$ 上的字符。记 $U^n=1+2^n\mathcal O_L$（$n\ge1$），导子是使字符在 $U^n$ 平凡的最小非负指数，$U^0=\mathcal O_L^\times$。$\varepsilon$ 的导子由二次扩张的导子判别式公式为 $c$，未分歧基变不改 Artin 导子：其上编号惯性过滤保持相同。于是 $\theta_i^2$ 在 $U^c$ 平凡，却在 $U^{c-1}$ 非平凡。因 $c\ge2$，二进对数指数在 $U^c$ 与 $2^c\mathcal O_L$ 上互逆，故 $(U^c)^2=U^{c+1}$。从而 $\theta_i$ 在 $U^{c+1}$ 平凡。又取 $u\in U^{c-1}$ 使 $\theta_i^2(u)\ne1$；写 $u=1+2^{c-1}x$，则 $u^2=1+2^cx+2^{2c-2}x^2\in U^c$（在 $c=2$ 处为 $1+4(x+x^2)$，只用包含，不用平方满射），而 $\theta_i(u^2)\ne1$。所以两线的导子各恰为 $c+1$。导子对直和相加，未分歧基变保导子，于是
$$
                     f_2(E)=2(c+1).
$$
同一证明适用于任意二次扭，因本征线的平方在惯性上不变。在单位群以外，$\theta_i$ 的 Frobenius 值可以带任意未分歧部分；没有断言 $\theta_i^2=\varepsilon$ 于整个 $G_L$。此处没有把野惯性按驯导子二处理。局部导子和未分歧基变所用的标准定义见 J.-P. Serre，*Local Fields*，Ch. IV §§1–3、Ch. VI §§2–3；J. S. Milne，*Class Field Theory*，局部互反与导子部分。[Milne 作者讲义](https://www.jmilne.org/math/CourseNotes/CFT.pdf)

## 5. 一个有理扭同时实现及绝对常数

对 $q$ 为奇且 $q\nmid D$（包括 $p$），取使约化好的局部二次扭。奇局部域的单位二次扭至多未分歧，故只需记录所取参数赋值的奇偶。原来好的素数可取零，只有有限多个奇处需要奇数赋值。取 $d_0$ 为这些奇素数的乘积。在奇分歧处取赋值零，上一节已给导子指数二。在 $2\nmid D$ 时也须使二处好。$\mathbf Q_2^\times/\mathbf Q_2^{\times2}$ 由 $-1,2,5$ 生成，其中 $5$ 对应未分歧二次扩张（$(1+\sqrt5)/2$ 的多项式模二不可约可分）。故可从 $1,-1,2,-2$ 中选 $a$，使 $ad_0$ 与二处要求的扭参数只差平方及至多未分歧扭。在 $2\mid D$ 时，可直接取 $a=1$。$a$ 在所有奇处为单位，不改先前安排。$F=E^{(ad_0)}$ 为所需的同一有理扭。此构造没有经弱逼近另添一个未控制的奇坏素数。

对 $D$ 奇，所有奇分歧素在 $D$ 中指数一，所求 $N_F=D^2$。对 $D$ 偶，二处指数为 $2c+2$，所有奇处相同，故 $N_F=4D^2$。$F$ 整 $j$，无乘法约化；其模 $p$ 射影像仍是非分裂 Cartan 的射影正规化子，不满射。Zywina 上引定理 1.10 对这个非 CM、无乘法约化的 $F$ 给出
$$
 p\le\frac{2}{\sqrt3}\sqrt {N_F}\prod_{q\mid N_F}\sqrt{\frac{q+1}{2q}}
$$
（已知 $p>37$，可去该定理中与 37 取最大值）。二处 Euler 因子为 $\sqrt3/2$，代入得到 (1)。

## 6. 与旧结果和相反方向的关系

[R27 定理 A](R27-fixed-quotient-field-at-one-mod-twelve.md) 允许 $j$ 非整，在本同余类选择一次扭，使 $p$ 处好，$\{2,3\}\cup\mathrm{Ram}(K)$ 外半稳定。[R58 §§2–3](R58-ring-class-splitting-and-small-split-primes.md) 研究相同余类的平方特征及环类分裂。[R1272](R1272-original-entangled-integral-conductor-and-class-number-one-exclusion.md) 已在另加二挠符号域等于 $K$、$D$ 奇时给 $N_F=D^2$ 及另一条 Sturm 界。[R1325](R1325-original-virtual-Artin-witness-and-superquadratic-discriminant.md) 在二挠符号异域、或同域且模四满的分支给更大的二挠判别式增长指数。这里的式 (1) 保住所有 $K$、dyadic 分歧、二挠符号及模四分支，并直接使用实际正规化子商域。

Zywina 的 Example 1.3 检查到导子 $500000$。故若 $D$ 奇且 $D\le707$，或 $D$ 偶且 $D\le353$，则本分支不能有 $p>37$ 异常。这个小域排除直接用已发表的有限覆盖。

要在此分支以判别式比较证明一致性，一种充分的相反方向为：若有无界的整 $j$、$p\equiv1\pmod {12}$ 异常层，则其中有无界子列上实际 $D=o(p)$；即使只证明 $\liminf D/p<1/2$ 也够。这一步未证。[R63](R63-all-prime-classes-and-quotient-discriminant-growth.md) 在变域上的无条件比较给下界；环类分裂及非主理想的 Frobenius 约束也指向判别式不能太小。已核对的这些结果没有给相反方向。即使全部这一同余类的整 $j$ 得到排除，非整 $j$ 及另三素数同余类仍须处理。


## 7. 任意整 j 与所有素数同余类的支撑界

**已证明的推论。** 对任意非 CM 的整 $j\in\mathbf Z$（故 $j\ne0,1728$），令
$$
 R=\prod_{\substack{q\ge5\ {\rm prime}\\
              3\nmid v_q(j)\ {\rm or}\ 2\nmid v_q(j-1728)}}q .
$$
若 $p>37$ 在 $j$ 异常，则
$$
       p\le 144\sqrt2\prod_{q\mid R}
                       \sqrt{\frac{q(q+1)}{2}} .
$$
该上界只读 $j$ 的立方类及 $j-1728$ 的平方类在 $q\ge5$ 处的支撑。若 $R$ 含 $p$，它不排除该 $p$。若 $R$ 无界，也没有得到绝对上界。下面的证明不经过固定 CM 参考，不限制 $p$ 的同余类。

**证明。** 置 $k=j/(j-1728)$，取 $E_0:y^2=x^3-3kx-2k$，其 $j$ 不变量为 $j$，判别式为 $1728k^2(k-1)$。对 $q\ge5$，好约化的整模型必有单位判别式，故 $c_4^3=j\Delta$、$c_6^2=(j-1728)\Delta$ 迫 $3\mid v_q(j)$ 与 $2\mid v_q(j-1728)$。反之，若这两条件都成立，则有下列选择。

* 两赋值均零时，$k$ 和 $k-1$ 为单位，原模型有好约化。
* $v_q(j)=3u>0$ 时，$v_q(k)=3u$ 且 $k-1$ 为单位。以 $q^{-u}$ 为二次扭参数，两个短 Weierstrass 系数的赋值分别为 $u,0$，判别式赋值为零。
* $v_q(j-1728)=2v>0$ 时，$k$ 和 $k-1$ 的赋值均为 $-2v$。以 $q^v$ 为二次扭参数，两系数赋值分别为 $0,v$，判别式赋值为零。

因为 $q\nmid1728$，三情形穷尽。取一个正整数 $d$，恰为上述需要奇数赋值扭参数的 $q\ge5$ 的乘积。对其余 $q\ge5$，$d$ 为单位。对每个可取得好约化的 $q$，$d$ 与上述参数的商是平方乘单位，在奇处只给至多未分歧的二次扭，故同一条有理曲线 $F=E_0^{(d)}$ 在全部 $q\ge5, q\nmid R$ 处均好。在 $q\mid R$ 处所有扭均坏，整 $j$ 又给潜在好约化；特征至少五使有限惯性驯，故加性约化的导子指数为二。在二、三处，通用椭圆曲线导子界分别给 $f_2\le8$、$f_3\le5$。于是 $N_F=2^{f_2}3^{f_3}R^2$。这些导子事实可参见 Silverman, *Advanced Topics in the Arithmetic of Elliptic Curves*（1994）, IV §§9–10, Theorem 10.4；[R220 §4](R220-common-conductor-adjoint-and-quadratic-twist-level.md) 已在其特定惯性分支使用这一奇处同时扭的论证。

由于 $j$ 整，$F$ 在所有有限处均无乘法约化。二次扭保留此处的异常素数，故对 $F$ 可用 Zywina 定理 1.10 的第一条上界
$$
 p\le\frac{2}{\sqrt3}\sqrt{N_F}
         \prod_{q\mid N_F}\sqrt{\frac{q+1}{2q}} .
$$
二处因子至多 $2^4\sqrt{3/4}=8\sqrt3$，三处至多 $3^{5/2}\sqrt{2/3}=9\sqrt2$；缺席时因子为一也满足同一上界。每个 $q\mid R$ 的贡献为 $\sqrt{q(q+1)/2}$。相乘即得。这个证明适用于任意变化的整 $j$。相比之下，[R1766 末节](R1766-seven-class-number-one-fields-effective-integral-j-exclusion-and-marked-depth.md) 将该定理用于有固定 CM 标记的特定导子。[Zywina 定理 1.10](https://pi.math.cornell.edu/~zywina/papers/EffectiveModl.pdf)

同一证明在 $R=1$ 时给 $N_F\le2^8 3^5=62208$。Zywina 的 Example 1.3 已核对所有导子不超过 $500000$ 的有理非 CM 曲线，两者相合便排除这整个整 $j$ 子族的所有 $p>37$，不需列出 $j$，也不需重新执行计算。这里用的是原论文的已发表有限覆盖；一般 $R$ 上的渐近障碍依然存在。[Zywina，Example 1.3](https://pi.math.cornell.edu/~zywina/papers/EffectiveModl.pdf)


## 核验及范围

root全文核p处潜在超奇异、全部有限惯性阶、2处平方角色的导子上下界及一次全局扭的拼合；亲核Zywina定理1.10/Example1.3、Furio–Lombardo定理3.11与R15旧二处限制。第7节不限制p同余类，第1–6节取p≡1 mod12并使用真实Cartan商域。两种估计均允许输入变化，但尚未给D或支撑R的绝对上界；小导子排除只使用已发表有限覆盖，没有新运行。
