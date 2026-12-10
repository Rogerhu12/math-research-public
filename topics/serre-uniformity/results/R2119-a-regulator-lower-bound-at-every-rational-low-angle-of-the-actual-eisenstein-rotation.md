# A regulator lower bound at every rational low angle of an actual Eisenstein rotation

**Proved.** Let $E/\mathbf Q$ be non-CM with sufficiently large actual exceptional prime $p$ having rotation field $M=\mathbf Q(\zeta_3)$. Put $J=j(E)$, $H=h(J)$, $X=\log^+|J|_\infty$. Use $A_t:y^2=x^3+t^2$ and its rational quadratic twists, and the oriented cubic class $b$ of [the three-source construction](R2119-three-cm-sources-for-a-single-actual-eisenstein-character-and-the-height-at-infinity.md). As in [the all-angle theorem](R2119-every-nontrivial-cm-angle-of-the-original-eisenstein-rotation-at-finite-and-infinite-cusps.md) take $z=J$ and, when the binary sign is $M$, also $z=U,V$ for $J=27UV,\ U+V=16$. Write
$$
      n=(p+1)/3,\quad c_0=4^n p,\quad p^*=(-1)^{(p-1)/2}p,\qquad
      t_\pm=zb(c_0 b^{-n})^{\pm1}\bmod \mathbf Q^{\times3}.
$$
Take each of the true rational curves
$$
      B\in \{ A_{t_+}, A_{t_-}, A_{t_+}^{(p^*)}, A_{t_-}^{(p^*)},
                                         A_{zb}^{(p^*)} \}.
$$
If $r=\operatorname{rank}B(\mathbf Q)$ and $\operatorname{Reg} B$ is the determinant for the rational Néron–Tate lattice, then $r\ge1$ and
$$
      X\ \ll_r\ p\log(2p(1+H))\,\operatorname{Reg} B .             \tag{1}
$$
In particular for integral $J$ and any one of these targets,
$$
        \operatorname{Reg} B\ \gg_r\ p/\log(2p).                  \tag{2}
$$
The constants do **not** depend on the height of a chosen twist parameter. Thus on a bounded-rank family even one of these regulators being $o(p/\log p)$ excludes unbounded actual primes on integral points. Neither analytic rank nor finiteness of the Tate–Shafarevich group is assumed.

There is also an unconditional consequence without a rank parameter. If $9\mid p+1$, $J$ is integral, and $[zb]=[4]$ for any of the allowed $z$, both
$$
              Y^2=X_0^3+p^2/4,\qquad Y^2=X_0^3+p^4/4
$$
have rational rank **exactly one**, and every nontorsion rational point on either has canonical height $\gg p/\log(2p)$.

## 1. One actual rational point with an exponentially small archimedean logarithm

We first give the point construction explicitly. Work on a fixed reference $A=A_1$ with fixed complex uniformization; use the distance to the lattice as logarithm norm, which also defines $\|\log Q\|$ for a point on $B$ after a geometric isomorphism to $A$. This last choice is immaterial as the automorphisms fixing zero are isometries. We claim that when $X>C p\log(2p)$, for a sufficiently large absolute constant, there exists a nontorsion $Q\in B(\mathbf Q)$ such that
$$
 \widehat h(Q)\le p^C(1+H)^C,\qquad
        0<\|\log Q\|\le p^C\exp(-X/(6p)).                        \tag{3}
$$
Constants $C$ in bounds may be increased, and the initial threshold chosen after fixing all polynomial exponents.

Use the primitive projective anchor $\theta$ of the all-angle theorem and put $\Xi=\theta(\psi_A\bmod p)$. Each displayed curve has a corresponding index
$$
    d\in\{n,-n,n+(p+1)/2,-n+(p+1)/2,(p+1)/2\}\bmod(p+1).
$$
For this index the evaluation character
$$
          \chi=\kappa_{zb^{1-d}}\Xi^{-d}
$$
of that theorem is the one cutting out the twist $B$ on $G_M$. In particular it takes values in $\mu_6\subset M$, so all exterior conjugates over $M$ have **this same** evaluation character. The identification is the rational rank consequence of the all-angle theorem: $4^np$ represents its $c_0$ and the possible inversion for $3\mid n$ only interchanges the pair.

By the large real cusp calculation there, choose an exponent $a\equiv1\bmod3$, $a\equiv d\bmod2$ modulo $p+1$, and a physical projection of a translate of the theta seed of $\psi_A\Xi^a$ with first Fourier coefficient $\gg1/p$ in absolute value. Use the selected low line and $\theta^{a-d}$ at $p$. Let $m$ denote the resulting Hom to $A$ with exterior coefficients and let $P-c$ be our actual point minus the cusp used in this chart, of width $N=3p$ or $6p$. Its evaluation modulo torsion has character $\chi$ by the all-angle calculation (2). Write $I$ for the integral of its differential on the short path in the cusp parameter. Its absolute value is nonzero, since the first term dominates the $O(p^C |t|^2)$ tail for $|t|=\exp(-(X+O(1))/N)$. Every coefficient conjugate row has short-path integral of size at most $p^C|t|$, including the same deck projections at the chosen marking.

