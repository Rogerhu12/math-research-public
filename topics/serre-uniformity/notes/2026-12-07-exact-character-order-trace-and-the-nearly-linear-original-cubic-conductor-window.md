# Exact-order averaging reaches a nearly linear cubic conductor on the original point

Let $E/\mathbf Q$ be non-CM and $p>37$ an actual exceptional nonsplit-normalizer prime. Put $J=j(E)$, $N=p-1$, $M=\mathbf Q(\sqrt{-3})$. **There is a set of rational primes of density one such that, for every $\epsilon>0$ and all its sufficiently large members, the following implication holds for every original Cartan quadratic field and every denominator**:
$$
 J\notin\mathbf Q^{\times3},\qquad J\in\mathbf Q_3^{\times3},
 \qquad f\le p^{1-\epsilon}
 \quad\Longrightarrow\quad J\in\mathbf Z.                        \tag{1}
$$
Here $f$ is the exact prime-to-$3p$ conductor of the cubic character of $M(\sqrt[3]J)/M$, explicitly $\prod_{r\ne3,p,\,3\nmid v_r(J)}r$. No bound on the powers in $J$, its height, the Cartan discriminant, or the two-division discriminant is assumed.

There is a second implication on the actual diagonal cubic graph. Suppose $K=M$ and the relative character $\theta$ of the original rotation cubic and the cubic partition is nontrivial, $\theta_3=1$. Let $f$ now be its conductor away from $3p$, not the conductor of $M(\sqrt[3]J)$. On the same density-one set $f\le p^{1-\epsilon}$ forces $J$ integral. For $p\equiv5\pmod{12}$ it excludes the exceptional point. For $p\equiv11\pmod{12}$ it excludes the point whenever the selected odd sign (5) in [the relative six-neighbor argument](2026-12-07-the-original-relative-cubic-twist-at-small-prime-to-p-conductor.md) is positive. These implications include arbitrary denominators before integrality is proved.

## A deterministic statement

Write $h=|\mathrm{Pic}(\mathbf Z+f\mathcal O_M)|$. For (1), take an even-character order $D>3$ dividing $N$ (every character of that order must be even); for the second implication, take an odd-character order $D>2$ dividing $N$ (every character of that order must be odd). Assume
$$
  12f^2<p^2,\qquad 300h\,2^{\omega(D)}<D,\qquad
  p>2^L(2L\sqrt p+2L+1),\quad L=(N/D)2^{\omega(D)}.           \tag{2}
$$
Then the respective original point is integral. In the second case, the further exclusions under its stated sign follow whenever the residual radical outside $2,3,p$ is at most $p^{1-\epsilon}$. No prime factor of prescribed size in $p-1$ is required by (2).

We retain the complete local and arithmetic constructions in [the all-Cartan-field proof](2026-12-07-integrality-for-small-original-cubic-conductor-over-every-cartan-field.md) and [the original relative-field proof](2026-12-07-the-original-relative-cubic-twist-at-small-prime-to-p-conductor.md). In the first case the original $Y$-point is $(x_E,\sqrt[3]J)$ over $H=M(\sqrt[3]J)$, independent of $K$, on the fiber product of the two rational nonsplit normalizer curves of levels $p$ and $3$. The physical $p$-angle is trivial. In the second, the physical cubic-twisted point over its prescribed $S_3$ field $H$ uses the order-three $p$ angle $\kappa$ paired with the first frequency at three. In both cases the required Mordell–Weil space is the nontrivial $C_3$-component over the same $H$. Both local types of $M_p$ in (1) have been paid; at a split $p$, an unramified nontrivial Frobenius value belongs to the global ideal-class weights. No local character is replaced by its inertia restriction in the global period.

## An exact-order toric trace at the same conductor

Use the classes of the positive quaternion algebra of discriminant $3$, with the full finite $p$-mark and the faithful $Z=C_4$ mark at three, as in the cited proofs. Write $m=6h$. For each $\alpha$ of order $D$ the column whose nonzero projection supplies a Waldspurger constituent is a sum of $m$ terms $c_i\pi_\alpha(g_i)w_\upsilon$ with $|c_i|=1$. The factors $c_i$ are the cubic ideal-class and fourth-root $3$-level characters. The local unit character $\upsilon^3=1$ and all the embedding frames $g_i$ can be fixed independently of $\alpha$. We average the squared norm of that very column, with the same true class representatives, over all $\varphi(D)$ characters of exact order $D$.

Terms carried by the same unordered axis contribute at least $h/4$ in total, for every $\alpha$ in the average. Indeed two axes with the same mod-$p$ Cartan are identical up to orientation by $12f^2<p^2$. The same orientation determines its class uniquely, with projective stabilizer $\mathcal O_f^\times/\{\pm1\}$. For $f>1$ this stabilizer is trivial. If $\upsilon\ne1$, reversing an axis changes the local character to its distinct inverse, hence its two unit vectors are orthogonal. For $f=1$, necessarily $\upsilon\ne1$ as $\theta$ is nontrivial and everywhere unramified would imply globally trivial; the three oriented stabilizer terms add with the same phase since $\upsilon(\zeta_3)=1$. If $\upsilon=1$, the nontrivial $\theta$ is an actual cubic character of $\mathrm{Pic}(\mathcal O_f)$. Either no opposite class occurs, or it is uniquely $b^*=b_0/b$ for a fixed $b_0$. In the latter case at least $2h/3$ classes satisfy $\theta(b)^2\ne\theta(b_0)$. These provide at least $4h$ oriented terms and thus at least $2h$ distinct unordered axes (at most two of those terms per axis). A single term has squared norm one; a pair has relative phase a nontrivial cube root times a fourth root, whose sum with one has squared magnitude at least $2-\sqrt3$. The normalizer sign is $\alpha(-1)$, fixed on the selected order. This gives the asserted absolute lower bound even after all remaining same-axis sums are included.

