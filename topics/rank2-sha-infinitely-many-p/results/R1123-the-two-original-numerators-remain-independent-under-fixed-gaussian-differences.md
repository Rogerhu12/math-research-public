# R1123. The two original conductor-800 numerators are independent under finite Gaussian differences

**已证明。** 同一原conductor800的两条真实模参数化在任何有限固定Gaussian差分群环上自由；同一行不同角须模去原μ₄重合。由真实Jacobian同态的正定高度矩阵，每个固定双行角集合在所有充分大高度的实际代数点上仍End(A)独立，允许关系系数随点任意变化。此结论不把原完整平均后的Euler积分改成单节点值。

Use the actual two maps \(F_{137}, F_{219}\) to \(A:y^2=x^3-5x\) in R67, with their original marked square centers. Transfer the \(b=3\) chart to the \(b=1\) chart as there. Passing from \(X_1\) to \(X_3=27X_1\) commutes with every scalar Gaussian rotation. Let \(J_1,J_2\) denote the centered Abel primitives on the common chart and \(P_\gamma\) pullback by an original marked Gaussian rotation. We consider constant algebraic Laurent polynomials in finitely many globally fixed rotations. If a rotation changes a determinant component, one first keeps the full finite vector with its actual translated markings.

**Theorem.** Suppose the angles \(\gamma_1,\dots,\gamma_r\) are multiplicatively independent modulo roots of unity. On the original common component,
\[
 Q_1(P_{\gamma_1},\ldots,P_{\gamma_r})J_1+
 Q_2(P_{\gamma_1},\ldots,P_{\gamma_r})J_2=0
 \quad\Longrightarrow\quad Q_1=Q_2=0 .
\]
Here the operators at the displayed component act by their actual scalar-angle marked substitutions, as in R13. In a redundant family the same statement holds after combining the coincident characters on the supported \(4\mid m\) powers.

**The two finite-place types.** Differentiate the proposed relation. The two functions become actual modular differentials in \(\pi_A={\rm AI}_{\mathbf Q(i)}^{\mathbf Q}(\rho\theta_5)\) on a common level. A rational Gaussian rotation acts on these vectors by right translation by its finite torus element, with the inverse convention if the fractional linear substitution is chosen inversely; this follows by left rational automorphy, including the Jacobian on the differential. All these finite torus translations commute.

At 137 the split torus is diagonal in the local Gaussian eigenbasis. For \(u\in\mathbf Z_{137}^{\times}\), put \(t_u=\operatorname{diag}(u,1)\) in that basis, trivial elsewhere. The genuine R67 \(F_{137}\) vector has Kirillov function supported on units and proportional there to the quadratic character of \(\mathbf F_{137}^{\times}\). Right action by \(t_u\) scales it by \((u/137)\), since the unramified Whittaker and modulus factors are one at units. The \(F_{219}\) vector at 137 is spherical, so \(t_u\) fixes it. In transporting the charts, the two square elliptic lattices have maximal Gaussian order at 137; their choices of integral local basis preserve the compact integral group. The \(F_{137}\) character is taken in its own split torus, and the \(F_{219}\) spherical assertion holds for the integral units in that torus. Equivalently one may use the original torus marking of R67 from the outset. All the Laurent-polynomial translates preserve these two types.

**Restriction to one determinant component.** Choose a common finite level fixing both differential vectors and all finitely many translates in the relation. The connected components are indexed by the finite determinant quotient \(C\), using positive rational determinants at infinity. The characteristic function of a chosen component \(c\) is
\[
 {\bf1}_c(g)=|C|^{-1}\sum_{\eta\in\widehat C}
        \eta(c)^{-1}\eta(\det g).
\]
Multiplication by \(\eta(\det g)\) sends the cuspidal representation \(\pi_A\) to \(\pi_A\otimes\eta\); for an odd finite character the archimedean sign is understood before restricting to the positive half. Projection of this sum to the \(\pi_A\) summand retains precisely its self-twists. The only possibilities are 1 and the Gaussian quadratic character \(\chi_{-4}\). Indeed restrict the CM Galois representation to \(G_{\mathbf Q(i)}\), where the two characters are \(\psi,\psi^c\). Their ratio has infinite order by their different infinity types. A finite-order twist preserving this pair is trivial on \(G_{\mathbf Q(i)}\), so factors through the group of order two. In particular each retained self-twist is trivial at the units of 137.

