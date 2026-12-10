# R1561. Twelve actual material preimages of a receiver normal obstruct a single target-sphere lift

**Status: proved within the stated scope.** Use the actual R1548 word0/order9 graph and its exact inner translation receiver on the same initial material. At each of four distinct inner material points the true outward normal also occurs at eleven further regular material points of that very graph. Three of the twelve shape matrices span the three-dimensional space of symmetric forms on the common tangent plane. As a consequence, at any receiver clock $1<\lambda\le8.5$, an isometric immersion of even the covered graph neighborhoods cannot have all its proper material tangent rotations of the form $Q(x)=L(N_0(x))$ for a single $C^1$ target-sphere function $L$, while realizing the genuine receiver motion. This obstruction concerns a factorization through the initial Gauss map. Rotations on separate material sheets can differ.

## The actual finite receiver

Let $F_0$ be the frozen graph in the horizontal axes of R1548. It is fully specified by the exact binary input, the stored free coefficients and polynomial constructors in that result. Let $g=D F_0^T D F_0$ and $N_0$ be its upward unit normal. On the true inner receiver use the genuine translation-surface clock of R1548. Let $F$ be an oriented isometric immersion on the relevant material neighborhoods. Its unique proper rotation $Q(x)$ sends $dF_0$ to $dF$ and $N_0$ to the consistently oriented $N$. Regard an initial tangent plane and its moving tangent plane as Euclidean planes in the same ambient space.

Suppose $Q=L(N_0)$ on these neighborhoods. Put $\Psi(n)=L(n)n$. For a normal shared by several materials let
$$
 M(n)=L(n)^{-1}d\Psi(n): n^\perp\longrightarrow n^\perp .
$$
Use the sign convention $S_0 dF_0=dN_0$ and $S\,dF=dN$. Both endomorphisms are self-adjoint. The Gauss map equation gives
$$
 B_i=L^{-1} S_i L=M(n)S_{0,i}
$$
on the $i$-th preimage. Intrinsic Gauss curvature is the same before and after an isometry. Since the initial normal is regular at the stated points, $\det S_{0,i}\ne0$, and $\det M=1$. An independent intermediate immersion or a derivative of the time clock is not required in this argument.

For a graph $(x,y,f(x,y))$, write $p=f_x$, $q=f_y$. Equal upward normal is precisely equal ordered slope $(p,q)$. All preimages then have the same graph tangent basis $(1,0,p),(0,1,q)$, first form, unit normal and its scale. Passing from their ordinary Hessians to their shape matrices in a fixed common orthonormal tangent basis is thus a single invertible congruence and a single nonzero scalar. Linear independence of three symmetric Hessians implies the same span for their genuine shape matrices.

In this common orthonormal basis write $M=\left(\begin{smallmatrix}a&b\\c&d\end{smallmatrix}\right)$ and $S_{0,i}=\left(\begin{smallmatrix}k_i&m_i\\m_i&\ell_i\end{smallmatrix}\right)$. Symmetry of $M S_{0,i}$ gives
$$
 m_i(a-d)+\ell_i b-k_i c=0.
$$
Three independent symmetric matrices imply $a=d$ and $b=c=0$. Thus $M=I$ or $M=-I$ at that normal. In particular $B_i=\pm S_{0,i}$ with the same sign on all three materials.

On the actual receiver the material second form in its separated coordinates changes from diagonal entries proportional to $f''$ and $g''$ to entries proportional to $p_\lambda f''$ and $g''/p_\lambda$ respectively, with the common factor $1/\sqrt{1+f'^2+g'^2}$. Here the $p_\lambda$ of R1548 satisfies $p_\lambda\ge\lambda>1$. Both central second derivatives are nonzero at the certified points. Consequently the moving second form is neither the initial form nor its negative. Conjugation by an arbitrary rigid placement of the receiver does not change this material statement. This contradicts $B_i=\pm S_{0,i}$ for any of the verified triples.

