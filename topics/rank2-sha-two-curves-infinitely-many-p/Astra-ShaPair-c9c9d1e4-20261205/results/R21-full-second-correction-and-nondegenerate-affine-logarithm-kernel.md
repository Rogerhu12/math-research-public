# R21. The full second correction and its nondegenerate affine logarithm kernel

**Status. Proved intermediate result.** On a positive-density subfamily for each sufficiently large Gaussian split study prime $p$, the two-variable logarithm part of the genuine second correction of [R19](R19-finite-depth-hurwitz-neighbors-for-the-full-joint-period.md) pairs the three fixed-discriminant row functions with three nonzero coefficient vectors. This follows by Fourier diagonalization of the actual affine logarithm kernel and a reverse-edge identity. Formula (4) also gives all one-variable and carry terms. The nondegeneracy of the operator does not decide the sum of these three specified pairings or the complete second coefficient.

## An invariant section and all children of a rational edge

Use R17 and R19 notation. At good mixed $Q$, let $F(X)=\det(X;XJ_*)$ for R17's fixed embedding. Every row over $\mathbf F_Q$ is outside its zero set. With $m=|\Gamma|=24$ set
$$
 H(X)=\prod_{g\in\Gamma}F(Xg)/\det(g),\qquad
 f_\nu(X)=\nu(H(X))^{1/m}
$$
on primitive rows, using reduction modulo $Q$ and the unique $m$th root in $\mu_p$. The homogeneous degree of $H$ is $2m$. Each factor is unchanged on changing its projective representative by a rational scalar, and left multiplication permutes $\Gamma$. Thus $H(Xg)=\det(g)^m H(X)$ and the determinant cocycle in R31 makes $I_\nu(g)f_\nu=f_\nu$. This section is a unit on every chart, with the correct degree-two character on scaling a primitive row. Its residual specialization is spherical. In R19 use $f_\nu$ as the base section, recording coefficients of all tests *relative to* $f_\nu$ on each chart. The proof there works verbatim: the averaged sections become $I_\nu(b_D)f_\nu$, and their ratios by $f_\nu$ have the same residual steps and depths. The new normalization $L_\nu(w_0\otimes f_\nu)$ is again a unit. Write $\xi=T_\eta/\varpi$, $\xi_D$ for its relative chart values and $t_D=\bar\xi_D$. These reductions are unchanged from R17.

Use the canonical generators $\beta_X$ of R3(4) indexed by their primitive left kernel $X\in V=\mathbf P^1(\mathbf F_Q)$, with $\operatorname{nrd}\beta_X=Q$. We take $Q=1\bmod8$ as in R17. The inverse edge is $\iota X=x_{\bar\beta_X}$; conjugation preserves the canonical normalization and gives $\beta_{\iota X}=\bar\beta_X$. Rank one of $\beta_X\bmod Q$ identifies $\iota X$ with its row image. A child over $X$ is indexed uniquely by $Y\ne\iota X$ and has generator $\beta_X\beta_Y$. Indeed a lift $r(Z)$ of its parent satisfies $r(Z)\beta_X=Qv$ with $v$ primitive and $v\beta_{\iota X}=r(Z)$. Modulo $Q$, this requires $v\bmod Q$ to lie on an affine line transverse to the outgoing projective directions, omitting $\iota X$. Concretely as the last chart digit of $Z$ varies in $\mathbf F_Q$, the residues $v$ differ by the nonzero image under $\beta_X$ of a tangent row transverse to $X$; their direction is $\iota X$. Since they satisfy $v\beta_{\iota X}=r(X)\bmod Q$, the affine line does not contain the origin. Its projective directions are precisely all $Y\ne\iota X$, once each. The product $\beta_X\beta_Y$ is then primitive at $Q$: its reduction is nonzero exactly when $Y\ne\iota X$, and the primitive left kernel mod $Q^2$ is the child just constructed.

Write $r(X)$ for the standard chart row and $\lambda=\mathrm{ind}_Q:\mathbf F_Q^\times\to\mathbf F_p$ for the original additive logarithm of $\nu$. Normalize it by $\nu(u)=\zeta_p^{\lambda(u)}$. Define
$$
 h(X)=m^{-1}\lambda H(r(X)),\qquad
 K(X,D)=\lambda\det(r(X),r(D))\ (X\ne D),\qquad K(X,X)=0.
$$
For every $D$ choose the unique $a_D\in\mathbf F_Q^\times$ such that
$$
 v\beta_D=a_D\det(v,r(D))\,r(\iota D)\pmod Q
