# Genuine Gersten residues for every norm angle and full Kummer specializations with both original point classes fixed

Work on the fixed CM elliptic curve and Néron lattice used for the [transverse unit graph](2026-12-14-one-transverse-cm-unit-graph-of-the-two-rank-zero-functions-gives-the-entire-original-prime-conductor-modular-symbol.md). Write $f=90$, $\mathcal O=\mathbf Z[\omega]$, $U_d=(\mathcal O/d)^\times$, $T_t=\Omega t/f$, $\chi(t)=\overline{\epsilon_{225}(t)}$, and $X_x=\Omega x/q$ for $x\in U_q$. Let $q\nmid6f$ be prime. The old group acts on all these coordinates with $\chi(u)=u$ for $u\in\mu_6$. We use additive notation for the tensor of a multiplicative group with $\mathcal O$. Thus zero in the tensor is a pair of multiplicative identities in the integral basis $(1,\omega)$.

## The true codimension-one boundary and its differential

For each primitive old mark $T=T_t$ define the Miller function $m_T$ with divisor $f([T]-[0])$. Normalize its leading Laurent coefficient at zero to one in the parameter of the marked invariant differential. It is defined over the fixed old field. With $Z=E_1^*$ one has
$$
            f^{-1}d\log m_T=(Z(z-T)-Z(z))\,dz.                       \tag{1}
$$
For a direct proof on the lattice take the $f$th power of $\sigma(z-T)/\sigma(z)$ times $\exp(\eta(fT)z)$, where $\eta$ is the real-linear quasiperiod map on the lattice span and $T$ on this line denotes a logarithm of the mark. The Legendre relation gives ellipticity, since $fT$ is in the lattice. Its logarithmic derivative is $f(\zeta(z-T)-\zeta(z))+\eta(fT)$, giving (1) for $Z(z)=\zeta(z)-\eta(z)$. The normalization changes only a multiplicative constant.

On the smooth surface $E\times E$ choose a fixed nonzero $V\in E[f]$ and $h=m_V^{-1}$. The actual function-field symbol $\{m_T(x),h(y-\omega x)\}$ has residue $m_T(x)^f$ along the graph $y=\omega x$, and $m_T(x)^{-f}$ along its translate by $V$. On $x=T$ and $x=0$ its residues are respectively $h(y-\omega T)^{-f}$ and $h(y)^f$. All of these use $f_1^{v(g_1)}/g_1^{v(f_1)}$ for the tame symbol up to the usual sign; at the generic points listed, only one entry has a nonzero valuation. Thus the graph residue is an actual element of the function field of a curve; the parallel graph and the two vertical divisors give its other boundary terms. Translate the first coordinate by any $X_x$, or equivalently substitute $m_T(z+X_x)$ in the first entry leaving the same graph factor. The graph residue becomes $m_T(z+X_x)^f$.

For an integral function $b$ of the norm angle define the global rational-function tensor
$$
 \mathcal U_{q,b}(z)=
       \sum_{x\in U_q,\ t\in U_f} b(Nx)\,\chi(t)\otimes m_{T_t}(z+X_x).
                                                                         \tag{2}
$$
The weighted actual graph residues above are $f\mathcal U_{q,b}$. Since $\sum_t\chi(t)=0$, (1) gives
$$
      f^{-1}d\log\mathcal U_{q,b}
       =\sum_{x\in U_q}b(Nx)G_{225}(z+X_x)\,dz .                       \tag{3}
$$
After taking the invariant-differential coefficient at $z=0$, this recovers each exact angular coefficient in the transverse-graph formula. Group translations, the finite additive Gauss sum and the old calibrations in that formula then recover the actual modular symbol. One can first use the integral indicator of each angle, then make every required linear combination.

A separate identity holds **prior** to regulators. Our fixed leading normalization gives $m_{uT}(uz)=m_T(z)$ for every $u\in\mu_6$: the divisors agree and $u^f=1$ removes the leading scalar. Since $N(ux)=Nx$, reindexing $(x,t)$ yields $\mathcal U_{q,b}(uz)=u\mathcal U_{q,b}(z)$. All entries are finite and nonzero at zero, because the $q$ and old orders are coprime and $x,T$ are nonzero. Evaluation there gives
$$
           \mathcal U_{q,b}(0)=0
                  \quad\text{in }\mathcal O\otimes F^\times,            \tag{4}
$$
where $F$ is any number field containing the marks and coefficient data. Indeed a primitive sixth root $u$ has $u-1\in\mathcal O^\times$. In both integral coordinates the actual product at zero is one. Thus each reduced graph-residue evaluation has trivial Kummer class. Its genuine logarithmic differential (3) at that very point can still have a unit second angular reading. This distinguishes the conclusion here from the [two independent infinitesimal entries](2026-12-14-fixed-smoothing-of-both-elliptic-dedekind-entries-and-the-relative-gersten-symbol-in-the-original-quadratic-augmentation.md): the functions in (2) are defined on an entire smooth curve.

