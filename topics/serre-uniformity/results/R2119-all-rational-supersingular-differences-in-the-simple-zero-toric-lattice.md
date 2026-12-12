# All rational supersingular differences lift to the integral simple-zero toric lattice

Let $p>73$ be prime with $p\equiv1\bmod4$. Write $X=X_{\rm ns}^+(p)$, $J=\operatorname{Jac}X$ and take the Heegner quotient $A$ of [R45](R45-heegner-quotient-integral-directions.md), consisting of all systems with $L'(f,1)\ne0$. We also use the corresponding abelian subvariety $A'\subset J$, the connected image of an integral multiple of the rational Hecke projector $e_A$. Write $S$ for the geometric supersingular set, $F$ for the permutation by $p$-power Frobenius and $R=S^F$. In [integral path coordinates](R2119-the-integral-hecke-action-on-the-two-centre-graph-by-moving-target-divisors.md) put
$$
 H=\mathbf Z[S]^0,\qquad H_A=e_A H_{\mathbf Q},\qquad
 \Lambda_A=H\cap H_A,\qquad W=\mathbf F_2[R]^0 .
$$
Superscript $0$ means kernel of degree. Frobenius here refers only to the permutation, without an orientation sign. It commutes with Hecke by the integral graph formula, so preserves $H_A$.

**Theorem (proved).** Reduction at the rational coordinates gives a surjection
$$
                 (\Lambda_A)^F\longrightarrow W .
$$
In particular at least $h(-4p)/2-1$ geometric toric systems with permutation sign $+1$ belong to the simple-zero quotient. For every $r_0\in R$, the functionals $u\mapsto u_r$ for $r\in R-\{r_0\}$ on $(\Lambda_A)^F$ are jointly surjective over $\mathbf Z_2$ after extension of scalars. If $b$ is an integral $F$-fixed vector in the complementary rational toric space, its coordinates on $R$ are constant modulo two.

## 1. A lift before symmetrizing

For $r\in R$, take any good lift over $\mathbf Z_p$ of a corresponding curve over $\mathbf F_p$. Its Frobenius $\pi$ is nonscalar on the two-torsion. Otherwise $(\pi-1)/2$ would be an integral endomorphism of norm $(p+1)/4$, impossible here. By [odd-class approximation](R2119-odd-class-cm-points-approximate-every-good-supersingular-lift.md) and [its Frobenius refinement](R2119-the-entire-prime-to-p-hecke-orbit-of-a-good-lift-modulo-frobenius-norms.md) there is a maximal-order CM orbit divisor $Z_r$ of odd degree $h_r$ from a field inert at $p$ whose specialization column $v_r$ is $F$-fixed and has rational coordinates $[r]$ modulo two. In fact all sections are unramified at $p$, with exactly one Frobenius-fixed member having reduction $r$ and all others paired.

For $r,s\in R$ set
$$
       P=[h_s Z_r-h_r Z_s]\in J(\mathbf Q),\qquad
       y=h_s v_r-h_r v_s\in H^F.
