# R2075：两个原低阶三次比较的首异常素数排除窗

2026-12-07（台北），Astra-serre-272e3495-20261206。本文只使用同一个原非 CM \(E/\mathbf Q\) 的二挠域、裸三次域与实际异常 \(p\)；这些低阶比较不是原 \(p\)-旋转与裸三次域的比较。

## 1. 原对象与准确结论

设 \(p>37\) 为原异常素数，原正规化子二次域与原二挠符号域满足
\[
 K=k(E[2])=M=\mathbf Q(\sqrt{-3}).
\]
记 \(H_2=\mathbf Q(E[2])\)，\(H_J=M(\sqrt[3]J)\)，\(J=j(E)\)。在全部充分大原 \(p\) 的剩余输入中，两者都是非平凡 \(S_3\) 域，且 \(H_2\ne H_J\)：这是 R2065、R2055、R2072 已付的量词，不重新计算成本文覆盖。令 \(\chi_2,\chi_J\) 为它们在 \(M\) 上的真实三次角色。本文逐一处理
\[
                         \theta=\chi_2\chi_J,\qquad
                         \theta=\chi_2\chi_J^{-1}.
\]
两个角色均非平凡，允许把每个角色换为其逆；全部导子和局部平凡性不变。令 \(f=f_\theta^{(3p)'}\) 为真实去 \(3p\) 的环类导子，保留二处因子。下表中的“平”指完整局部角色平凡，所有均匀子权仍按实际角色处理。

对于每个固定 \(\varepsilon>0\)，全部充分大的原 \(p\) 均有：

| 该真实 \(\theta\) 的局部条件 | 任意原有理分母下的必要导子下界 | 已知 \(J\in\mathbf Z\) 时的必要导子下界 |
| --- | --- | --- |
| \(\theta_3=1\)，\(\theta_2,\theta_p\) 任意 | \(f>p^{3/4-\varepsilon}\) | \(f>p^{1-\varepsilon}\) |
| \(\theta_2=1\)，\(\theta_3\ne1\) 任意深度，\(\theta_p\) 任意 | \(f>p^{3/4-\varepsilon}\) | \(f>p^{1-\varepsilon}\) |
| \(\theta_p\ne1\)，\(\theta_2,\theta_3\) 任意 | \(f>p^{1/3-\varepsilon}\) | \(f>p^{1-\varepsilon}\) |

因此，只要二、三处至少一处平凡，整个原有理支在四分之三窗中排空；当两处都非平凡但 \(\theta_p\ne1\) 时，三分之一次窗仍排空。若整数已由其它原输入证明，以上三行的窗口都扩大到任意固定幂余量的近线性范围。每行直接排原首异常素数，不只是排一个更深层或第二枚素数。

原 \(K=k_2=M\) 的关系可写成
\[
 J=1728-3v^2=27UV,\qquad
 U=8+v/3,\quad V=8-v/3,\quad U+V=16.
\]
Cardano 角色为 \(\chi_2=[U/V]\)、\(\chi_J=[UV]\)；故两真实比较域正是 \(M(\sqrt[3]U)\)、\(M(\sqrt[3]V)\)，只差取逆和顺序。表格必须分别对这两个真实数的导子使用，不以任意可选的三次扩张代替。若 \(3\nmid v_p(J)\)，且处于原输入的相应势好分支，则恰一侧有非平凡 \(p\)-局部角色，第三行适用于那一侧。

本文不覆盖 \(\theta_2\ne1,\theta_3\ne1,\theta_p=1\) 的全部输入，也不限制超出表格窗口的导子。没有从一个局部角色可换名字而推出中央值非零；剩余局部型需要另外的真实周期输入。原旋转域 \(H_R\) 可以与 \(H_2,H_J\) 独立。

## 2. 三条证明使用的同一个原几何源

实际六级图源只匹配两个低阶 \(S_3\) 标记，保留原 \(p\)-Cartan 标记；在 \(M\) 上，指定点由真实 \(\theta\) 的三次扩张定义。两种主系列奇偶都在该原源有物理线。二处的老形式空间必须真实保留：三个二同源的 Tate 参数分别为 \(T,-T,T^4\)，第一频率是标准二型的单位，不能把全部高频都写成单纯的 \(a_n(g)\)。

- 三处平时，使用 \(B_{3,\infty}\) 的实际原环面周期与固定整轴 Plancherel。
- 三处野而二处平时，使用 Hamilton–Hurwitz 的 \(B_{2,\infty}\)，在三处选择实际标准型的 \(\theta_3\) 线。深度只到 \(c\le2\)，真实最优格将环类导子换成 \(3^{c-1}f\le3f\)；这不改变幂窗口。
- \(p\) 处非平时，使用 \(B_{p,\infty}\) 的实际三次 \(D_p\) 型与净 Brandt 列。在原六级源的高频必须保留
\[
 C_n(g)=b_nS_{hn}a_n(g)
       +\mathbf1_{4\mid n}\,b'_n a_{n/4}(g).
\]
有限处选取 \(r>R/2\) 的净列时 \(n/4<r\)，该额外项真正被杀；无穷处按频率递增处理时它已在前行消去。两种消去均在同一个原源进行。

前三分之四窗在同一个原分母剩余域使用 R2071 的支撑平方下界，先迫 \(J\) 整；真实多份秩零谱的短整算子再给亚二次高度，与原 CM 平方下界相矛盾。第三行先得到
\[
 \log\operatorname{den}J\ll
        \frac{p^2\log p}{Rk},\qquad k\gg R/\log R,
\]
在 \(R=p^{1/3+\varepsilon/4}\) 时为 \(o(p^{4/3})\)，随后依次使用 R2063 的完整有理高度及 R2061 的原两周期下界。不是把“分母小”直接视作“分母为一”。

三处野分支的原三次域尖挠由真实 \(54\) 倍算子处理：二部分仍保留原 \(-1\) 惯性；三部分在至多 \(24\) 的好约化域中，逐次三乘的形式群赋值 \(1/24\to1/8\to3/8\to9/8\) 给 \(27\) 倍。没有把原三次域的全部挠当成六倍。

## 3. 冻结来源与审查

以下三稿均已全文根审，物理二处老形式、同一分母素数、真实三处深度与挠界接口逐项核对；完整正文列于后文，不仅链接摘要。

| 内容 | 冻结提交 | 冻结 blob |
| --- | --- | --- |
| [三处平的两低阶比较](../notes/2026-12-07-first-prime-bounds-for-both-low-division-comparisons.md) | 45de1dd7593af593ed7fed927005bb03c4879fca | 7a5fee9f1f839937ef5c71ae36f9bbe26b96191e |
| [Hurwitz 三处野周期](../notes/2026-12-07-the-hurwitz-toric-period-for-ramified-low-division-comparisons.md) | cbbd5ac2c767becdb385d211453e5962b29d8ea2 | cdad62b6c47de4816a4845c8319a7cbdb8f999ed |
| [原 \(p\) 处非平比较](../notes/2026-12-07-the-original-low-division-comparison-when-its-local-character-ramifies-at-p.md) | 76b97dc4aa284191b3d10c8cc95d7f7db6041697 | f5ff5747d6e58c7aeb3a509271167055a9823dcf |

依赖：[R2070](R2070-nearly-linear-original-cubic-conductor-window-and-full-rational-height.md)、[R2071](R2071-all-prime-integrality-and-exclusion-in-the-eisenstein-cubic-conductor-window.md)、[R2067](R2067-clean-ring-class-labels-and-the-two-original-wild-cubic-conductor-windows.md)、[R2072](R2072-an-absolute-exceptional-prime-bound-on-the-brau-jones-level-six-family.md)、[R2063](R2063-two-independent-original-periods-and-arbitrary-rational-height.md)、[R2061](R2061-mixed-period-lower-bounds-and-exclusion-of-the-fixed-cubic-matching-field.md)。ELMV、Waldspurger 与 Nekovář 的适用对象及主来源在各完整证明中说明。

---

## A. 三处平的完整证明

### Uniform first-prime exclusions for the two comparisons between the original two- and three-division fields

Let $E/\mathbf Q$ be non-CM, $J=j(E)$ and let $p$ be an exceptional prime. Assume its nonsplit-Cartan sign and the sign of $E[2]$ both cut out $M=\mathbf Q(\sqrt{-3})$. Over $M$ let $\chi_2$ be the three-cycle character of $E[2]$ and $\chi_J$ the three-cycle character of the partition of the four projective $E[3]$ lines; the latter field is $H_J=M(\sqrt[3]J)$. Trivial characters are allowed as inputs. For either sign, put $\theta=\chi_2\chi_J^{\pm1}$, taking one orientation once globally. Assume $\theta\ne1$, let $H/M$ be its cyclic cubic field, and write $f$ for its prime-to-$3p$ ring-class conductor. Anticyclotomicity follows from the two actual $S_3$ actions, so $H/\mathbf Q$ is $S_3$. Suppose $\theta$ is trivial on $G_{M_3}$.

For each fixed $\epsilon>0$ and all sufficiently large $p$, such an original point satisfies
$$
        f>p^{3/4-\epsilon},\qquad
        J\in\mathbf Z\ \Longrightarrow\ f>p^{1-\epsilon}.
$$
The bound is uniform in the original rotation cubic $H_R$ and in the conductor of each of the two separate small characters. In particular it applies when the three cubic characters of $H_R,H_2,H_J$ are linearly independent over $\mathbf F_3$. If the small characters have trivial quotient, the entire Brau–Jones branch has already been excluded. [Equal small fields](../notes/2026-12-07-an-absolute-exceptional-prime-bound-on-the-brau-jones-level-six-curve.md).

## The arithmetic point on the low-level diagonal

Choose the identification of the two copies of $S_3$ so that the prescribed $\theta$ is their quotient on $G_M$. Either choice of orientation is realized by conjugating one labeling by a reflection. Put $N=6p$. On the curve of the equal-small-field proof use the group
$$
 G=\{s_2(g_2)=s_3(g_3),\quad
       g_p\in N(C),\quad\varepsilon(g_p)=\operatorname{sgn}s_2(g_2)\}.
$$
Here $s_3$ is the three-partition quotient. Write $G^0=G\cap\{\det(g_3)=1\}$. Fix the component corresponding to the given embedding of $M$. Its model over $M$ is $X_G\times_{\mathbf Q} M$: $G^0$ is a subgroup of index two distinguished solely by the Weil determinant at $3$. In particular all $p$ directions in $C$ are allowed. Over $H$ the two rotations match, and the original marking gives $x\in X_G(H)$. Let $u$ act by a three-cycle at $2$ only. It normalizes $G^0$ and defines a deck transformation over $M$; a reflection over $\mathbf Q$ conjugates it to its inverse. For a generator $\sigma$ of $\operatorname{Gal}(H/M)$, orient $u$ so $\sigma x=ux$. This equality follows from the actual two small rotation characters and the fact that $G_M$ preserves the $p$ orientation. The cusp width is $6p$ by the same elementary unipotent test as in the equal-field proof. The $j$ degree and genus are $O(p^2)$.

## A genuine old vector at two in the toric forms

Apply the **toric-functional** calculations of [R2057](../results/R2057-integrality-windows-for-the-original-cubic-conductor-and-relative-exclusion.md), [R2070](../notes/2026-12-07-the-second-moment-of-the-toric-gram-matrix-and-the-two-thirds-cubic-conductor-window.md) §§VII–VIII and [R2071](../results/R2071-all-prime-integrality-and-exclusion-in-the-eisenstein-cubic-conductor-window.md) §I to this $\theta$. They take an anticyclotomic cubic character of $M$, with the actual conductor $f$ and local unit character $\theta_p|_C$, on the definite quaternion algebra of discriminant $3$. No reference to $H_R$ or to the origin of $\theta$ enters their ideal-class sums. In particular there is no condition that $\theta$ be trivial at $2$; a nontrivial conductor there moves the toric test vertex while the representation remains spherical. A nonzero column at $\alpha^2\ne1$ gives a weight-two newform $g$ of level $9p^2$, with trivial nebentype, genuine three-partition cuspidal standard type at $3$, principal type $V_\alpha$ at $p$, and $L(g_M,\theta,1)\ne0$. Nekovář's Theorem A′ as checked in R2057 gives finite nontrivial $C_3$-component in $A_g(H)$. CM by $M$ is impossible because of the distinct individually Frobenius-fixed inertial characters at the inert $p$. These assertions persist for the whole rational Hecke orbit by the interpretation in $A_g(H)$. [Nekovář](https://webusers.imj-prg.fr/~jan.nekovar/pu/level.pdf#page=4).

We need the **old** two-level vector on $X_G$. At $2$ the representation of $g$ is unramified and generic, so the full mod-two invariants are the permutation representation on $\mathbf P^1(\mathbf F_2)$, the direct sum of the trivial and standard representations. This follows directly from the unramified induction model, or from the three order-two quotient maps. For the latter label the two étale kernels at a fixed full cusp by $e_1,e_2$ and the multiplicative one by $e_0$. Relative to the source parameter $q_N$, the two étale Tate quotients have opposite first terms and the multiplicative quotient starts at index $4$. Indeed their target Tate parameters are $q_E^{1/2},-q_E^{1/2}$ and $q_E^2$. Taking the $3p$-th roots in the underlying level-$3p$ chart gives opposite first terms after choosing compatible target frames, since $3p$ is odd. Equivalently the translation by $N/2$ is the nontrivial $U_2$ element, fixes $e_0$ and swaps $e_1,e_2$, and acts on the primitive frequency by $-1$. The first coefficient of the split-newvector $g(z/N)$ is $1$ at the normalized reference cusp. Consequently the relative first-coefficient functional here is $(0,1,-1)$ up to a common nonzero factor. The three translated forms are the actual degeneracy maps with the prime-to-two structures transported through the isogeny. Their local tensor factors outside $2$ are the same, as also follows by taking the three translates at $2$ only on the full arithmetic level. The coefficients of the first terms for both three-cycle eigenvectors in the old standard space are therefore $\pm(\zeta_3-\zeta_3^2)$ in that normalization. They are units at every $q>p+1$. Projecting to the standard summand uses the integral permutation model and denominator at most $3$, and removes only a vector whose primitive coefficient vanishes. At the archimedean place its norm compared with the reference form is polynomially bounded: these sums use three translates of equal norm, and the original $g(z/N)$ has the uniform polynomial Petersson bound from R2062 §IV. This exhibits the required vector even if a level-two newform is congruent to an oldform at another prime.

Use these eigenvectors $v_2^\pm$ and the eigenvectors $v_3^\pm$ of the true standard representation at $3$. In the actual rational $G$ line the reflection-invariant combination is
$$
   (v_2^+v_3^-+\alpha(-1)v_2^-v_3^+)\,w_{\alpha,1}.
$$
The oriented curve has both summands individually. At the fixed primitive $3$-frequency one summand vanishes and the other is a unit at $q>p+1$. The endomorphism $1-u$ multiplies this surviving summand by $1-\zeta_3^{\pm1}$. This works for both parities of $\alpha$ and for the same original cusp and chosen $H$; the physical $p$-vector is always $C$-invariant. Its finite coordinates are $\alpha(x^2-d)^{-1}$ up to the common frame comparison. The **toric** character $\theta_p|_C$ in the nonvanishing argument is allowed to be nontrivial.

## Integrality on the three-quarters window

Let $q$ be a pole of $J$. Then $q>p+1$, the valuation of the denominator is divisible by $p$, and the two-torsion inertia at $q$ is trivial: the Tate transvection, if nontrivial, would be an odd permutation, whereas $M/\mathbf Q$ is unramified there. Thus the valuation is even. In the range $f<p$ the field $H$ is also unramified there. The relation defining $\theta$ forces $H_J/M$ unramified there and hence divisibility by $3$. All projective marks are available over an unramified extension and $v_q(q_E^{1/N})\ge1$.

Let $c$ be the cusp with the same reduction. For every good system of the preceding section, every corresponding translated quotient map defined over $M$ sends $(1-u)(x-c)$ to torsion. In fact, choose a rational $u$-invariant cuspidal divisor of positive degree such as $j^*(\infty)$. Modulo cusp torsion and after clearing this degree, the indicated class is the nontrivial $\operatorname{Gal}(H/M)$-part of an $H$-rational point. Use relative rank zero and Manin–Drinfeld. At the indicated $q$ its good-reduction formal image is zero, because it is torsion in an unramified formal kernel. The newvector comparisons at $3,p$ are precisely those of R2071; the old two-term comparison and the $1-u$ factor were verified above. Higher terms in the integral divided by its cusp parameter have positive valuation. Thus, in the same residue field of characteristic $q$, every good $\alpha$ kills the Mellin coefficient of
$$
       F(v)=\sum_{x^2=d+v}\zeta_p^{a x}
       \quad(v\in\mathbf F_p^\times),\qquad d\ {\rm nonsquare},\quad a\ne0 .
$$
Both $d$ and $a$ are fixed throughout the comparison. R2071 §I bounds the number of zero toric columns, including both parities after summation. Allowing the two omitted low characters gives
$$ s=|\operatorname{supp}\widehat F|\ll p^{o(1)}(1+f^2/p). $$
The proof for bounded $f$, including $f=1$ when $\theta_p$ is nontrivial, is the direct Gram estimate in R2057: reverse axes carry orthogonal characters, or their matched diagonal phases have a nonreal cubic factor on a positive proportion of classes. For either parity the remaining bounded off-diagonal Gram mass tends to zero. When $f=1$, the cubic unit stabilizers are automatically compensated by the idele character on the global $\zeta_3$. For the physical two affine frames of R2071 §IV, $F(-d)=1$. Their entrywise matrix product is the identity of size $(p-2+(\frac{-1}p))/4$. Its rank is at most $s^2$ in the same characteristic. This contradicts the displayed bound for $f\le p^{3/4-\epsilon}$. Hence $J$ is integral in that range.

## The integral height obstruction up to the near-linear conductor

For $f\le p^{1-\epsilon}$, R2070 §VIII gives $k\gg_\epsilon p^{\epsilon/4}/\log p$ different relatively rank-zero eigensystems of one principal type of large exact order (take $R=p^{\epsilon/4}$ there). Their whole rational orbits give as many systems at each conjugate type. At the fixed archimedean cusp the leading Mellin sum is the one of R2070 §IV with $\kappa=1$ and a nonzero additive frequency. Its mean square over the exact order $D\asymp p$ gives a conjugate $\alpha$ with $|S_\alpha|\gg\sqrt p$ at that very cusp. Each good system there has a differential whose selected first term is nonzero after $1-u$, of size at least $p^{-O(1)}$, while its norm is $p^{O(1)}$.

On this $X_G$ use the source-Jacobian correspondence of [R2062 §§V–VII](../results/R2062-an-absolute-prime-bound-for-the-original-mixed-six-division-plane.md). At a fixed type there are $O(p)$ systems after twisting to level $36p$. All old systems, including those outside the selected rank-zero orbits, are counted when excluding the bad eigenvalues. Taking the rational trace from the real character field of the $p$-inertia projector times good Hecke correspondences supplies an integral $T$ supported on the good orbits, nonzero on at least one at the visible type, with $\log(2+\|T\|)\ll(p/k)\log p$. The image of $T$ on the nontrivial part of $A(H)$ for $A=\operatorname{Jac}(X_G)$ is torsion by the actual relative vanishing. More explicitly $T(x-ux)$ is torsion because it has zero $H/M$-norm. The point $T(c-uc)$ is cuspidal torsion. Both points are defined over $H\mathbf Q(\zeta_N)$. Its local ramification at $3$ is unchanged from that of $\mathbf Q(\zeta_N)$ since $\theta_3=1$. The proof of the sixfold cusp-field torsion bound in R2062 §I therefore also applies to the good image there. Equivalently one may use its same local proof over an unramified extension of the completion. In particular $6T(1-u)(x-c)=0$.

The endomorphism $1-u$ on the geometric source has norm at most $2$, and the source Jacobian has shortest period $\gg N^{-6}$. For a sufficiently small cusp parameter the integral period $6T(1-u)\int_c^x$ must vanish. A good differential on which $T^*$ is nonzero contradicts this for $0<|q_N|<\exp(-C(p/k)\log p)$, by the polynomial first-term and tail estimates above. Thus
$$
     \log^+|J|\ll_\epsilon p^2\log(2p)/k
           \ll_\epsilon p^{2-\epsilon/4}(\log(2p))^2 .
$$
For integral $J$ compare the true lower bound $1+h(J)\gg p^2$ of [R2061](../results/R2061-mixed-period-lower-bounds-and-exclusion-of-the-fixed-cubic-matching-field.md). Together with the finite-place argument this proves both assertions.

The Kummer description makes the two conductors directly testable at the original point. For $J=1728-3v^2$, $v\in\mathbf Q$, write $U=8+v/3$ and $V=8-v/3$, so $J=27UV$. Cardano gives $[\chi_2]=[U/V]$ up to inversion, and $[\chi_J]=[UV]$. The two relative fields are exactly $M(\sqrt[3]{U})$ and $M(\sqrt[3]{V})$, unordered, since these two products give the classes of $U^2,V^2$ up to inversion. This assertion uses neither a condition on $\Gamma$ nor integrality of $v$. Each side separately is subject to the bound whenever its own character is trivial at $3$. Conductors and local characters of the opposite side need not agree.


---

## B. 三处野而二处平的完整证明

### A ramified-at-three toric calculation for the low-division comparisons

Use the notation and the low-level diagonal $X_G$ of [the two original low-division comparisons](../notes/2026-12-07-first-prime-bounds-for-both-low-division-comparisons.md). The original $K=k(E[2])=M=\mathbf Q(\sqrt{-3})$, and the nontrivial $\theta=\chi_2\chi_J^{\pm1}$ is the specified comparison with field $H/M$. In this note the dyadic character $\theta|_{G_{M_2}}$ is trivial, whereas $\theta_3$ on integral units factors through
$$
   (\mathcal O_{M,3}/3)^\times/\mathbf F_3^\times\simeq C_3
$$
and is nontrivial there. The prime-to-$3p$ conductor is $f$. The local $p$-character is allowed to be nontrivial. For every fixed $\epsilon>0$, every sufficiently large exceptional $p$ in this range satisfies
$$
         f>p^{3/4-\epsilon},\qquad
         J\in\mathbf Z\ \Longrightarrow\ f>p^{1-\epsilon}.
$$
This includes a fixed relative field such as $H=M(\sqrt[3]5)$. Its cubic subfield has discriminant $-27\cdot25$ (the pure cubic integral basis at $3$ for $5\not\equiv\pm1\bmod9$), giving conductor $(15)$ over $M$ by the conductor formula for quadratic induction. At $2$, $5$ is a rational local cube. Its $f=5$ for $p>5$. The other small cubic field, the bare cubic field and the high rotation need no independent conductor bound.

## The primitive local vectors

Take the quaternion algebra $B=(-1,-1)_{\mathbf Q}$, ramified at $2,\infty$, with Hurwitz maximal order $\mathcal O$. Embed $\zeta_3=(-1+i+j+k)/2$. This is an optimal embedding of $\mathcal O_M$. The order has class number one and $\mathcal O^\times/\{\pm1\}$ has order twelve. Use the maximal level at $2$ in the division algebra: its two possible unramified character extensions on $B_2^\times$ have trivial restriction to $M_2^\times$ (the norm valuation there is even), exactly as required by the specified $\theta_2$. After JL this is a Steinberg unramified twist with actual full-two-level standard type.

At $3$ use the finite standard representation $V_3$ through the partition quotient. Multiplication by $\zeta_3$ on $\mathcal O_M/3$ is a nontrivial unipotent, giving a three-cycle. The fixed torus units thus have their two possible nontrivial angular characters in $V_3$, each once. Choose the unit vector of the character dual to the torus-integral convention. This treats the complete unit group since $\theta_3$ kills $1+3\mathcal O_{M,3}$. On $\sqrt{-3}$ the character is $1$ because conjugation negates this element, fixes its character value on rational $-1$, and inverts $\theta$. In the finite class sum one retains the full idele including this uniformizer, represented by a global $\sqrt{-3}$ and the resulting units elsewhere; it is not being discarded from the torus integral.

At the inert $p$ use each principal series $V_\alpha,\ \alpha^2\ne1$, and its unique Cartan line $w_\upsilon$ of the required test unit character $\upsilon=\theta_p|_C$ (or its dual consistently). The physical original Cartan line on $X_G$ remains trivial. At primes of $f$ choose a vertex with multiplier order $\mathbf Z_\ell+\ell^{v_\ell f}\mathcal O_{M,\ell}$; the automorphic representation is spherical there. The resulting global multiplier order is $\mathcal O_f$. The class-number-one expansion of the full torus-period Riesz vector in $V_3\otimes V_\alpha$ has the form
$$
  W_f^\alpha=\sum_i c_i w_{i,3}\otimes\pi_\alpha(g_i)w_\upsilon ,
  \qquad |c_i|=1,\quad \|w_{i,3}\|=1 .
$$
The index runs over actual $\mathrm{Pic}(\mathcal O_f)$ representatives and the twelve left units, before stabilizer normalization. Indeed decompose $by=v_b k_b$ up to central ideles in the one right ideal class, with $k_b$ integral; $g_i$ is the $p$ component of the resulting frame, and $w_{i,3}$ is its $3$-component acting on the specified unit vector. Integration over torus units at $3,p$ is exactly the projection to their two indicated character lines. Thus $c_i,w_{i,3},g_i$ can be fixed independently of $\alpha$ for either parity. When $f=1$ the oriented stabilizer $\mu_3$ acts trivially on the tensor after its matching class weight because $\theta$ is trivial on the global principal unit. The resulting stack factor is bounded absolutely.

The oriented axes are integral conjugates of $f\sqrt{-3}$ of reduced norm $3f^2$. Equal oriented axes identify their class and differ only by the unit stabilizer: the frame comparator centralizes $M$ and lies in $M^\times$, whence equality in $\mathrm{Pic}(\mathcal O_f)$ by the multiplier order. **Opposite axes cannot occur.** Choose class ideles away from $2$ and $y_2=1$. All relevant frames at $2$ are division-order units up to central scaling. Conjugation by such units acts trivially on the commutative residue field $\mathcal O_2/\mathfrak P=\mathbf F_4$, whereas reversal of an $M$ embedding exchanges the two distinct residues of $\zeta_3,\zeta_3^2$. This compares embeddings in characteristic zero first. Reducing $f\sqrt{-3}$ itself modulo $2$ would fail to distinguish the directions.

## A count of zero columns and multiplicity in one exact type

These facts allow use of the integral-axis argument on the fixed ternary lattice $\mathcal O^0$ of the Hurwitz order. We give the details of the transfer from [R2070 §§VII–VIII](../notes/2026-12-07-the-second-moment-of-the-toric-gram-matrix-and-the-two-thirds-cubic-conductor-window.md). To get a single column use $r=s=1$. For amplification use distinct primes $r,s$ in $[R/2,R]$ inert in $M$ and prime to $6pf$. Each actual $T_r$ at a spherical inert vertex consists of the $r+1$ descendants of conductor $fr$. Locally the torus acts transitively on the $r+1$ neighbors, with stabilizer the order of conductor $r$ in $\mathcal O_{M,r}^\times$. Therefore the same class-integral calculation gives exactly the $\mathrm{Pic}(\mathcal O_{fr})$ column up to a common nonzero scalar, with $\theta$ extended by pullback. Stabilizers at $f=1$ give the same bounded class-number unit factor throughout. The extra Hilbert-space coordinate at $3$ is transported by the same frames, so it continues to contribute unit vectors.

Write $X_i$ and $X_j$ for trace-zero integral axes of norms $3f^2r^2$ and $3f^2s^2$, respectively. Their reductions can agree up to normalized sign only if $p^2\mid\operatorname{Nrd}(sX_i\mp rX_j)$. Equivalently $p^2\mid 6f^2rs\mp\operatorname{Trd}(X_i\overline{X_j})$, since $rs$ is invertible modulo $p^2$. If $12f^2R^2<p^2$, the absolute bound $|\operatorname{Trd}(X_i\overline{X_j})|\le6f^2rs$ forces actual parallel axes. For $r\ne s$ the optimal multiplier orders have different conductors, so this is impossible. For $r=s$ the true diagonal has a positive mass $\asymp h_{fr}$ with unit-length vectors at $3$, and there are no reverse-axis pairs. All statements apply also to the unamplified column.

For fixed pair of columns work in $\mathrm{PGL}_2(\mathbf F_p)$ with the $\upsilon$-projector $e$ of the test Cartan. The element whose contraction gives the off-diagonal Gram entry is $eXe$, with
$$
 X=\sum_{i,j}^* \overline{c_i}c_j
           \langle w_{i,3},w_{j,3}\rangle [g_i^{-1}g_j] .
$$
The star removes parallel axes. The new inner product has absolute value at most one and is independent of $\alpha$. A double coset in this sum has size $\gg p^2$ because distinct nonsplit Cartans have bounded intersection. The normalized trace pairing of its two axes is fixed modulo $p$ up to sign. Put $T_0=f^2rs$. For the number $m_v$ of such pairs at a residue $v$ we have
$$
              \sum_v m_v^2 \ll p^{o(1)}(T_0+T_0^2/p).
$$
Indeed, for fixed integral inner product $t$ with $|t|\le6T_0$, the ELMV–Pall binary representation bound in the fixed positive definite integral ternary norm lattice gives at most $p^{o(1)}\max\{u:u^2\mid\gcd(3f^2r^2,3f^2s^2,t)\}$ independent pairs. Each axis occurs with bounded marked multiplicity as proved above. If $g^2$ is the largest square dividing the gcd of the two norms, the fixed-residue count is bounded by $p^{o(1)}\sum_{u\mid g}u N_{u,v}$ with $N_{u,v}\ll1+T_0/(pu^2)$ and $\sum_v N_{u,v}\ll1+T_0/u^2$. Cauchy–Schwarz over divisors gives the asserted second moment since $g^2\le3T_0$. A fixed scaling of the integral lattice at $2$ changes these bounds by an absolute factor. [ELMV, Proposition 3.4](https://ems.press/content/serial-article-files/44237#page=22).

Haar averaging on each double coset now bounds $\|eXe\|_2^2$ by $p^{-2}\sum_v O(m_v^2)$. Finite-group Plancherel, $\dim V_\alpha=p+1$, and the class-number estimates $h_{fr}h_{fs}=T_0p^{o(1)}$ give the same normalized Gram variance as R2070:
$$
      \ll p^{o(1)}(p^{-1}+f^2R^2/p^2).
$$
For the unamplified column, summing over all $\alpha$ with both parities and allowing the two omitted low types, this bounds the number of bad types by $p^{o(1)}(1+f^2/p)$. For amplification take $R=p^{\epsilon/4}$ if $f\le p^{1-\epsilon}$ (one may reduce $\epsilon$ when $f$ is bounded). The number of eligible inert primes is $k_0\gg_\epsilon R/\log p$; primes dividing $f$ remove $O(\log p)$ terms. On an exact-order family $D\asymp p$ there are $\varphi(D)=p^{1-o(1)}$ characters. Summing the variance over the $k_0^2$ entries leaves mean squared Hilbert–Schmidt error $o(k_0)$ from the positive diagonal. Thus one type has Gram rank $\gg k_0$, and the Hecke translates give that many different eigensystems in the support of its true $\theta$-period. In particular the number is not obtained from the dimension of one local representation.

These are now true newforms at level $18p^2$ with nonzero $L(g_M,\theta,1)$; the definite toric period, JL and Waldspurger give the assertion for each system supporting the functional. Nekovář A′ applies exactly as in R2057 since a nontrivial inert principal type excludes CM by $M$; it gives relative Mordell–Weil rank zero over this very $H$. At $2$ use the actual Steinberg finite standard type on the physical $X_G$. Its two rotation eigenvectors each have nonzero primitive Whittaker pairing, with the same unit normalization at $q>p+1$. At $3$ the physical character continues to select just one small summand. The local toric test vector at $3$ need not equal this physical vector.

## Applying both estimates on the original point

At an actual pole $q>p+1>f$, $H/M$ is unramified there. The proof on $X_G$ again gives $6p\mid v_q(\operatorname{den}J)$, because the two-torsion sign is $M$ and the ratio of the two small characters is unramified. The same nontrivial deck projection of $x-c$ is torsion on each good quotient. The resulting multiplicative Fourier transform of the physical $F(v)=\sum_{x^2=d+v}\zeta_p^{ax}$ is supported on at most $p^{o(1)}(1+f^2/p)$ characters in one residue field. The two affine matrices in R2071 §IV then give support at least $\sqrt{p-3}/2$, proving integrality below $p^{3/4-\epsilon}$.

On the archimedean side the large orbit contains a physical $|S_\alpha|\gg\sqrt p$ at the same cusp; the source Hecke correspondence and first term from the low-comparison proof apply to the $k\gg_\epsilon p^{\epsilon/4}/\log p$ good systems. Only the cusp-field torsion exponent now needs an adjustment. In $H\mathbf Q(\zeta_{6p})$ the absolute local ramification at $3$ divides six, and its extension over $\mathbf Q_3(\zeta_{6p})$ divides three. Inertia thus retains an element acting as scalar $-1$ on the good part's prime-to-three Tate module: cube the element of the original cusp field when necessary. After the same tame quartic good-reduction extension as in R2062 §I the absolute ramification is at most $24$. The $-1$ descent action implies that an $H\mathbf Q(\zeta_{6p})$-rational three-primary torsion point reduces to zero (apply prime-to-three Tate modules to identify the special-fiber endomorphism $[-1]$). In the resulting formal group three applications of $[3]$ send normalized depth $1/24$ to at least $1/8,3/8,9/8$ successively, beyond the torsion-free logarithm threshold $1/2$. The prime-to-three part is killed by two; hence $54$ kills the required cusp-field torsion, uniformly in $f$. The source period and visible first term now yield $\log^+|J|\ll_\epsilon p^{2-\epsilon/4}(\log(2p))^2$. The integral lower bound $h(J)+1\gg p^2$ gives the second assertion and completes the first.

This proof applies separately to the two original side classes $[8\pm v/3]$ for $J=1728-3v^2$. The last section treats the deeper character at $3$.

## All nontrivial local cubic characters at three

The same two inequalities hold if the dyadic character is trivial and the restriction at $3$ is **any** nontrivial local cubic character of the original comparison. Let $3^c$ be its exact ring-class conductor there. Write $s=\sqrt{-3}$, $U_j=\mathbf Z_3^\times(1+3^j\mathcal O_{M,3})$ for $j\ge1$, and $U_0=\mathcal O_{M,3}^\times$. Anticyclotomicity and rational scalars imply that a character unramified at this ramified quadratic place is trivial, so the case under consideration has $c\ge1$. In fact $c\le2$: all of $1+9\mathcal O_{M,3}$ consists of cubes, since the logarithm there has normalized valuation at least two and division by three still lies in the exponential domain $v_3>1/2$.

At the split quaternion place $3$, move the true test vertex to the rank-two $\mathbf Z_3$-lattice with basis $(1,3^{c-1}s)$. Its order is $\mathbf Z_3+3^{c-1}\mathcal O_{M,3}$ and its stabilizer in $M_3^\times$ modulo rational scalars is $U_{c-1}/\mathbf Z_3^\times$. In that basis the matrix of a local order unit $a+b3^{c-1}s$ is
$$
     \begin{pmatrix}a&-3^{2c-1}b\\ b&a\end{pmatrix}.
$$
Its projective image modulo three is the three-element lower unipotent, and the kernel on $U_{c-1}$ is $U_c$. The original character descends to a nontrivial character of precisely this quotient. The true finite cuspidal standard type at $3$ has both nontrivial eigenlines, so take the indicated line at this vertex. The local torus integral is the corresponding unit projection; the compactly induced matrix coefficient has support in the conjugate of $\mathbf Q_3^\times\mathrm{GL}_2(\mathbf Z_3)$, cutting out the stated vertex stabilizer. The global ideal-class expansion still accounts for the torus uniformizer and every exterior class.

With $F=3^{c-1}f$ the true optimal axes are now integral conjugates of $F\sqrt{-3}$, and after the Hecke step of $Fr\sqrt{-3}$. Their orders, oriented stabilizers and class multiplicities in the proof above are obtained by replacing $f$ by $F$. The extra local vector at the translated vertex has unit norm and remains independent of the principal series at $p$. In particular the no-reversal argument at the Hamilton division place $2$ still applies without a change. Since $F\le3f$, the estimates on the number of zero columns and on the number of distinct good Hecke systems hold in the same power windows (absorb the fixed factor using an arbitrarily small part of the original $\epsilon$). The physical group, level $18p^2$ of the newforms, and the two small angular factors on the source were never changed by the choice of test vertex. The torsion estimate uses $[H:M]=3$ and therefore is unaffected by the conductor exponent at $3$.

Combining this argument with the companion proof using the division algebra of discriminant $3$, the two conductor bounds apply to either of the original nontrivial comparisons whenever **at least one of its local characters at $2$ and $3$ is trivial**. Both local characters can be nontrivial for a general rational cubic class, which remains outside this conclusion.


---

## C. 原异常素数处非平的完整证明

### Original low-division comparisons with nontrivial local character at the exceptional prime

Let $E/\mathbf Q$ be non-CM. Write $J=j(E)$, let $p>37$ be an original exceptional prime, and suppose the nonsplit-Cartan sign and the sign of $E[2]$ both have field $M=\mathbf Q(\sqrt{-3})$. Fix either genuine comparison $\theta=\chi_2\chi_J^{\pm1}$ over $M$. Here $\chi_2$ is the rotation on the two-division field and $\chi_J$ is the rotation on the three-partition field $M(\sqrt[3]J)$. Let $H/M$ be the field of $\theta$, and $f$ its ring-class conductor away from $3p$. Subscripts on $\theta$ denote its local components.

For each fixed $\epsilon>0$ and all sufficiently large $p$, the hypothesis $\theta_p\ne1$ implies
$$
 f>p^{1/3-\epsilon},\qquad
 J\in\mathbf Z\ \Longrightarrow\ f>p^{1-\epsilon}.
 \tag{1}
$$
There is no extra restriction at $2$ or $3$, on the denominator of $J$, or on the original $p$-rotation cubic. The [low-division comparison](../notes/2026-12-07-first-prime-bounds-for-both-low-division-comparisons.md) already gives the stronger all-denominators exponent $3/4$ when $\theta_3=1$. The [Hurwitz period](../notes/2026-12-07-the-hurwitz-toric-period-for-ramified-low-division-comparisons.md) gives a stronger bound in its own dyadically trivial range. The additional case treated below includes simultaneous ramification at $2,3,p$ with unbounded separate conductors for $\chi_2$ and $\chi_J$.

## The point, the toric functional and the genuine two-old differential

Use the actual level-$6p$ small-comparison curve $X_G$ of the first cited proof. On the oriented arithmetic component over $M$, its group identifies the two small three-cycles and allows the entire nonsplit Cartan at $p$. The chosen point $x$ is defined over $H$. A generator $\sigma$ of $\mathrm{Gal}(H/M)$ satisfies $\sigma x=ux$ with $u$ the genuine deck action by a three-cycle at $2$ only. The cyclic cubic extension is cut out by this particular $\theta$ and $H/\mathbf Q$ has group $S_3$. The cusp width is $6p$. For $D=j^*(\infty)$, $Z=[\deg(D)x-D]$ satisfies $(1-u^i)Z=(1-\sigma^i)Z$ for $i=1,2$.

Suppose henceforth $\theta_3\ne1$. Apply the quaternionic toric functional in [R2067 §§1, 3](../results/R2067-clean-ring-class-labels-and-the-two-original-wild-cubic-conductor-windows.md) to this specified $\theta$. Its construction depends on its local characters and the ring-class data, so we give the full identifications. The algebra is ramified at $p,\infty$. At the inert $p$, $\theta_p$ is trivial on the rational uniformizer and has exact cubic character $\beta$ on $\mathbf F_{p^2}^\times/\mathbf F_p^\times$. The division-algebra representation induced from $\beta$ on the even-valuation subgroup has a test line of precisely the required character. Its split JL finite type is the rational-valued cuspidal $W_\beta$ of $\mathrm{PGL}_2(\mathbf F_p)$. At $3$, let $3^c$ be the true local ring conductor. A nontrivial anticyclotomic cubic cannot be unramified here, as conjugation fixes unramified characters and inverts $\theta$. Also $1+9\mathcal O_{M,3}\subset(M_3^\times)^3$ by the $3$-adic logarithm. Thus $c=1$ or $2$. The lattice $\mathbf Z_3+3^{c-1}\mathcal O_{M,3}$ realizes the last quotient of unit groups as the full order-three unipotent on its reduction modulo three. In the compactly induced depth-zero cuspidal type at $3$ use the corresponding eigenline of the actual partition standard representation. Its matrix coefficient on the supporting vertex pairs with $\theta_3$ on its stabilizer and vanishes on torus elements moving that vertex. At all primes of $f$, including $2$ when its character is nontrivial, choose the vertex with the stated multiplier order. The automorphic representation at $2$ is spherical. The resulting Riesz vector $w$ is the full $\theta$-weighted sum on the marked classes of $\mathcal O_a$ for $a=3^{c-1}f$. When $a=1$ its unit multiplicities agree because $\theta$ is trivial on the principal idèle $\zeta_3$.

Under $aR^2\le p^{1-\delta}$, the integral endomorphism count of R2067 §1 yields $k\gg R/\log R$ distinct inert primes $R/2<r<3R/4$ and primitive coordinates $\delta_r$ such that, for $n\le R$ prime to $3p$,
$$
 \langle\delta_r,T_n w\rangle=0\ (n\ne r),\qquad
 \langle\delta_r,T_r w\rangle\ \text{is a unit at every }q>p+1.
 \tag{2}
$$
This comparison counts all degree-$n$ subgroups, including at $2$ when $2\mid a$. Its Smith-factor estimate already allows $n$ to share a prime factor with $a$. The actual $T_n$ at $2$ is spherical. Each system $g$ in the support of $w$ has $L(g_M,\theta,1)\ne0$ by the toric period formula. Nekovář's Theorem A′ gives finite nontrivial cubic part in $A_g(H)$ with precisely this $H$. For $M$-CM systems the two induced weight-two CM factors give the same conclusion by the treatment in R2067 §3. The source mark is used here to select $(1-u^i)Z$, while the toric test itself used $\beta$ at $p$. The physical $p$-line is $W_\beta^C$, of dimension one. Its negative reflection sign is allowed by the $M$-orientation. On the rational source the opposite pairs of $2$- and $3$-eigenvectors are exchanged with that sign. On the oriented source the two combinations of $1-u$ and $1-u^2$ select either summand. Every required cusp map can be obtained from the ordinary arithmetic full level by isogeny correspondences and then restricted over $M$. [Cai–Shu–Tian §2](https://msp.org/ant/2014/8-10/ant-v8-n10-p05-p.pdf#page=16). [Nekovář A′ and §0.12](https://webusers.imj-prg.fr/~jan.nekovar/pu/level.pdf#page=4).

Here the actual $2$-mark changes the **higher** physical coefficients. Fix the primitive $3$-frequency $n\equiv2\bmod3$, including all the chosen $r$. Use the spherical $g$ and the three actual degree-two degeneracy maps. Two étale kernels have opposite first Tate parameters, interchanged by the full-level translation acting at $2$ only. The multiplicative kernel starts at exponent $4$ in the width-$6p$ parameter. Write a three-cycle eigenvector with coordinates $1,\zeta_3,\zeta_3^2$, up to permutation and a common cube root. The two étale contributions to frequency $n$ differ by $(-1)^n$. For $n<p$ in the chosen $3$-class, the resulting coefficient has the form
$$
 C_n(g)=b_n S_{hn}\,a_n(g)
       +\mathbf 1_{4\mid n}\,b'_n a_{n/4}(g).
 \tag{3}
$$
Here $h\in\mathbf F_p^\times$ is fixed at a given cusp. $S_{hn}$ is the same cyclotomic integer of R2067 §3(2), produced by the split reference line, the nonsplit $C$-projector and the specified additive frequency. The first factor $b_n$ contains the unit $\zeta_3+(-1)^n\zeta_3^2$, up to inversion and root of unity, along with the fixed three-mark normalization. It is a unit at $q>p+1$ and it and its inverse have polynomial archimedean bounds. The other coefficient $b'_n$ is independent of $g$, integral at those $q$, and polynomially bounded. Indeed the transported $3,p$ frames on the multiplicative-kernel quotient act on the same finite local types for every $g$; on that branch the starting parameter is a root of unity times the fourth power of the source parameter. The fixed width change in the differential supplies only an absolute rational factor with denominators in $\{2,3\}$. Equivalently one applies the two-old sum to the scalar series after the finite-group comparison of R2067. The two étale branches are related by the single local unipotent at $2$, so their other local vectors coincide. On the other $3$-class and at multiples of $3$ the selected physical coefficients vanish. Higher coefficients at $q$ stay integral by the good full-level cusp expansion principle and finite projections with denominators supported on $6p(p^2-1)$. In particular (3) requires no division by $S_{hn}$.

## The two integrations

For any denominator prime $q$ in either range of (1), $q>p+1>f$. The same Tate marking as on the low-comparison curve gives $6p\mid v_q(\operatorname{den}J)$. Indeed the unramified two-division sign forces its transvection to be trivial, the local comparison is unramified, and the bare cubic is therefore unramified as well. Put $s_q=v_q(\operatorname{den}J)/(6p)\ge1$. The projections of $(1-u^i)(x-c_0)$ at a nearby cusp $c_0$ are torsion on the good systems by the identity for $Z$ and Manin–Drinfeld. Their abelian logarithms vanish.

Apply (3) to the scalar Brandt combination whose coefficients are $\langle\delta_r,T_n w\rangle$ at $(n,3p)=1$ and zero at multiples of $3,p$. The projected series is integral at every such $q$ by the scalar-to-full-level argument of R2067. For $n\le R$ with $4\mid n$ the extra term in (3) vanishes exactly by (2), since $n/4<r$. Hence $r$ is its only visible coefficient up to $R$ and is $S_{hr}$ times a $q$-unit. Integrating and using $v_q(l)\le(l-R)s_q$ at $l>R$ gives $v_q(S_{hr})\ge (R-r)s_q$. All $S_{hr}$ are distinct embedded labels of the single nonzero integer $S_1\in\mathbf Z[\zeta_p]$, of absolute norm at most $\exp(Cp\log p)$. At each fixed $q$ the physical scaling $h$ is common to all $r$. Summing over the embeddings with their residue degrees gives
$$
          \log\operatorname{den}J\ll p^2\log p/(Rk).
 \tag{4}
$$

For the complex calculation take the same rational Hecke support and the first-term proof of R2067 §§2–3. We specify how the changes to the source enter. Its central-character projector is the integral character sum of $W_\beta$, whose character values are integers. At the fixed tame level $6$, the $H^1$ multiplicity argument for the finitely generated $\Gamma(6)$ again bounds the number of eigensystem embeddings by $O(p)$; it includes the old systems at $2$. In $H\mathbf Q(\zeta_{6p})$, the absolute local ramification at $3$ divides six. The original tame scalar $-1$ of the local WD representation remains after a possible cubic extension by taking its cube. The special-fiber action after a further extension giving good reduction is still $[-1]$, by the prime-to-three Tate module. Hence $2$ kills prime-to-three torsion and all three-primary torsion reduces to zero. The absolute ramification after good reduction is at most $24$; the formal group law $[3]$ increases minimum depth from $1/24$ successively to at least $1/8,3/8,9/8$. The last is greater than $1/2$. Thus $54$ kills the torsion in the good images. This bound applies to the two deck differences and does not require the trivial cubic part of $A_g(H)$ to be finite.

When $L=\log^+|J|\gg p^2$, the source short-correspondence and period estimates of R2062/R2067 leave only $O(\log p)$ good embeddings undetected. On the remaining Galois-stable set consider the usual real Hecke rows $(a_n(g))_g$ in increasing visible $n$. At least $k-O(\log p)$ rows increase the rank by (2). R2067's integral Gram bound gives each new row distance at least $\exp(-CR\log p)$ from its predecessors. At most $O(p^{\delta'}\log p)$ of the distinct $S_{hn}$ have modulus below $\exp(-p^{1-\delta'})$. Choose $\delta'>0$ with $p^{\delta'}\log p=o(k)$. For one of the remaining rank-increasing rows select a length-one combination annihilating every preceding usual Hecke row. At multiples of four, $n/4<n$ has the same residue modulo three as $n$. The extra term in (3) and every earlier extra term consequently vanish. The leading physical coefficient retains the lower bound $\exp(-p^{1-\delta'}-CR\log p)p^{-O(1)}$, and the normalized analytic tail is at most $\exp(CR)p^{O(1)}$. Since $R\log p=o(p)$, this contradicts the exact zero integral at $|q_{6p}|\le\exp(-c p)$. All norms of the added two-old maps are polynomially bounded and each cusp reference has the same three-degeneracy calculation.

For arbitrary denominators take $R=\lfloor p^{1/3+\epsilon/4}\rfloor$ in $f\le p^{1/3-\epsilon}$. Equation (4) gives $\log\operatorname{den}J=o(p^{4/3})$. The true three-period bound of R2063 gives $h(J)\gg p^{4/3}$, so $h(J)\sim L$, and the two-period bound of R2061 gives $p\sqrt{1+L}\ll1+h(J)+\log p$. It follows that $L\gg p^2$ and the contradiction applies. If $J$ is integral, $L\gg p^2$ holds directly; take $R=\lfloor p^{\epsilon/4}\rfloor$ in $f\le p^{1-\epsilon}$. In each case $aR^2\le p^{1-\delta}$ for some $\delta>0$, as required in (2).

In terms of the original rational point $J=1728-3v^2$, the two fields are $M(\sqrt[3]{U})$ and $M(\sqrt[3]{V})$ with $U=8+v/3$ and $V=8-v/3$. Since $p$ is inert and the sides are rational, their $p$-components are nontrivial exactly when their valuations are nonzero modulo three. The identity $U+V=16$, the absence of a pole at $p$, and $J=27UV$ show that if $3\nmid v_pJ$, exactly one side has this property. Formula (1) applies to that particular side, with arbitrary actual dyadic and triadic types. No conclusion for a side with $\theta_2,\theta_3$ nontrivial and $\theta_p=1$ is inferred from the test on $B_{p,\infty}$.
