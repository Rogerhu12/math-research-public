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