# R3231 — A uniform linear-depth barrier for bounded-support presentations of the genuine ordinary orbit quotient

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-a-uniform-linear-depth-barrier-for-bounded-support-presentations-of-the-genuine-ordinary-orbit-quotient.md)。以下保留全部证明正文。

# A uniform linear-depth barrier for bounded-support presentations of the genuine ordinary orbit quotient

Fix the old split ray, the original curve $A=E_{225}$, its reference $C=E_{25}$, and the [genuine ordinary orbit quotient](../notes/2026-12-13-global-descent-of-the-classical-orbit-quotients-and-the-exact-local-index-of-the-genuine-eisenstein-reference-lattice.md). For $G_b=C_{p^{b-1}}$ let $q_b$ be this quotient. A presentation over the integer ring of any extension of the marked $p$-adic coefficient field means
$$
             P=Dq_b,\qquad \operatorname{aug}D\ \text{a unit}.
$$
Support counts the group elements with nonzero coefficient; the two supports are counted separately. For each fixed $r$ there are constants $C_r,p_r$, independent of $b$, such that
$$
 p>p_r,\quad |\operatorname{supp}P|+|\operatorname{supp}D|\le r
                      \quad\Longrightarrow\quad b\le C_r p.            \tag{1}
$$
No compatibility of presentations or bound on their coefficients is needed. In particular the minimum total support tends to infinity along all strong split primes and depths with $p\to\infty$ and $b/p\to\infty$. For each fixed sufficiently large study prime it also tends to infinity as $b\to\infty$. Thus the [globally integral compatible presentations](../notes/2026-12-13-compatible-global-integral-presentations-of-the-original-orbit-quotients-with-a-quarter-exponent-at-every-depth.md) with small individual archimedean coefficients necessarily use an unbounded number of group elements.

## Integral elimination of positions and coefficients

Choose $m=2r+1$. For a fixed shape consisting of $u$ numerator and $v\ge1$ denominator positions, $u+v\le r$, the $m$ rational functions
$$
 \left(\frac{\sum_{k=1}^u A_k X_k^i}{\sum_{l=1}^v B_l Z_l^i}\right)^2,
                     \qquad 1\le i\le m,
$$
belong to a rational function field over $\mathbf Q$ in at most $2r$ independent indeterminates. They satisfy a nonzero integral polynomial relation. For $u=0$ we can use the first coordinate polynomial. Take the product of one relation for each of the finitely many shapes, obtaining $F_r\in\mathbf Z[Y_1,\ldots,Y_m]\setminus\{0\}$. After clearing denominators the identities are polynomial identities in the coefficients and positions. They hold under substitution in any commutative ring where the displayed denominators are invertible.

Let $\Psi_i$ be the group-ring endomorphism induced by $g\mapsto g^i$. In the actual group ring a presentation with at most $r$ positions therefore gives the exact identity
$$
                  F_r((\Psi_i q_b)^2:1\le i\le m)=0.                 \tag{2}
$$
Indeed substitute actual coefficients for the $A,B$ and the marked group elements for $X,Z$. Every $\Psi_iD$ has unit augmentation and is invertible. Over a valuation ring this follows from the regular-representation determinant: modulo the maximal ideal a group ring of a finite $p$-group in characteristic $p$ has nilpotent augmentation ideal. An extension of coefficients does not change (2), which already lies in the original marked group ring. This also treats shared positions between the two rows.

For the true Iwasawa quotient $Q_p(T)$ put
$$
 \mathcal F_{p,r}(T)=
       F_r\big(Q_p((1+T)^i-1)^2:1\le i\le m\big),\qquad
 \omega_{b-1}(T)=(1+T)^{p^{b-1}}-1 .
$$
The original $q_b$ is the image of $Q_p$ modulo $\omega_{b-1}$ in the native marking, by the [orbit-lattice identity](../notes/2026-12-13-the-whole-original-ordinary-derivative-in-the-integral-orbit-lattice-of-a-second-fixed-classical-weight-one-form.md). More explicitly, both rational-index Mellin rows have the same group-like width factor on the diagonal, so it cancels; the [two-variable reference factorization](../notes/2026-12-13-the-unit-eisenstein-factor-removes-the-entire-opposite-weight-and-gives-the-same-valuation-for-every-primitive-cm-point-logarithm.md) identifies the diagonal quotient with the one-sided $Q_p(T)$. If a reciprocity convention inverts the cyclic generator, first apply that inversion to the presentation, which preserves its support and its augmentation. Thus (2) gives the exact integral divisibility
$$
                        \omega_{b-1}\mid\mathcal F_{p,r}.              \tag{3}
$$
The [independence at distinct linear weights](../notes/2026-12-13-distinct-polynomial-weights-of-the-original-hermite-quotient-and-the-genuine-ordinary-point-function-satisfy-no-algebraic-recurrence.md) shows that this last series is nonzero, also for the squares, by evaluating at $T=(1+p)^s-1$. It cannot be divisible by $\omega_{b-1}$ for unbounded $b$. For example, divide the series by its coefficient content over the unramified integer ring. Since the quotient by $\omega_{b-1}$ has no $p$-torsion, the same divisibility persists. Its reduction then vanishes to order at least $p^{b-1}$ because $\omega_{b-1}(T)\equiv T^{p^{b-1}}\bmod p$. This proves the fixed-prime assertion and gives the intrinsic sharper condition $p^{b-1}\le\lambda(\mathcal F_{p,r})$.

