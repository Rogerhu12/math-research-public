# Only CM scalars act on the characteristic rational point subgroup and the exact finite-depth cost of every other linear map

Inside the rationalized CM span $V=K^2$ of $P_1,P_2$ on $A=E_{225}$, take the [characteristic subgroup $J$ of the entire point group](2026-12-13-one-division-field-detects-the-isogeny-class-of-the-original-curve-by-freeness-and-recovers-its-strict-lines-in-a-characteristic-subgroup.md). Its full additive endomorphism ring is
$$
                      \operatorname{End}_{\mathbf Z}(J)=\mathcal O_K.   \tag{1}
$$
In particular the rank-four group $J$ has no nontrivial direct-sum decomposition, and its abstract automorphisms are the six CM units. A single calibration prime suffices for (1). There is a finite-depth arithmetic strengthening for each original one-sided lattice, expressed directly in the marked basis.

At a study prime $p=\pi\bar\pi$ let $\Gamma_k$ be the [explicit point lattice](2026-12-13-arbitrarily-small-points-from-the-two-original-rational-points-in-one-sided-kummer-fields-with-trivial-abelian-intersection.md) over the degree-$p^k$ strict division field. In the actual fiber at depth $b$ use $k=(b-\nu_p)_+$. Let $c$ denote coordinatewise field conjugation on $K^2$. Take an additive map $F=L+Bc$ with $L,B\in M_2(\mathcal O_K)$. Let $r=(\ell_2,-\ell_1)/a$ be the primitive opposite row, written as a column, with $a$ generating the two elliptic logarithms locally. Write subscripts $1,2$ for the connected and opposite embeddings. Define
$$
 \delta_p(F)=\min\{v_p(\det(r,L_2r)),\,
                     v_p((B_1r)_1),\,v_p((B_1r)_2)\},                 \tag{2}
$$
with $v_p(0)=\infty$. The least nonnegative $e$ for which $p^e F\Gamma_k\subseteq\Gamma_k$ is
$$
                            e=(k-\delta_p(F))_+.                        \tag{3}
$$
For $F=c$ this exponent is exactly $k$ at every depth. For every $F$ other than a CM scalar the threshold is finite, with
$$
       \delta_p(F)\ll_A p^3(\log p)^2\log(2H),\qquad
       H=\max\{1,|L_{ij}|,|B_{ij}|\}.                                 \tag{4}
$$
Thus implementing such a transformation integrally at depth $k$ requires coefficients of exponential size in $k$ at a fixed study prime. Equations (2) and (3) also cover operators congruent to scalars to high precision.

## The two CM embeddings and the infinite stabilizer

At $p$ the lattice $\Gamma_k$ has a full integral connected plane and the opposite plane $\mathbf Z_p^2+p^{-k}\mathbf Z_p r$. Conjugation interchanges the two coordinate planes. At all other primes the base lattice is unchanged. Since $F$ already preserves the integral base, one needs only apply it to the additional generator $p^{-k}r$ in the opposite plane. Its connected image is $p^{-k}B_1r$, and its opposite image is $p^{-k}L_2r$. Membership in the opposite lattice after multiplication by $p^e$ is tested by the determinant against the primitive $r$. This proves (2) and (3).

