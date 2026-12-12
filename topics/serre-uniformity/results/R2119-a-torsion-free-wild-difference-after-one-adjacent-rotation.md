# A principal divisor with no auxiliary Hecke neighbours

Keep $Y$, $M'$, $H=H_{Cp^k}$, $m$, $t$, $y$ and $D_y=\operatorname{Tr}_{H/M'}y$ of [the diagonal quotient theorem](R2119-a-quartic-class-number-range-for-the-diagonal-at-twice-the-attained-depth.md). Suppose $h_K>1$. Let $\tau$ generate the rotations of $M'/K$ and let $\sigma$ be any rotation of order $p$.

**Theorem (proved).** If $Q=[(\sigma-1)D_y]$ is torsion, then
$$
                       pQ=0,\qquad \tau Q=-Q.
$$
In particular the integral divisor
$$
                         (1+\tau)(\sigma-1)D_y                         \tag{1}
$$
is principal. There is no scaling by a multiple of $p$ in (1). Consequently $2t<\gamma(Y)$ suffices for a nonzero CM projection with full wild order, improving the $12t$ condition. This assertion is about the actual cyclic quotient and has no restriction on the order of its prime-to-$p$ part beyond the construction there.

## 1. Prime-to-$p$ torsion cannot contribute

Write $J=J(Y)$. For every prime $\ell\ne p$, $\sigma$ acts trivially on $J(M')[\ell^\infty]$. If some prime $r\ne\ell$ ramifies in $K$, inertia there contains a reflection on $M'$ and acts trivially on this torsion by good reduction at $r\ne p$. Indeed $Y$ is a prime-to-$r$ level modular curve and its Jacobian has good reduction outside $p$, also seen from the unramified Tate representations of its modular factors away from $p$ and the Tate prime. The normal closure of any reflection in the dihedral group contains all squares of rotations, including $\sigma$.

If $\ell=2$ or $3$ there is such an $r$: the only imaginary quadratic fields ramified solely at two or solely at three are $\mathbf Q(i),\mathbf Q(\sqrt{-2}),\mathbf Q(\sqrt{-3})$, all of class number one. For $\ell\ge5$ we give an independent argument. If the order-$p$ operator $\sigma$ acts nontrivially on the $\ell$-primary torsion, it acts nontrivially on some simple constituent of $J(M')[\ell]$ over $\overline{\mathbf F}_\ell$. Indeed the action on successive $\ell$-layers is detected on $\ell$-torsion and an operator of order prime to $\ell$ which is unipotent is trivial.

The constituent has dimension at most two. As recalled in [the wild quotient torsion theorem, §2](R2119-no-true-pole-torsion-in-a-wild-supercuspidal-quotient-over-the-original-marking-field.md), the rational Tate module of the Jacobian, after splitting the coefficient fields, is a sum of two-dimensional modular representations with cyclotomic determinant. The semisimplified reduction is independent of the lattice. A simple constituent of dimension two thus has mod-$\ell$ cyclotomic determinant. On the other hand the dihedral relation interchanges two distinct nontrivial inverse eigencharacters of $\sigma$ on the constituent under consideration. It therefore has dimension exactly two. All rotations preserve the two lines and act by inverse characters, so its determinant is trivial on $G_K$. This would put $\mathbf Q(\mu_\ell)$ in a quadratic field, impossible for $\ell\ge5$.

Now $(1+\sigma+\cdots+\sigma^{p-1})Q=0$ exactly, by telescoping on divisors. On the $\ell$-primary part just considered this operator is multiplication by $p$, a unit. Hence only $p$-primary torsion remains.

## 2. The possible order-$p$ class

Choose any $r$ ramified in $K$. It differs from $p$, so the same inertia argument on $J(M')[p^\infty]$ gives trivial action of $\tau^2$ and of an inertia reflection $s$ above $r$. In particular $\sigma$ acts trivially there. The telescoping identity now gives $pQ=0$. One cannot simply assert that $\sigma$ fixing torsion kills the difference, since the original divisor is not assumed torsion or even of degree zero.

For the CM marking $sD_y=\tau^aD_y$ for some integer $a$. Here is the orbit justification. Use the lattice of the order of conductor $C$. Complex conjugation on this lattice has projective matrix in $T\iota$ in a torus-compatible frame. After allowing the chosen involution $w$ in the quotient this is a torus translate. Every such translate is attained by CM reciprocity from the local units at $p$, up to the global units that already fix the point. Thus complex conjugation, and hence every element outside $G_K$, carries $y$ into its $H/K$ orbit. The trace to $M'$ respects this property since the two fields are Galois over $\mathbf Q$.

On divisor classes,
$$
             Q=sQ=[(\sigma^{-1}-1)\tau^aD_y]=-\sigma^{-1}\tau^aQ
                    =-\tau^aQ.
$$
If $a$ is even this forces $Q=0$ since $p$ is odd. Otherwise it gives $\tau Q=-Q$, proving (1) in either case. More generally $1+\tau^j$ works for every odd $j$.

## 3. Degree and character support

The four terms in (1) have disjoint supports: the distinct rotations give disjoint supports and $\tau$ does not belong to the order-$p$ subgroup. Its positive part has degree $2t$. Principality would give a nonconstant function of degree $2t$, proving the claimed gonality comparison. Outside the torsion case, the nonzero class projected to characteristic zero is supported on characters nontrivial on $\sigma$, precisely those with the full $p$-part $p^{k-1}$ in their order. Thus the two rank-one point spaces follow from the diagonal quotient theorem, with the separated Fourier inequalities at $k=2n$ from [the separated progressions theorem](R2119-separated-wild-fourier-progressions-and-a-one-sided-heegner-logarithm-bound.md). The exact divisor (1) is also available without any size bound whenever those projections all vanish.