Use [the three-source theorem, §2](R2119-three-cm-sources-for-a-single-actual-eisenstein-character-and-the-height-at-infinity.md) with this one exponent $a$. To recall the arithmetic, a nonzero normalized Manin period $G_{-a}$ of the reverse exponent makes $G_{-a}m$ defined in exterior coefficient field $F=M(\zeta_{p+1})$. This resource is available also for the varying $a$: the inverse character is nonquadratic at $p$ since its order is divisible by three, the reverse CM form is nonzero of level dividing $(6p)^2$, and all the period, slash and denominator estimates in that section are uniform. Indeed the variable exponent only raises roots of unity to powers and the size of the finite lattice is unchanged. For $s=[F:M]$ the traces
$$
          f_j=b_0\operatorname{Tr}_{F/M}
                (\zeta_{p+1}^{\,j}G_{-a}m),\qquad 0\le j<s ,
$$
are honest geometric homomorphisms for a common positive integer $b_0\le p^C$. Their evaluations on $P-c$ have canonical heights at most $p^C(1+H)^C$ by the degree and Laurent expansion argument of that section. This part of the argument precedes, and does not use, a multiplicity bound on the point space.

Every trace differential has short-path integral bounded by $p^C|t|$, and at least one of these integrals is nonzero. In fact the trace vectors are obtained by an invertible Vandermonde matrix from the $s$ exterior conjugates of $G_{-a}m$, and the identity conjugate has integral $G_{-a}I\ne0$. This assertion is about linear combinations of **complex integrals on the same path**; it does not algebraically conjugate the value of a transcendental integral.

The points $f_j(P-c)$ are defined over a common extension of polynomial degree, namely the compositum of the reference and actual division fields at the levels of the construction (these can be enlarged to include the fixed low factors). On this field the torsion of $A$ is killed by an integer $b_1\le p^C$ as in §3 of the same theorem: at two distinct polynomial-size primes $-1\bmod 6p$ the residue degrees are bounded since the Cartan fields are $M$ and the outside matrices square to the negative determinant. The reference satisfies $F_\ell^2=-\ell$; reduction at the two primes bounds all primary parts including those of their residue characteristics. The arithmetic Galois action on the evaluations is by $\chi$ modulo this torsion: replacing $c$ by the component cusp average is harmless by Manin–Drinfeld. Multiply by $b_1$. These are now exact $\chi$-points, and the nonzero integral still stays strictly shorter than the shortest nonzero period of $A$. Its point cannot have been torsion.

Untwisting gives a nontorsion $Q'\in B(M)$, with unchanged canonical height and logarithm norm. For complex conjugation $c_\infty$, both
$$
       Q'+c_\infty Q',\qquad [\sqrt{-3}](Q'-c_\infty Q')
$$
are rational, and at least one is nontorsion. Conjugation preserves the lattice distance (the isomorphism to the reference may change by a unit). Both combinations thus preserve (3) up to absolute factors. This proves the claim.

## 2. Linear dependence on the regulator

Here is the logarithm estimate needed for (3). All the rational twists under consideration become the same fixed $A$ over a field of degree at most six. Hence on the rational Mordell–Weil lattice there is a positive absolute lower bound for nonzero canonical heights and an absolute bound for the order of the torsion subgroup, by Northcott on $A$. In particular $\operatorname{Reg} B\gg_r1$ by Minkowski's second theorem.

Choose a basis of the free lattice with lifts $P_i$, $1\le i\le r$, satisfying
$$
             \prod_i(1+\widehat h(P_i))\ll_r\operatorname{Reg} B .
$$
Indeed take a basis of lengths bounded by a dimension-dependent multiple of the successive minima, using $\sqrt{\widehat h}$ as length. To see this, saturate the flag defined by independent successive-minimum vectors one dimension at a time. Lift a primitive generator of each new free quotient; the length of its perpendicular projection is no larger than the corresponding minimum, and its component along the previous basis can be reduced into the centered parallelepiped. This gives the length bound by induction. Now use the lower height bound and the second theorem. The same determinant estimate gives
$$
         Q=\sum_i m_i P_i\pmod{\mathrm{tors}},\qquad
                 |m_i|\ll_r\sqrt{\widehat h(Q)} .
$$
For example Cramer's rule bounds each coefficient by the length of $Q$ times the product of the other basis lengths divided by the covolume.

Identify these points with points on $A$ over the same bounded-degree field. Put $u_i$ equal to bounded principal logarithms of the basis points, and append two coordinates $\omega_1,\omega_2$ forming a period basis of the fixed curve. After multiplying $Q$ by a fixed torsion annihilator, a shortest logarithm of the result is a nonzero integral linear form $\Lambda$ in these $r+2$ coordinates. All integer coefficients are bounded by $O_r(1+\sqrt{\widehat h(Q)})$, since the logarithms lie in a bounded parallelogram. In particular $|\Lambda|\ll\|\log Q\|$.

