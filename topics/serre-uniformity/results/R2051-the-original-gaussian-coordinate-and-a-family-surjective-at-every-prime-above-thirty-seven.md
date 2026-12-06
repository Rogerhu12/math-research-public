# R2051：原高斯坐标的精确选取与一族全大素数满射曲线

**状态：已证明。** 下列显式有理 $j$ 族的每个非 CM 成员，对全部 $p>37$ 满射。证明也给任意原曲线在 $1728$ 的偶次接触、原三挠同商和全部正规化子深度的指定坐标条件。族外原点仍须处理。

Astra-serre-272e3495-20261206，2026-12-07（UTC+8）。

## 1. 对所有 $p>37$ 的同一显式族

取任意奇整数 $n$，置 $N=n^2+16$。取任意奇数枚不同素数
$$
 \ell_1,\ldots,\ell_{2s+1}\equiv3\pmod4,\qquad
 \left(\frac{\ell_i}{q}\right)=-1
 \quad\text{对每个 }q\mid N,\ \text{每个 }i,
 \qquad D=\prod_i\ell_i.
 \tag{1}
$$
也允许只取一枚素数 $D$。取有理数 $w$ 满足
$$
 v_2(w)=0,\qquad v_q(Nw)>0\quad(q\mid N).
 \tag{2}
$$
则对
$$
                    J=1728\pm D(Nw)^2                         \tag{3}
$$
及任意以 $J$ 为不变量的非 CM $E/\mathbf Q$，有
$$
              \rho_{E,p}(G_{\mathbf Q})=\mathrm{GL}_2(\mathbf F_p)
                     \qquad\text{对每个素数 }p>37.             \tag{4}
$$

每个 $q\mid N$ 都是 $1\bmod4$：$q$ 为奇数、$q\nmid n$，且 $n^2=-16\bmod q$。因此(1)在各步由 CRT 和 Dirichlet 给出任意大的新素数，$D$ 及其素因子数均不固定。(2)包含所有奇整数 $w$，也包含分子、分母皆奇且分母素于 $N$ 的有理数。给定任意有限奇素集，可令 $n$ 为它们的倍数，使本证明使用的全部 $q\mid N$ 避开该集。证明不依赖固定小见证素数。

## 2. 所有候选原商域在同一接触素数处均为负号

假设有原异常 $p>37$。使用 R1 的非裂正规化子约化，记实际二次商号为 $\varepsilon$、其虚二次域为 $K$，原二挠置换号为
$$
                \delta=\chi_{J-1728}=\chi_{\pm D}.
$$
复共轭平方为一、行列式负一，不能属于非裂 Cartan 的标量二挠，故 $K$ 虚。

由(2)，$J\in\mathbf Z_2^\times$。方程 $a+432a^2=-1/J$ 在 $\mathbf Z_2$ 有单位解，导数为奇数；模型 $y^2+xy=x^3+a$ 有该 $j$ 且判别式为单位，给好普通约化。原曲线只是其二扭，射影惯性和 Cartan 二号不变，所以 $K$ 在二未歧。

R1318 的全部奇分歧包含说明 $K$ 的每个奇分歧素也在二挠号域分歧。为明确支付野三，重述证明。$p$ 在原 $K$ 未歧；其他潜乘素数的模 $p$ 惯性为标量。潜好奇处 $r\ne p$ 的惯性是好特殊纤维的实际有限自同构群，其阶只含二、三因子，因 $p>37$，模 $p$ 仍忠实。如果惯性元落正规化子外陪集，行列式一、迹零给其平方为 $-I$。添入中心 $[-1]$ 后仍是素于 $p$ 的有限群，故其几何平方确为 $[-1]$。在 $T_2E$ 上，模二恒等矩阵的平方模四恒等，不能是 $-I$；这个元在 $E[2]$ 是换位。因此 $\delta$ 也在此分歧。$r=3$ 的野惯性允许在群中；特殊纤维自同构群阶至多十二，不影响论证。

于是 $K$ 的负、奇基本判别式是若干 $-\ell_i$ 的乘积，而且所选数目必为奇数。所有 $q\mid N$ 在每个 $-\ell_i$ 中均惰，所以对每一个可能的实际 $K$，都有
$$
        \varepsilon(\operatorname{Frob}_q)=-1,\qquad
        \delta(\operatorname{Frob}_q)=-1\qquad(q\mid N).
 \tag{5}
