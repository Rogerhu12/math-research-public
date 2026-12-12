# R2366 — Small arithmetic representatives for every virtual radical and a quadratic height cost for replacing them by points

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-small-arithmetic-representatives-for-every-virtual-radical-and-a-quadratic-height-cost-for-replacing-them-by-points.md)。以下保留全部证明正文。

# Small arithmetic representatives for every virtual radical and a quadratic height cost for replacing them by points

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$ and let $N$ be a product of powers of sufficiently large distinct good split study primes. Choose one prime $\pi$ of $K$ over each, let $\mathfrak n$ be the resulting one-sided ideal of norm $N$, and put $L=K(E[\mathfrak n])$, $d=[L:K]$. Choose a generator $T$ of $E[\mathfrak n]$, of exact integer order $N$. Use the absolute logarithmic Weil height $h$ and the Néron–Tate height $\widehat h$ for the degree-one divisor $[O]$.

**Theorem.** There is a constant depending only on the fixed elliptic curve such that **every** everywhere virtual class in $L^\times/L^{\times N}$ has an algebraic integer representative $a$ with
$$
               h(a)\ \ll_E\ N\sqrt d\log(2N),\qquad d\le N.             \tag{1}
$$
This includes the true finite Selmer radicals and does not require an integral lifting of their classes. The representative is in the original scalar field; principalization of its divided ideal is unnecessary.

Let $f_{N,T}$ be the function of divisor $N[T]-N[O]$ with leading coefficient one in $-x/y$ at $O$. There is a uniform comparison
$$
          \left|\,h(f_{N,T}(Q))/N-\widehat h(Q)\,\right|\le C_E          \tag{2}
$$
for all $Q\ne O,T$ over all number fields. Thus every fixed old point yields an explicit representative of height $O_{E,Q}(N)$ at all primes and all mixtures at once. Its ordinary $N$-th root ideal has bounded normalized finite divisor height.

For the usual finite group take primes also split in the fixed Heegner field $F=\mathbf Q(\sqrt{-71})$ or $\mathbf Q(\sqrt{-239})$. For $y\in\operatorname{Sel}_N(E/\mathbf Q)$ write $e$ for the order of its Weil–Châtelet image. Its contraction with $T$ has a representative $a_y$ as in (1). If $e>1$, take any point $Q\in E(F^{\rm ab})$ representing the restriction of $y$ modulo $N$. Such points exist by [R2267](../notes/2026-12-12-every-usual-class-has-a-cyclic-splitting-field-of-its-period-and-an-exact-weil-chatelet-kernel.md), applied componentwise. In $LF^{\rm ab}$, with a common choice of Weil pairing sign, write $f_{N,T}(Q)=a_y b^N$. There is a constant $\beta>0$ depending only on $E,F$ such that
$$
             h(b)\ \ge\ {\beta\over2}(1-e^{-1})N^2
                             -O_E(\sqrt d\log(2N)+1).                  \tag{3}
$$
This applies to every representative point and every choice of $N$th root. In particular an arithmetic representative of size (1) exists just as much for a new class as for an old one, while the direct Weil-function value on any abelian point realizing a new class has height of order at least $N^3$. Formula (3) measures the genuine power correction between the two constructions. The Néron–Tate lower bound on the Heegner side is already used for several prescribed fields and prime components in [R2251](../notes/2026-12-12-one-actual-orbit-at-several-study-primes-and-the-height-carried-by-genuinely-mixed-characters.md) and [R2254](../notes/2026-12-12-a-conductor-weighted-height-bound-for-actual-original-marks-at-every-tame-inertia-group.md). The upper bound for all arithmetic representatives and its uniform comparison with the normalized Weil function are the inputs here.

## Small units in the scalar fields

Let $\mathfrak f$ be a fixed conductor for the CM Hecke character of $E$. Outside finitely many primes the full scalar group over $K$ on $E[\mathfrak n]$ is $(\mathcal O_K/\mathfrak n)^\times$: at each separate good prime, inertia fills its entire connected factor and is trivial in the others. The extension is inside the ray field $K(\mathfrak f\mathfrak n)$ by CM reciprocity. Its index there is bounded only in terms of $\mathfrak f$, by the ray class degree formula and class number one. The discriminant–conductor formula gives
$$
               [L:\mathbf Q]^{-1}\log |D_L|\ll_E\log(2N).              \tag{4}
