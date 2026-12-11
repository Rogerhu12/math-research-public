# R1859 — The logarithmic potential on the quaternary cone and its tangent correction

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-the-logarithmic-potential-on-the-quaternary-cone-and-its-tangent-correction.md)。以下保留全部证明正文。

# The logarithmic potential on the quaternary cone and its tangent correction

Let $p,q$ be distinct odd primes with $p\mid q+1$ and $p>3$. Let $k$ be a field of characteristic $p$, $F=\mathbf F_{q^2}$, and $\ell:F^\times/\mathbf F_q^\times\to k$ a nonzero additive logarithm, extended by $\ell(0)=0$. We describe a simultaneous expression for the line weights of [the fixed-level test](../notes/2026-12-11-a-weight-three-test-on-one-fixed-level-with-all-moving-primes-removed.md) on one nonsplit quaternary cone at $q$. The formulas include arguments on every one of the rational conics.

In both settings of [the fixed prime spectrum](../notes/2026-12-11-fixed-prime-tests-and-the-hecke-spectrum-of-two-weight-three-square-classes.md), take $p$ sufficiently large and $q$ sufficiently large depending on $p$. The conics are those of the prime vectors on each fixed lattice. The maps from the **whole direct sum** of their sum-zero spaces modulo constants to functions on the quadric are simultaneously injective on a proportion at least $e^{-1}$ of the stated auxiliary primes, in relative Chebotarev density. This remains true under any compatible additional finite abelian Frobenius prescription. For all sufficiently large $q$ we give the exact kernel dimension in terms of a graph of degenerate intersections, even without injectivity.

Use the projective parametrization of the isotropic lines by $\mathcal P=\mathbf P^1(F)$, and write $\mathcal C$ for any finite list of conics $C=g_C\mathbf P^1(\mathbf F_q)$, with $g_C\in\mathrm{GL}_2(F)$. At each conic take coefficients $d_C(U)$ in a $k$-vector space with
$$
                            \sum_{U\in C}d_C(U)=0 .
$$
The distinguished point $P\notin C$ gives two conjugate points in the rational coordinate of $C$, namely $g_C^{-1}P$ and its conjugate. Choose the first for the moment. If $U=g_C u$ with a representative $u\in\mathbf F_q^2$, the weight on $U$ up to a common additive constant is
$$
                 W_C(P,U)=\ell\big(\det(X_P,g_Cu)\big),              \tag{1}
$$
where $X_P$ is any representative in $F^2$. In fact the determinant on the right is proportional, by a factor independent of $u$, to the linear form in $u$ with kernel $g_C^{-1}P$. Its values on the rational lines identify them with $F^\times/\mathbf F_q^\times$ and transform under the nonsplit torus by its character on this one-dimensional quotient. This is precisely the defining logarithmic rule for the chosen eigenvalue. Reversing the choice negates the weight up to a constant since conjugation negates $\ell$. We take every weight to be zero on $P\in C$ as in the omitted shell convention.

## A common kernel for all conics

Choose representatives $X_U$ for all $U\in\mathcal P$ once. For each $U\in C$ write $g_Cu=y_C(U)X_U$ with $u$ rational. Put
$$
          L(P,U)=\ell(\det(X_P,X_U)),\qquad
          t_C(U)=\ell(\det g_C)-2\ell(y_C(U)).
$$
The diagonal of $L$ is zero. With standard affine representatives $X_U=(U,1)$ and $X_\infty=(1,0)$ the scalar $t_C(U)$ is the logarithm of the tangent direction of $C$ in this coordinate at $U$. Indeed an affine fractional linear transformation has derivative $\det(g_C)/(c u+d)^2$, and in reciprocal coordinates at infinity the sign adjustment has zero logarithm. Replacing the rational parametrization by another one leaves $t_C$ unchanged.

Write $\mathcal A(P)=\sum_{C,U}W_C(P,U)d_C(U)$ and
$$
 D(U)=\sum_{C\ni U}d_C(U),\qquad
 T(U)=\sum_{C\ni U}t_C(U)d_C(U),\qquad
 K_0=\sum_{C,U}\ell(y_C(U))d_C(U).
$$
One has the exact identity
$$
         \boxed{\qquad \mathcal A(P)=
            \sum_{U\in\mathcal P} L(P,U)D(U)+K_0+T(P) .\qquad}      \tag{2}
