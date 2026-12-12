# R2376 — A uniform half-length bound for every rational character block in the ordinary CM division class group

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-a-uniform-half-length-bound-for-every-rational-character-block-in-the-ordinary-cm-division-class-group.md)。以下保留全部证明正文。

# A uniform half-length bound for every rational character block in the ordinary CM division class group

Take $E:y^2=x^3+225$ over $\mathbf Q$, $K=\mathbf Q(\sqrt{-3})$, and $p=\pi\bar\pi$ any sufficiently large split prime. Write $n=p-1$ and $F=K(E[\pi])$, with $\Delta=\operatorname{Gal}(F/K)\simeq\mathbf F_p^\times$ and connected character $\psi$. The proof works for the analogous one-sided cyclic fields of any fixed full-CM curve over a class-number-one imaginary quadratic field, at its large split primes. The group considered throughout is the ordinary ideal class group. For $d\mid n$, $d>1$, set $k_d=\varphi(d)$ and
$$
  L_d(p)=\sum_{\substack{\theta:\Delta\to\mathbf Z_p^\times\\
                         \operatorname{ord}\theta=d}}
       \operatorname{length}_{\mathbf Z_p}
              \big(e_\theta(\mathrm{Cl}(F)\otimes\mathbf Z_p)\big).
$$
There is a constant depending only on the fixed arithmetic data such that, uniformly in $d,p$,
$$
 L_d(p)\le\frac{k_d}{\log p}
  \left(\tfrac12\log p+\log(k_d/d)+\log\log p+
             \sum_{q\mid d,\ q\ {\rm prime}}\frac{\log q}{q-1}+O(1)\right).
                                                                         \tag{1}
$$
In particular $L_d(p)\le(\tfrac12+O(\log\log p/\log p))k_d$, with an absolute error constant once the curve is fixed. At least $(\tfrac12-o(1))k_d$ characters of exact order $d$ have trivial entire ordinary $p$-class component. The proportion having length at least $t\ge1$ is at most $(\tfrac12+o(1))/t$. For $d=2$ the component is zero. For $d=3,4,6$ the total length of the two components is at most one whenever the order occurs and $p$ is sufficiently large.

The full usual residual Selmer rank of the original curve satisfies
$$
      \dim_{\mathbf F_p}\operatorname{Sel}_p(E/\mathbf Q)
                   \le 1+L_{p-1}(p).                                  \tag{2}
$$
The bound (1) applies to *every* sufficiently large split $p$ in this example. In particular it gives the old sublinear sequence with constant $e^{-\gamma}/2$ directly from the class-group estimate. The sublinear residual-rank statement, including stronger lower bounds for the number of suitable primes and simultaneous fixed-curve applications, is already proved by [R1592](../notes/2026-12-10-a-sublinear-bound-for-the-usual-residual-selmer-rank-on-an-unbounded-sequence-of-ordinary-study-primes.md) and its [quantitative continuation](../notes/2026-12-10-many-ordinary-study-primes-with-simultaneous-sublinear-usual-ranks-for-the-fixed-curves.md). Formula (1) controls the sum of the full lengths across every order, at the given prime, by a different argument.

## A cyclic subfield and its actual conductor

Let $D=F^{\ker(\theta)}$ for any character of order $d$. This is the unique subfield of relative degree $d$ over $K$. On $p$-class groups the extension-of-ideals map identifies $\mathrm{Cl}(D)\otimes\mathbf Z_p$ with the invariants of $\operatorname{Gal}(F/D)$: norm followed by extension is the sum over that group, and extension followed by norm in the other direction is multiplication by $[F:D]$, a unit at $p$. Thus we can compute the left side of (1) on the faithful rational block of the cyclic group $G=\operatorname{Gal}(D/K)$.

Choose a conjugation-stable fixed integral ideal $\mathfrak f$ of $K$ containing the old CM conductor factors, in the divisibility sense. The conductor $\mathfrak m$ of $D/K$ divides $\mathfrak f\pi$, and has norm $Q\ll_E p$. Indeed the one-sided torsion representation is unramified away from the old conductor and its connected prime, has conductor exponent one at that prime at residual level, and is étale at the opposite prime. The old exponents are bounded by those of the fixed CM Hecke character. Every faithful character of $G$ has exactly the conductor $\mathfrak m$, since a subgroup of inertia acts trivially on one faithful character precisely when it acts trivially on $D$. Write $H=K(\mathfrak m)$ for the ray class field.

The number $w_H$ of roots of unity in $H$ is bounded uniformly. If $\zeta\in H$ is a root of unity, then the conductor of $K(\zeta)/K$ is invariant under complex conjugation: the field is an abelian extension of $\mathbf Q$ containing $K$. That conductor divides $\mathfrak f\pi$ and its conjugate, hence divides $\mathfrak f$ after excluding the finitely many $p$ in $\mathfrak f$. All these roots of unity already lie in the fixed field $K(\mathfrak f)$.