We apply É. Gaudron, [*Formes linéaires de logarithmes effectives sur les variétés abéliennes* (2006), §§3.1–3.3, Theorem 3.1 (11)](https://lmbp.uca.fr/~gaudron/art5.pdf#page=10), in the following specific form:
$$
       -\log|\Lambda|\ll_r
       \log(2+\widehat h(Q))\prod_{i=1}^r(1+\widehat h(P_i)).       \tag{4}
$$
For precision, take the product of $r+2$ fixed principally polarized elliptic curves $A$, the linear hyperplane $W_0$ of the indicated integral linear form on its tangent space, the additional additive logarithm zero, and $H_{\rm aux}=0$ in that theorem. Its hypothesis (1) on p. 708 is sufficient; one does **not** assume independence of the tuple modulo every proper abelian subvariety, which would fail for the period coordinates. In fact a connected algebraic subgroup contained in the tangent constraint must have zero additive part, since the linear and abelian factors have no common nontrivial algebraic group quotient and the constraint is the graph of projection to the tangent quotient. Its abelian part is therefore contained in the kernel of the corresponding integral homomorphism to $A$ by the tangent inclusion. The image of the tuple under this homomorphism is the nonzero multiple of $Q$, of infinite order. Thus no positive multiple of the tuple lies in any such subgroup.

For the parameter in (9), fix $\mathfrak e=\exp(1)$, order the factors by increasing logarithmic parameters, and give the two period coordinates equal fixed positive $\log a_i$ large enough for their fixed norm bounds. For the remaining coordinates take $\log a_i=C(1+\widehat h(P_i))$ with a sufficiently large absolute $C$. In particular the **least** $\log a_i$ is constant; the integer in (9) is bounded independently of the regulator. The field degree and Faltings heights are bounded. In (8) we can take $\log b_{\rm aux}\ll_r\log(2+\widehat h(Q))$: the additive point is zero, and the height of the hyperplane in the fixed product metric is bounded by the log of the maximum coefficient plus $O_r(1)$ (use the exterior minors, proportional to the primitive coefficient vector). With $t=1$, $\varsigma_{H_{\rm aux}}=1$, zero-dimensional auxiliary group, and all factor dimensions one, (11) gives (4). Indeed the distance to the graph is at most a constant times $|\Lambda|$ by orthogonal projection, since the nonzero integral coefficient vector has length at least one in fixed coordinates.

Combining (3)–(4) proves (1), including the smaller $X$ range by the lower bound on the regulator. For integral $J$ we have $H=X\gg p^2$ by [R2061, A (2)](R2061-mixed-period-lower-bounds-and-exclusion-of-the-fixed-cubic-matching-field.md). The monotonicity of $H/\log(2p(1+H))$ then gives (2).

## 3. The two prime-supported curves

For $3\mid n$ and $[zb]=[4]$, $[2t_\pm]=[p^{\pm1}]$. The two indicated curves are exactly the corresponding rational targets up to rational isomorphism. Their positive rank follows from the all-angle theorem. To see the upper bound directly, put $F=p$ or $p^2$ and $C:Y^2=X_0^3+(F/2)^2$. Write $\phi:C\to C'$ for the quotient by the order-three point $T=(0,F/2)$ and $\widehat\phi$ for its dual. The model $y^2+Fy=X_0^3$ shows good reduction outside $3p$. In the Kummer map for $\widehat\phi$ the rational image lies in $\mathbf Q^\times/\mathbf Q^{\times3}$, unramified outside $3p$, and contains $F$ up to inversion from $T$.
 Indeed the function is $Y-F/2$, as in [the original three-isogeny descent](../notes/2026-12-07-the-original-cubic-rotation-as-a-rational-three-isogeny-selmer-class-for-every-cartan-field.md). At three its valuation away from the special points is always divisible by three: the product $(Y-F/2)(Y+F/2)=X_0^3$ and the difference of the factors is a unit. If both valuations are negative they coincide, and otherwise at most one is positive. Hence the rational image is the single line generated by $p$.

For $\phi$ the rational image is in $H^1(\mathbf Q,\mathbf Z/3)$. Restricting to $M$ is injective and gives, after identifying $\mathbf Z/3$ with $\mu_3$, anti-invariant cube classes unramified away from $3p$. The unramified assertions for both maps follow at good primes different from three by pulling back a section under a finite etale isogeny over the local integers. As $M$ has class number one and the primes above $3$ and $p$ are each unique, anti-invariance forces both valuations zero modulo three. The remaining unit group modulo cubes has dimension one. Thus $\dim C'(\mathbf Q)/\phi C(\mathbf Q)\le1$. The factorization of $[3]$ now gives
$$
   1+\operatorname{rank} C(\mathbf Q)
       \le\dim C(\mathbf Q)/3C(\mathbf Q)
       \le\dim C'(\mathbf Q)/\phi C(\mathbf Q)
                  +\dim C(\mathbf Q)/\widehat\phi C'(\mathbf Q)\le2 .
$$
This proves rank one, and (2) now bounds the canonical height of every nontorsion rational point from below as stated.
