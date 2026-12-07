# R2095 — 首二进脱层的有效线性导子界

## 准确结论与原输入

固定非 CM $E/\mathbf Q$，$J=j(E)$。设原二挠符号域 $k$ 本身是一个异常 $p>37$ 的非分裂 Cartan 商，故为虚二次域。令
$$
 D=|\operatorname{disc}k|,\qquad
 U=\prod_{\substack{q\ge5\\v_qJ>0,\ 3\nmid v_qJ}}q .
$$
令 $P_k$ 为同一曲线、同一原商 $k$ 的最高实际整数正规化子层之积；论证适用于任意有限子积。[R2094 定理 B](R2094-positive-numerator-support-and-the-first-escaping-dyadic-stratum.md) 已给实际首脱层 $m\in\{2,3,4\}$，置 $e=m-1$ 与
$$
 V_e=\prod_{\substack{q\ge5\\v_qJ<0,\ v_2(-v_qJ)=e}}q .
$$
每个极点赋值已被 $2^e$ 整除。存在有效绝对常数，使
$$
                    P_k^2\ll DU V_e\log^5(3DUV_e). \tag{1}
$$
此处不设 $DU$ 的小量前提，不设整性、平方/立方分母或 $J$ 为非立方。高于实际首层的二进极点赋值均不贡献到 (1)。

若 $P_{\rm all}$ 是同一曲线全部原商的最高层积，且本共同商出现，则 R2094 的 $P_{\ne k}\ll(6DU)^{C_0}$ 和 (1) 给
$$
 P_{\rm all}^2\ll(6DU)^{C_1}V_e\log^5(3DUV_e). \tag{2}
$$
这保留 $D,U$，只使所选实际极点层的贡献为线性；不能忽略这些仍会变化的原支撑。若共同商不出现，只用原 $P_{\ne k}$ 界。(1) 不替换 R2094 在小 $DU$ 下更强的四次必要界。

## 核对要点与旧范围区分

完整证明固定自 e39b0f6bb35c713e0d51d8787f9f1ba0346c3213，
blob f92d1fe9bf05439053ffbc1fee02ce7093a59dc9，
[原 note](../notes/2026-12-07-the-effective-linear-conductor-at-the-first-escaping-two-adic-level.md)，root 已全文核读，并再次全文核读 [R2040](R2040-effective-cubic-support-bounds-for-every-original-eisenstein-quotient.md) 与 [R2041](R2041-all-original-cartan-quotients-and-removal-of-cubic-denominator-primes.md) 的完整接口。

真首脱层 $S_4$ 的标准表示为 $\sigma$，符号为 $s$，旋转表示为 $\rho=s\sigma$。比较
$W_+=1\oplus\rho$、$W_-=s\oplus\sigma$。三个奇处惯性型在两者的不变维数都是二，所以实际四维导子均为 $O((DUV_e)^2)$。其中新增的换位惯性并非额外删去的素数：其中央化群没有四循环，故其完整 Euler 因子在两侧相同。三循环惯性的正规化群也没有四循环。余下未歧或双换位惯性若有 Euler 差，通过原一次 Frobenius 陪集的平均就取得四循环，未把高次 Frobenius 当作一次。

$\rho$ 在真实正规域 zeta 函数中的重数三，以及每个未歧正幂迹或分歧不变迹至少 $-1$，使 R2040 的有效 Stark 留数下界逐字适用；仅删固定 $2,3$。两个度四函数方程移线给误差 $O(H\log^4(3H))$，$H=DUV_e$，主项为 $\gg X/\log(3H)$。取 $X=C H\log^5(3H)$ 后，只可能来自乘法约化的项以原 $P_k\mid q+1$ 及 $d_4$ 倍数估量支付。若 $P_k\ll\log^5(3H)$，则由 $\log^5(3H)\ll H$ 已得 (1)；否则得到同一个 $\mathbf F_q$ 好模型的非零迹，承载全部最高层同余并由 Hasse 结束。

R1837 的全支撑含所有极点；R2041 的三挠支撑含所有非三倍赋值极点；本条只含首二进脱层的 $V_e$。R1939 的指定整数立方及同余支不是本条的一般有理分母输入。这里没有把同一已登记定理换名，也没有由一个支撑下界宣称绝对一致性。