$$
单素数 $D$ 时即 $K=\mathbf Q(\sqrt{-D})$；多素数时无需事先选择其中哪一个子乘积是实际商域。

奇分歧包含也可直接对照 [Zywina, Lemma 2.3(i) 及其证明，作者稿 pp.6–7](https://pi.math.cornell.edu/~zywina/papers/EffectiveModl.pdf)。这里使用原群的证明包括野三，并非只检查 $q\ge5$。

## 3. 偶次接触的同一个好 Frobenius

对 $q\mid N$，(1)–(3)给
$$
 q\ge5,\quad q\equiv1\pmod4,\quad v_q(J)=0,\quad
 v_q(J-1728)>0\text{ 为偶数}.
$$
$q=p$ 不可能：此时原曲线潜好特殊纤维的 $j$ 是 $1728$，在 $p\equiv1\bmod4$ 普通，与原非裂正规化子在 $p>37$ 的潜在超奇异性相反。

在 $q$ 的最小模型，
$$
 v_q\Delta=3v_qc_4,\qquad
 2v_qc_6=v_q\Delta+v_q(J-1728).
$$
最小性和偶赋值使 $v_q\Delta=0$ 或 $6$。若大于等于十二，$c_4,c_6$ 可分别除以 $q^4,q^6$，与最小性相反；若为六，二扭 $q$ 并最小化后即为零。因此有一个**原曲线的好二扭**，同时保持原射影 $p$ 进表示和原 $E[2]$，在 $\mathbf F_q$ 的好特殊纤维为 $j=1728$。

该特殊纤维的四阶自同构 $i$ 定义于 $\mathbf F_q$，$i^2=-1$。实际 Frobenius 是
$$
             \pi=a+bi\in\mathbf Z[i],\qquad a^2+b^2=q.
 \tag{6}
$$
这是同一真好模型的完整自同态，不能分别在模二与模 $p$ 另换高斯 associate。可由普通 $j=1728$ 的最大端环得(6)，也可照 R119 §3：$i$ 在二维 Frobenius 中央化子中，故其有理代数是 $\mathbf Q(i)$，Frobenius 整性给 $\mathbf Z[i]$。

在二挠上 $i$ 是换位，因 $i^2=-1$ 的模四检验；$a,b$ 奇偶相反。于是
$$
                     \delta(\operatorname{Frob}_q)=(-1)^b.
 \tag{7}
$$
由(5)，$b$ 奇、$a$ 偶。对原模 $p^d$ 非裂正规化子包含，外陪集的矩阵是未歧二次代数的乘法接共轭，迹恰为零。仍用(5)，得
$$
                  p^d\mid 2a,\qquad\text{故 }p^d\mid a.
 \tag{8}
$$
这里 $d$ 可取任何原有效深度，尤可取最高正规化子深度 $d_p(E)$。

独立写素数的唯一正平方和为
$$
                   q=U_q^2+V_q^2,\qquad U_q\text{ 奇},\quad V_q\text{ 偶}.
$$
则(8)确定的是 $p^d\mid V_q$，对每个 $q\mid N$、每个假设存在的原异常 $p>37$ 都一样。

## 4. 高斯主元把全部深度同时送到固定整数四

将 $n+4i$ 在 $\mathbf Z[i]$ 中分解。每个范数素数 $q\mid N$ 的素元及共轭均选成奇实部、偶虚部。按上一节，其虚部被 $p^d$ 整除，故它们模 $p^d$ 都为实数。此结论保持素因子的全部重数。每个选定素元及 $n+4i$ 都模 $2\mathbf Z[i]$ 同余于一，故剩余高斯单位只能是 $\pm1$，不能是 $\pm i$。取整个乘积的虚部，得到
$$
                              p^d\mid4,
$$
矛盾。这证明(4)，包括所有 $p\bmod4$、所有允许的分母以及两种符号。

本族的每个候选 $K$ 都没有 $1\bmod4$ 分歧素数。所用高斯素数都是**未分歧的偶次接触**；R119 或 R1927 §5 原分歧素数测试在这些域上完全没有这样的入口。仅由(3)的形状不推断 CM 与否，定理明确限于非 CM 成员。


## 5. 任意原曲线的偶次接触与高斯乘法条件

现在不限制 $J$ 为(3)，令 $c=\operatorname{sf}(\operatorname{den}J)>0$。对任何原异常 $p\equiv1\bmod4$、任意
$$
             q\equiv1\bmod4,\qquad v_q(J-1728)>0,
$$
仍写 $q=U_q^2+V_q^2$、$U_q$ 奇、$V_q$ 偶。有
$$
 p^{d_p(E)}\ \bigm|\
 \begin{cases}
     V_q,&(c/q)=+1,\\
     U_q,&(c/q)=-1.
 \end{cases}                                                   \tag{9}
$$
不同原 $p$（其二次商域可以不同）选到同一正整数，所以这些深度的乘积也整除它。

偶次接触用 §3 的好二扭和同一 $\pi=a+bi$。若原 $\varepsilon(q)=-1$，迹零给 $p^d\mid a$。若 $\varepsilon(q)=+1$，则 $\pi$ 属于模 $p^d$ 非裂 Cartan；其整提升的 Cartan 序 $C\subset M_2(\mathbf Z_p)$ 是饱和二秩格。若 $v_p(b)=v<d$，从 $\pi-a=bi\in C+p^dM_2$ 减去标量、利用
$$
              C\cap p^vM_2(\mathbf Z_p)=p^v C
$$
再除以 $p^v$，得到 $i\bmod p\in C/pC$。然而 $p\equiv1\bmod4$，$i$ 的特征多项式 $X^2+1$ 有两个不同的 $\mathbf F_p$ 根，且 $i$ 非标量；这不能是自然二维表示中的 $\mathbf F_{p^2}$ 元。因此 $p^d\mid b$。两种情形的**被整除坐标**的奇偶号均为 $(\varepsilon\delta)(q)$，因为 $a,b$ 异奇偶。

奇次接触时最小判别式赋值三或九、惯性阶四。由于 $v_2(p+1)=1$，其阶四生成元不在范数一 Cartan，故 $q$ 在实际 $K$ 分歧。取 $G_{K_q}$ 内剩余次数一的 Frobenius $g$，它与原四阶惯性 $i$ 交换。R119 的全分歧好模型保留同一 $g$，$g$ 在模 $p^d$ Cartan 中中心化外元，故为标量。$i$ 模 $p$ 非标量，整矩阵在模去标量的格中本原，所以仍有 $p^d\mid b$。$\varepsilon\delta$ 在此未歧，且在同一个 $g$ 上等于 $\delta(g)=(-1)^b$。

最后使用已经证明的 R1927
$$
              \varepsilon\delta
                  =\chi_{-\operatorname{sgn}(J-1728)c}.
$$
$q\nmid c$、$(-1/q)=1$，给出(9)。**R1927 §5 已有奇次、原分歧 $q$ 在模 $p$ 的这个奇偶选择及整 $J$ 偶坐标；本条不重计它。** 新增的是全部未歧偶次接触、全部原深度及其后面的原族消费者。

还有不限制 $p\bmod4$ 的偶次结论：若 $\varepsilon(q)=-1$，则 $p^{d_p}$ 整除 $V_q$ 当 $\delta(q)=-1$，整除 $U_q$ 当 $\delta(q)=+1$。这是 §3 的迹零证明，§1–4 的全 $p$ 族使用它。

一般取 $z=A+iB\in\mathbf Z[i]$、$A$ 奇、$B$ 偶，$N_z=A^2+B^2$ 与 $c$ 互素，并要求每个分裂素数 $q\mid N_z$ 都在 $J-1728$ 有正赋值。按(9)将素元选成奇实部、偶虚部：$(c/q)=+1$ 时模 $p^d$ 为实，负时为纯虚。惰素因子为实，且在 $N_z$ 中指数偶；剩余单位由模二为 $\pm1$。于是
$$
 (c/N_z)=+1\Longrightarrow p^d\mid B,\qquad
 (c/N_z)=-1\Longrightarrow p^d\mid A.
 \tag{10}
$$
Jacobi 符号保留全部重数。

例如 $n$ 奇且被 $c$ 的奇部整除，$N=n^2+16$ 与 $c$ 互素、$N\equiv1\bmod8$；二次互反给 $(c/N)=1$，因为每个奇 $\ell\mid c$ 上 $N\equiv16\bmod\ell$，二因子也取正号。若所有 $q\mid N$ 都支撑于原 $J-1728$ 的分子，(10)的 $n+4i$ 排除全部 $p\equiv1\bmod4$。§1–4 进一步安排所有原候选商域与原二挠在这些位同时为负，从而支付剩余 $p\equiv3\bmod4$。

## 6. 原三挠选择同一坐标，并越过指定普通八次提升

令 $J=t^3$、$K=K_3=\mathbf Q(\sqrt{-3(t^2+12t+144)})$，允许全部二挠号域 $k$ 和分母。对任意 $q\equiv1\bmod12$ 分歧于 $K$，在 $q=a_q^2+b_q^2$ 中将 $b_q$ 定为**唯一被三整除的正坐标**。则
$$
       3\prod_{\substack{p>37\ {\rm exceptional}\\K_p=K_3}}
            p^{d_p(E)}\ \mid\ b_q.
 \tag{11}
$$
若 $k=K_3$，可将左边的三改为六。

确实取 R119 的同一个 $g\in G_{K_q}$ 和同一个全分歧好特殊纤维。原 $p$ 进标量性给 $p^{d_p}\mid b$。R2050 在 $q\equiv1\bmod4$ 证明原三射影域在 $K_q$ 上全裂，所以同一个 $g$ 在 $E[3]$ 标量。$i^2=-1$ 在 $\mathbf F_3$ 不可约，$1,i$ 线性独立，故 $3\mid b$。范数 $q\equiv1\bmod3$ 使两个整数坐标中恰一个被三整除，所有 $p$ 遂选中同一个绝对整数。若 $k=K$，$\delta(g)=1$ 又给 $b$ 偶。各 $p$ 的好模型可以不同，但这个正整数由三和原平方和唯一确定，故可合乘全部深度。

该条件确实排掉通过 R2050 指定普通 $C_8$ 提升的域。对任意预给
$$
                p_0>37,\qquad p_0\equiv5\bmod12,
$$
存在任意大的 $r\equiv1\bmod12$，以及对每个这样的 $r$ 为正密度的一族 $s\equiv1\bmod12$，使 $K=\mathbf Q(\sqrt{-3rs})$ 满足：

1. 有一个指定普通未歧 $C_4$ 域 $\mathcal L/K$，中间域为 $KM$，在全部分歧素数三、$r,s$ 全裂，而且同一个 $\mathcal L$ 确实有普通 $C_8$ 提升。
2. $p_0$ 在 $K$ 惰，R15 在全部奇分歧素数的 $(-p_0/q)=1$ 同时成立，R119 的旧无序条件 $p_0\mid a_qb_q$ 在 $r,s$ 同时成立。
3. 但不存在**任何** $p>37$ 和原非 CM 曲线，以这个 $K$ 为其原 $K=K_3$；没有 $p\bmod4$、二挠号或分母限制。

构造如下。写 $G=\mathbf Q(i)$。对有限集 $S$ 的每个 $\ell>37$，在 $G$ 的射线模 $12\prod_{\ell\in S}\ell$ 指定素元
$$
           \gamma=a+bi\equiv1\bmod12,\qquad
           \gamma\equiv i\bmod\ell\quad(\ell\in S).
 \tag{12}
$$
所以 $b$ 偶且三整除，$\ell\mid a$、$\ell\nmid b$，范数为 $1\bmod\ell$。可同时使所选有理素数全裂于任何预定、在 $S$ 处未歧的有限 Galois 域 $F/\mathbf Q$：射线类(12)由 $S$ 处的单位惯性生成，故在与 $FG$ 的交域上平凡，能与 $FG$ 上恒等拼合；Chebotarev 对这个有理共轭类给正密度。共轭仅将 $\pm i$ 交换，不改变所需整除条件。此处使用有限射线域的交域，不假定两个全域线性无交。

第一次取 $S=\{p_0\}$，$F$ 为 $M=\mathbf Q(\sqrt{-3})$ 的模 $4\sqrt{-3}$ 射线域，得到 $r$。其 Eisenstein 素元可选 $\pi_r\equiv1\bmod4\sqrt{-3}$，高斯坐标满足 $p_0\mid a_r$、$p_0\nmid b_r$。第二次令 $S$ 含 $p_0$ 以及全部 $\ell>37$、$\ell\mid b_r$；$r\notin S$，因为 $0<b_r<\sqrt r$。取 $F$ 为 $M$ 的模 $4\sqrt{-3}\,r$ 射线域，得到
$$
 \pi_s\equiv1\bmod4\sqrt{-3}\,r,\qquad
 p_0\mid a_s,\qquad
 \gcd(b_r,b_s)\ \text{没有大于37的素因子}.
$$
(11)立即排全部实际原 $p$。

为核实指定 $C_8$ 真通过，置
$$
 \mathcal L=M(\sqrt{\pi_r\pi_s},\sqrt{\bar\pi_r\bar\pi_s}).
$$
R2050 的逐处证明给普通未歧 $C_4$、中间域 $KM$，三全裂。单素数域 $\mathbf Q(\sqrt{-3r})$ 的比较四次域也三全裂；三与 $r$ 的分歧素理想乘积主，故在 $r$ 全裂，等价于 $\bar\pi_r$ 是 $r$ 处平方单位。$\bar\pi_s\equiv1\bmod r$ 保留这一性质，所以 $\mathcal L/K$ 在 $r$ 也全裂。三、$r,s$ 的分歧素理想全乘积主，进而在 $s$ 全裂。这些类生成类群二挠，所以该**指定**四次特征杀二挠，逐循环直因子取平方根给同一个普通八次提升。

最后 $r,s\equiv1\bmod p_0$、$p_0\equiv-1\bmod3$ 给
$$
       (-3rs/p_0)=-1,\qquad
       (-p_0/r)=(-p_0/s)=(-p_0/3)=1.
$$
而 $p_0$ 整除的是两个互补的高斯坐标，故旧无序测试全部通过。原点仍被三挠选定的另一坐标共同排除。

这个构造中的 $b_r,b_s$ 也是偶坐标。因此旧 R1927 已在同一域族上排除平方分母、$p\equiv1\bmod4$ 的任意 $J$；记下这个兼容性，不把旧奇偶测试重新编号。任意 $p$ 的一般原分歧位还可用 $\varepsilon\delta$ 的实际值选取奇偶坐标，详见下面的全深度原稿；它不能在该号变化时一概改成偶坐标。

## 7. 来源、查重与继续范围

- [偶次接触和全 $p$ 族完整原稿](../notes/2026-12-07-the-selected-gaussian-coordinate-at-even-contact-and-an-all-primes-family.md)，1034320656676a46a9333b7706bdeedd66288a0f。
- [原三挠选定坐标及过指定八次提升](../notes/2026-12-07-the-three-selected-gaussian-coordinate-and-common-cartan-fields-passing-the-eight-lift.md)，5cf0a8a67b4460877d9f67f95ec6c8f2de2b0bf9。
- [全部原二挠号与原深度](../notes/2026-12-07-the-two-division-sign-selects-the-gaussian-coordinate-for-every-original-curve.md)，28e1d8b2608ba3e5a32a51fa4b3175468759e87e。
- [R119](R119-ramified-prime-gaussian-frobenius-square-bound.md)、[R1318](R1318-original-all-primes-inertia-sign-and-two-division-discriminant.md)、[R1927](R1927-original-denominator-squareclass-law-and-integral-entanglement.md) 分别提供同一个好 Frobenius、包含野三的奇分歧包含、原分母平方类；R1927 §5 的既有定向范围已明确标出。
- 真实非裂正规化子约化及原 $p$ 处输入见 R1、R5、R15；root 已查原论文 [Furio–Lombardo, Theorem 1.5](https://arxiv.org/abs/2305.17780) 和上述 Zywina Lemma 2.3 全部局部假设。

root 完整读三份原稿及 R119/R1318/R1927，独立核偶次最小判别式、同一个 $T_2/T_p$ 好模型、整 Cartan 饱和性、全部可能 $K$ 的负号、模二确定的高斯单位和射线交域；height/kummer 互核。

式(3)给真实的全大素数排除族，但它并不覆盖所有有理 $J$。一般式(9)–(11)仍是原点的必要条件；尚未证明每个未排原点都必须提供虚部绝对有界的高斯主元，或等价的全域矛盾。因此总题的绝对界量词仍未完成。没有运行或增加原 $p$ 数值探针。
