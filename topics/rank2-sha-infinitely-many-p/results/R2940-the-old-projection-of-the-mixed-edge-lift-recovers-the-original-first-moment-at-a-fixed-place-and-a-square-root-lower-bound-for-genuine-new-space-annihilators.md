# R2940 — The old projection of the mixed edge lift recovers the original first moment at a fixed place, and a square-root lower bound for genuine new-space annihilators

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-the-old-projection-of-the-mixed-edge-lift-recovers-the-original-first-moment-at-a-fixed-place-and-a-square-root-lower-bound-for-genuine-new-space-annihilators.md)。以下保留全部证明正文。

# The old projection of the mixed edge lift recovers the original first moment at a fixed place, and a square-root lower bound for genuine new-space annihilators

Let $K=\mathbf Q(\sqrt{-3})$, let $\Omega$ be the original cubic toric character, and use the definite transfer $f$ for $B:y^2=x^3+2025$ on the fixed old projectively neat set of R2928. Use both cubic coordinates, or equivalently tensor the integral multiplicative statements of R2936 with $\mathbf Z[\Omega]$ and read their two integer coordinates. All constants and correspondences described as fixed below precede $p,q,r$. The old plane at a fixed split place reads the actual one-prime coefficient, while true new-only testers at other split places require good Hecke indices growing with the testing place.

## Two degeneracy traces at a fixed place

Take a good $s$ split in $K$ and put $\omega_s=\Omega(\mathfrak s)$ in a fixed orientation. Let $q$ be a different regular first conductor, $n=p^a\mid q-1$, and take all the original labels $t$ at conductor $cq$. Write
$$
          m_t=\Omega(t)\operatorname{ind}_{q,n}(t),\quad
          b_q=\sum_t m_t f(x(t))=[X]T_{\{q\}}\pmod n .
$$
Use actual integral coordinate lifts of these weights for the characteristic-zero lists, before reducing modulo $n$. At $s$ consider the signed divisor $B_{q,s}$ of the two horizontal eigenlines of each marked $t$ with coefficient $m_t$, as in (3) of R2936. Put $u(x,L)=f(x)$ and $v(x,L)=f(y_{x,s,L})$ for the two old degeneracy lifts. Then, with the positive mark assigned to the ideal $\mathfrak s$,
$$
            \langle B_{q,s},u\rangle=0,\qquad
            \langle B_{q,s},v\rangle
                     =(\omega_s^{-1}-\omega_s)b_q\pmod n .                  \tag{1}
$$
The second formula does not require $s$ to split in the $q$-angle. In using the marked list version choose rational frames integral at $s$, which is possible at good $s\ne q$ in the fixed old lattices; projective coset representatives can be scaled to be integral units there. Equivalently the horizontal directions are given intrinsically by the optimal integral split torus at that place.

Indeed the source vertices of the two horizontal edges agree and the target vertices are $x(t\rho)$ and $x(t\rho^{-1})$ for the class $\rho$ of $\mathfrak s$. Put $d=\operatorname{ind}_{q,n}(\rho)$. Reindexing the full sum with the two signs gives the right side of (1) minus
$$
           (\omega_s^{-1}+\omega_s)d\sum_t\Omega(t)f(x(t)).
$$
The final sum is the augmentation of the actual one-prime table, which is zero integrally by split deletion and vanishing of the empty toric period. This proves (1), including any nontrivial relative angular Frobenius.

Let $v^\perp=v-a_s(B)u/(s+1)$. With the matching old mass normalization the Gram matrix of $u,v$ has diagonal $(s+1)\langle f,f\rangle$ and off-diagonal $a_s(B)\langle f,f\rangle$. Thus $v^\perp$ has positive fixed squared norm and, over $\mathbf Z_p[\Omega]/n$ away from the fixed denominators, the orthogonal projection onto their plane equals
$$
        \operatorname{pr}_{u,v} B_{q,s}
                = \frac{(\omega_s^{-1}-\omega_s)b_q}
                        {\langle v^\perp,v^\perp\rangle}\,v^\perp .         \tag{2}
