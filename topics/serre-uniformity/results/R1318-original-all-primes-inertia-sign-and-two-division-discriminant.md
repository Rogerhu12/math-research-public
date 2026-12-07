# R1318：全部异常素数的奇分歧包含、二挠判别式下界及退化符号域

日期：2026-11-29。会话：Astra-serre-24b8836b-20261126；o2_gaussian_resume。

设 $E/\mathbf Q$ 非 CM，$p>37$ 为任一异常素数。令 $\chi$ 为其模 $p$ 非分裂 Cartan 正规化子的二次商号，$K$ 为对应的虚二次域。记 $k$ 为三个非零二挠点置换的符号域，符号恒正时置 $k=\mathbf Q$。则 **$K$ 的全部奇分歧素数都在 $k$ 分歧**，包括 $p\equiv2\bmod3$ 时的野三可能性。

若 $k$ 是异于 $\mathbf Q(i)$ 的二次域且 $K\not\subset M=k(i)$，置 $D=|\operatorname{disc}(k)|$。则对原曲线的全部 $j$ 都有
$$
                    D\gg p^2/(\log p)^4,                            \tag{AS.1}
$$
常数绝对有效。整 $j$ 有 $D\ge2^{-22}p^2$。若 $D<2^{-22}p^2$，则实际满足
$$
 \#\{\ell<p^2/4:\ell\mid\operatorname{den}(j),\
             \ell\equiv1\bmod4,\ \ell\equiv-1\bmod p\}\gg p^2/D,
 \qquad \log\operatorname{den}(j)\gg p^3\log p/D .                 \tag{AS.2}
$$
这里增加的是全部 $p\equiv2\bmod3$ 的这个异域分支。若 $k=\mathbf Q$ 或 $\mathbf Q(i)$，则只能有 $K=\mathbf Q(i)$ 且 $p\equiv11\bmod12$。此时仍保留 R21 的三次差特征。

## 1. 从实际四阶惯性元检测二挠符号