$$
Indeed for $P\notin C$ equation (1) expands into the first two terms. For $P\in C$ and $U\ne P$ one has
$$
           L(P,U)+\ell(y_C(U))=\ell(\det g_C)-\ell(y_C(P))
$$
since the two rational lines are distinct. The term at $U=P$ on the left is $\ell(y_C(P))$. Thus the correction needed for a constant weight on all of $C$ is exactly $t_C(P)$ at this diagonal entry. The sum-zero condition now proves (2). In particular $K_0=-\tfrac12\sum_U T(U)$.

For the standard affine representatives the row and column of $L$ at infinity vanish, and its finite block is additive convolution by $\ell$. Normalize $\ell$ to have values in $\mathbf F_p$. In a field containing the necessary roots of unity, on the additive character indexed by $\lambda\in F$ with the trace pairing, the eigenvalue is exactly $\ell(\lambda)$. At zero the sum is zero. For the character of index one sum first over the nonzero multiples of each rational direction. The result is $q$ times the logarithm of the trace-zero direction, hence zero since the square of a trace-zero element is rational. Scaling the variable for $\lambda\ne0$ gives $\ell(\lambda)$, since the character sums to $-1$ on the nonzero elements and $\ell(-1)=0$. This proves in particular $L^p=L$.

The same kernel applies to all the neighbor inputs after **reversing** the edges. For example in (7) of [the full neighbor transfer](../notes/2026-12-11-one-fixed-lattice-map-for-the-full-neighbor-trace-and-its-exact-overlap-at-every-index.md), set on each fixed $M$
$$
      B_{M,u}(P)=
          \sum_{\substack{b\in M_P\\Q_M(b)=u}}\eta(\nu_M(b))\, b
                                \quad\text{in }M/pM\otimes k .
$$
Use the unchanged old completions, so the rational vectors in the sum have a well-defined reduction. Take $d_{C_e}$ to be the covector $16(J_{e,U}-J_{e,U}^{(p)})$, with a fixed sign if the chosen ruling differs by conjugation from (1). These coefficients have sum zero by $a_q(E)=0$. The contribution before the common mass and $q\eta(q)$ factors is
$$
     \sum_U D(U)\big((L B_{M,u})(U)\big)
         +\sum_U T(U)\left(B_{M,u}(U)-\tfrac12\sum_P B_{M,u}(P)\right).
                                                                         \tag{3}
$$
This follows directly by symmetry of $L$. In particular (3) does not identify the lines on different incoming lattices without transport.

## The intersection geometry

In the two stated settings let $M$ range over the corresponding fixed lattices and write $B$ for the polar form of $Q_M$. Let
$$
         M'=\{z\in M:B(z,M)\subset2a\mathbf Z\},
               \qquad R=Q_M/a\ \text{on }M' .
$$
The form $R$ has integral inner product $B/(2a)$. All normals $e$ of the prime-vector conics are vectors of $M'$ of norm $p$ for $R$. Any additional restriction at two is retained in choosing the conics. We use each pair of signs once.