$$
Indeed each relative conductor divides $\mathfrak f\mathfrak n$, and the fixed base discriminant only adds a constant.

We use $d-1$ genuine units $\epsilon_i\in U_L$ whose logarithm vectors are independent over $\mathbf R$ and satisfy
$$
                \max_{\iota:L\hookrightarrow\mathbf C}
                       |\log|\iota\epsilon_i||\ll_E\log(2N).           \tag{5}
$$
Here are details of the uniformity assertion. Fix one auxiliary ideal $\mathfrak a$ of norm greater than one, prime to $6\mathfrak f$ and to the varying study primes after excluding finitely many. For every nontrivial complex character $\chi$ of $\operatorname{Gal}(L/K)$ use its primitive conductor $\mathfrak c\mid\mathfrak f\mathfrak n$. The finitely many conductors dividing $\mathfrak f$ can be handled by a fixed system of units in the corresponding intersections with $K(\mathfrak f)$. These are among finitely many fields. Otherwise $\mathfrak c$ contains a large study prime, so the six global roots of unity inject modulo $\mathfrak c$.

Evaluate the fixed Robert rational function $\Theta_{E,\mathfrak a}$ at a primitive $\mathfrak c$-division point, take its norm from the ray field to its intersection with $L$, and apply a conjugation difference $\sigma-1$ with $\chi(\sigma)\ne1$. One may take the twelfth-power normalization throughout. These are ordinary units, also at a prime-power conductor by the conjugation difference. Their conjugates span every nontrivial character component over $\mathbf C$. Explicitly the $\chi$-component of the primitive logarithm sum is a nonzero scalar times $L'_{\mathfrak c}(0,\bar\chi)$; the fixed auxiliary ideal introduces the nonzero factor $N\mathfrak a-\chi(\mathfrak a)^{\pm1}$. The primitive derivative is nonzero by the functional equation and nonvanishing at one. Norm to the indicated intersection retains the component since $\chi$ factors there. This is the primitive-conductor logarithm formula for elliptic units; see [Oukhaba and Viguié, §2, Lemma 3.1 and the Robert norm identity in §4](https://doi.org/10.4153/CMB-2011-173-1), [Schmitt, §2, definitions and normed differences](https://www.mathi.uni-heidelberg.de/fg-sga/Preprints/Comparison%20of%20elliptic%20units_vFINAL.pdf), and [Rubin, §§7–8, the rational function and its CM reciprocity](https://swc-math.github.io/aws/1999/99RubinCM.pdf). The primitive conductor avoids the extraneous Euler factors possible at an imprimitive modulus.

Every conjugate in this calculation is a value of the same fixed rational function at a torsion point with annihilator dividing $\mathfrak f\mathfrak n$, up to a root of unity and the finitely many conjugate models. Its divisor is supported on fixed torsion. On the fixed complex elliptic torus, a point of order dividing $C N$ distinct from one of these supports has distance at least $c/N$ from it. A rational function with fixed zeros and poles thus has absolute logarithm $O_E(\log(2N))$ at all the division points used. The norm uses a bounded number of factors since $LK(\mathfrak c)\subset K(\mathfrak f\mathfrak n)$, and a conjugation difference adds at most one more copy of the bound. This proves (5) for the entire spanning set. Dirichlet's theorem identifies its real span with the hyperplane of mean-zero archimedean logarithms. Select $d-1$ independent members. This step needs no bound for the index of the generated unit subgroup.

## Rounding the arithmetic representative