$$
We identify divisors with their mass-dual using a neat level of constant stabilizer size, absorbing its common normalization. If $\omega_s\ne1$, the factor in (2) is a unit for every $p>3$.

Here is a realization by an actual integral Hecke test, including multiplicities of the old vector. On the fixed module at Iwahori level $s$, first project rationally to the full old $B$-isotypic space by good Hecke operators. Away-from-level multiplicity one separates it from all other systems. At $s$ its Iwahori invariants have dimension two, so it consists precisely of the two degeneracy copies of the old multiplicity space. On the old factors away from $s$, project further to the particular line $\mathbf Q f$. To justify this step, the full level Hecke algebra away from $s$, allowing correspondences at the fixed old primes, acts as the full complex matrix algebra on the old fixed-vector space of this representation. Indeed the fixed-vector module of an irreducible smooth admissible representation is simple for its compact-open Hecke algebra (one generates the representation and averages back to the fixed vectors); apply this to the restricted product away from $s$ and then use the finite-dimensional density theorem over $\mathbf C$. The old space is defined over $\mathbf Q$ by the rational good eigenvalues, and the double cosets act rationally. Thus their rational span on this old space is the full rational matrix algebra by dimension. Take the rational orthogonal projection to $f$ and clear all denominators together. Acting also on the original spherical level, this gives a fixed integral correspondence $P_s$ away from $s$ with
$$
        P_s B_{q,s}=c_s\,\operatorname{pr}_{u,v}B_{q,s},\qquad
        P_s^*f=c_s f
$$
for a fixed nonzero integer $c_s$. The operation on the two old copies is the same, since the two degeneracy maps commute with correspondences away from $s$. Orthogonal projection on old multiplicity spaces has the stated plane as its range and is orthogonal for the displayed Gram form. It matters here that a good Hecke projector by itself only singles out the entire eigenpacket.

One can choose a fixed large $s$ with $\omega_s\ne1$ and with trivial action on the old norm-component group. Indeed the cubic anticyclotomic quotient is independent of the abelian-over-$\mathbf Q$ norm-component field over $K$: its quotient on which conjugation and inversion agree trivially has exponent at most two. At such large $s$, for a vertex where $f(y)\ne0$, its neighbors sample the entire norm fiber with positive proportions by the fixed definite Ramanujan estimate. On that fiber the cusp function is nonconstant, by orthogonality to norm characters. Thus $v^\perp(y,L)$ takes different values at two lines at such a vertex. Prescribe the reductions of the third ramified CM directions of R2936 so that $\langle C_s,v^\perp\rangle\ne0$. This is done by varying that one line. Equations (2) and (3) of R2936 give the two readings of one complete edge lift:
$$
 \begin{split}
       M_{P_s\Phi_q}(r)&=M_{\Phi_q}(r)^{c_s},\\
       v_{\mathfrak s}Z_{P_s\Phi_q}(r)
            &\equiv c_s(a_r(B)-2)
                \frac{\langle C_s,v^\perp\rangle}{\langle v^\perp,v^\perp\rangle}
                  (\omega_s^{-1}-\omega_s)b_q\pmod n .                    \tag{3}
 \end{split}
$$
Use the split $r$ inert in the third CM field and splitting the torus fields of the transformed marks as in R2936. The first identity follows from transport of every marked flag by the correspondence away from $r$, with its adjoint acting by $c_s$ on $f$. The left sides in (3) are interpreted in the two original integer cubic coordinates. In particular the outer fixed-place valuation of this old projection detects the original $b_q$ whenever the displayed constants and $a_r(B)-2$ are units. One may choose $r$ on the regular $-I$ baseline with the old and marked fields split when they are prime to the study conductor. This formula identifies the original arithmetic quantity retained by the projected valuation; its nonvanishing is not assumed.

## A lower bound uniform in the testing prime for spherical separators