## 完整证明

### A linear conductor bound at the first escaping two-adic level

Let $E/\mathbf Q$ be non-CM, $J=j(E)$, and suppose the true two-division sign field $k$ occurs as a nonsplit Cartan quotient at one or more primes $p>37$. In particular $k$ is imaginary quadratic. Put $D=|\operatorname{disc}k|$. Let $P_k$ be the product of the highest actual integral normalizer prime powers of this same $E$ with quotient $k$. Write
$$
 U=\prod_{q\ge5,\ v_q J>0,\ 3\nmid v_qJ}q,\qquad
 V_e=\prod_{q\ge5,\ v_qJ<0,\ v_2(-v_qJ)=e}q .
$$
Choose the first $2^m$ at which the original two-adic image escapes every conjugate of the unramified Cartan normalizer, and let $e=m-1$. The [first escaping level theorem](../notes/2026-12-07-a-fourth-power-obstruction-on-even-nonquartic-poles-in-the-common-cartan-field.md) gives $m\in\{2,3,4\}$ and $2^e\mid v_qJ$ at every pole $q\ge5$. There is an effective absolute constant such that
$$
                       P_k^2\ll D U V_e\,\log^5(3D U V_e).            \tag{1}
$$
This applies for unrestricted $D,U,V_e$ and rational denominators. In particular, poles of higher two-adic valuation do not enter (1). The stronger fourth-power bound from the cited theorem applies when $DU$ is small.

#### Inertia and the local Euler polynomials

Use the actual $S_4$ quotient at this first level, with sign $s$ cutting out $k$, standard three-dimensional representation $\sigma$ and rotational representation $\rho=s\sigma$. Put $W_+=1\oplus\rho$, $W_-=s\oplus\sigma$. Their character difference is four on four-cycles and zero otherwise. For $q\ge5$, the possibly nontrivial inertia in this field is as follows.

| Inertia generator | Possible support | Dimension of invariants of each $W_\pm$ |
| --- | --- | --- |
| Transposition | $q\mid D$ | $2$ |
| Three-cycle | $q\mid U$ | $2$ |
| Double transposition | $q\mid V_e$ | $2$ |

For a transposition the standard representation has eigenvalues $1,1,-1$ and the rotational representation has eigenvalues $-1,-1,1$. For the other two rows the representations agree on inertia and their three-dimensional invariant space has dimension one. All three rows are tame. At $2,3$ the Galois degree is at most $24$, so the local Artin conductors have bounded effective exponents, using the different estimate $e_q-1+e_qv_q(e_q)$. Write $H=DUV_e$ and denote the $S_4$ field by $N$. Thus $Q(W_\pm)\ll H^2$ and $|\operatorname{disc}N|\ll H^{16}$. In particular the transpositions have discriminant exponent $12$.

Let $I$ be inertia and $gI$ the arithmetic Frobenius coset. An inequality of local Euler polynomials implies that for some $n\ge1$ the traces of $g^n$ on the two inertia-invariant spaces differ. Averaging the character difference over $g^nI$ gives a four-cycle in that coset. For transposition inertia the centralizer of its generator is a Klein four group, and for three-cycle inertia its normalizer is a point stabilizer $S_3$. Neither admits any four-cycle. In the other two cases $I$ is even. Then $n$ is odd and $g$ is odd. If $g$ is already a four-cycle take it, and if $g$ is a transposition then $g^n=g$. Hence every prime with different Euler polynomials admits a four-cycle in its degree-one Frobenius coset. This reasoning keeps the Euler factors even when the $S_4$ field ramifies there.