For a virtual class choose $u\in L^\times$ with $(u)=J^N$. By Minkowski's ideal class bound replace $J$ in its ideal class by an integral ideal $J_0$ with $\log NJ_0/[L:\mathbf Q]\ll_E\log(2N)$, using (4). Replace $u$ by the corresponding $N$th power multiple $u_0$, so that $(u_0)=J_0^N$. In particular $u_0$ is integral. Write $v_0=(\log|\iota u_0|)_\iota$ with one embedding from each conjugate pair, and give the $d$ coordinates probability weight $1/d$. Its mean $M=N\log NJ_0/[L:\mathbf Q]$ is nonnegative. Expand
$$
           (v_0-M{\bf1})/N=\sum_{i=1}^{d-1}z_i\log|\epsilon_i|
                              \quad(z_i\in\mathbf R).
$$
Independently round each $z_i$ to one of its two neighboring integers $n_i$, choosing the probabilities so that $\mathbf E n_i=z_i$. The error has variance at most $1/4$. At an embedding each cross term has expectation zero, so (5) gives
$$
 \mathbf E\left\|\sum_i(z_i-n_i)\log|\epsilon_i|\right\|_2^2
                               \ll_E d\log^2(2N).
$$
Some simultaneous choice attains this bound, also giving the corresponding $L^1$ bound by Cauchy–Schwarz. The integer $a=u_0\prod_i\epsilon_i^{-Nn_i}$ has no finite poles. Its archimedean positive logarithm has mean at most $M+O_E(N\sqrt d\log(2N))$, proving (1).

## The uniform height of the normalized function

Use local Néron functions $\lambda_v$ for $[O]$, with global sum $\widehat h$, and the formal parameter $z=-x/y$. Put $b_v=\lim_{P\to O}(\lambda_v(P)+\log|z(P)|_v)$. For all algebraic local points there are constants $C_v$, zero at good integral places outside a fixed finite set, with
$$
 \lambda_v(X)\ge-C_v,\qquad
 \min(\lambda_v(X),\lambda_v(Y))\le\lambda_v(X-Y)+C_v,\qquad
 |b_v|\le C_v.
$$
At good places this follows from the standard local formula $\frac12\log^+|x|_v$ and the formal group ultrametric. At the finitely many bad places make a fixed potential-good base extension and change to a good model; $j=0$ gives potential good reduction. The coordinate normalization changes the Néron function by a fixed constant. At complex places compare $\lambda_v$ with minus the logarithm of distance to the origin in a translation-invariant torus metric, and use the triangle inequality. The constants have bounded normalized global sum, uniformly after any base extension.

The divisor and leading term of $f=f_{N,T}$ give the exact local formula
$$
      \log|f(Q)|_v/N
                =\lambda_v(Q)-\lambda_v(Q-T)+\lambda_v(T)-b_v .
$$
The two sides have the same divisor as Green functions; their constant is fixed by letting $Q\to O$. Since $T$ is torsion, the global sum of $\lambda_v(T)$ is zero and the normalized sum of $|\lambda_v(T)-b_v|$ is bounded by a constant depending only on $E$. Also the global sum of $\min(\lambda_v(Q),\lambda_v(Q-T))$ lies between two fixed constants, by the displayed inequalities and $\widehat h(T)=0$. The sum of the absolute differences $|\lambda_v(Q)-\lambda_v(Q-T)|$ therefore differs from $2\widehat h(Q)$ by a bounded amount, using $\widehat h(Q-T)=\widehat h(Q)$. The product formula expresses $h(f(Q))$ as half the sum of the absolute logarithms, proving (2). In particular, if $(f(Q))=J^N$ in a number field $D$, the sum of the absolute finite exponents of $J$ weighted by $\log N\mathfrak l/[D:\mathbf Q]$ is at most $2h(f(Q))/N$.

## The gap between a small radical and an abelian point representative

Restriction from $\mathbf Q$ to $F$ is injective on the indicated Weil–Châtelet primary groups by the degree-two norm. Moreover $E(F^{\rm ab})[p]=0$ for the study primes in use here. Indeed the large residual CM image over $F$ contains the split Cartan over $FK$ and an element exchanging its two lines. The two separate inertia groups at $p$ fill the Cartan, since $p$ splits in $F$. Commutators with the exchanging element give $\operatorname{diag}(a,a^{-1})$ for all $a\in\mathbf F_p^\times$. Taking $a\ne1$ shows the commutator subgroup has no fixed vector. Thus the Kummer restriction in $H^1(F,E[N])$ to $F^{\rm ab}$ is injective.