Let $g$ generate $G$, and use the Stark element $\varepsilon_{\mathfrak m}\in H^\times$ of [Oukhaba–Viguié, §2, formula (2.1)](https://doi.org/10.4153/CMB-2011-173-1). Define
$$
                          u=(N_{H/D}\varepsilon_{\mathfrak m})^{g-1}.
$$
This is an actual elliptic unit in their group $\mathcal E_D$. In Definition 2.1 the annihilator element $w_H$ gives $\varepsilon_{\mathfrak m}$ itself up to roots of unity, and hence its norm belongs to their $\mathcal P_D$. For a modulus supported at a single prime the divisor of $\varepsilon_{\mathfrak m}$ is a multiple of the product of all primes above it; for a modulus with at least two prime factors it is a unit from the outset. Thus raising the norm to $g-1$ gives an ordinary unit in both cases.

Use the $d$ complex places over the fixed embedding of $K$, with $|z|_{\mathbf C}=z\bar z$, as in that paper. For $a\in D^\times$ put $\ell(a)_h=\log|h(a)|_{\mathbf C}$, $h\in G$. For every complex faithful character $\chi$ of $G$, folding the ray-class sum along $H/D$ gives, up to the common Fourier sign or inversion,
$$
 \left|\sum_{h\in G}\chi(h)\ell(u)_h\right|
       = |1-\chi(g)|\,w_H\,|L'_{\mathfrak m}(0,\chi)|.                 \tag{3}
$$
Here and below the use of $\bar\chi$ on both sides in the opposite Fourier convention leaves every bound unchanged. No factor $[H:D]$ occurs on taking the norm, since the sum includes every ray-class automorphism exactly once. The true conductor ensures that no removed Euler factor introduces a zero. The functional equation over the imaginary quadratic field identifies the absolute derivative with $c_K\sqrt Q\,|L(1,\bar\chi)|$, with a fixed positive $c_K$. It is nonzero: the finite-order Hecke factors are holomorphic at one for nontrivial characters, and the factorization of the Dedekind zeta function of the ray class field and its simple pole show that none vanishes there.

For completeness, $|L(1,\bar\chi)|\ll_K\log(2Q)$ uniformly. Since $K$ has class number one, the ideal sum is a sum over nonzero lattice elements of $\mathcal O_K$, divided by its fixed number of units. The finite character on residues modulo $\mathfrak m$, extended by zero on nonunits, has sum zero. In any residue class the number of lattice elements with absolute norm at most $x$ equals a common area term plus $O_K(1+\sqrt{x/Q})$. Indeed the principal ideal $\mathfrak m$ is a rotation and dilation of the fixed lattice by a factor $\sqrt Q$, and the boundary estimate for a disk follows by tiling with its fundamental parallelogram. Summing with the residue character cancels the area and bounds the partial sum by $O_K(Q+\sqrt{Qx})$. The absolute sum up to $Q$, weighted by inverse norm, is $O_K(\log(2Q))$ by counting all ideals. Partial summation of the indicated character bound makes the tail from $Q$ to infinity $O_K(1)$. Consequently the left side of (3) is nonzero and at most $C_E\sqrt p\log p$ for every faithful character at once.

## An integral primitive lattice and its two covolumes

Write $k=\varphi(d)$, let $V\subset\mathbf R^G$ be the real subspace with precisely the primitive complex Fourier frequencies, and let $e$ be its orthogonal projection. The subspace has dimension $k$, and $e$ is the rational group-ring projector to the faithful rational constituent. Formula (3) and orthonormal Fourier inversion imply
$$
                \|e\ell(u)\|_2\ll_E\sqrt{k/d}\sqrt p\log p.            \tag{4}
$$
All its primitive Fourier coefficients are nonzero, so its $G$-translates span $V$. Choose $k$ independent translates. Their Euclidean volume is at most the right side of (4) to the power $k$.

Use the integral group-ring operator
$$
                       A=\prod_{q\mid d,\ q\ {\rm prime}}
                                           (1-g^{d/q}).
$$
It annihilates each nonfaithful character and is nonzero on each faithful one. On $V$ its absolute determinant is exactly
$$
                 |\det(A|V)|=\prod_{q\mid d}q^{\,k/(q-1)}.             \tag{5}
$$
In a single factor $\chi(g^{d/q})$ runs through the nontrivial $q$th roots uniformly as $\chi$ runs through all primitive frequencies; their $1-\zeta$ product is $q$. Apply $A$ to the chosen projected translates. They are now logarithms of genuine elliptic units, since $Ae=A$. They span an integral sublattice $\Lambda_0$ inside
$$
                   \Lambda=\ell(\mathcal O_D^\times)\cap V.
$$
Its covolume is bounded above by (5) times the preceding volume bound.

There is a lower bound independent of the shape of this sublattice or of any regulators of intermediate fields. The [Amoroso–Zannier relative height theorem](https://www.numdam.org/item/ASNSP_2000_4_29_3_711_0/) gives $h(a)\ge c_K>0$ for every nontorsion $a\in(K^{\mathrm{ab}})^\times$. Each nonzero vector $\ell(a)$ of $\Lambda$ therefore has $\ell^1$ norm $4d h(a)\ge4c_Kd$: finite places contribute nothing for a unit and its positive and negative logarithms have equal mass. Its Euclidean norm is at least $4c_K\sqrt d$. Balls of half that radius centered on $\Lambda$ are disjoint up to their boundaries. Integration over a fundamental domain, using the $k$-dimensional ball volume, yields
$$
                          \operatorname{covol}(\Lambda)
                                      \ge (c'_K\sqrt{d/k})^k.           \tag{6}
$$
The rank is $k$ since $\Lambda_0$ already spans $V$ and the ambient logarithmic unit lattice is discrete. Combining (4)–(6) gives
$$
             [\Lambda:\Lambda_0]\le
       \left(C_E\sqrt p\,\log p\,\frac{k}{d}
                    \prod_{q\mid d}q^{1/(q-1)}\right)^k.               \tag{7}
$$

To pass to the actual ideal group, [Oukhaba–Viguié, Theorem 3.5](https://doi.org/10.4153/CMB-2011-173-1) gives the equality of the class-group order and elliptic-unit index on this *entire nontrivial rational block* after inverting $d$. In particular it gives the equality of their $p$-parts since $p\nmid d$. The $p$-primary unit group has no torsion from roots of unity at the large study primes by the fixed bound above. On tensoring with $\mathbf Z_p$, the saturated lattice $\Lambda$ is exactly the $e$-part of the full unit lattice because $e\in\mathbf Z_p[G]$. The integral sublattice $\Lambda_0$ lies in the elliptic units in that part. Thus $p^{L_d(p)}$ divides the index on the left of (7). The class group splits over $\mathbf Z_p$ into the stated characters because $d\mid p-1$. Taking logarithms proves (1). For its uniform simpler form note that $\sum_{q\mid d}\log q/(q-1)\ll\log\log(3d)$, by splitting at $\log(3d)$ and using the elementary Chebyshev bound on smaller primes, while $\sum_{q\mid d}\log q\le\log d$. Integer lengths give the vanishing and small-order assertions.

## The original rank and the field counts

At the chosen curve the point $(0,15)$ has order three. For sufficiently large good $p$ it follows from the Hasse bound that $p\nmid\#E(\mathbf F_p)$: the only possible positive multiple of $p$ in the Hasse interval is $p$, whereas the order is divisible by three. Hence all large good split primes in this example are nonanomalous. By the ordinary one-slot comparison of [R2348](../notes/2026-12-12-one-sided-cm-division-a-square-ray-modulus-and-the-exact-torsor-test-at-one-moving-prime.md), the $\mathbf F_p$-rank of $e_\psi(\mathrm{Cl}(F)/p)$ is $\dim\operatorname{Sel}_p(E/\mathbf Q)-\epsilon_p$ with $\epsilon_p\in\{0,1\}$. Its rank is at most its full length, and $\psi$ is faithful. This proves (2). In particular the $p$-logarithm of the number of infinitely prolongable children over any old parent in [R2372](../notes/2026-12-12-the-minimum-discriminant-affine-cm-field-tree-has-exactly-p-to-the-usual-corank-infinitely-prolongable-children.md) satisfies $s_p+1\le L_{p-1}(p)$.

For the horizontal consequence let $M$ be the product of the primes up to $y$, including three, and take a prime $p\equiv1\bmod M$ with $M<p\ll M^C$ by [Linnik's theorem](https://www.impan.pl/shop/publication/transaction/download/product/83078). Then $p$ splits in $K$, $\log\log p=\log y+O(1)$, and Mertens's product theorem gives $\varphi(p-1)/(p-1)\le(e^{-\gamma}+o(1))/\log y$. Equations (1) and (2) therefore recover
$$
      \liminf_{\substack{p\to\infty\\p\ {\rm split}}}
       \frac{\log\log p}{p}\,\dim_{\mathbf F_p}\operatorname{Sel}_p(E/\mathbf Q)
                           \le \frac{e^{-\gamma}}2 .
$$
Unlike a bound on one growing rank, (1) also gives a scarcity statement at the individual study prime. If a positive original corank could be shown to force total length exceeding (1) in any one of these rational blocks for infinitely many primes, that would prove the original finiteness statement. The lower bound $s_p+1$ in its single faithful character does not by itself exceed this aggregate upper bound.