By the first escaping level theorem a four-cycle lift has trace equal to $2^{m-1}$ modulo $2^m$ on the actual two-power torsion. Its quotient sign is negative. If $E$ is potentially good at $q$, choose such a Frobenius lift and quotient its decomposition group by the kernel of inertia on the prime-to-$q$ Tate module. The closed subgroup generated by this lift splits the projection to $\widehat{\mathbf Z}$ and has finite index. The corresponding totally ramified extension gives good reduction over residue field $\mathbf F_q$. Its trace $a_q$ is nonzero by the two-adic congruence. If $q$ were exceptional, the supersingular reduction over $\mathbf F_q$, $q>3$, would have zero trace. Therefore all $p\mid P_k$ are different from $q$. The same chosen lift is outside their integral Cartans and has trace zero modulo each of their highest prime powers. Consequently $P_k\mid a_q$ and $P_k^2\le4q$. If $E$ is potentially multiplicative, $q$ is also nonexceptional and its Tate semisimplification gives $P_k\mid q+1$.

#### Effective comparison

The [effective $S_4$ residue argument, R2040 §2](R2040-effective-cubic-support-bounds-for-every-original-eisenstein-quotient.md) gives $L(1,\rho)\gg1/\log(3H)$. To see why the same bound applies, $\rho$ is induced from the same nontrivial quadratic character of a square stabilizer $D_8$, and $\zeta_N$ contains $L(s,\rho)^3$ with all other nontrivial factors entire. At unramified places the trace of every positive power is at least $-1$. In the new transposition-inertia row the rotational invariant line is again real and one-dimensional, so the same lower Euler bound holds at every $q\ge5$. Stark's estimate in the cited proof excludes a near-real exceptional zero of this triple factor, with the discriminant bound just established. Deleting $2,3$ changes the residue only by bounded positive factors. The other series $L(s,W_-)$ is entire.

For fixed smooth $0\le w\le1$ compactly supported and nonzero in $(1/2,1)$, move the Mellin integrals for both degree-four series, with only $2,3$ deleted, to $\Re s=-1/(100\log(3H))$. Their functional equations give an error $O(H\log^4(3H))$, since the full conductors are $O(H^2)$ and the right-edge Euler products are bounded by $\zeta(1+1/(100\log(3H)))^4$. For $X=C H\log^5(3H)$ with an effective absolute $C$ sufficiently large, the coefficients therefore satisfy
$$
           \sum_n(a_+(n)-a_-(n))w(n/X)\gg X/\log(3H).
$$
If no potentially good prime $q\le X$ gives different Euler polynomials, each $n\le X$ contributing on the left has a prime factor $q\equiv-1\bmod P_k$. Both coefficient sequences are bounded by $d_4(n)$. Since $d_4(qm)\le4d_4(m)$ and $\sum_{m\le Y}d_4(m)\ll Y\log^3(2Y)$, the absolute contribution is
$$
       \ll X\log^3(2X)\sum_{1\le j\le (X+1)/P_k}\frac1{jP_k-1}
       \ll \frac{X\log^4(2X)}{P_k}.
$$
This is the [multiplicative-prime estimate of R2041 §3](R2041-all-original-cartan-quotients-and-removal-of-cubic-denominator-primes.md). Either $P_k\ll\log^5(3H)$, which already gives (1), or a potentially good witness gives (1) by Hasse. No prime divisor of $P_k$ was added to the analytic conductor solely on account of being exceptional.

In combination with the uniform effective bound $P_{\ne k}\ll(6DU)^{C_0}$ of the first escaping level theorem, this gives $P_{\rm all}^2\ll(6DU)^{C_1}V_e\log^5(3DUV_e)$ when the common field occurs. If the common field does not occur, the bound for $P_{\ne k}$ alone controls the product. Thus the contribution of even poles from the first nontrivial Tate stratum to this all-quotient estimate is linear up to logarithms. The original quantities $D,U,V_e$ can still vary.

## 应用补充：指定原点固定模四首脱层，及全部正平方 \(c_4\)

设 \(u,v>0\) 互素、\(u\ne v\)、\((uv,6)=1\)，并写
\[
 U=u+v,\quad V=u-v,\quad S=UV,\quad D_0=u^2+v^2,\qquad
 C:y^2=x^3-3S^2x+2D_0S^2 .
\]
其两个原点之和为
\[
 P_++P_-=(V^2,-4uvV)\notin2C(\mathbf Q).
\]
无有理半点的断言不需异常素假设，也容许一边为一；完整切线四次式化为固定秩零曲线 \(Y^2=X(X-1)(X+8)\)，二同源下降与模五的八个点给出全部可能半点。原模四商
\(\mathrm{GL}_2(\mathbf Z/4)/(1+2\mathbf F_4)\simeq S_4\)
中的分划交换二号，恰为这个点的真实二下降类。若原异常存在，原二挠群为 \(S_3\)，非平二号迫整个商为 \(S_4\)，所以实际首逃逸层必为 \(m=2\)。

