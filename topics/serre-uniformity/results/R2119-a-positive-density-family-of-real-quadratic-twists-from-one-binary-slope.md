# A positive-density family of real quadratic twists from one binary slope

Let $p>67$ be inert in $K=\mathbf Q(\Pi)$, $\Pi^2=-2$, with $p\equiv2\bmod3$. Use a split Steinberg fundamental Eisenstein form $f$ and the integral quotient $\mathcal A$ of the binary curve $Y$, with $B(P)=\varphi([3P-r^*r(P)])$ for the binary forgetful map $r$. Use the fine slopes $M(e)$ in a primitive dyadic cocharacter coordinate over $R=\mathcal O_{K_f,\lambda}$. Let $e_\infty$ on $C:y^2+y=x^3$ be the marking defined by the Frobenius involution $\Pi_F$, and put $2h=M(e_\infty)$. Here $h$ is integral by [the common slope calculation](R2119-a-common-slope-for-the-ramification-orbit-and-the-second-quadratic-cm-lift.md). Use $q$ for a period generator and $n=\operatorname{ord}_2 q$. Assume $h\notin2R$.

**Theorem.** For every good prime $\ell\equiv3\bmod8$ with $a_\ell(f)$ a unit at $\lambda$, the twist $\mathcal A^{(2\ell)}$ by $\mathbf Q(\sqrt{2\ell})$ has an explicit rational point of infinite order. Its local Kummer class at two on the $\lambda$-component of the two-torsion, projected to the period quotient, is
$$
                          (a_\ell(f)-2)(h/n)[2\ell].                   \tag{1}
$$
In particular $n$ is a unit and the point is primitive at $\lambda$ if $h$ is a unit. The indicated set of primes has natural density $(1-1/N)/4$, $N=(p+1)_{\rm odd}$. If $p$ does not divide the ordinary class number of $\mathbf Q(\sqrt{2\ell})$, the twist has rank exactly one over $K_f$.

## 1. The two halves of an isogeny orbit

Use $E_0:y^2=x^3+4x^2+2x$ of invariant $8000$ with CM endomorphism $\alpha$ acting on differentials by $\Pi$. Its binary subgroup is $\ker\alpha$ and its canonical $p$-marking is the projective involution of $\alpha$. Both descend to $\mathbf Q$. Write $P_\infty$ for this rational marked point of $Y$. Its image under $B$ vanishes on the completed $\lambda$-component by [the split Steinberg rank bound](R2119-split-steinberg-local-conditions-and-localized-class-group-rank-bounds.md) and absence of rational $\lambda$-primary torsion by inertia at $p$.

The prime $\ell\equiv3\bmod8$ splits in $K$. In an eigenbasis for $\alpha$ on $E_0[\ell]$ omit its two eigenlines. Partition the other lines, indexed by $v\in\mathbf F_\ell^\times$ in slope coordinates, according to the squareclass of $v$. For such a line $D$ let $P_D$ be the quotient of $P_\infty$ by $D$, transporting the two labels. Then $w_2 P_D=P_{\alpha D}$. Indeed $\alpha$ induces the binary isogeny from $E_0/D$ to $E_0/\alpha D$, carries $E_0[2]$ onto its own kernel and preserves the canonical $p$-marking. Multiplication by $\alpha$ exchanges the two parts since its eigenvalue ratio is $-1$, nonsquare modulo $\ell$.

The quadratic character permuting these parts over $\mathbf Q$ is the one for $\mathbf Q(\sqrt{2\ell})$. On $G_K$ the matrices are diagonal, and the squareclass of the coordinate ratio is the squareclass of the determinant. This gives the Legendre character of the cyclotomic determinant, cutting out $\mathbf Q(\sqrt{-\ell})$ on restriction to $K$. Complex conjugation interchanges the two eigenlines and has determinant $-1$. Hence the product of its two off-diagonal entries is one and it acts on the index by $v\mapsto c^2/v$, preserving the parts. Of the two extensions from $G_K$ it is therefore the character of the real quadratic field.

Define
$$
                   X_\ell=\sum_{v(D)\ \mathrm{square}}
                                  (B(P_D)-B(P_\infty)).