## Directed equal-slope witnesses on the frozen physical graph

For each exact inner point in the table, two interval evaluations enclose its target slope and its Hessian. A finite grid in the actual graph only supplies numerical starting points for other putative preimages of that exact slope. For every accepted point take the two-dimensional rational box with radius $2^{-21}$. A much smaller box of radius $2^{-37}$ encloses the value of the slope at its exact center. All these boxes lie in individual polynomial cells, after applying the prescribed even-reflection signs to the first and mixed derivatives. The only graph inversion is the already audited 128-bit R1548 directed Legendre inverse. The polynomial contributions are the joint biquintic Bernstein enclosures of that same frozen graph. No new LP or initial surface is generated.

Let $P=\nabla f(x_*)$ for the fixed exact inner material $x_*$. For an additional root candidate with center $z$, choose an invertible dyadic preconditioner $Y$ approximating $D^2f(z)^{-1}$. For its box $Z$ the source encloses
$$
 -Y(\nabla f(z)-P)+(I-Y D^2f(Z))(Z-z).
$$
Both components lie strictly inside the radius-$2^{-21}$ interval. The mapping $x\mapsto x-Y(\nabla f(x)-P)$ therefore takes the closed box into its interior; Brouwer's theorem gives an actual root for the exact $P$. The enclosed Hessian determinant excludes zero everywhere in that box. The accepted centers are pairwise separated by more than $10^{-5}$ in Euclidean norm, with the same separation from $x_*$. This is greater than twice the box circumradius. The strict positive lower bounds below concern the actual determinant of the three rows $(f_{xx},f_{xy},f_{yy})$ for one triple containing the inner point. Regularity and the implicit function theorem also give three branches on a neighborhood of that normal, shrinking it if necessary to preserve the nonzero minor.

| Exact inner material | Additional disjoint roots | Strict absolute determinant lower bound |
|---|---:|---:|
| $(3/250,21/500)$ | 11 | $4.46$ |
| $(11/500,7/100)$ | 11 | $17.25$ |
| $(1/125,1/50)$ | 11 | $2.50$ |
| $(9/500,1/20)$ | 11 | $5.88$ |

For the first input the target slope is within $10^{-9}$ of $(.0206531275,-.0181407251)$. The three directed Hessian rows in its selected triple are within $.002$ entrywise of
$$
 (1.708439,0,-.431963),\qquad
 (-4.514,-.499,3.015),\qquad
 (-3.061,-.2888,-3.390).
$$
The directed determinant test uses the full enclosures of the actual roots. It does not infer independence from these rounded rows. The twelve proven points give a lower bound on the number of preimages. There is no need to claim they exhaust the entire cap or all normal fibers.

## Physical scope and reproducibility

The true initial graph, derivative convention, support, curvature and receiver clock are those of [R1548](R1548-a-frozen-s4-strip-pays-initial-space-and-finite-curvature.md). The obstruction already holds on these genuine physical open patches. It requires no unproved connection to the remainder of a complete cap. It includes arbitrary smooth global target Hamiltonian rotations, independently of the number of angular basis functions. Materially localized lifts and fields through different normal sheets remain available.

The new producer is a4616419eb2181385ebbad2a1da17df5e3a49462 (6282 B), with unchanged R1548 directed kernel aa97d972a378418c8d50db24ff55e46d8a0bc0db (13925 B), exact source parents 5bb50c6551cce40ff8d4b75da8011db340c5c40d and d1be10381dfed898ad8a538e76741e8330bbf9ff, and frozen original archive 16362331491. Run 48490601567, trigger e949c0237af9992e9735eb162d56d231e2d01500, workflow bffd0ffccc87b84730af94ab75d6bcdf870685b7. The four original jobs are 148960269743, 148960270150, 148960270130 and 148960270146 in table order. The complete original return including every box, Hessian, archive digest and rule read is f58d9b3ca72b5a993d994f444d7979825e8bef1b (18295 B).
