# R2487 — A quadratic point of logarithmic height isolates the original ordinary place in the global root discriminant

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-a-quadratic-point-of-logarithmic-height-isolates-the-original-ordinary-place-in-the-global-root-discriminant.md)。以下保留全部证明正文。

# A quadratic point of logarithmic height isolates the original ordinary place in the global root discriminant

Keep $F,F_1,B_r,M_r,U_1$ for the strong split prime $r$ as in [the exact root discriminant](../notes/2026-12-12-the-exact-root-discriminant-of-the-second-division-field-of-the-undivided-original-ordinary-angular-point.md). In particular $B_r=F(E_1[r^2])$ and $M_r=B_r([\alpha^2]^{-1}U_1)$ for the genuine undivided exponent-one point. Let $v_*$ be the original place of $F$ over $\alpha$, $e=r-1$, and $m_1$ the global $\alpha$-division depth of $U_1$. At other places the embeddings of the scalar coefficients defining this same point remain fixed.

**Theorem.** There exist a quadratic extension $H_r/F_1$ and a point $P_r\in E_1(H_r)$ of canonical height at most $(9/2)\log r+O_F(1)$ such that, for
$$
       D_r=B_rH_r,\qquad T_r=D_r([\alpha^2]^{-1}P_r),
$$
one has
$$
 \begin{split}
 [D_r:B_r]&=2,\qquad [T_r:D_r]=r^2,\qquad
 [T_rM_r:T_r]=[M_r:B_r]=r^{\max(2-m_1,0)},\\
 \log\frac{\operatorname{rd}(T_rM_r)}{\operatorname{rd}(T_r)}
     &=\frac{\log r}{r[F:\mathbf Q]}\,{\bf1}_{\{\lambda_r=2\}}.    \tag{1}
 \end{split}
$$
The point $P_r$ uses only the local exponent-one point lattices, with no knowledge of $U_1$ or of the desired degree. Thus if $\lambda_r>2$, the extension $T_rM_r/T_r$ is everywhere unramified and cyclic, with the full order in (1). If $\lambda_r=2$ its only ramification lies over $v_*$ and has local degree $r$ and break $r-1$. The fields satisfy
$$
                    [T_r:\mathbf Q]\ll_F r^6,\qquad
                    \operatorname{rd}(T_r)\ll_F r^{16}.           \tag{2}
$$
Here $F$ may be enlarged once at the outset so that $E_1$ has everywhere good reduction over $F$. Such an enlargement exists by potential good reduction at the two bad primes; for example use a fixed full torsion field of prime-to-residue characteristic odd level at each bad prime and the torsion-free principal congruence criterion. Equivalently the fixed extensions can be incorporated in the old strong ray.

## Matching the local point lines

At each $v\mid\alpha$ the local field $L_v$ of $F_1$ is totally tamely ramified of degree $e$ over $\mathbf Q_r$. Its exponent-one connected point lattice is free of rank one over $\mathbf Z_r$ by the formal logarithm and the tame idempotent. At $v\ne v_*$ choose any generator $W_v$ of this local lattice. It lies in the formal group and has formal coordinate of valuation one. Over the completion of $B_r$ its second $\alpha$-division field is universal for this exponent at this place: every class modulo $\alpha^2$ in the lattice is an integral scalar multiple of $W_v$ modulo $\alpha^2$. The required containment also holds after any choice of the root since the torsion is rational. This statement depends only on the lattice and the choice of a generator has no effect on the field.

Use $E_1:y^2=x^3+1$ and the local parameterization
$$
           P(t)=\big(t^{-2},t^{-3}\sqrt{1+t^6}\big)
$$
near the origin, with the root congruent to one. The ordinary formal parameter $-x/y=-t/\sqrt{1+t^6}$ is an integral analytic coordinate with unit linear coefficient for large $r$. Thus write $W_v=P(t_v)$ with $t_v\in\mathfrak m_{L_v}$. For $v_*$ and for all places over $\rho$ put $t_v=0$. Prescribe an algebraic integer $t\in F_1$ congruent to $t_v$ modulo $r^3\mathcal O_{L_v}$ at all these places. The Chinese remainder theorem gives one common residue class in $\mathcal O_{F_1}/r^3$. At a non-target place the resulting point differs from $W_v$ by a formal point of valuation at least $3e$, for the indicated root sign. This difference is locally twice $\alpha$-divisible: the formal logarithm lattice is $\mathfrak m_{L_v}$ and $3e\ge 2e+1$. At $v_*$ the resulting point itself is twice divisible. The other root gives the negatives with the same division fields.

Choose once a good rational prime $\ell_0\equiv1\bmod12$ unramified in $F$. All sufficiently large $r$ are distinct from it, and $B_r/F$ and $F_1/F$ are unramified there. There is an integer $t_0$ with $v_{\ell_0}(1+t_0^6)=1$, by a simple root modulo $\ell_0$ and a choice of lift modulo $\ell_0^2$. Add $t\equiv t_0\bmod\ell_0^2$ to the residue conditions. Then $H_r=F_1(\sqrt{1+t^6})$ is quadratic and ramified at the primes over $\ell_0$, so $D_r/B_r$ is quadratic. At every place above $r$ the root extension is split by Hensel's lemma since all $t_v$ are in the maximal ideal. Both signs give the stipulated local fields. Take $P_r=P(t)$ over $H_r$.

## Global degree, disjointness and the single-place discriminant