For completeness let $Q$ represent the restricted original class in $E(F^{\rm ab})/N$. All its conjugate differences over $F$ belong to $N E(F^{\rm ab})$ by invariance. Choose a finite abelian $D/F$ containing $Q$ and let $S$ be the stabilizer of $Q$ modulo torsion in $\operatorname{Gal}(D/F)$. The finite subgroup generated by its torsion differences has order prime to $N$. Multiplying $Q$ by its exponent $t$ gives a point of $E(D^S)$. Multiply again by an inverse to $t$ modulo $N$ to get a point over $D^S$ with the same class as $Q$ over $F^{\rm ab}$. The restriction in $H^1(D^S,E[N])$ is still injective because $E[N](F^{\rm ab})=0$. Hence the original Weil–Châtelet class actually dies over $D^S$, so $e\mid[D^S:F]$. If $g\notin S$, then $(gQ-Q)/N$ is a nontorsion point of the fixed field $F^{\rm ab}$. Its canonical height is at least $\beta(E,F)>0$ by [Baker and Silverman](https://arxiv.org/abs/math/0312393). By averaging the squared Néron–Tate distances over all $g$, one obtains
$$
        2\widehat h(Q)\ge
           \mathbf E_g\widehat h(gQ-Q)\ge
                              (1-e^{-1})\beta N^2 .
$$
The first inequality also follows by subtracting the height of the mean in the rational point space. This argument extends the comparison used in R2251 to arbitrary abelian representatives.

Take an original finite Selmer class $y$. Contract its restriction to $L$ with $T$ using the Weil pairing. Its Kummer radical is everywhere virtual: at every individual CM prime and precision this follows from [R2152](../notes/2026-12-11-the-entire-artin-matrix-of-a-single-division-slot-and-its-higher-jordan-layers.md), and the Chinese remainder factors for $N$ are invertible in their respective slots. In particular (1) supplies $a_y$. Over $LF^{\rm ab}$ the standard Weil-function Kummer formula applied to $Q$ gives the same radical, up to the common pairing convention. Thus the asserted $b$ exists and
$$
           h(b)\ge h(f_{N,T}(Q))/N-h(a_y)/N.
$$
Formulas (1), (2) and the point height bound prove (3). Replacing $y$ by a lift shifted by either old rational point preserves $e$, so the same estimates apply to every such shift.

Finally combine (2) with [R2362](../notes/2026-12-12-ordinary-capitulation-in-all-abelian-overfields-and-the-mixed-unit-heights-of-one-fixed-point-at-arbitrarily-many-primes.md). On its infinite subsequence the same rational point $P$ gives nontrivial ordinary ideal at arbitrarily many distinct primes, with respective levels chosen there. The mixed $N$th root ideal $J$ of $f_{N,T}(P)$ has uniformly bounded normalized finite divisor height by (2). Its $p$-component has the same order $e_p$ as the specified root ideal: restriction to the separate slot gives the old point radical times a $p$-adic unit modulo $p^{m_p}$. In the product of the separate abelian principalizing fields of R2362 let $J=(b)$ after extension. Then $v=f_{N,T}(P)/b^N$ is an integral unit, to which the proof of the orbit and height estimates there applies unchanged. If the archimedean logarithm of $b$ involves at most $j$ distinct auxiliary prime factors simultaneously, the logarithm of $v$ does as well since $f_{N,T}(P)$ belongs to the scalar base field. For $j\ge1$ this gives
$$
            h(b)\ge {c_K\over8\sqrt2\,j^2}
                       \sqrt{\sum_p(1-e_p^{-1})^2}-O_{E,P}(1).
$$
In particular generators whose auxiliary factors enter only separately have unbounded height along longer lists, even for these ordinary ideals of uniformly bounded normalized divisor height.

The height comparison supplies a quadratic lower bound for the correcting element in a nonzero primary and an upper bound for every arithmetic radical. A construction of correcting elements below that quadratic scale for infinitely many primes would be further arithmetic input.
