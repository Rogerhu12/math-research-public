# The last possible wild torsion class vanishes

Use [the diagonal marking](R2119-a-quartic-class-number-range-for-the-diagonal-at-twice-the-attained-depth.md) with $n=1,\ k=2$, including the whole square-free shallow-pole conductor $C$. Assume $h_K>1$. Write $D=D_y$ and let $\sigma$ have order $p$ in the rotations of $M'/K$.

**Theorem (proved).** If $Q=[(\sigma-1)D]\in J(Y)(M')$ is torsion, then $Q=0$. In particular $t<\gamma(Y)$ suffices for a nonzero full wild CM projection. The vanishing assertion itself has no upper bound on $t$.

## 1. A cyclic map with just the cusps as branch points

Let $X$ be the projective frame quotient at $p$ by the reduction of the involution $w$ used for $Y$. There is a rational map $\pi:Y\to X$. On choosing one of the two projective components at the upper level, $X$ becomes a component of the projective frame curve at $p$, geometrically $X(p)$, and $Y$ the quotient of the corresponding upper component by $U$. This identification works because $w$ exchanges the components.

The first principal kernel modulo scalars is $\mathfrak{sl}_2(\mathbf F_p)$ additively. Quotienting by $U$ kills the plane of antilinear maps, leaving the trace-zero Cartan line. In particular $\pi$ is geometrically cyclic of degree $p$, generated on this component by a last-step Cartan translation $s$. The unipotent stabilizer above every cusp contributes a nonzero nilpotent to the first principal kernel. No such vector belongs to the plane, since every nonzero antilinear map of the residue field is invertible. Thus all
$$
                              N=(p^2-1)/2
$$
geometric cusps are totally ramified. There is no other branch point since the interior elliptic stabilizers have order prime to $p$. The deck group is normalized by Galois, which at most inverts $s$.

## 2. The compensating inertia action

Choose the component containing a lift of the seed. Every point in the trace defining $D$ lifts to that same component before dividing by $w$. Indeed the field of the frame modulo $U$ over $K$ is still $H_{Cp^2}$ by the same stabilizer calculation. The determinant square class on the CM orbit factors through $M'$. Here are details for the latter assertion. On a CM-compatible lattice the projective Galois action between frames uses local units at $p$ when the underlying lattice class is fixed. On inertia at $p$ its determinant square class is the norm square class and factors through $T/T[b]$, since $m$ is even. Globally the quadratic determinant character over $K$ is the cyclotomic square class, which also factors through the **actual** projective diagonal modulo $T[b]$ by the determinant-one condition on $U$ and the same evenness. Hence it is trivial on $G_{M'}$.

For $g\in I_p\subset G_K$, denote by $u_g$ its CM local unit modulo $p^2$, with convention that its action on the seed frame is right multiplication by $u_g$. This is projectively defined by reciprocity. Choose the unit via local reciprocity, so that its norm is the cyclotomic character modulo $p^2$. Equivalently use the inverse of the local Artin unit in the arithmetic convention. Units so obtained range over the whole unit group. There are no extra global units since $h_K>1$. Right translation commutes with Galois on the two-component curve modulo $U$. As the CM orbit there is abelian over $K$, the same right translation describes $g$ on every summand of the lifted trace. In particular we may and do choose $s$ so that
$$
                                 \sigma D=sD.
$$
Indeed the last-step units map isomorphically onto the subgroup of order $p$ in the actual quotient. They have square determinant.

Act on the chosen component by $g$ followed by right translation by $u_g^{-1}$. The composite preserves the component, fixes $D$ and commutes with $s$, hence fixes $Q$. Its permutations of the cusps are transitive. To see the exact action, normalize a level-$p$ frame $\alpha$ to a fixed Weil exponent using a scalar, uniquely up to sign. On the Tate curve label a cusp by $v\in\mathbf F_p^2\setminus\{0\}$ modulo sign with $\alpha(v)=\zeta_p$ in the multiplicative subgroup. These labels classify the cusps by the unipotent stabilizer. Under the composite the frame is $g\alpha\circ u_g^{-1}$, already normalized by the norm identity. Hence the new label is
$$
                        \chi_p(g)^{-1}u_gv=\bar u_g^{-1}v.
$$
Here $\chi_p$ denotes the mod-$p$ cyclotomic character and the bar conjugates the residue field. One such permutation is a single $N$-cycle.

## 3. Invariant classes