令 \(z^3=U/V,\ F=\mathbf Q(z)\)。在上述原异常族，\(w=v_2S\ge5\)，指定二次扩张
\[
 L=F\!\left(\sqrt{z^4+z^2+1}\right),\qquad
 N_{F/\mathbf Q}\mathfrak d_{L/F}=\operatorname{sf}(uv)^2
\]
非平，实位分裂。四个切线斜率生成的四次域判别式恰为
\(|\operatorname{disc}F|\operatorname{sf}(uv)^2\)。
平方 \(uv\) 时因此 \(F\) 的**普通**类数为偶数。这是此指定三次域的结论；不把另一个三分划域 \(F_3=\mathbf Q\sqrt[3]{2uv/S}\) 的类数挪来使用。这里分划交换角色与本条原证明用的旋转表示分清：消费本条式(1)只需已证 \(m=2\)，不将两种角色混同。

令 \(R=\prod_{q\ge5,\ 3\nmid v_qS}q\)。原负平方族的全部异常商同为 \(M\)，故本条式(1)给同一曲线全部实际最高层的有限任意子积
\[
 P_{\rm all}^2\ll R\,\operatorname{sf}(uv)\,
                    \log^5(3R\,\operatorname{sf}(uv)),
\]
常数有效。特别平方 \(u,v\) 时右端不含任何极点，包含其估值并非三倍和两条真实二分域相等的情形。若 \(\operatorname{sf}(uv)>1\)，R2094原来就从一枚估值二模四的极点迫 \(m=2\)；本次的新消费者是平方 \(uv\) 支原先尚容许的 \(m=3,4\)，不把旧范围再登记一次。

对任意正平方 \(c_4\) 的非CM曲线，取有符号互素非零整数 \(a,b,\ a\ne\pm b\)，
\[
 J=\frac{432(a+b)^2}{ab},\qquad
 R_+=\prod_{q\ge5,\ 3\nmid v_q(a+b)}q,\qquad
 W_4=\prod_{q\ge5,\ 4\nmid v_q(ab)}q.
\]
则对全部异常最高层的同一积，任意 \(\epsilon>0\) 有
\[
 P_{\rm all}^2\ll_\epsilon (R_+W_4)^{1+\epsilon}.
\]
一般常数容许无效；共域分支有有效 \(R_+W_4\log^5(3R_+W_4)\) 界。R2108锁同一 \(K=I\) 或 \(M\)；非共域一次使用R2098的同一群元素，已属旧覆盖。共 \(I\) 与R2102真实二处惯性表冲突；共 \(M\) 化回上面的切线计算，唯一退化 \(u/v=3,1/3\) 由原 \(J=-3072\) 在五的真实迹 \(-4\) 排除。此延伸只消费切线与群计算，不把先前 \((uv,6)=1\) 的精确二次判别式声明到新的三歧参数。

固定源为提交 4ba23f06772a4276d3d8c039f539013c5ae00a46、blob f8b8a29e5bee2495accf27a3b0924b1ba0800fd4，[原稿 §§5–8](../notes/2026-12-07-the-symplectic-type-and-the-matched-two-division-field-at-negative-square-poles.md)。该稿 §§1–4的同一CM辛型与匹配域已在R2114，以下保留原节号以便核对。root全文读取并独核完整二同源下降、矩阵商及两修正角色、每个分歧位、切线域的真实Artin导子和R2095式(1)的全部最高层量词；另直接核R2098式(1)、R2108唯一原商、R2102的八阶惯性行。共 \(I\) 行中的三次根在 \(\mathbf Q_2\) 取，不假定 \(J\) 是有理立方。

### 5. The sum of the two original points has no rational half