$$
The sum is rational over this real quadratic field. Its conjugate is its negative since $w_2$ acts by minus one on differences and fixes $P_\infty$. This defines an actual rational point on the twist. The subtraction does not change its completed component.

## 2. Slope and period computations

Identify the good special fiber so that $\alpha$ reduces to $\Pi_F$ as in [the CM sign calculation](R2119-the-first-and-fifth-binary-coefficients-from-the-trace-at-three.md). The nonidentity point of $\ker\alpha$ has fine parameter valuation $1/2$ by the formal endomorphism with linear coefficient of valuation $1/2$ and unit quadratic coefficient. Each $\ell$-isogeny transports this fine binary parameter preserving its valuation since it has unit formal derivative. Denote the special target marking by $e_D$. For the two eigenlines the target marking is $e_\infty$ up to special automorphism, since those isogenies are induced by generators of the two principal primes of norm $\ell$ in $\mathcal O_K$. For the remaining lines the slopes in each pair $D,\alpha D$ agree, since on the good special fiber $\alpha$ acts by Frobenius and the target torus is split. The slope Hecke identity consequently gives
$$
                 (a_\ell(f)-2)2h=2\sum_{v(D)\ \mathrm{square}}M(e_D).
$$
This follows directly by taking slopes in the Hecke identity on differences of points of the fine annulus. Each subgroup is an étale label, the odd isogeny preserves the fine parameter up to a unit and commutes with binary forgetting. This includes $\ell=3$ by choosing a lifted three-line on the target independently of the kernel.

Write $T_\ell$ for a toric lift of the completed point over the local quadratic field. It exists by split uniformization with constant period lattice. Its norm is a period $q^j$, $j\in R$. In the valuation calculation each fine lift differs from the corresponding half-slope by an integral constant, and passage to a common lift only adds period valuations. This uses the unramified fields of definition of the special annuli, as in [the total slope calculation](R2119-a-total-slope-bound-for-all-embeddings-over-a-fixed-fundamental-type.md). The reference point has integral half-slope $h$. Thus
$$
          jn=2\operatorname{ord}_2 T_\ell\equiv(a_\ell(f)-2)h\pmod{2R}.
$$
One computes in integral torus coordinates first, projecting linearly afterwards.

To see that $n$ is a unit, use the second binary fixed point on the same annulus. The common slope calculation gives it parameter $-2$ and toric value $(-1)^h$, using the coarse coordinate which has the rational point at $2$. This gives a nonzero ramification difference since $h\notin2R$ and the period lattice has no torsion. By [the sign comparison](R2119-opposite-steinberg-signs-and-the-ramification-module-at-two.md) the residual system is the induction from $K$ of the odd ray character of order $N$. On the local group at two it is the nontrivial transvection through $[-2]$, so the period class is a nonzero residue multiple of $[-2]$. Its valuation $n$ is consequently a unit.

The period projection of the Kummer class of $X_\ell$ on the twist is $j[2\ell]$ modulo two. Indeed halving the torus lift, on the outer coset the twisted action inverts the lift, requiring correction by $j$ half-periods. On the subgroup fixing the local quadratic field no period correction occurs. This proves (1). Its nonvanishing follows from $h\notin2R$ since $a_\ell(f)-2$ and $n$ are units. There is no rational $\lambda$-primary torsion on the twist by inertia at $p$, so the point has infinite order. If $h$ is a unit the projection is already nonzero on reduction modulo $\lambda$.

## 3. Density and rank

A rational prime $\ell\equiv3\bmod8$ has unit trace exactly when the odd ray character at a prime above it differs from one. Over $K$ the ray extension of order $N$ is disjoint from $\mathbf Q(\zeta_8)$ by oddness. For the Chebotarev count, the condition on the cyclotomic restriction prescribes one of the four classes over $\mathbf Q$. The prime already splits in $K$ and on the cyclic odd factor every element except the identity is allowed, a condition stable under inversion. This gives the density in the theorem.

Finally $p$ is unramified in $\mathbf Q(\sqrt{2\ell})$ and this field has exactly one dyadic place. If $p$ does not divide its class number the split Steinberg rank bound gives at most one over the coefficient field, attained by the point just constructed.