## Complete independent specializations in two fixed point classes

For each of finitely many distinct $q$ choose any quotient of $\mathbf F_q^\times$ and include any collection of distinct angle indicators $b_j$. Write $\mathcal U_{q,b_j}$ as a pair of rational functions in the basis $(1,\omega)$; let $d$ denote the total number of these angle indicators. Take a positive integer $n$ prime to $f$. Fix a number field $F$ containing the marks, $\mu_n$, and any prescribed finite extra extension of the initial field of definition. Take two linearly independent rational points $P_1,P_2$ on the original curve, transported to the common CM model over $F$ if required. For every $M>0$ and every prescribed residue $m_0\bmod M$, there is an entire nonempty arithmetic progression of $m\equiv m_0\bmod M$ for which the $4d$ actual values of the two coordinate functions on each of $[m]P_1,[m]P_2$ generate a full
$$
                      (\mathbf Z/n)^{4d}
$$
Kummer extension of $F$. In particular one may put $n\mid M$ and $m_0=1$. Both original point classes modulo $n$ are then fixed, over every field, throughout the progression. The extra extension included in $F$ may itself contain the point-division fields.

Here is the geometric and arithmetic proof. In (2), the contribution at $z=-X_x$ cancels because the sum of $\chi$ is zero. The order at $z=T_t-X_x$ is exactly $f\,b_j(Nx)\chi(t)$ in $\mathcal O$. These labels $(t,x)$ have no collisions since their prime-to-one-another primary components determine both marks. For different $q$ the primitive nonzero $q$ components also distinguish them. Every angle occurs because the norm $U_q\to\mathbf F_q^\times$ is surjective, for both splitting types. At any one $x$ in that angle, use the old labels $t$ and $\omega t$. The integral coordinate vectors $\chi(t)$ and $\omega\chi(t)$ form a unimodular basis, since $\chi(t)$ is a unit. Therefore the two valuations isolate both coordinates of that angle with determinant $\pm f^2$, a unit modulo $n$. All other selected angles and conductors have zero valuations there.

Now on $E^2$ pull each function back by the first and second projection. Their divisorial valuation rows are disjoint vertical and horizontal copies. The preceding minors prove over the algebraic closure that the Kummer extension of the function field obtained by taking the $n$th roots of these $4d$ functions has Galois group $(\mathbf Z/n)^{4d}$. Every nontrivial cyclic quotient ramifies along one of the displayed divisors: the corresponding nonzero combination of exponents has a nonzero valuation at its precise cyclic order, by those same unimodular minors modulo each divisor of $n$. Equivalently the inertia elements at these divisors span the entire Kummer group. All nontrivial subextensions therefore ramify, also after extending constants. Normalizing $E^2$ gives a finite surjective geometrically integral cover with no nontrivial étale subcover.

Put $P=(P_1,P_2)$. Its infinite cyclic subgroup is Zariski dense in $E^2$. Otherwise the connected component of its Zariski closure is annihilated by a nonzero $E^2\to E$ after isogeny, giving a relation $\alpha P_1+\beta P_2$ torsion with $\alpha,\beta\in\mathcal O$, not both zero. Complex conjugation of the relation on the original rational model gives the conjugate coefficients. Subtracting and using rational linear independence clears their imaginary parts, and then their rational parts. This is a contradiction. Apply the translation by $[m_0]P$ to pull back the cover and apply Corvaja–Demeio–Javanpeykar–Lombardo–Zannier, Theorem 1.4, to the resulting cover and $\langle [M]P\rangle$. This yields a finite-index coset with all fibers integral. The branch divisors have only finitely many intersections with the points of our cyclic subgroup: each coordinate $[m]P_i$ takes any fixed torsion value at most once, and only at $m=0$. Shrink the coset if necessary to avoid it. Each retained fiber is a torsor over $F$ for the constant Kummer group; integrality of the fiber gives its full Galois group. This proves the progression assertion. See [Corvaja, Demeio, Javanpeykar, Lombardo and Zannier, Compositio Math. 158 (2022), Theorem 1.4](https://www.cambridge.org/core/journals/compositio-mathematica/article/on-the-distribution-of-rational-points-on-ramified-covers-of-abelian-varieties/775198D2DDCD37DC7E16DF3406EA70CB).

Thus the genuine residue functions are maximally independent on simultaneous representatives of the two original point classes, even relative to any preassigned finite field. At the fixed analytic origin all their products have exactly the value (4). This specialization result controls the extension degrees, without bounding the logarithmic *derivatives at the origin* of these functions. Obtaining a common arithmetic proportionality coefficient for those derivatives remains the open comparison.