In this and the following section allow \(u,v>0,\ u\ne v\), including \(u=1\) or \(v=1\). Keep \(\gcd(u,v)=1\) and \((uv,6)=1\). The assertions of this section require no exceptional prime. Write \(U=u+v,\ V=u-v\). The horizontal tangent points \(P_+=(S,2vS)\) and \(P_-=(-S,2uS)\) have sum
\[
             P=(V^2,-4uvV)\notin 2C(\mathbf Q).                       \tag{8}
\]
Indeed if \(2Q=P\), the tangent at \(Q\) passes through \(-P\) and has a rational finite slope \(m\). For \(y^2=x^3+A x+B\) and \(P=(x_0,y_0)\), substituting this line in the cubic and requiring a repeated residual intersection gives
\[
 m^4-6x_0m^2-8y_0m-3x_0^2-4A=0.
\]
Set \(k=m/V,\ z_0=U/V\). The equation reads
\[
                (k+1)^3(k-3)+4(2k+3)z_0^2=0.
\]
Neither \(k=-1\) nor \(2k+3=0\) is possible. Then
\[
 X=-2k-2,\qquad Y=4z_0(2k+3)/(k+1),\qquad Y^2=X(X-1)(X+8).
\]

Here the entire rational point computation takes a two-isogeny descent. Write the last cubic as \(X^3+7X^2-8X\), and its quotient by \((0,0)\) as \(X^3-14X^2+81X\). For a curve \(y^2=x^3+a x^2+b x\) the isogeny descent sends a point to \(x\bmod\mathbf Q^{\times2}\), with \((0,0)\) sent to \(b\). Every class has a square-free signed representative \(d\mid b\), and the corresponding equation is \(n^2=d l^4+a l^2h^2+(b/d)h^4\) with coprime \(l,h\). In the first descent the class \(-1\) is impossible modulo three, since \(-l^4+7l^2h^2+8h^4\equiv2\bmod3\) whenever at least one of \(l,h\) is a unit. The class \(-2\) occurs at \((0,0)\), so the image is exactly \(\{1,-2\}\). In the dual descent the factor \(X^2-14X+81\) is everywhere positive on the real line, hence the image is contained in \(\{1,3\}\), and \((3,12)\) supplies the second class. The product of the two image orders is \(4\), giving rank zero by the isogeny descent formula. Good reduction at five has eight points: the roots modulo five are \(0,1,2\), and each of \(3,4\) has two lifts. The kernel of reduction over \(\mathbf Q_5\) has no torsion by the formal logarithm. Thus all rational points are
\[
 O,\ (0,0),\ (1,0),\ (-8,0),\ (4,\pm12),\ (-2,\pm6).
\]
The only nondegenerate parameters are \(z_0=\pm2,\pm1/2\). Since \(u,v>0\), one has \(|z_0|>1\); hence \(u=3v\) or \(v=3u\), contrary to \((uv,6)=1\). This proves (8), even when every pole is split multiplicative.

### 6. The first escaping level is four and its quadratic conductor is explicit

Return to the original exceptional setting. Let \(F=\mathbf Q(z)\) with \(z^3=U/V\). This is the cubic field of a nonzero two-torsion point, with splitting field of group \(S_3\) as in [R2094, Theorem B](../results/R2094-positive-numerator-support-and-the-first-escaping-dyadic-stratum.md). The order-four calculation below more generally needs just this cubicity. The level-four image already escapes every nonsplit Cartan normalizer. Its canonical \(S_4\)-quotient gives the nontrivial quadratic extension
\[
       L=F\bigl(\sqrt{z^4+z^2+1}\bigr),\qquad
       N_{F/\mathbf Q}\mathfrak d_{L/F}=\operatorname{sf}(uv)^2.       \tag{9}
\]
Here \(\operatorname{sf}\) means the positive square-free part. The unique real place splits. In particular, if both \(u\) and \(v\) are squares, the ordinary class number of \(F\) is even. There is no restriction on the size of \(R\), the splitting types of the poles, or the comparison between the two cubic division fields. In the matched case of Section 3 this also determines when the odd-class-number input for the [comparison two-descent](../notes/2026-12-07-the-size-and-three-descent-of-the-original-cubic-twist-at-negative-square-poles.md) is unavailable.