## One fixed auxiliary place gives nonzero global tests

Write $w_N=u_{A,N}/u_{C,N}$ for the two fixed physical Hermite rows in their common degree-$360$ chart. For one fixed nonzero algebraic $a$ the [exact positive-weight square comparison](../notes/2026-12-13-one-fixed-signed-hermite-sequence-approximates-the-genuine-inverse-heegner-point-quotient-at-arbitrarily-many-primes.md) gives, for positive $(p-1)\mid N$,
$$
                     Q_p((1+p)^N-1)^2=a^2w_N^2.                       \tag{4}
$$
We use the exact equation at positive weights prior to taking the signed square root. The reference is nonzero there. All terms on the right belong to one fixed number field $J'$.

Fix once and for all a sufficiently large auxiliary split prime $\ell$ on the same old ray. The function
$$
         s\longmapsto F_r\big(Q_\ell((1+\ell)^{is}-1)^2:
                                              1\le i\le m\big)
$$
is a nonzero restricted analytic function on $\mathbf Z_\ell$. Its nonvanishing as a function follows from the same algebraic independence. The exponential parametrization takes the closed disk into $\ell\mathcal O$, so the composition with the bounded Iwasawa series is restricted analytic on the full closed disk. Strassmann's theorem gives only finitely many zeros there. In particular, for every sufficiently large positive integer $N$ divisible by $\ell-1$ the algebraic number
$$
                W_N=F_r(a^2w_{iN}^2:1\le i\le m)                     \tag{5}
$$
is defined and nonzero by (4) at $\ell$. A single fixed prime gives this assertion for every large integer in the progression. The exceptional set does not depend on the varying study prime.

## Heights of the physical derivatives

The fixed chart gives an absolute logarithmic height bound
$$
                       h(w_j)\ll 1+j\log(j+1)                         \tag{6}
$$
whenever the two samples are defined. We give the details of a denominator estimate to make the uniformity in $j$ clear. A fixed physical section has local analytic expression $\sigma(z)^d R(z)$, with $\sigma$ the normalized reduced sigma of the fixed CM chart, $R$ an algebraic elliptic function and $d$ fixed. Scalar and fixed algebraic changes of scale cost $O(1+j)$ in height. Choose an algebraic parameter $t$ at the origin with $t=z+O(z^2)$ in the invariant parameter and let $\partial=d/dz$. After shrinking an affine neighborhood $U$ of the origin, $t^dR$ is regular. Introduce the two regular analytic germs
$$
    S=\sigma/t,\qquad H=\partial\log(\sigma/t),\qquad \partial S=HS .
$$
The derivative $\partial H$ is an algebraic elliptic function regular on $U$ after shrinking again: the derivative of the logarithmic derivative of reduced sigma is $-\wp$ plus a fixed algebraic constant in the CM chart, and the principal parts cancel against $\partial^2\log t$. At the equianharmonic lattice the weight-two reduced-sigma correction vanishes by its sixth-root symmetry. The initial values of $S,H$ are algebraic by the normalization of sigma and the algebraic parameter. Thus $\partial$ preserves the finitely generated algebra $\mathcal O(U)[H,S]$ interpreted as formal germs over a fixed number field; this follows equivalently by adjoining formal variables with the two indicated derivative rules. It contains $S^d t^dR$.

Take finite algebra generators and scale them to make their evaluations at the origin integral. Clearing the finitely many coefficients of their derivatives and of the original section then gives a fixed integer $c\ge1$ for which $c\partial$ preserves the resulting integral polynomial algebra and $cS^dt^dR$ belongs to it. Hence $c^{j+1}u_{D,j}$ is algebraic integral for every $j$. At any of the finitely many archimedean embeddings, the same differential equations with the conjugate algebraic data define holomorphic germs on a fixed neighborhood: equivalently use the complex uniformization for that embedding and the first-order equations for $H,S$. Cauchy's estimate gives $|u_{D,j}|\le j!C^{j+1}$ after taking the maximum over these embeddings. Together these bounds imply $h(u_{D,j})=O(1+j\log(j+1))$. The height inequality for a quotient proves (6). Since $F_r,m$ and $a$ are fixed, (5) satisfies
$$
                    h(W_N)\ll_r 1+N\log(N+1).                        \tag{7}
$$

## Testing the depth

At the varying prime take $N=(\ell-1)(p-1)$. For every sufficiently large $p$ the global $W_N$ from (5) is nonzero. Applying (4) at $p$ identifies it exactly with $\mathcal F_{p,r}((1+p)^N-1)$. If a presentation of the stated size exists at layer $b$, (3) implies
$$
  v_p(W_N)\ge v_p((1+p)^{Np^{b-1}}-1)= b+v_p(N),
$$
where $v_p(p)=1$. The product formula for the nonzero element of the fixed field $J'$ yields $v_p(W_N)\log p\le[J':\mathbf Q]h(W_N)$. Now $N=O_\ell(p)$ and (7) gives (1).

This argument forces additional group elements in every integral numerator-denominator presentation, even when its coefficients range over an arbitrarily large extension. It uses actual fixed global positive-weight values to obtain a moving-prime bound. The original central first derivative may still vanish in a quotient with arbitrarily large support.