For two different normals up to sign put $t=B(e,e')/(2a)$. We claim
$$
                       0<|t|<p .                                    \tag{4}
$$
The strict upper bound follows from definiteness and the equality case of Cauchy–Schwarz. For the lower bound use the old local form
$pQ_M=-u^2-4Nvw+a n^2$ at $s=3$ in setting I and at $s=7$ in setting II, where $v_s(a)=1$. In I the condition on the polar functional forces $3\mid u$ and the cross coefficient $4N$ has valuation at least two. In II it forces $7\mid u,v,w$. Hence for any two such prime vectors the ternary part of their inner product before division by $a$ is zero modulo $s^2$. The norm equation gives $n^2\equiv p^2\bmod s$ and the inner product gives $pt\equiv n n'\bmod s$. This proves (4) even for the whole norm-$p$ shell of $M'$.

For sufficiently large $q$ the conics are distinct and pairwise nontangent, since all pair Gram determinants are nonzero integers. There are no triple intersections. Indeed three rationally independent normals have a nonsingular Gram matrix modulo large $q$, so their common perpendicular is a nonsingular line. If three belonged to a rational plane, the positive integral binary lattice obtained by intersecting it with $M'$ would represent $p$ in at least three ways up to sign. There are at most two orbits under its proper isometry group. To see this, any vector of norm $p$ is primitive. Complete it to an oriented basis with form $(p,b,c)$. Shearing the second basis vector fixes $b\bmod2p$. From $b^2\equiv\Delta\bmod4p$ and the parity there are at most two possibilities modulo $2p$ for the fixed discriminant $\Delta$. Within one such class the sheared bases give identical forms. A proper isometry beyond the two scalars would be a rotation of order four, three or six by the integral trace. A quarter turn would give a perpendicular vector of norm $p$, excluded by (4), while the other rotations would give inner product $\pm p/2$, contrary to integrality. Thus there are at most two vectors up to sign in that plane.

At any intersection $U$ of $C_e,C_{e'}$ the difference of the two tangent logarithms equals up to sign
$$
                   \ell(\alpha_t),\qquad
              \alpha_t=\frac{t+\sqrt{t^2-p^2}}{p}.                  \tag{5}
$$
Here reduction at $q$ is understood. Indeed the tangent plane of the quadric at $U$ is $\operatorname{Hom}(U,U^\perp/U)$ and the induced binary space $U^\perp/U$ is anisotropic. In projective-line coordinates its quadratic form is a scalar times the norm of $F$. This can be seen at the origin of the Hermitian model $[1,z,z^q,z^{q+1}]$, then at every point by a change of chart. The images of $e,e'$ have equal norm, and their inner product divided by that norm is $t/p$. The two tangent directions are their perpendiculars in this plane, so the ratio of representatives of the directions has norm one and trace $2t/p$ after the same perpendicular rotation is used. Its roots are (5) and its inverse, as asserted. Equivalently the two conics intersect precisely when $t^2-p^2$ is nonsquare modulo $q$, since the span of their normals must be anisotropic for its orthogonal complement to split in this nonsplit four-space.

## The full kernel

Use scalar coefficients first. At each conic the summation kills constants by the regular logarithm on the rational lines when $P\notin C$, and by definition otherwise. Form the map
$$
          \mathcal W:\ 
           \bigoplus_{C\in\mathcal C}
              \{d\in k^C:\sum_U d(U)=0\}/k\mathbf1
                   \longrightarrow k^{\mathcal P},
                     \qquad (d_C)\longmapsto\mathcal A .
$$
Make a graph $\Gamma$ on the conics with an edge between two conics if they intersect and the logarithm in (5) is zero. Let $c(\Gamma)$ count connected components including isolated vertices. For all sufficiently large $q$ depending on $p$ one has
$$
          \boxed{\quad
                \dim\ker\mathcal W
                  =2|E(\Gamma)|-|V(\Gamma)|+c(\Gamma).
           \quad}                                                     \tag{6}
$$

To prove this, let $S$ be the set of intersection points. If $\mathcal A=0$, on each $C$ the function $d_C$ is constant on $C\setminus S$. In fact the [circle separation argument, Section 2](../notes/2026-12-11-circle-sums-separate-the-true-logarithms-after-summing-every-prime-vector-of-a-fixed-lattice.md) applied at any point of $C\setminus S$ pairs it with all but a bounded number of other points by a circle disjoint from all other conics and having nonzero direction logarithm. The sum on that circle reads the difference of the two coefficients times a unit. Any two starting points have a common allowed partner when $q$ is sufficiently large. The argument uses only the fixed finite arrangement with the transversality just proved. Subtract a constant on each conic to obtain a unique representative supported on $S$, still of sum zero since $p\mid q+1$.

Now (2) implies that the logarithmic potential of $D$ is constant off $S$. Choose infinity outside $S$. This forces $D=0$. Otherwise apply a linear functional over $\mathbf F_p$ to obtain scalar coefficients $d_U\in\mathbf F_p$ not all zero, taking $\ell$ normalized as before. Lift the $d_U$ to integers between zero and $p-1$. The polynomial
$$
                         \prod_{U\in S}(X-U)^{d_U}
$$
then has constant logarithm off its roots and $S$, hence constant value under a multiplicative character of order $p$ on $F^\times$ off $S$. The kernel of such a character is the kernel of $\ell$ since $F^\times$ is cyclic. This contradicts the Weil character sum bound $O_{p,|S|}(q)$ over $F$, as one multiplicity is not divisible by $p$ and $|S|$ is bounded for fixed $p$. Equation (2) now gives $K_0=0$ off $S$ and $T=0$ on $S$. Conversely $D=T=0$ suffices by the formula for $K_0$.

At each intersection exactly two conics occur. Their two coefficients must sum to zero, and the sum weighted by the two tangent logarithms must vanish. They therefore both vanish unless the pair is an edge of $\Gamma$. On an edge there are two independent opposite assignments, one at each of its intersection points, before imposing the sum-zero condition at each conic. The latter is the oriented incidence matrix with each edge column repeated twice. Its rank is $|V(\Gamma)|-c(\Gamma)$ by a spanning forest. This proves (6). The same calculation applies coordinatewise to vector-valued assignments.

## Simultaneous auxiliary choices

For all the lattices together take every field $F_t=\mathbf Q(\sqrt{t^2-p^2})$ in (5). There are at most $p-1$ of them by (4) and the symmetry in $t$. The prime $p$ splits in each, since $p\nmid t$. The element $\alpha_t$ has norm one and is a unit away from $p$. At the two primes over $p$ the valuations are $1,-1$ in some order, since the numerator with one sign is a unit there and the product of the two signed numerators is $p^2$. In a common field $F_t$ all these elements therefore agree up to inversion and a root of unity by the imaginary quadratic unit theorem. Use one representative $\alpha_F$ per distinct field.

Put $H=\mathbf Q(\mu_{pL},F_t\text{ for all }t)$ with $L$ as in the fixed prime spectrum. The classes of the $\alpha_F$ in $H^\times/H^{\times p}$ are linearly independent. Each is nonzero by the valuation at a prime above $p$, since the ramification index in $H$ is $p-1$. The lines have different quadratic characters under $\operatorname{Gal}(H/\mathbf Q)$ by the norm-one condition, and this group has order prime to $p$ for large $p$. Thus
$$
      H'=H(\sqrt[p]{\alpha_F}\text{ for all }F)
$$
has the full product of the Kummer coordinate groups over $H$. This is Galois over $\mathbf Q$ since every conjugate of a generator downstairs equals it or its inverse. Moreover $H'\cap\mathbf Q^{\rm ab}=H$. Indeed an automorphism of $H$ acting nontrivially on $\mu_p$ but trivially on the other displayed fields exists by ramification at $p$. Its lift acts on every Kummer coordinate by the same nontrivial scalar. Hence the entire Kummer subgroup lies in the commutator.

Fix any compatible auxiliary congruences as above, and even any additional abelian Frobenius data. Refine these first to one Frobenius $\sigma$ in $H$. It inverts $\mu_p$ and has order two by the chosen residues. Choose an involutive lift to $H'$ by the odd order of the Kummer kernel. On the coordinate for $F$ its conjugation action is the product of the signs on $\mu_p$ and on $\alpha_F$. For the fields inert at $\sigma$, exactly the fields of the intersecting pairs, this product is $+1$. Therefore as the lift is multiplied by arbitrary Kummer elements, the square of the resulting lift ranges uniformly and independently on these inert coordinates, by multiplication by two. The other coordinates of the square are trivial. The added abelian data do not change this distribution by the maximal abelian subfield assertion.

At a prime with such Frobenius the square acts at the residue field of size $q^2$ over the selected prime of $H$. On an inert coordinate its Kummer value is the reduction of $\alpha_F^{(q^2-1)/p}$. This is nontrivial exactly when $\ell(\alpha_F)\ne0$. Zero versus nonzero is unchanged under conjugation and under all the root and inversion choices. Chebotarev thus gives probability
$$
                   (1-1/p)^r\ \ge\ \exp(-1)
$$
of avoiding every degenerate intersection simultaneously, where $r\le p-1$ counts the distinct inert fields in this refinement. The inequality follows from $\log(1-x)\ge-x/(1-x)$. Averaging over the refinements preserves the lower bound. Equations (5) and (6) prove simultaneous injectivity. The dual maps onto the corresponding dual direct sums are then surjective.

One may additionally keep the simultaneous $T_q$ invertibility of the fixed prime spectrum, with relative proportion at least $\exp(-1)-O(1/p)$ by its trace estimate and a union bound. The arbitrary linear inputs in the surjectivity conclusion do not replace the actual vectors $B_{M,u}$ in (3). The remaining issue is nonvanishing of their specified weighted pairings after the full lattice sum.