$$
for every row $v$. These are calculable from the canonical matrix and chart rows. Applying the adjugate formula for a rank-one matrix yields $a_{\iota D}=-a_D$, though the formulas below do not require this replacement.

For a child $(X,Y)$, the residual first logarithm of the *tame factor* in $(I_\nu(\beta_D)f_\nu)/f_\nu$ is
$$
 e_D(X)=2\lambda(a_D)+2K(X,D)+h(\iota D)-h(X)\quad(D\ne X),            \tag{1}
$$
$$
 e_X(X,Y)=h(Y)-2\lambda(a_{\iota X})-2K(Y,\iota X)-h(X).              \tag{2}
$$
For (1) use the rank-one formula and degree $2m$ of $H$. For (2), the row $v=Q^{-1}r(Z)\beta_X$ in the child computation satisfies
$v=r(Y)/(a_{\iota X}\det(r(Y),r(\iota X)))\bmod Q$ by $v\beta_{\iota X}=r(X)\bmod Q$. The determinant unit $\operatorname{nrd}(\beta_D)/Q$ is one. These calculations include the two projective charts and the exceptional children.

## The complete correction and the double sums

In the formulas over the residue field denote also by $A,B,H_j$ the reductions of R19's units; specifically $H_1=B-A$, $H_2=B(B-A)$, $AB=1$, $A\ne\pm1$. Put
$$
 l_X=\phi_0 W(\beta_{X,2}^{-1}),\qquad
 l_{XY}=\phi_0 W(\beta_{Y,2}^{-1})W(\beta_{X,2}^{-1}).
$$
R19(2) with the invariant section and the exact identity of step functions gives
$$
 H_1\overline{R_1\xi}(X,Y)
      =-A\sum_{D\ne X}t_D e_D(X)-B t_X e_X(X,Y).                      \tag{3}
$$
Indeed at the relative chart the parent section is identically one, and at a nonexceptional or exceptional row the characteristic-zero multiplier is respectively $A$ or $B$ times the tame phase. Subtract its unramified step, divide by $\varpi$ and reduce, obtaining (1)–(3). Thus if $a_0=c_1(\xi)$ in the new normalization, the **complete** second scalar is
$$
 s_2=\overline{a_0/\varpi}-
 \frac{1}{H_1H_2}\sum_X\sum_{Y\ne\iota X}
 (l_{XY}-A l_X)
 \left(A\sum_{D\ne X}t_D e_D(X)+B t_Xe_X(X,Y)\right).                 \tag{4}
$$
Here $a_0$ is evaluated over the characteristic-zero local coefficient ring on the original test divided by $f_\nu$ per R19. Explicitly it is
$c_1(\xi)=\sum_X(\phi_0W(\beta_X^{-1})-A\phi_0)(\xi_X)/(B-A)$ with characteristic-zero $A,B$. It is divisible by $\varpi$ by R17. Formula (4) includes that exact carry. Vanishing of $s_2$ is exactly valuation at least three.

We isolate the terms from $K$ in the double sum, leaving in (4) the known terms from the one-variable functions $a_D,h$ and $a_0/\varpi$. The spherical step identity gives
$\sum_Y l_Y=(QA+B)\phi_0$: sum R31(7) over all neighbors in the old unramified representation and evaluate as in R19(3). This identity also holds in characteristic zero with the *old* spherical values of $A,B$. Since $\beta_X\beta_{\iota X}=Q$ is central,
$$
 \sum_{Y\ne\iota X}(l_{XY}-A l_X)=B l_X-\phi_0.
$$
The matrix $K$ is symmetric because $p$ is odd. On the finite affine chart it is $\lambda(x-y)$ off diagonal and zero on the diagonal, and its infinity row and column vanish. All its row and column sums are zero since the product of the elements of $\mathbf F_Q^\times$ is $-1$. Consequently the terms involving $K$ in $H_1H_2 s_2$ **from (3)** are exactly
$$
 2B \sum_{X,Y}l_{XY}(t_X)K(Y,\iota X)
   -2AB\sum_{X,D} l_X(t_D)K(X,D).                                      \tag{5}
$$
Terms independently present in the carry are still retained in (4).