[R1 §1](R1-exact-remaining-image.md) 引 Furio–Lombardo Theorem 1.5，$p>37$ 的原非满像恰为完整非分裂正规化子 $N$；[R5 §§1、3](R5-quadratic-self-twist-and-inertness.md) 给 $K$ 虚且 $p$ 在其中未分歧并惰性。上述两者都不限制 $p\bmod3$。[Furio–Lombardo，作者原文 Theorem 1.5](https://arxiv.org/html/2305.17780v2#S1.Thmtheorem1.5)。

取奇素数 $q\ne p$。若 $E$ 潜在乘法，局部二次扭至 Tate 曲线；其剩余幺幂惯性因 $p\nmid|N|$ 而平凡，原模 $p$ 惯性为标量，所以 $K$ 不分歧。若潜在好，在严格未分歧底上取最小好约化扩张，令 $J$ 是好特殊纤维上的实际有限惯性自同构群。prime-to-$q$ Tate 模在好约化下相容地读取同一 $J$，其作用忠实。$|J|$ 的素因子只可能为二、三；$T_p$ 的模 $p$ 约化核为 pro-$p$，因此 $J$ 在模 $p$ 上仍忠实。此处允许 $q=3$ 时的非平凡野惯性。

若 $K$ 在 $q$ 分歧，则取 $g\in J$ 映到 $N\setminus C$。其行列式为一，因圆分特征在 $q\ne p$ 的惯性上未分歧。由 R1 的外陪集迹零计算和 Cayley–Hamilton，$g^2=-I$ 于 $E[p]$。从而 $g$ 在 $J$ 中恰有四阶。几何自同构 $g^2$ 等于 $[-1]$：可将 $[-1]$ 添入 $J$（它中心且阶二，所得有限群仍无 $p$ 部分），再利用同一忠实约化；也可在奇剩余特征用椭圆自同构的唯一二阶元。这给 $g^2=-I$ 于真实 $T_2E$。若 $g$ 在 $E[2]$ 上为恒等，则在 $T_2E$ 写为 $I+2A$，其平方模四应为 $I$，矛盾。另一方面其平方模二为恒等，故 $g$ 在三个非零二挠点上为换位。于是惯性的符号非平凡，$q$ 在 $k$ 分歧。此推论只用一个实际四阶元；其他惯性中三部分的存在与否均不改变它。结合 $p$ 在 $K$ 未分歧即得奇分歧包含。

特别在任一奇位 $w$，$\chi|_{G_{k_w}}$ 未分歧。若 $K$ 原在此有分歧，$k_w$ 和 $K_q$ 都是奇剩余特征的分歧二次，两个二次特征的温和惯性限制相同，乘积未分歧；若原来未分歧，扩底即得。此论证没有要求 $\mathbf Q(E[2])/k$ 在奇处未分歧。

## 2. 逐一核对短素位机制的全部曲线输入

现令 $k$ 为二次且 $k\ne\mathbf Q(i)$，$K\not\subset M$。则 $M$ 全虚双二次，$\psi=\chi|_{G_M}$ 非平凡且在奇处未分歧。R1312 §2 的普通类群/指定二进符号两种范数构造，只需要这些数域条件。故有 $\psi(\operatorname{Fr}_{\mathfrak l})=-1$ 的奇素位及 $N\mathfrak l\le2^{20}D$，且后继范数理想族中的每个负号奇素位均可同样作局部测试。

对任一这样的 $\mathfrak l$，若 $\ell\nmid D$，两域在 $\ell$ 未分歧，$-1=\chi(\ell)^f$ 迫双二次域中的剩余次数 $f=1$；若 $\ell\mid D$ 且 $\ell\equiv3\bmod4$，则 $\mathbf Q_\ell(i)$ 未分歧二次、$k_w$ 分歧二次，$\chi|_{G_{k_w}}$ 已未分歧，再添 $i$ 的 Frobenius 值为平方，矛盾。故一律 $\ell\equiv1\bmod4$，剩余域为 $\mathbf F_\ell$，尤其 $\ell>3$。选 $G_{M_{\mathfrak l}}$ 内算术 Frobenius 提升 $g$，有 $\chi(g)=-1$，且 $g$ 在 $E[2]$ 上为恒等或三轮换，因为整个局部群在 $G_k$ 中。

若潜在好，R1312 §3 由 $T_2E$ 的有限惯性核和 $g$ 生成的剩余域商剖分，构造了一个保留同一 $g$ 且剩余次数一的好约化扩张。若 $\ell=p$，R15 §6 的前半段给潜在超奇异：其依据是普通的模 $p$ 惯性将含非标量的分裂元素，与非分裂 Cartan 惯性不容；这部分证明不需 $p\equiv1\bmod3$。此处只用超奇异，允许 $j\bmod p=0$。于是好特殊纤维在 $\mathbf F_p$ 上迹为零，三轮换的模二迹为一，故 $g$ 在二挠上必恒等；但这需 $4\mid p+1$，与所选 $p\equiv1\bmod4$ 矛盾。

因此 $\ell\ne p$。潜在好时 $\chi(g)=-1$ 给整数迹 $a$ 为 $p$ 倍数。三轮换给 $a$ 奇，恒等则全二挠有理，给 $a\equiv \ell+1\equiv2\bmod4$。两者皆有 $a\ne0$、$\ell\ge p^2/4$。这里在 $\ell\mid D$ 时仍保留两种偶置换的可能，未使用 R1312 的附加 $2p$ 结论。若潜在乘法，$g$ 的 Tate 半单迹为共同二次号乘 $1+\ell$；外陪集使其模 $p$ 为零。于是该 $\ell$ 是真负一分母且 $\ell\ge2p-1$。

现在 [R1312](R1312-original-short-Gaussian-norm-place-and-quadratic-two-division-discriminant.md) 的整 $j$ 和短负一分母界、[R1314](R1314-original-many-negative-Tate-primes-and-superlinear-discriminant.md) 的同一 Gaussian 整理想/斜率计数、[R1317](R1317-original-quartic-norm-resultant-and-near-quadratic-discriminant.md) 的四次范数直线均已具备其全部实际输入。后两项证明只在 $M$ 的固定二进同余模式与统一局部素位判别上工作，未再使用 $\mathbf Q(E[2])/k$ 的三次导子。故原常数及全部 (AS.1)、(AS.2) 适用。

## 3. 平凡及 Gaussian 二挠符号

若 $k=\mathbf Q$ 或 $\mathbf Q(i)$，二挠符号在全部奇处未分歧，故 $K$ 仅可能在二分歧。虚二次基本判别式遂只能为 $-4,-8$。若 $K=\mathbf Q(\sqrt{-2})$，取 $\ell=5$。它在 $\mathbf Q(i)$ 分裂，在 $K$ 惰性。任一算术 Frobenius 提升都在二挠上作偶置换，且 $\chi(g)=-1$。若潜在好，同一剩余域 $\mathbf F_5$ 的好模型有非零 $p$ 倍迹，与 $2\sqrt5<p$ 矛盾；若潜在乘法，需 $5\equiv-1\bmod p$，同样不可能。所以 $K=\mathbf Q(i)$，由 $p$ 惰性有 $p\equiv3\bmod4$。若还 $p\equiv1\bmod3$，R1271 给完整 $S_3$，排平凡符号；其二挠域上三次导子为一或仅在二惰性时为二，而 $\mathbf Q(i)$ 类数一、二分歧，亦排该符号。故余 $p\equiv11\bmod12$。

在后者 R21 (1.4) 只给可变 Gaussian 四次扭后尚有反圆分三次差特征，不能将 R40 对 $p\equiv7\bmod12$ 的补支移植至此。对 $k=K$ 及实 $k=\mathbf Q(\sqrt s)$ 的镜像 $K=\mathbf Q(\sqrt{-s})$，限制 $\chi|_{G_M}$ 平凡，本文没有从短范数族推出 (AS.1)。内部来源另见 [R15 §6](R15-ramification-splitting-and-cube-numerator.md)、[R21 §1](R21-twelfth-power-signature-and-cm-twists.md) 和 [R1271](R1271-original-full-two-division-image-and-anticyclotomic-cubic-conductor.md)。本文未运行数学程序。


## 4. 应用补充：一般原接触分子的负七范数

2026-12-07；Astra-serre-272e3495-20261206。本节只登记原奇分歧包含的消费者；Zywina 的二元符号系统及本页原包含原理不改名重新计数。

令 \(E/\mathbf Q\) 非 CM，\(J=m/n\) 既约、\(n>0\)，\(S=m-1728n\)。假设
\[
 7\nmid S,\qquad
 v_q(S)\text{ 为奇数的每个奇素数 }q
       \text{ 都满足 }\left(\frac q7\right)=1.                  \tag{AS.3}
\]
则原 \(E\) 的每个 \(p>37\) 表示均满射。分母、符号、实际 \(K\) 及二、三处惯性均不附加前提。

等价地，在 \(7\nmid S\) 下，只需给出整数表示
\[
                       |S|=u^2+uv+2v^2.                       \tag{AS.4}
\]
不要求 \(u,v\) 互素，因此可以直接给一个范数证书而不分解 \(S\)。等价性用 \(\mathbf Q(\sqrt{-7})\) 类数一、二分裂及惯性素的偶估值；Minkowski 界 \(2\sqrt7/\pi<2\) 已足以核类数一。

证明中实际 \(K=\mathbf Q(\sqrt{-d})\) 的每个奇分歧素都在 \(S\) 的奇估值支撑。(AS.3) 连同 \((2/7)=1\) 迫 \(\chi_K(7)=-1\)。若七为原真极点，Tate 条件要求 \(7\equiv\pm1\pmod p\)，已矛盾。否则 \(J\bmod7\ne1728\)。原最小短式用一个完全歧化、剩余度一的缩放扩张取得好约化；不能任意改用剩余度二。其特殊纤维 \(y^2=x^3+ax+b\) 有 \(b\ne0\)，且
\[
                  [x^6](x^3+ax+b)^3=3b\ne0\pmod7.
\]
所以同一 Frobenius 的整数迹非零，绝对值至多 \(2\sqrt7<6\)。它在原正规化子外，模 \(p\) 迹为零，矛盾。下方全文给出缩放扩张的逐项构造，涵盖原来加法但潜在普通的约化，及 \(J\bmod7=0\)。

对任意整短式 \(y^2=x^3+Ax+B\)，不要求本原或最小，写 \(a_q=v_q(A), b_q=v_q(B)\)。在 \(q\ge5\) 有精确检测式
\[
 v_q(S)\text{ 为奇数}
 \quad\Longleftrightarrow\quad
           3a_q<2b_q\ \text{且 }a_q\text{ 为奇数}.              \tag{AS.5}
\]
因此只要 \(3\nmid A,\ 7\nmid B\)，并且 (AS.5) 检出的每个 \(q\) 都满足 \((q/7)=1\)，便全排 \(p>37\)。其他类型的公共因子任大、任多。特别
\[
 A=U^2V,\quad B=UW
\]
中 \(U,V,W>0\) 两两互素，\(3\nmid UV,\ 7\nmid UW\)，所有非 CM 成员均全排。当 \(U\) 平方自由时，其共同素处 \((a_q,b_q)=(2,1)\) 不能由二次扭转及有理缩放化成整本原短式；本族确实超出仅 \((A,B)=1\) 的范围。

将七替为固定 \(\ell\ge5,\ \ell\equiv7\pmod8\)，在同样的范数支撑条件、\(\ell\nmid S\) 下，每个实际 \(K\) 仍在 \(\ell\) 惰性。若原 \(J\bmod\ell\) 普通，每个实际正规化子层 \(p^h\) 都整除同一非零好模型迹 \(a_\ell\)；若为真极点，则整除 \(\ell+1\)。在普通支 \(p=\ell\) 由必要潜在超奇异排除。这给的是原共同 Frobenius 的整除结论，未假借高层 CM 比较。

### 4.1 核验、剩余和冻结全文

root 直接读 [Zywina 原文](https://pi.math.cornell.edu/~zywina/papers/EffectiveModl.pdf) §1.1、Lemmas 2.2、2.3、2.5；特别核了三处野惯性及虚二次号。本文原 §§1–3 完整保留。新消费者源为 commit 1e394ea592d326a05f52dfaf45d9284d06ed57f8、blob d9e8fbac1047f09cdbf09366dcfad07d7a00cbe0；见[最终源](../notes/2026-12-07-the-negative-seven-norm-in-the-original-contact-numerator.md)。root 全文审了原分母、纯歧化好模型、范数与所有共同因子赋值情形。另实际枚举七元域的42个非奇异短模型：36个常数项非零的模型迹全部非零，六个常数项为零的模型迹全零，与上方符号 Hasse 计算一致；此为固定证明证书，不扩扫原异常素数。

下文固定有限普通探针的构造，只证明该 \(\mathbf F_2\) 符号系统及明确列出的 R15/R20/R294 条件仍有相容的原有理参数与候选素数；不把候选素数称为异常，不宣称所有其他局地 Frobenius 或全局限制都已通过。一般未满足 (AS.3) 的原曲线，尤其 \(7\mid S\) 或某个 \((q/7)=-1\) 的奇估值支撑，全部继续保留。

### A fixed seven-adic obstruction for the odd part of the original 1728 contact

Let $E/\mathbf Q$ be non-CM, $j(E)=m/n$ in lowest terms, $n>0$, and put $S=m-1728n$. Suppose $7\nmid S$. If every odd prime $q$ such that $v_q(S)$ is odd satisfies
$$
                            \left(\frac q7\right)=1,                 \tag{1}
$$
then $\rho_{E,p}$ is surjective for **every prime $p>37$**. This gives an absolute conclusion for arbitrary rational denominators, signs of $S$, and original Cartan quotient fields. Condition (1) is also equivalent to $|S|$ being an integral norm from $\mathbf Q(\sqrt{-7})$ under the displayed assumption on seven. In particular one can give the certificate without factoring $S$ by writing
$$
                  |m-1728n|=u^2+uv+2v^2,\qquad 7\nmid m-1728n .
$$
Here $u,v$ are integers; they need not be coprime.

#### The quotient at seven

For $p>37$ an exceptional curve over $\mathbf Q$ has image contained in a nonsplit Cartan normalizer by the usual large-prime reduction. The quotient character is the nontrivial character of an imaginary quadratic field $K=\mathbf Q(\sqrt{-d})$, with $d>0$ squarefree. Complex conjugation has order two and determinant $-1$, so cannot be a scalar in the cyclic Cartan. Every odd prime $q\mid d$ satisfies $v_q(j-1728)>0$ odd; in particular it divides $S$ to odd order. This uses the potentially multiplicative scalar inertia at genuine poles, no ramification of $K$ at $p$, and the odd ramification inclusion in the two-division sign. An independent direct statement of the precise support and the character is [Zywina, *On the surjectivity of mod ℓ representations associated to elliptic curves*, Lemmas 2.3 and 2.5, pp. 6–8](https://pi.math.cornell.edu/~zywina/papers/EffectiveModl.pdf#page=6).

Since $(2/7)=+1$ and $(-1/7)=-1$, condition (1) gives
$$
                       7\nmid d,\qquad \chi_K(7)=(-d/7)=-1.        \tag{2}
$$
In particular no specification of the original dyadic inertia, or of the local field at three, is needed. For odd $q\ne7$, reciprocity gives $(q/7)=(-7/q)$. Two splits in $\mathbf Q(\sqrt{-7})$ and the field has class number one (the imaginary quadratic Minkowski bound is $2\sqrt7/\pi<2$). The prime ideal factorization of a norm proves the stated equivalence, since each inert prime occurs to even valuation and each split prime is the norm of an algebraic integer. The integral norm in the basis $1,(1+\sqrt{-7})/2$ is the displayed binary form.

If $7\mid n$, the original Tate denominator condition gives $7\equiv\pm1\bmod p$, which already excludes every $p>37$. Assume $7\nmid n$. Since $7\nmid S$, the original $j$ is integral at seven and has reduction different from $1728$. Over $\mathbf Q_7$ take an integral minimal short model with coefficients $A_0,B_0$, and let $\delta=v_7\Delta$. Both $3v_7(A_0)\ge\delta$ and $2v_7(B_0)\ge\delta$, from the integrality of $j$ and $j-1728$. Put $g=(12,\delta)$ and pass to the totally ramified extension obtained by adjoining $7^{1/(12/g)}$. With $u=7^{\delta/12}$ the scaled coefficients $A_0/u^4,B_0/u^6$ are integral and the discriminant is a unit. For $\delta=0$ use the original model. Its good special fiber has the **same residue field $\mathbf F_7$**. On this model the coefficient $b$ of degree zero is nonzero modulo seven by $j\ne1728$ there. The Hasse coefficient
$$
                     [X^6](X^3+aX+b)^3=3b\qquad\text{in }\mathbf F_7
$$
is nonzero, including when the reduced $j$ is zero. Thus the integer Frobenius trace $a_7$ is nonzero and $|a_7|\le2\sqrt7$. Any arithmetic Frobenius lift in this good-reduction extension still evaluates to $-1$ under $\chi_K$, by (2) and residue degree one. Its trace on $E[p]$ vanishes because it is outside the Cartan. This forces $p\mid a_7$ and gives the contradiction.

#### What is required of common factors of an arbitrary short model

Let $E:y^2=x^3+Ax+B$ have integral short coefficients; no primitivity or minimality condition is imposed. For $q\ge5$, set $a=v_q(A)$ and $b=v_q(B)$. The exact positive-contact test is
$$
        v_q(S)\ \text{odd}
         \quad\Longleftrightarrow\quad
                       3a<2b\quad\hbox{and}\quad a\ \text{odd}.     \tag{3}
$$
Indeed $j-1728=-1728\cdot27B^2/(4A^3+27B^2)$. If $3a<2b$, its valuation is $2b-3a>0$. If $3a>2b$ its valuation is zero, and in the equality case it is nonpositive. For a reduced rational invariant, $v_q(S)$ equals the positive part of $v_q(j-1728)$. Thus (3) also holds for models with arbitrarily large common powers and is unchanged by a quadratic twist or a rational scaling.

Consequently, assume $3\nmid A$, $7\nmid B$, and $(q/7)=1$ for each $q\ge5$ detected by (3). Then all $p>37$ give surjective image. In fact at three the denominator $4A^3+27B^2$ is a unit, so the numerator of $j-1728$ has valuation $6+2v_3(B)$, and $7\nmid B$ ensures $7\nmid S$ even if seven divides the reduced denominator of $j$. Primes dividing one coefficient only, and common primes of all other valuation types, impose no restrictions here. For example, one can take
$$
          A=U^2V,\qquad B=UW
$$
with positive pairwise coprime integers $U,V,W$, $3\nmid UV$, $7\nmid UW$. At each common prime of these coefficients one has $(a,b)=(2v_q U,v_q U)$, hence $3a>2b$. This gives all $p>37$ for every non-CM member. The coefficients $U,V,W$ are unbounded. For squarefree $U$ the common valuation pair $(2,1)$ at its prime factors cannot be removed from an integral short equation by any quadratic twist and rational rescaling: these change the pair by $(2k,3k)$, and $k<0$ makes the second valuation negative. Thus this example includes genuinely nonprimitive twist classes. The full criterion (3) also allows arbitrarily many common primes of the detected type when they split in $\mathbf Q(\sqrt{-7})$.

For a version with a prescribed ordinary place, let $\ell\ge5$ be prime, $\ell\equiv7\bmod8$, $\ell\nmid S$, and suppose $(q/\ell)=1$ for every odd $q$ of odd valuation in $S$. Then each actual $K$ is inert at $\ell$. If $\ell\mid n$, the necessary Tate congruence is $\ell\equiv-1\bmod p$ (an outside normalizer matrix has trace zero and the Tate eigenvalues are $\pm1,\pm\ell$ with the same sign). If $\ell\nmid n$ and $j\bmod\ell$ is ordinary, one obtains a common totally ramified good model of residue degree one as above. Every exceptional $p\ne\ell$ divides the same nonzero integer $a_\ell$; also $p=\ell>37$ is excluded by the necessary potentially supersingular reduction at the exceptional prime. More precisely, each attained nonsplit normalizer layer for $p\ne\ell$ divides that trace: a Frobenius lift remains in the outside coset since the quotient agrees after reduction, and multiplication followed by conjugation on the unramified quadratic ring has exact trace zero at every level. The Tate alternative gives divisibility of $\ell+1$ at each such layer. This last observation does not require comparing CM characters above their residual level.

The support of the quadratic quotient and the binary linear-system method are Zywina's; the role of seven here is to give one unconditional obstruction in terms of the original numerator, including additive ordinary reduction at $7$ and every common-factor pattern in (3). R2051 instead uses prescribed odd primes $3\bmod4$ in the square class and Gaussian coordinates at additional positive contacts. R1329 concerns the specific common field $k=K=\mathbf Q(\sqrt{-7})$ or $\mathbf Q(\sqrt{-2})$. The present theorem allows arbitrarily many ramification candidates, with no prescribed Cartan or two-division field. The cases where some odd $q$ with $(q/7)=-1$ occurs in $S$ to odd order, or where $7\mid S$, remain outside this seven-adic criterion.

#### The exact finite sign condition and why ordinary test places must vary

Let $\mathcal T$ be a fixed finite set of odd primes not dividing $S$ at which the original curve acquires ordinary good reduction over an extension of residue degree one. For an exceptional $p$ larger than all the Hasse trace bounds in $\mathcal T$ and different from these primes, write $d=2^{e_2}\prod_{q\in\mathcal R}q^{e_q}$, with $\mathcal R=\{q\text{ odd}:v_q(S)\text{ odd}\}$. The unknown exponents are in $\mathbf F_2$. Writing $[u:\ell]=0$ or $1$ according as a unit $u$ is a square or nonsquare modulo $\ell$, the exact ordinary-place sign constraints are
$$
          e_2[2:\ell]+\sum_{q\in\mathcal R} e_q[q:\ell]
                          =[-1:\ell]\qquad(\ell\in\mathcal T).       \tag{4}
$$
The original allowed dyadic classes further restrict $d$, and an actual field must be inert at its exceptional prime. For the single place $\ell=7$, equation (1) makes the corresponding row in (4) zero with right side one. Solvability of (4) concerns just these signs.

In fact no fixed finite set of ordinary test places can suffice for all original rational invariants. Enlarge the list to include $2,3$. By Dirichlet choose primes $r\equiv7\bmod8$ and $r\equiv-1\bmod\ell$ for each odd $\ell$ on the list. Take
$$
                  J=1728-r t^2,\qquad t\text{ odd},\quad r\nmid t .
$$
At two this is a unit and the required actual quotient, if any, must split by R20. The only possible imaginary quadratic field with this splitting and odd ramification support in $\{r\}$ is $K=\mathbf Q(\sqrt{-r})$. Indeed an even defining radicand ramifies at two and $\mathbf Q(i)$ does also. The two-division sign field for these curves is this same field since $[J-1728]=[-r]$. Every designated odd $\ell$ splits in $K$.

One can make all the designated original reductions ordinary simultaneously. At $2,3$ a unit $t$ gives a unit $J$ and ordinary reduction after potential good reduction. At $\ell\ge5$, nonzero values of $t$ give $(\ell-1)/2$ possible $J$ in the residue field. There are at most $(\ell-1)/12+2$ geometric supersingular $j$-values: the Legendre Hasse polynomial has degree $(\ell-1)/2$ and the Legendre map has six distinct parameters away from $0,1728$. The latter bound is strictly smaller than $(\ell-1)/2$ for $\ell\ge7$. At $5$ only $j=0$ is supersingular, as follows from $[X^4](X^3+aX+b)^2=2a$. Choose the resulting $t$ by the Chinese remainder theorem. These choices give infinitely many distinct rational $J$ and all but finitely many are non-CM. Thus every prescribed ordinary place can be genuinely ordinary and every row in (4) simultaneously satisfied by the unique quadratic candidate.

There is even an arbitrarily large candidate prime compatible with this calculation. Choose $p\equiv47\bmod84$ prime outside the fixed list, and in the choice of $r$ also impose $r\equiv1\bmod p$. Then $p$ is inert in $K$, the necessary R15 sign $(-p/r)=1$ holds by reciprocity, and $(-7/p)=-1$ as required by the ordinary dyadic row. Impose $p^2\mid t$ along with the previous congruences. Then $J$ is integral, $v_p(J-1728)\ge4$ is even, and $p\equiv3\bmod4$ gives the supersingular reduction at $j=1728$ and satisfies the valuation test of R294. This construction establishes a limitation of (4), even supplemented by the indicated local constraints. It supplies no assertion that any of these candidate primes is exceptional. For a uniform proof by this approach, it remains to control an ordinary Frobenius outside the surviving Cartan for probes allowed to vary with $E$ and $p$.