For this assertion let $s$ vary instead over large primes fully split in the fixed old oriented torus class fields. Use the fixed old list $\Phi_0$ of R2936 whose signed endpoint divisor is nonzero; it may include that result's fixed old seed. Then $B_{0,s}$ is purely $s$-new in characteristic zero since both degeneracy traces vanish. There exists a constant $c>0$ depending only on the old frames and list such that the following holds. Suppose
$$
                        P=\sum_{m\le L}a_m T_m,\qquad a_m\in\mathbf Z,
$$
uses the usual full spherical lattice-index operators away from the old bad places and $s$. If $P B_{0,s}=0\bmod p$ while $e_f(P)$ is a $p$-unit, then $L\ge c\sqrt{s}$, for all sufficiently large $p$ independent of $s$. This applies in particular when $P$ annihilates the whole $s$-new space integrally. It also holds in characteristic zero with nonzero old eigenvalue. The bound concerns the largest **expanded** good Hecke index, including all indices produced by products. Extra old correspondences in the fixed-plane projection above were not assumed to have such a spherical expansion.

First work on the projective lines in characteristic zero with the genuine signed endpoint divisors. For a good lattice index $m$ the double cosets of $T_m$ include neighbors with full new conductor exponent $v_b(m)$ at each $b\mid m$. In the local tree start from the vertex of maximal CM order. In the split case take the first step away from the marked apartment and continue outward; in the inert case start at the unique torus-fixed vertex and continue outward. Each such terminal vertex has order of the stated conductor and a unique path inwards to the apartment, or to the torus vertex in the inert case. Full conductor exponent costs at least that many steps. Hence for an endpoint of exact added conductor $m$ every step of an $m$-path is used for this descent, all local lattice factors are primitive, and the old oriented mark is uniquely recovered by ascent at all the primes. No other index can contribute unless it is divisible by $m$. This argument is adelic on lattice classes; the projectively neat old marking identifies repeated presentations, and the two opposite orientations remain distinct in the fixed old congruence marking. If there is a fixed old fiber factor it can be divided out at large $p$.

Choose $m$ maximal under divisibility among the indices with $a_m\ne0\bmod p$. The hypothesis on $e_f(P)$ ensures existence. Starting from a nonzero old endpoint coefficient prime to $p$, the preceding private endpoint has nonzero coefficient in $P B_0\bmod p$ as a divisor on the **rationally marked** projective lines. This includes $m=1$. The identical argument over $\mathbf Q$ only asks for a nonzero coefficient.

It remains to bound accidental collision on reduction. The definite norm form is positive. The arrows of index $m$ between any two fixed old lattices have homogeneous quaternion representatives with fixed common denominators, reduced norm a fixed positive rational multiple of $m$, and archimedean coordinates $O(\sqrt m)$. Indeed they belong to the fixed Hom lattice of the two ideal-class representatives; the local sublattice indices specify their reduced-norm ideal, and positive rational generators over $\mathbf Q$ differ only by the fixed lattice norm factors. Projective representatives may be rationally rescaled to this integral lattice convention. This works for imprimitive arrows as well. Acting by their adjugates on the finitely many fixed old marks therefore gives homogeneous pairs in $\mathcal O_K^2$ of archimedean size $O(\sqrt L)$ after clearing one fixed denominator. Distinct projective points give a nonzero determinant of size $O(L)$, with absolute rational norm $O(L^2)$ since $K$ is imaginary quadratic. For $s>C L^2$, beyond the fixed bad frames, two such distinct marks on the same chart cannot have equal reduction modulo a prime over $s$. The homogeneous pairs also cannot have a common factor over such an $s$, by the same size bound on their entries. Reduction therefore preserves the private nonzero coefficient of $P B_0\bmod p$. This contradicts annihilation of $B_{0,s}$ and proves the square-root bound. In particular a fixed finite good Hecke polynomial preserving the native eigenvalue cannot remove the true new endpoint data at arbitrarily large split testing places.
