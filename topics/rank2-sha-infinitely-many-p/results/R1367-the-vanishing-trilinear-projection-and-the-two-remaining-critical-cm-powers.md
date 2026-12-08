# R1367 — 三线性投影的一侧精确消零与余下两个高权 CM 中心值

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-08-the-vanishing-trilinear-projection-and-the-two-remaining-critical-cm-powers.md)。以下保留全部证明正文。

# The vanishing trilinear projection and the two remaining critical CM powers

Let \(K=\mathbf Q(\sqrt{-3})\), \(p\equiv 11,17\bmod24\) sufficiently large, \(n=p+1\), \(m=2n+1=2p+3\). Put \(D'=E_{-200}, D=E_{-648}, R=E_{-45000}, D_0=E_{81}, R_0=E_{5625}\), with \(E_d:y^2=x^3+d\), and \(\Phi=\varphi_{D'}\) in the CM convention of the [original one-factor Selmer criterion](../notes/2026-12-08-one-generalized-weight-one-factor-in-the-usual-selmer-test-for-e-minus648.md). For the cubic and quadratic characters \(\xi,q\) in that criterion, let \(\lambda=\xi q\). We have
\[
  \Phi\xi=\varphi_R,\quad \Phi\xi^{-1}=\varphi_D,\quad
  \Phi\lambda=\varphi_{R_0},\quad \Phi\lambda^{-1}=\varphi_{D_0}.
\]
The [global eigenspace calculation](../notes/2026-12-08-the-isolated-global-cm-eigenform-and-the-actual-weight-one-product-for-the-first-toric-moment.md) realizes the original \(M_1\bmod p\) as a nonzero factor times the reduction of an integral projected Petersson coefficient involving a difference divided by \(p\). We show that one side of this difference is zero in characteristic zero for **every** old summand. For the other side, the complete primitive degree-eight central product is
\[
 L(D_0,1)L(R,1)\,
 L_K(\varphi_D^{m},n+1)L_K(\varphi_{R_0}^{m},n+1).                 \tag{1}
\]
This identifies which two high critical values occur in the original projection. The statement about its \(p\)-adic valuation below retains the entire sum over old tests.

## The two global projections before division

Let \(F_n=\Theta(\Phi^{n+1})\), the primitive eigenform of weight \(n+2=p+3\) and exact level \(43200\) isolated integrally in the preceding calculation. The finite character of \(\Phi\) takes values in \(\mu_6\). Since \(6\mid n\), its \(n\)-th power on any ideal \((b)\) prime to its conductor is \(b^n\). This formula gives the primitive conductor-one Hecke character \(\mu_n\) on all ideals of \(K\), because \(h_K=1\) and the full unit group is \(\mu_6\). Thus \(\mu_n=\Phi^n\) as primitive Hecke characters (including the unramified extensions at the old primes).

In the actual finite expansion write the two labels as \(A,B\), and use \(c\) as a superscript for conjugation of ideals. The correlated old torus actions give
\[
                   AB=\lambda^{-1},\qquad AB^c=\xi^{-1}.            \tag{2}
\]
The [full compact test](../notes/2026-12-08-both-cm-fields-in-the-actual-old-test-for-the-fourth-order-toric-quotient.md) proves these relations on each contributing valuation stratum, including the old zero residues and any old Euler depletion required there. A weight-one first input is \(g_A=\Theta(A)\). The two summands of the second input \(P_{B,p}\) are the CM theta series of \(\mu_n B\) and \(\mu_n B^c\), both of weight \(n+1\). Their old dilations and imprimitive Euler factors specify vectors in the corresponding primitive representations. All the induced representations used here are cuspidal. The character \(A/A^c\) is nontrivial by (2) and the different orders of \(\xi\) and \(q\); the larger weights have unequal infinity exponents.