$$
By the Gross–Zagier implication for the [maximal-order CM traces](R2119-many-disjoint-simple-central-zeros-at-each-individual-inertia-label.md) the image of $P$ in $(J/A')(\mathbf Q)$ is torsion. Indeed subtract the degree times a common cusp in both traces, and use that a nonzero projection modulo torsion requires a nonzero central derivative. For every odd prime $l\ne p$ put $D_l=T_l-1-l$. Then
$$
                             D_lP\in A'(\mathbf Q).
$$
The quotient has good reduction at $l$, inherits Eichler–Shimura and hence has $T_l=1+l$ on its rational reductions. Specialization is injective on rational torsion, including the $l$-part by the formal logarithm over $\mathbf Z_l$ for odd $l$.

By the [half-period calculation](R2119-dyadic-class-separation-and-affine-rank-of-the-actual-bad-height-targets.md) the Jacobian skeleton class of $P$ in $H_{\mathbf R}/H$ is $y/2$ modulo $H$. Each CM section meets a multiplicity-one leaf and retracts, up to a tree, to the associated midpoint. By [functoriality on cycles](R2119-the-integral-hecke-action-on-the-two-centre-graph-by-moving-target-divisors.md) the class of $D_lP$ is $(D_l y)/2$. It also belongs to the image of $(H_A)_{\mathbf R}$ there. To see this without any saturation assertion about the skeleton of a quotient, write $D_lP=N e_A Q$ for some $Q\in J(\mathbf C_p)$ with $Ne_A$ an actual endomorphism of image $A'$, and retract. Consequently some $z\in\Lambda_A$ satisfies
$$
                           z\equiv D_l y\pmod {2H}.
$$
Indeed twice a representative in $(H_A)_{\mathbf R}$ is integral by this congruence and thus belongs to the rational subspace $H_A$. Since $D_ly$ is $F$-fixed, $(z+Fz)/2$ belongs to $(\Lambda_A)^F$ and has **exactly** the rational coordinates of $z$.

## 2. The missing Eisenstein block

The reduction map $H^F\to W$ is surjective by differences of rational vertices, and lands in $W$ since all other coordinates occur in pairs. It is Hecke equivariant for the Brandt action on the Frobenius quotient modulo two. The quadratic signs disappear there and paired columns have even contributions at every rational row. Write $V\subset W$ for the image of $(\Lambda_A)^F$. It is stable under the full good Hecke algebra. We have just shown that
$$
                          D_l W\subset V \qquad(l\nmid 2p).
$$

Recall the [class group description](R2119-dihedral-residual-support-on-the-rational-supersingular-locus.md). Put $C=\operatorname{Cl}(\mathbf Q(\sqrt{-p}))=C_2\times C_o$ with $C_2$ cyclic dyadic and $C_o$ odd. In $\overline{\mathbf F}_2[C]$ the rational vertices are the disjoint pairs $[a]+[c/a]$ for a fixed nonsquare $c$. Odd split prime operators act by $b+b^{-1}$ with every class $b$ available, by the prime ideal theorem in classes. Hence the odd-prime Eisenstein primary part comes only from the trivial $C_o$-character. Also $T_2$ acts as the permutation induced by the ramified ideal above two. Indeed only Frobenius-stable lines contribute modulo two, there is one since Frobenius is nonscalar, and the line is the common kernel of that ideal. Its square acts trivially. Thus the only possible support of $W/V$ is the full maximal ideal
$$
                     (2,T_l-1-l:l\ne p).
$$

If $p\equiv5\bmod8$, the ramified ideal at two has genus character $(2/p)=-1$ and order two, so $|C_2|=2$. Here one can use the character $(N\mathfrak a/p)$ on ideals prime to $p$, trivial on principal ideals by the norm form. The projection of every pair to $\overline{\mathbf F}_2[C_2]$ is the same sum of both elements. Thus $W$ has zero trivial-odd component.

If $p\equiv1\bmod8$, the full dyadic Eisenstein idempotent in the completed integral good Hecke algebra on $J$ has image in $A$ up to isogeny by [full Eisenstein support](R2119-no-missing-dyadic-eisenstein-lift-for-any-rational-source.md). On $H^F\otimes\mathbf Z_2$ its image therefore lies in $(\Lambda_A)^F\otimes\mathbf Z_2$, by intersection with a rational subspace. Applying it to the surjection onto $W$ gives the entire Eisenstein part inside $V$. This proves the theorem's surjection in both cases.

Deleting any one rational coordinate now gives the asserted dyadic surjectivity by Nakayama. The number of rational vertices is $h(-4p)/2$ by the same class group description. Each toric system contributes one dimension to graph homology by prime-level multiplicity one and the integral graph formula. Finally the complementary space is orthogonal for $\sum_i w_i u_i b_i$, with $w_i=|\operatorname{Aut}(E_i)|/2$ odd, by Hecke self-adjointness. For $F$-fixed vectors the paired terms disappear modulo two, giving the last assertion by orthogonality to all of $W$.

This concerns the linear toric lattice. In the quadratic height tests the coordinates enter through squares, so the surjection alone does not give separation of every pair of height targets.