For two different axes, use the homogeneous norm $Q$ of $M_p\bmod p$ and write $R_i(X)=Q(g_i^{-1}X)/\det(g_i^{-1})$. In every common nonzero coordinate of the two vectors their $\alpha$ factor is $\alpha(R_i(X)/R_j(X))$ up to a common inversion. All other local angular and ideal-class factors have absolute value at most one and are independent of $\alpha$. The length of each torus orbit used to normalize the vectors is $p+1$ for the inert case and $p-1$ for the split case; in the latter, the two fixed endpoints have coefficient zero. Different axes give a nonconstant rational function $R_i/R_j$ of degree at most two, allowing a shared root in the split case. On the common nonzero coordinates any value has at most two preimages.

If $v\in\mathbf F_p^\times$ and $e$ is the order of its image in the cyclic quotient of order $D$, elementary Ramanujan orthogonality gives
$$
  \frac1{\varphi(D)}\sum_{\operatorname{ord}\alpha=D}\alpha(v)
       =\frac{\mu(e)}{\varphi(e)}.
$$
In fact reduction from $(\mathbf Z/D)^\times$ to $(\mathbf Z/e)^\times$ is surjective, with equal fibers, and the sum of all primitive $e$-th roots is $\mu(e)$. Consequently the sum over all $v$ of the absolute values of these averages is $(p-1)2^{\omega(D)}/D$: in the quotient there are $\varphi(e)$ elements of each order $e\mid D$. The averaged inner product for an ordered pair of different axes is therefore bounded in absolute value by $2\,2^{\omega(D)}/D$, including all its scalar angular factors. This estimate is in characteristic zero; it averages the actual Fourier column and introduces no auxiliary character field or denominator prime.

There are fewer than $36h^2$ ordered pairs. Hence the orbit-average squared norm is at least
$$
            h/4-72h^2\,2^{\omega(D)}/D>0
$$
by (2). In particular one exact-order $\alpha$ has a genuine form $g$ of level $9p^2$ with $L(g_M,\theta,1)\ne0$. It belongs to the prescribed $p$ principal type and the level-three finite cuspidal standard type. Nekovář's Theorem A′ gives the required relative rank zero; when $g$ is CM by $M$ use the actual direct sum of the two weight-two induced twists and Theorem B(a), exactly as in the all-Cartan-field proof. No Galois covariance of the column weights is being assumed in this averaging.

## Opposing exact order at a hypothetical pole

Use again the one physical cusp at any pole $q$. The real prime-to-level structures, normalized differentials and the true degree-three field of the point give, in its residue field,
$$
 S_\alpha=\sum_v\alpha(v)^{-1}F(v),\qquad
 F(v)=\sum_{x^2=d+v}\kappa([x+\tau_0])^{-1}\zeta^x,
 \qquad \tau_0^2=d,
$$
with common nonsquare $d$, primitive $p$-th root $\zeta$, and $\kappa=1$ in (1). In the relative problem $\kappa$ has order three. The existence of the rank-zero system at one exact-order $\alpha$ forces zero physically on the entire character order in the following precise sense. If $S_{\alpha'}\ne0$ at any $\alpha'$ of order $D$, then *every* quotient of that finite type has nonzero Hecke projection of the original deck difference. Its multiplicity over the $S_3$ field is a rational Hecke-field space. Galois conjugation of the finite principal inertia type carries the whole packet to the packet of $\alpha$, preserving this nonzero multiplicity; the rational standard representation and the curve are fixed. This includes all $g$ of the latter type, contradicting the one just found. Only physical rank components, not the finite-field values at unrelated embeddings, are transported.

To show such an $S_{\alpha'}$ must exist, use [the exact-order filter, (6)–(7)](2026-12-07-many-genuine-relative-rank-components-for-an-arbitrary-diagonal-cubic-twist.md). In detail, average $F$ under the subgroup of order $N/D$ and multiply by one translation difference for each distinct prime dividing $D$, lifting a translation of precisely that prime order in the quotient. Exactly the order $D$ survives in finite character coordinates; all the $L$ translates of $F$ in the expansion are at different multipliers $a$. Prescribe $d+v$ a nonzero square and every other $d+av$ a nonsquare. In the character expansion of these $L$ requirements each product of distinct linear polynomials is squarefree; the admissible count is at least $p/2^L-L\sqrt p-2L-1>0$ by (2). Exactly $F(v)=z+z^{-1}$ survives at that $v$, with $z$ retaining its primitive $p$-part, so it is nonzero in the one residue field ($z^4\ne1$). Thus the physical pole is impossible.

Finally all but a density-zero set of primes have $\omega(p-1)\le1.1\log\log p$. A proof from the first two moments of prime factors $\le X^{1/12}$ and Bombieri–Vinogradov in arithmetic progressions is given in the cited exact-order filter proof. Conditional on this deterministic bound take $D=N/2$ in (1), $D=N$ in the relative problem: the first choice has even and the second odd characters. Then $L\le2(\log p)^{1.1\log2}=o(\log p)$, so the last inequality of (2) holds. The other two follow from $f\le p^{1-\epsilon}$ and $h\ll f\log\log(3f)$. In the relative problem its true residual radical outside $2,3,p$ is at most $f$ and now the original denominator is square, so the already-calculated six-neighbor signs apply without any height or original numerator bound. That last sign implication uses $K=M$ only in the relative problem. The integrality statement (1) holds for every original Cartan field.