Normalize $\phi_0$ as identity evaluation in R3. On the old four-element dyadic fibre $V_0$, write $h_X\in V_0$ for the colour of $\beta_X$ in R3(5), distinct from the scalar function $h(X)$ above. Multiplication of $(1+2v)$ modulo $4\mathcal O_2$ adds the labels, so $l_{XY}(t)=t(h_X+h_Y)$, $l_X(t)=t(h_X)$; also $h_{\iota X}=h_X$. Each $t_X$ has mean zero on $V_0$ by the old six-dimensional representation. Write $t_X(v)=\sum_{\psi\ne1}t_\psi(X)\psi(v)$ for its three nontrivial binary character coefficients. Put $u_\psi(X)=\psi(h_X)$ and $(D_\psi f)(X)=u_\psi(X) f(\iota X)$. Then (5) is
$$
             2B\sum_{\psi\ne1}\langle t_\psi,
                          (D_\psi-A)K u_\psi\rangle,                    \tag{6}
$$
where the pairing is the ordinary sum over all projective rows. This follows by expansion and symmetry of $K$. Since $D_\psi^2=1$ and $A\ne\pm1$, each $D_\psi-A$ is invertible. Formula (6) isolates exactly the indicated two-variable contribution to (4); the other terms cannot be discarded.

## Frobenius and nondegeneracy on a compatible subfamily

Regard $K$ on the affine chart as an endomorphism over $\mathbf F_p$ and extend by zero at infinity. Over a field containing a primitive $Q$th root $\omega$ in characteristic $p$, the nontrivial additive modes of $\mathbf F_Q$ are indexed by $a\ne0$ (here $Q$ is rational prime). Their eigenvalues are
$$
 \kappa+\lambda(a),\qquad
 \kappa=\sum_{t\ne0}\lambda(t)\omega^t,\qquad
 \kappa^p-\kappa=\lambda(p\bmod Q).                                     \tag{7}
$$
Indeed the change of variable $t\mapsto a^{-1}t$ subtracts $\lambda(a)$ in the logarithm, and the nontrivial additive-character sum on the units is $-1$. Either Fourier sign gives the same eigenvalue because $\lambda(-1)=0$. Raising $\kappa$ to $p$ gives the same change with $a=p$. The Fourier basis exists since $Q\ne p$. In particular on the space of affine functions with sum zero,
$$
                      K^p-K=\lambda(p)\operatorname{Id},               \tag{8}
$$
where the power is operator composition. If $\lambda(p)\ne0$ the operator is invertible on this space, while constants on the affine chart and the delta function at infinity are killed.

This condition can be imposed on R17's actual Gaussian ray for every sufficiently large split $p$. Over $K_0=\mathbf Q(i)$ the splitting field
$M=K_0(\zeta_p,p^{1/p})$ has group $\mathbf F_p\rtimes\mathbf F_p^\times$: the cyclotomic extension has full degree $p-1$ and valuation $p-1$ for $p$ there, excluding a $p$th power. Its Kummer kernel is order $p$ and conjugation is cyclotomic, with the evident complement acting on $\zeta_p$ and fixing the real $p$th root. Its maximal abelian subextension is $K_0(\zeta_p)$ because the commutator contains the whole additive group. The R17 restrictions specify a class in an abelian Gaussian ray field with $Q=1\bmod p$. Its action is therefore trivial on the intersection with $M$ (inside the cyclotomic subextension; one may enlarge the ray field by that subextension). Choose a nonidentity additive Frobenius in $M$ and the specified ray class. Chebotarev on their compositum gives positive density of degree-one Gaussian primes with these conditions. Their residue field is $\mathbf F_Q$; Frobenius fixes a $p$th root of $p$ exactly when $p$ is a $p$th power there because $\mu_p$ is split, proving $\lambda(p)\ne0$ for the chosen family.

The vectors $(D_\psi-A)Ku_\psi$ in (6) are genuinely nonzero on this subfamily for each $\psi$ and sufficiently large $Q$. In fact in the fixed old spherical representation $\sum_Y l_Y=a_Q(E_1)\phi_0$ by the old eigenvalue just computed ($Q A_{\rm old}+B_{\rm old}=\sqrt Q(\alpha+\beta)=a_Q$). Apply this to the old vector that equals $\psi$ on $V_0$ and zero on the other norm fibre; it is in $W$ since it sums to zero on both fibres. Then $\sum_X u_\psi(X)=a_Q$. Hasse's bound gives both signs more than one occurrence when $Q$ is large. Thus the restriction to the affine chart is nonconstant, also after reduction since $p$ is odd. Its affine sum-zero part is nonzero as $Q$ is a unit in the residue field, so (8) gives $K u_\psi\ne0$. The invertible involution shift finishes the assertion.

The three $t_\psi$ come from the logarithms of the R17 genus-weighted quadratics. The coefficient vectors just obtained come from the four-square labels at norm $Q$. Formula (4) gives their arithmetic pairing and its additional terms; neither self-pairing nor a nonzero discriminant for these specific data is asserted.