To identify the quotient, realize the residual two-dimensional space as \(\mathbf F_4\). The order of \(G=\mathrm{GL}_2(\mathbf Z/4)\) is \(16\cdot6=96\). In this group \(N'=1+2\mathbf F_4\) is normal: conjugation preserves the residual algebra generated by the unique subgroup of order three in \(\mathrm{GL}_2(\mathbf F_2)\). The kernel \(N'\) has order four. The Teichmüller units of order three and conjugation in the unramified quadratic algebra lift a complement \(S_3\), and the quotient is \((M_2(\mathbf F_2)/\mathbf F_4)\rtimes S_3=S_4\) in its affine four-letter action. The nonsplit Cartan normalizer has order \(2\cdot12=24\) and maps to a point stabilizer \(S_3\). The three nonzero residual two-points correspond equivariantly to the three partitions of the four letters into two pairs. Fix one residual point \(T=(e,0)\), where \(e=-S(z+z^{-1})\). Write \(f(X)=X^3-3S^2X+2DS^2\).

For the stabilizer of \(T\), the sign of the permutation of the two cyclic subgroups of order four above \(T\) has square class \(f'(e)\): the two abscissae are \(e\pm\sqrt{f'(e)}\) by the duplication formula in the equation translated to \(T\). Multiply this sign by the determinant character modulo four and the sign of the mod-two permutation. The product descends to the partition stabilizer \(D_8\) in the quotient. In fact \(1+2a\in N'\) exchanges the two lifts exactly when \(a\in\mathbf F_4\setminus\mathbf F_2\), exactly the elements with trace one and determinant \(3\bmod4\). To check the descended character, take a Teichmüller lift of the chosen residual vector as basis element \(1\) in the unramified quadratic algebra. In the basis \((1,\zeta_3)\) its conjugation has matrix \(\left(\begin{smallmatrix}1&-1\\0&-1\end{smallmatrix}\right)\). It fixes both four-lines \(\langle1\rangle,\langle1+2\zeta_3\rangle\), has determinant \(-1\), and transposes two residual vectors. It induces a transposition in \(S_4\) on which the product is \(+1\), and the two transpositions in this \(D_8\) are conjugate in \(D_8\). The product is nontrivial: \(1+2B\) with \(B=\left(\begin{smallmatrix}0&0\\1&0\end{smallmatrix}\right)\) exchanges the lifts and has both other signs positive. The resulting character is precisely the sign for interchanging the two blocks of the partition, since their two internal transpositions generate its kernel.

For the original curve the two correcting characters have square classes \(-1\) and \(-3\), respectively. Thus the field over \(F\) for the block interchange has square class
\[
       3 f'(e) \sim e^2-S^2=(S-e)(-S-e).
\]
This is exactly the two-descent class of \(P_++P_-\): ordinary full two-descent over the cubic algebra sends \(Q\) to \(x(Q)-e\), is a homomorphism, and has kernel \(2C(\mathbf Q)\). For completeness, the exact sequence \(0\to C[2]\to\operatorname{Res}_{F/\mathbf Q}\mu_2\xrightarrow{N}\mu_2\to0\) splits by the diagonal copy of \(\mu_2\) since \([F:\mathbf Q]=3\); hence this cubic-algebra test loses no rational Kummer class. Substituting \(e=-S(z+z^{-1})\) yields \(e^2-S^2=(S/z)^2(z^4+z^2+1)\). By (8) this class is nontrivial. A subgroup of \(S_4\) surjecting to the residual \(S_3\) is either all of \(S_4\) or a point-stabilizer complement, since \(S_3\) acts irreducibly on the normal four-group. The intersection of any point stabilizer with any partition stabilizer has order two, generated by an internal transposition. A complement therefore makes the block character trivial. The true quotient is the full \(S_4\), proving the claimed first escaping level.

It remains to compute its actual conductor. Factor
\[
 z^4+z^2+1=(z^2+z+1)(z^2-z+1)
           =\frac{z^3-1}{z-1}\frac{z^3+1}{z+1}.
\]
At an odd place where \(v(z)>0\) both factors are units. Where \(v(z)<0\) they each have valuation \(2v(z)\). These cases include all places over three, since \(U,V\) have opposite divisibility by three. At every other odd prime away from \(uv\) the two factors are units by \(z^3-1=2v/V,\ z^3+1=2u/V\). If \(q\mid v\) then \(q\ge5\), and \(F\) is unramified above \(q\) since \(z^3-1\equiv0\bmod q\) has three distinct roots geometrically. More precisely \(U/V\equiv1\bmod q\), the simple root \(z=1\) gives a distinguished degree-one place, and the other two geometric roots account for total residue degree two. At that distinguished place \(z^2+z+1\) is \(3\bmod q\). On the complementary primes it has valuation exactly \(v_q(v)\); the other factor is everywhere a unit. For \(q\mid u\) the identical computation uses \(z=-1\) and \(z^2-z+1\). Thus a prime with \(v_q(uv)\) odd contributes precisely the complementary square-free divisor of norm \(q^2\), with tame quadratic discriminant exponent one at each of its places.

At 2 replace \(z\) by \(z^{-1}\) if necessary, which multiplies the radicand by a fourth power. Then \(v_2(z)=(w-2)/3\ge1\) with the normalization \(v_2(2)=1\), since \(w\ge5\) and \(\{v_2 U,v_2 V\}=\{1,w-1\}\). The radicand belongs to \(1+4\mathcal O_{F,2}\). Adjoining its square root gives at most an unramified quadratic extension, as follows from the integral equation \(H^2+H=(z^4+z^2)/4\) with unit derivative. Finally \(z^4+z^2+1\) is positive for real \(z\). This proves (9).

The four tangent slopes of Section 5 describe the four halves of \(P\). Their Galois action is an affine \(C[2]\)-action, with the same residual \(S_3\). The corresponding translation cocycle is the Kummer class of \(P\). Thus the cubic resolvent is \(F\), and the field of one slope is a quartic field with full \(S_4\) closure: otherwise the action would have a globally fixed half, as every complement fixes a letter. The block-interchange character of this affine action is the Kummer class evaluated at \(T\) by the Weil pairing. Indeed a translation interchanges the two cosets of the line generated by \(T\) exactly when its pairing with \(T\) is \(-1\); taking the stabilizer of \(T\) gives the same cocycle on the stabilizer, expressed by \(x(P)-e\) in full two-descent. Hence the induced three-dimensional representation is the standard four-letter representation. Its conductor-discriminant formula gives the exact absolute discriminant of the quartic slope field,
\[
      |\operatorname{disc}\mathbf Q(k)|=
      |\operatorname{disc}F|\,\operatorname{sf}(uv)^2.
\]

### 7. The exact denominator factor at the attained exceptional depths

Apply [R2095, equation (1)](../results/R2095-an-effective-linear-conductor-bound-at-the-first-dyadic-exit.md). Let \(P_M\) be the product of the highest attained depths at the exceptional primes for this curve with Cartan field \(M\). Its coefficient \(D\) in that result is \(3\). The positive contact product \(U_{\rm pos}\) is exactly \(R=\prod_{q\ge5,\ 3\nmid v_qS}q\), since \(J=-432 S^2/(uv)^2\) for this two-point family. At a pole \(q\mid uv\), the positive denominator valuation is \(2v_q(uv)\). Section 6 fixes the first escaping level at four, so R2095 uses \(e=m-1=1\) and its factor \(V_e\) is the square-free part of \(uv\). Consequently, with an effectively computable absolute implied constant,
\[
 P_M^2\ll R\,\operatorname{sf}(uv)\log^5\!\bigl(3R\,\operatorname{sf}(uv)\bigr).   \tag{10}
\]
For square \(u,v\) the right side is \(R\log^5(3R)\), independently of every pole, including poles of valuation prime to three. This bound applies also when the two-division fields of \(C\) and its CM comparison agree. It is obtained from the first escaping level and the two specified horizontal tangents, with no assumption on the ordinary class number. The evenness assertion in (9) is a consequence for the pure cubic field of the parameters themselves.

### 8. One denominator product for every positive square \(c_4\)

For a non-CM curve with \(c_4\) a nonzero rational square, use the coprime signed coordinates \(a,b\) of [R2108](../results/R2108-square-c4-at-full-depth-and-fixed-supersingular-reductions.md):
\[
 J=432(a+b)^2/(ab),\quad k=\mathbf Q(\sqrt{3ab}),\qquad
 R_+=\prod_{\substack{q\ge5\\3\nmid v_q(a+b)}}q,\qquad
 W_4=\prod_{\substack{q\ge5\\4\nmid v_q(ab)}}q .
\]
Let \(P_{\rm all}\) be the product of all attained maximal exceptional depths, with \(p>37\). For every \(\epsilon>0\),
\[
              P_{\rm all}^2\ll_\epsilon (R_+ W_4)^{1+\epsilon}.        \tag{11}
\]
The uniform constant in (11) is allowed to be ineffective. On the common-field branch the effective bound (10) holds with \(R=R_+\) and \(\operatorname{sf}(uv)\) replaced by \(W_4\). Poles of valuation divisible by four contribute nothing even if their valuations are prime to three.

Indeed R2108 gives the same Cartan field \(K\) for every exceptional prime of the curve, either \(I=\mathbf Q(i)\) or \(M\). When \(K\ne k\) the identity on \(k\) extends to an element acting nontrivially on this one field \(K\); this includes \(k=\mathbf Q\). Thus [R2098, equation (1)](../results/R2098-simultaneous-noncommon-cartan-quotients-without-even-pole-support.md) takes **all** the attained depths at once. Its positive contact product is \(R_+\), and its sign-field discriminant is at most \(24\prod_{q\ge5,\,2\nmid v_q(ab)}q\le24W_4\). This whole noncommon-field branch was already in R2098 and R2108.

If \(K=k=I\), the two square classes \(J-1728\) and \(J\) agree and equal \([-1]\). Consequently \(J\) is a negative square, and \(v_2J\) is even. The Gaussian row of R2108 therefore requires \(v_2J=6\). The dyadic unit \(s=\sqrt[3]{J}/4\) is \(7\bmod8\), since every odd unit equals its cube modulo eight. The order-eight inertia row of [R2102](../results/R2102-the-complete-dyadic-table-and-simultaneous-fourth-power-depths.md) gives the local square class \(-3(s^2+3s+9)\equiv3\bmod8\), inconsistent with \(I_2\).

It remains to take \(K=k=M\). Now \(J=-3X^2,\ J-1728=-3Y^2\) with positive rational \(X,Y\), so \(Y^2-X^2=576\). Equivalently \(J=-432(t-t^{-1})^2\), with \(t=(Y+X)/24=u/v>1\) in lowest terms. In the \(a,b\) coordinates the two coprime absolute values are \(u^2,v^2\), in either order. Thus \(W_4\) is the square-free part of \(uv\) away from six. The curve \(C\) above has this \(J\), and its scalar quadratic twist to the original curve leaves the projective level-four quotient unchanged. R2094 gives the required full residual \(S_3\) on the two-torsion.

The tangent calculation in Section 5 used the prime-to-six hypothesis only at its last step, to remove \(t=3,1/3\). Here those values give \(J=-3072\); the specific curve \(C:y^2=x^3-192x+1280\) has good reduction at five. Its equation modulo five is \(y^2=x^3+3x\), with ten points and trace \(-4\). Five is inert in \(M\), so Frobenius would have trace zero modulo \(p\). The scalar quadratic twist to the given curve cannot alter this test. For every remaining actual input Sections 5–6 give the full mod-four \(S_4\)-quotient even when \(3\mid uv\); only the group calculation and (8) are needed. The first escaping level is four. R2095 then has \(D=3,\,U_{\rm pos}=R_+,\,V_1=W_4\) and proves the effective claim.

When \(W_4>1\) in the common branch, a pole already has valuation \(2\bmod4\), so R2094 previously forced the same first escaping level. The new part of (11) is the absence of every denominator prime on the common \(M\) branch when all its pole valuations away from six are divisible by four. Neither \(R_+\) nor \(W_4\) is bounded across this family.