Write \(v_1,v_2\) for the two differential vectors after applying \(Q_1,Q_2\), and put \(S=\sum_{\eta:\pi_A\otimes\eta=\pi_A}\eta(c)^{-1}M_\eta\), \(M_\eta v=\eta(\det) v\), the sum over characters of \(C\). Vanishing on component \(c\) implies \(S(v_1+v_2)=0\) by the preceding projection. The operator \(S\) commutes with \(t_u\), since \(\eta(\det t_u)=1\) for each retained character. Taking a nonsquare unit \(u\) thus gives \(Sv_1=Sv_2=0\). On the component \(c\), \((Sv_i)(g)=\#\{\text{retained characters}\}\,v_i(g)\); hence each \(v_i\) separately vanishes there. Multiplicity one, or orthogonality of the inequivalent cuspidal summands, justifies the intervening projection. A compact unit of nonsquare determinant need not itself preserve \(c\); the projection is essential.

**No individual annihilator.** Restoring the base constants gives \(Q_i(P)J_i=0\) separately, since each summand was centered. R67's actual Waldspurger/Greenberg statement gives \(j_{i,m}=[X^m]J_i\ne0\) for every sufficiently large \(m\) divisible by 4. Hence \(Q_i(\gamma_1^{4n},\ldots,\gamma_r^{4n})=0\) for every sufficiently large integer \(n\). Its finitely many distinct Laurent monomials give distinct nonzero bases after taking fourth powers. The equations at as many consecutive sufficiently large \(n\)'s as there are monomials form a Vandermonde system, whose determinant is nonzero. All coefficients therefore vanish. This uses the actual eventual nonvanishing at every supported weight in R67; it needs no subspace theorem. The redundant formulation follows by grouping terms whose bases have the same fourth power (or first restricting to a fixed progression for other possible torsion). For Gaussian angles the only torsion is \(\mu_4\).


## A height lower bound for the first nodes

One can prove the needed divergence without a quantitative equidistribution theorem. The singular modulus for discriminant \(-4p^2\) has integral conjugates parametrized by the primitive reduced forms of that discriminant, of which there are \(h(-4p^2)=(p-\chi_{-4}(p))/2\) for odd \(p\). For every prime \(5\le q\le\sqrt p\) with \(q\equiv1\bmod4\), take an integer \(u\) with \(u^2\equiv-p^2\bmod q\) and \(|2u|<q\). Then
\[
      [q,2u,(u^2+p^2)/q]
\]
is primitive and strictly reduced. Its CM point has imaginary part \(p/q\). Distinct \(q\)'s give inequivalent forms. The Fourier expansion at the cusp gives \(\log^+|j(\tau)|\ge \pi\,{\rm Im}\,\tau\) uniformly for sufficiently large imaginary part. Thus the absolute Weil height of *every* singular modulus of this discriminant is at least a fixed positive constant times
\[
              \sum_{\substack{5\le q\le\sqrt p\\q\equiv1\bmod4}}1/q,
\]
which tends to infinity by Dirichlet's theorem on the reciprocal primes in this progression. Every marked lift on a fixed finite cover therefore has height tending to infinity for any fixed ample height.

## Fixed angular translates, with both original maps

Fix any finite list of maps \(\Phi_j\) obtained by pulling back \(F_1\) or \(F_2\) along fixed Gaussian rotations, identifying copies with the same row and angle modulo \(\mu_4\). Use one common finite modular cover so they are honest maps; a point on that cover means the specified marked branch. The two-numerator torus-character theorem proves that these maps have no \({\rm End}(A)\)-linear relation modulo constants. In that argument translations whose angles generate a non-free list may first be expressed in a basis of the finitely generated norm-one group modulo \(\mu_4\).

At every point \(x\) on this fixed cover of sufficiently large ample height the points \(\Phi_j(x)\) are independent over \({\rm End}(A)\) modulo torsion. In particular this holds at every sufficiently large original first node, lifted on its indicated common branch. The coefficients of a hypothetical relation are allowed to depend on \(x\), with no height bound.

Here are details of specialization. Append the maps \([i]\Phi_j\) and use real Néron–Tate heights on this list of \(2N\) maps. For any fixed map \(\Phi\) and a degree-one ample divisor \(H\) on the source (rational scaling is harmless),
\[
   \widehat h_A(\Phi(x))=
       \deg(\Phi^*L)\,h_H(x)+O_\Phi\big(\sqrt{1+h_H(x)}\big)
\]
for the fixed symmetric ample divisor \(L\) on \(A\). Indeed \(\widehat h_L=h_L+O(1)\), and the height of a fixed degree-zero divisor is \(O(\sqrt{1+h_H})\) by the Abel–Jacobi embedding and Cauchy–Schwarz for the canonical pairing on its Jacobian. Apply this formula to each map and each pairwise sum. The height Gram matrix at \(x\), divided by \(h_H(x)\), tends entrywise to the degree Gram matrix on their homomorphisms from the source Jacobian. This limit is positive definite: the pullbacks of a nonzero homomorphism to \(A\) have positive degree, and the degree form on \({\rm Hom}(J_Y,A)\otimes\mathbf R\) is positive definite by the Rosati form (also by the Petersson norm of the pullback of the invariant differential). The \(2N\) homomorphisms are real-linearly independent in this real vector space because they are rational-linearly independent in its rational structure. Hence the specialized real Gram matrix is positive definite for all sufficiently large heights. This proves the assertion. 


The height statement is uniform for all algebraic points on each one fixed common cover; it is not limited to bounded-degree points. For any finite-place embedding, independence of the points also gives independence over \(\overline{\mathbf Q}\) of their based elliptic logarithms. Multiply by one nonzero integer to enter the local exponential domain; the torsion based values disappear. Apply [Fuchs–Pham, Theorem 2.2](https://arxiv.org/pdf/1412.1248) to the simple elliptic curve \(A\), whose algebraic Lie algebra has scalar endomorphism ring \(\overline{\mathbf Q}\).

The common cover and the angular support in the height specialization are fixed. The original central readings use a growing complete tame orbit followed by an Euler primitive. Their nonvanishing does not follow from this statement, and no fixed-size support bound for those functionals has been assumed.

## Source and marking checks

The two actual maps, their local 137 versus spherical types, the honest contraction, torsion base points, exact μ₄ symmetry, eventual nonvanishing at every sufficiently large supported weight and \(X_3=27X_1\) are all in the [original R67 conductor-800 supplement](https://github.com/Rogerhu12/math-research-public/blob/main/topics/rank2-sha-two-curves-infinitely-many-p/Astra-TwoSha-421b40c0-20261203/results/R67-supplement-both-original-secondary-periods-on-the-curve-of-conductor-800.md), source blob `102d4c45137f4fa6c503b134cdab477640c2a00f`. In particular the local quadratic Gauss test is the actual test tensor; replacing it by an unweighted spherical vector would destroy the separation proof. The determinant-component projection is included explicitly so no compact torus unit is silently assumed to preserve one connected component. The height and Vandermonde arguments above are proved directly.