Write \({\rm per}_n\) for the exact linear projector coefficient onto \(F_n\) after normalized trace to its minimal level, equivalently the Petersson quotient of the global eigenspace calculation. In that calculation take the entire weighted old sum (including \(U_{12},b'_d/(12d),T_d,r_b,c_{\rm old}\)). Denote by \(a_B\) and \(a_{B^c}\) its projected coefficients when the divided form is replaced termwise by \(\Theta(\mu_n B)\) and \(\Theta(\mu_n B^c)\), respectively. The subscript denotes the choice in **all** the relevant terms; the labels can vary. The previously constructed integral \(a_p^*\) satisfies
\[
                  a_p^*=(a_B-a_{B^c})/p,\qquad a_B=0.               \tag{3}
\]

For the second assertion use tensor induction in the classical arithmetic normalization. The three primitive factors are \(\operatorname{Ind}\Phi^{n+1},\,\operatorname{Ind}A,\,\operatorname{Ind}(\Phi^n C)\), where \(C=B\) or \(B^c\). Induction is over \(K/\mathbf Q\); the normalized first form is self-dual in unitary normalization and has trivial nebentype. The other two central characters cancel. Selecting \(\Phi^{n+1}\) in the first factor gives the four induced characters, one for each choice \(A,A^c\) and \(\Phi^n C,\bar\Phi^n C^c\). This is induction of representations, hence gives the primitive Euler factors at all places, including the bad ones. As \(\Phi\bar\Phi=N_{K/\mathbf Q}\), at the arithmetic center \(s=n+1\) the last choice yields the two low Hecke values at \(1\), and the first yields two high Hecke values at \(n+1\). They are exactly
\[
\begin{array}{c|c|c}
 C&\text{low characters}&\text{high characters}\\ \hline
 B&\Phi\xi^{-1},\ \Phi\lambda&
            \Phi^{m}\lambda^{-1},\ \Phi^{m}\xi\\
 B^c&\Phi\lambda^{-1},\ \Phi\xi&
            \Phi^{m}\xi^{-1},\ \Phi^{m}\lambda .
\end{array}                                                         \tag{4}
\]
In particular the first line contains \(L(D,1)=0\). The projection of the product of the two holomorphic vectors against \(F_n\) is the global trilinear integral on the split algebra, using the antiholomorphic vector for the Petersson test. The weights are \(1,n+1,n+2\); no raising operator is needed. [Ichino, Theorem 1.1](https://doi.org/10.1215/00127094-2008-052) implies that central vanishing kills this integral for all old local vectors. Normalized traces, dilations and depletions are linear combinations of such periods. An output Hecke operator or an old \(U\) can be moved by its adjoint to the test, without leaving the \(F_n\) representation. This proves the termwise vanishing in (3). In the other line \(m\equiv1\bmod6\), so the high characters are \((\Phi\xi^{-1})^m,(\Phi\lambda)^m\), giving (1) with the displayed signs. In particular both low factors of the surviving projection are nonzero, with the independent integer certificate for the other reference \(R_0\) used in the original Selmer construction.

Let \(\mathfrak p\) be the same place of the coefficient field used for the projection. By (3), \(a_{B^c}\in p\mathcal O_{\mathfrak p}\); the condition \(a_{B^c}/p\in\mathcal O_{\mathfrak p}^{\times}\) is exactly the nonzero first moment modulo \(p\). It suffices for finiteness of the whole usual \(\Sha(D)[p^\infty]\). Absolute complex nonvanishing of (1) alone does not determine this condition. For the old sum in the second line one has to keep the trilinear functional **linear** up to the last sum, or polarize its squared norm. In particular different strata cannot be treated as a sum of their individual squared periods.

## The complete lattice representative and the finite local types

There is a choice of characteristic-zero representative of this test which restores the exact homogeneous quaternion polynomial in each summand. At an old valuation stratum let \(b_0\) be the generator removed from the second coordinate, as in the finite expansion. We may take products of \(2,5,\delta=\sqrt{-3}\), up to \(\mu_6\), and \(r_b=5N b_0\). In the entire divided integral expression replace \(r_b\) by
\[
                              5b_0^n .                               \tag{5}
\]
Since residue Frobenius at \(p\) acts by conjugation, \(b_0^n\equiv N b_0\bmod p\). The divided difference was already integral before making this replacement. Consequently the modified coefficient \(\widetilde a_p^*\) equals \(a_p^*\bmod\mathfrak p\), by the integral Hecke idempotent, and gives the exact same \(M_1\). One should make this replacement on the divided difference before discarding either term. Afterward both the original \(a_B\) and its modified version vanish identically by (4), so the modified second coefficient \(\widetilde a_{B^c}=-p\widetilde a_p^*\) has the same unit test.

Indeed \(b_0^n=\bar b_0^n\): its ratio to its conjugate is in \(\mu_6\). In the old finite sum reindex the \(B^c\)-theta series by conjugation. It then has the finite coefficient \(B(b')\) and uses \(\bar b'{}^n\), where \(b=b_0 b'\); the \(B\)-version uses \(b'{}^n\). The old depletions are stable under conjugation at each of the unique primes over \(2,3,5\). Equation (5) consequently reconstructs \(5\bar b^n\) and \(5b^n\) on the *same original old function* \(c((a+bj)/\delta)\) on the lattice \(Na+5Nb\). It also reconstructs them on a zero-residue stratum where the residual unary variable is unrestricted. There is no added axis contribution: \(a=0\) violates the old unit condition at five, and \(b=0\) cannot have dyadic Smith type \((1,4)\) in the unramified quadratic torus. This rewrites the two original global theta kernels as homogeneous harmonic polynomials of degree \(n\) on the full quaternion lattice, with the original old coefficients. The \(U_{12}\) extraction and good projector still act on the resulting theta series.

Some old constants in this normalized representation can be made independent of the weight. In unitary normalization \(\Phi_u=\Phi/N^{1/2}\), its \(n\)-th power is trivial on the old compact units and at the rational uniformizers over two and five. Over three its value on \(\delta\) is \((-1)^{n/2}\), since \(\delta/|\delta|=i\) and finite factors are in \(\mu_6\). Thus \(\Phi_u^n\) at three is the restriction of the unramified quadratic or trivial character of \(\mathbf Q_3^\times\) with that value on \(3\). In the local triple, both the output and the second unary factor receive this same twist; it cancels on the simultaneous diagonal. The residual character \(\kappa=B\nu\), for \(\nu^2=q,\ \nu^c=\nu^{-1}\), is conjugation invariant. It extends to \(G_{\mathbf Q}\) by choosing either sign of complex conjugation. The two unary factors have reciprocal determinant twists by that extension. They too cancel on the diagonal, so the finitely many remaining terms can be transported to vectors for the same triple rather than comparing unrelated central products.

For example, in unitary slash normalization \(V_r f=f(rz)\) is \(r^{-k/2}\) times translation by \(\operatorname{diag}(r,1)\) in weight \(k\). For \(r_b=5N b_0\) the factor contributed by (5) and this dilation is
\[
  5b_0^n r_b^{-(n+1)/2}
     =5^{\,1-n/2} r_b^{-1/2}(b_0/|b_0|)^n .
\]
Writing \(b_0=2^a5^b\delta^j\) up to units, the last factor is \((-1)^{jn/2}\); it is exactly the above determinant twist evaluated at the \(3\)-part of \(r_b\) and disappears under the identification with the original local type. The norm powers in a local Euler depletion also transport in unitary normalization: the unramified eigenvalue in the linear term scales by \(\ell^{n/2}\) and \(V_\ell\) contributes its reciprocal, with the determinant twist included in both. The analogous two factors in the quadratic term scale by \(\ell^n,\ell^{-n}\). The three factors in \(U_{12}\) act on an output of the same varying weight in every summand. Finally \(T_d\) can be put on \(F_n\); the common factor \(\sum_d b'_d a_d(F_n)/d\) is a \(p\)-unit since \(F_n\bmod p=\vartheta f_{D'}\) and \(\sum b'_d a_d(D')=1\) for the original good projector. In particular no varying good Hecke denominator can supply the missing unit test.

These facts retain the actual old tensor and its relative phases, without claiming that a single old vector's local norm computes the entire sum. Establishing the \(p\)-unit of \(\widetilde a_{B^c}/p\) at infinitely many study primes is the remaining arithmetic condition.