We record the precise descent argument over $\overline{\mathbf Q}$. Every $s$-invariant class in $\operatorname{Pic}(Y)$ has an invariant divisor representative. For a representative $B$ write $(s-1)B=\operatorname{div} f$. The norm of $f$ is constant and can be scaled to one, so Hilbert 90 gives the assertion by changing $B$ by a principal divisor. An invariant divisor off the ramified cusps is pulled back from $X$, and $p$ times each ramified cusp is also a pullback. Consequently there is an equivariant surjection
$$
 \mathbf F_p^{\,N}\longrightarrow
 \operatorname{Pic}(Y)^{s}/\pi^*\operatorname{Pic}(X)
$$
using the ramified cusps, with degree modulo $p$ given by summation. We require no independence of the cusp images. A class fixed by the compensating action is represented in this quotient by a constant vector, by averaging any vector over the $N$ powers of the indicated permutation. Since $p\nmid N$, in degree zero its image is zero.

Also $\pi^*$ on the Picard group is injective. A function with divisor a pullback is an eigenfunction of $s$. At a ramified point its order is divisible by $p$, so comparison in a local parameter gives trivial eigenvalue. The function descends, proving injectivity.

By [the wild difference theorem](R2119-a-torsion-free-wild-difference-after-one-adjacent-rotation.md), $pQ=0$ and $\sigma Q=Q$ in the torsion case. The chosen inertia lift of $\sigma$ commutes with $s$ on the component and acts by $s$ on $D$, hence $sQ=Q$. We obtain $Q=\pi^*Q_0$ uniquely with $Q_0\in J(X)[p]$. By rationality and injectivity $Q_0$ transforms just as $Q$ does. Rotations act by signs and an inertia reflection fixes it by that theorem. If nonzero, it spans a Galois line unramified away from $p$ by good reduction. Its character is therefore trivial or the quadratic character $\epsilon_p$ of conductor $p$.

## 4. Neither character occurs downstairs

All weight-two systems on $X$ have trivial central character and level $p$ or $p^2$. For clarity, the local representation has invariants by the principal congruence subgroup of level $p$. Among them is a nonzero vector fixed by the diagonal units. Indeed if the upper unipotent over $\mathbf F_p$ acts nontrivially, sum the translates of a nontrivial eigenvector by $\operatorname{diag}(a,1)$ over $a\in\mathbf F_p^\times$. They lie in distinct eigenspaces and the center acts trivially. Otherwise the finite action factors through determinant. In this latter case a vector transforms by a determinant character, giving a spherical vector after a tame twist. This would yield a weight-two level-one form when the center is trivial, since the determinant character is then quadratic or trivial. The resulting diagonal invariance in the former case gives $K_0(p^2)$ invariance after conjugation by a diagonal matrix of ratio $p$: the two off-diagonal entries can both be made divisible by $p$. The argument also applies after twisting by $\epsilon_p$, which preserves principal-kernel invariance.

By the modular decomposition of the rational Tate module and independence of semisimplified reduction from the lattice, the line would occur in a residual two-dimensional system with cyclotomic determinant. Twisting by $\epsilon_p$ if necessary, we get a normalized newform of level $p$ or $p^2$ with $a_\ell\equiv1+\ell$ at every $\ell\ne p$. This is impossible at $p^2$ by [the level-square Eisenstein exclusion](R2119-no-residual-eisenstein-system-in-characteristic-p-at-level-p-squared.md).

For completeness here is the prime-level version. Put $k=p-1$ and $G=E_k(z)-p^kE_k(pz)$. Trace $fG$ to level one without dividing by the degree. At infinity $G\equiv1$, and at the opposite cusp $G|_k S=E_k(z)-E_k(z/p)$ is divisible by $p$, whereas $f|_2 S=\pm p^{-1}f(z/p)$. The sum over the $p$ translations therefore vanishes modulo $p$. The resulting weight-$(p+1)$ cusp form reduces to $f$ at infinity. Add $24$ times this reduction to $\overline E_{p+1}$ to get a form $F$ with constant one and expansion in $q^p$, by the good Hecke recurrence and the Eisenstein congruence in the level-square proof. The rational function $F^{p-1}/H^{p+1}$ on the $j$-line, with $H$ the Hasse invariant, has zero differential by its expansion, hence is a $p$th power. At every simple Hasse zero on the modular stack we get
$$
                (p-1)\operatorname{ord}F-(p+1)\equiv0\pmod p .
$$
Thus $H^{p-1}$ divides $F$, impossible by weight. This excludes the last case and proves $Q=0$.

Finally $(\sigma-1)D$ has disjoint positive and negative parts of degree $t$ by the exact field of definition of the CM marking. Its principality violates $t<\gamma(Y)$, giving the claimed support.