The ratio of the two nonzero $\ell_i$ is transcendental over $\overline{\mathbf Q}$ embedded in $\mathbf C_p$. Indeed, if algebraic, the logarithm of the pair of points lies on a line defined over $\overline{\mathbf Q}$ in $\operatorname{Lie}(A^2)$. Multiply both points into the formal exponential disk. The [$p$-adic analytic subgroup theorem](https://arxiv.org/abs/1502.00768) yields a positive-dimensional algebraic subgroup with Lie algebra in that line containing a positive multiple of the pair. A one-dimensional abelian subvariety of $A^2$ is cut out up to finite groups by a nonzero row in $\operatorname{End}^0(A)^2=K^2$. This contradicts the CM independence of $P_1,P_2$.

Every additive endomorphism of $J$ extends to a rational-linear map on $V$, uniquely written $L+Bc$ with $L,B\in M_2(K)$. At the calibration prime it preserves the unique divisible line in $J\otimes\mathbf Z_p$. Its connected component there must vanish, so $B_1r=0$. Irrationality of the ratio forces $B=0$. The opposite component gives $\det(r,L_2r)=0$. A nonscalar $2$-by-$2$ matrix over $K$ has all its eigenlines defined over an extension of degree at most two over $K$. Transcendence forces $L$ to be scalar. Every local embedding of that scalar is integral: at an ordinary unmodified prime the group is the base lattice, and at a modified prime its two planes still have integral quotients of ranks two and one respectively on dividing out the divisible line. The integral base is an $\mathcal O_K$-lattice also at the finitely many excluded primes. Conversely $\mathcal O_K$ acts integrally on the whole point group and preserves the saturation. This proves (1), including indecomposability by the absence of nontrivial idempotents.

## The finite loss for a moving transformation

Take either projective coordinate $t=\ell_i/\ell_j$ in $\mathbf Z_p$ with $|\ell_j|_p=\max(|\ell_1|_p,|\ell_2|_p)$. Up to a local unit, the first quantity inside the valuation in (2) is a polynomial in $t$ of degree at most two with coefficients in the opposite embedding of $\mathcal O_K$, of archimedean size $O(H)$. The two other quantities are polynomials of degree at most one for the connected coefficients. All three polynomials vanish identically exactly for $B=0$ and scalar $L$. Choose one nonzero polynomial $P(T)$ among them. Its leading coefficient has valuation $O(\log(2H)/\log p)$ by its absolute norm. Each root $\beta$ has degree at most four over $\mathbf Q$ and height $O(\log(2H))$ by the fixed polynomial degree and the elementary coefficient bound for root heights.

We recall the parameters in the two-elliptic-logarithm bound to ensure uniformity for these algebraic roots. Let $\delta=\lambda-1$ for the CM Frobenius at $\bar\pi$. The points $[\delta]P_i$ are in the formal group with heights $O(p)$ since $\operatorname{Nm}\delta=\#A(\mathbf F_p)$. Their logarithms $u_i=\delta\ell_i$ have positive integral valuations. The fixed-curve comparison between canonical and affine $x$-height applied over $K$ gives $v_p(u_i)\log p\ll p$ from the formal $x$-denominator. Thus the parameter $E=p^{-1/(p-1)}/\max|u_i|_p$ has $\log p\ll\log E\ll p$. The field $K(\beta)$ has degree at most four here. In [Hirata-Kohno and Takada, Corollary 2.1](https://www.jstage.jst.go.jp/article/kyushujm/64/2/64_2_239/_article), the two point-height factors are $O(p)$ each, the coefficient-height factor is $O(\log(2H))$, the parameter $d$ is bounded and $g\ll\log p$. The argument and formal exponential normalization are the same as for [the two original rational-point towers](2026-12-13-the-exact-intersection-with-every-rational-point-division-tower-and-two-sided-height-bounds-for-a-single-rational-generator-of-the-original-field.md). Since $u_i-\beta u_j\ne0$ by transcendence,
$$
         v_p(t-\beta)\ll_A p^3(\log p)^2\log(2H).
$$
For $\beta=0$ use the individual formal-parameter bound directly. Factoring $P$ gives (4), since at most two root valuations and the leading coefficient enter. For the antilinear map $c$ in particular $B_1r=r$ is primitive, making $\delta_p(c)=0$ without an estimate.

The depth $k$ in this statement is the genuine surviving depth for actual division fields. Endomorphism rigidity explains why the marked rational direction cannot admit an unbounded-depth non-CM linear symmetry. The calibration-only group already has (1), so that identity alone does not require infinitely many nontrivial native conductors.