The degree $[M_r:B_r]$ is as asserted. The Kummer function of the globally maximally divided angular point on $G_{F^{\rm ab}}$ reads a unit by the [integral saturation result](../notes/2026-12-12-simultaneous-integral-kummer-control-of-the-exact-angular-rows-with-one-digit-separation-from-the-old-points.md). Since $B_r\subset F^{\rm ab}$, the second-level image for $U_1$ over $B_r$ has exactly the stated order. It is unchanged after the quadratic extension. The order of $T_r/D_r$ is $r^2$ already at any non-target place over $\alpha$, by the primitive local calculation for $W_v$. There is such a place because the fixed old field contains $\mu_{120}$.

Both division fields over $D_r$ are stable under the involution of $D_r/B_r$. Its action on the translations of $T_r/D_r$ is negation: it sends $P_r$ to $-P_r$ and fixes the torsion over $B_r$. On the translations of $D_rM_r/D_r$ its action is the identity, since $M_r/B_r$ is an odd cyclic extension disjoint from the quadratic field. Thus the intersection over $D_r$ is trivial, since an odd-order quotient admitting both indicated actions must vanish. This proves the degree assertion of (1).

Away from $r$ all these elliptic division extensions are unramified over their respective torsion bases by good reduction; any ramification already in $D_r/B_r$ is harmless under base change. At the places over $\rho$ the original field splits completely, and at the non-target places over $\alpha$ its completions are contained in those of $T_r$ by the universal local line. At $v_*$ the fields $H_r$ and then the $\alpha^2$-division of $P_r$ are locally split over $B_r$, so the local contribution of the original point is unchanged. The exact local different and degree calculation in the root-discriminant formula therefore gives precisely the second identity of (1). Complex archimedean places introduce no ramification.

## Height of the quadratic point

Write $n=[F_1:\mathbf Q]=[F:\mathbf Q]e$. Since $F_1/F$ is unramified away from $r$, tame of index $e$ on both sides of $r$, its root discriminant is $O_F(r)$. In the canonical Euclidean Minkowski embedding of $\mathcal O_{F_1}$, use the factor $\sqrt2$ on complex coordinates. Its Euclidean dual identifies, up to conjugation on complex coordinates, with the trace codifferent. A nonzero element of the latter has absolute norm at least $1/|\operatorname{disc}F_1|$, by taking the norm of its product with the different. The arithmetic-geometric mean inequality therefore bounds the shortest dual length below by $\sqrt n/\operatorname{rd}(F_1)$. The Euclidean covering-radius transference inequality $\mu(\Lambda)\lambda_1(\Lambda^*)\ll n$ of Banaszczyk, also in [Aggarwal and Stephens-Davidowitz](https://arxiv.org/abs/1907.09020), now gives covering radius $O(\sqrt n\operatorname{rd}(F_1))$. Every prescribed residue class modulo $r^3\ell_0^2$ consequently has an integral representative with
$$
                     \max_\sigma|\sigma(t)|\ll_F r^{9/2}.
$$
The $\ell_0$ condition excludes zero. Since $x(P_r)=t^{-2}$, the canonical height differs from $h(t)$ by $O_{E_1}(1)$, proving the stated bound.

Finally $[B_r:F]\le r^4$ by the split Cartan. Its root discriminant is $O_F(r^2)$: it is unramified away from $r$, and at a place over $r$ its ramification index is $re$ with the ramified part given by the cyclotomic character modulo $r^2$ up to unramified twist. The local conductor-discriminant formula gives normalized exponent at most two. The relative discriminant of the quadratic extension $D_r/B_r$ divides $4(1+t^6)$, giving $\operatorname{rd}(D_r)\ll_F r^{2+27/2}$. The extension $T_r/D_r$ ramifies only over the non-target places above $\alpha$. At each its primitive local contribution, summed above that place of $F$ and normalized by the absolute degree, is $(1+r^{-2})(\log r)/[F:\mathbf Q]$ by the exponent-one discriminant formula. At all places above $r$ the quadratic extension is split and the local class of $P_r$ is congruent to the indicated lattice generator modulo $\alpha^2$ or zero. The number of contributing places is at most $[F:\mathbf Q]/2$. The factor $r^{1/(2r^2)}$ is uniformly bounded. This proves (2).

## The number of primitive old embeddings is eventually constant

There is also a fixed description of the integer $n_0$ in the unmodified discriminant formula. Choose an algebraic local parameter $s$ at $P_0$ over $F$, integral and étale there outside fixed primes. For the based maps $f_i$ let $a_i\in F$ be their tangent coefficients in $s$ and the parameter $-x/y$ of $E_1$. Write $\iota_*$ for the coefficient embedding of $F$ and $\iota_v=\iota_*\circ g$ for the embedding at a place over the same $\alpha$, where $g$ runs over $\operatorname{Gal}(F/K)$. Then, for sufficiently large strong primes,
$$
                  n_0=\#\left\{g:\ \sum_i d_i\,g(a_i)\ne0\right\}.
                                                                    \tag{3}
$$
Indeed the conductor-$r$ CM point has $v_{L_v}(s(P_{\zeta_r}))=1$: the Serre–Tate parameter at its based CM lift is a local coordinate, and its primitive displacement has this valuation; fixed étale changes of coordinate preserve it. The based images reduce to the origin. In the first graded quotient of the formal group the coefficient row acts by the usual linear tangent map. The positive exponent-one idempotent is the identity on that quotient. Hence the depth is zero exactly when $\sum_i\iota_*(d_i)\iota_v(a_i)$ is nonzero modulo $r$. Fixed denominator exclusions and the finitely many prime divisors of the nonzero algebraic sums in (3) give the asserted equality. The marked term itself vanishes by the order-six vanishing of the original differential. Formula (3) determines the stable term of the unmodified root discriminant, whereas (1) isolates the original contribution for each study prime. Proving that this contribution is positive for infinitely many such primes remains open.
