# Two exact cylinder adjoints give the whole spherical scale mismatch a Cartesian shape gradient

**Proved.** Fix the two marked material poles and the same spherical first forms on open neighborhoods of them. Use the [exact finite-cylinder operator and its two harmonic tails](R939-two-exact-spherical-polar-disks-give-the-full-moving-sphere-a-finite-cylinder-poisson-problem-with-exact-fourier-boundary-conditions.md). A weighted discrepancy from one general conformal metric on the entire common material sphere has a shape derivative obtained from two adjoints of that same operator. The number of adjoints does not grow with the number of Cartesian shape columns. The derivative includes the motion of the conformal registration and its exact polar tails.

The result gives a physical optimization direction, not existence of a zero of the nonlinear equations. Its integral objective does not itself give the required uniform one-part-per-million bound.

## Fixed coordinates and the complete scalar objective

Write $p=(x,u)\in\mathcal C=\mathbb R\times S^1$ for the common original cylinder. For an actual immersion $X$ put
$$
 I=(DX)^TDX,\qquad d=\sqrt{\det I},\qquad A=dI^{-1}.
$$
The two prescribed polar first forms make $A=I_2$ off one fixed compact cylinder $\Omega$. The true polar disks may move in space. Their first forms remain fixed in these original material coordinates. Let $\chi=(U,a)$ be the exact two-pole conformal chart with the left-end angular mean of each correction fixed to zero. Write
$$
 B=D\chi,\qquad j=\det B>0,\qquad C=B^{-1}.
$$
Here $B_{ai}=\partial_i\chi_a$; thus $C_{ia}$ has a material-coordinate row index and a common-coordinate column index. The complete induced conformal factor, in common coordinates $y=\chi(p)$, is
$$
 \rho(y)=\frac{d(p)}{j(p)}.
$$

Choose one fixed positive reference factor $\rho_*(y)$ which defines a regular metric at both poles, and put $\ell_*=\log\rho_*$. Use a fixed positive weight $\omega(y)=\operatorname{sech}^2 U$, or any smooth weight with the same integrability properties. For a continuously differentiable function $\Phi$, with its derivative bounded on the attained residual range, set
$$
 e(p)=\log d(p)-\log j(p)-\ell_*(\chi(p)),\qquad
 \mathcal J(X)=\int_{\mathcal C}\omega(y)\Phi(\log\rho(y)-\ell_*(y))\,dy
             =\int_{\mathcal C}j\,\omega(\chi)\Phi(e)\,dp.       \tag{1}
$$
The usual choice is $\Phi(e)=e^2/2$. Then $\mathcal J=0$ if and only if the exact conformally registered first form equals the reference everywhere, including the regular pole limits. Small positive $\mathcal J$ is only a weighted integral diagnostic. When $\chi$ is an approximate numerical chart, $d/j$ remains the actual area factor, but its equality to $\rho_*$ alone does not remove the two anisotropic metric errors. Those must be tested using the full relative eigenvalues.

## Direct variation before eliminating the chart response

Consider a differentiable family of actual Cartesian positions whose first form is fixed on the two open polar ends. The variations $\dot I,\dot A,\dot d$ vanish there. All expressions below are in the fixed original material coordinates. Put
$$
 t=j\omega\Phi'(e),\qquad
 q=j\omega\big(\Phi(e)-\Phi'(e)\big),\qquad
 h_a=j\big(\Phi(e)\partial_a\omega-\omega\Phi'(e)\partial_a\ell_*\big),
                                                               \tag{2}
$$
where the functions of $y$ are evaluated at $\chi(p)$. Differentiating (1), including the moved evaluation of the reference factor, gives
$$
 \dot{\mathcal J}
 =\frac12\int_\Omega t\,\operatorname{tr}(I^{-1}\dot I)\,dp
 +\sum_{a=1}^2\int_{\mathcal C}
       \left(q\,C_{ia}\partial_i\dot\chi_a+h_a\dot\chi_a\right)\,dp .
                                                               \tag{3}
$$
Indeed $\dot{\log d}=\tfrac12\operatorname{tr}(I^{-1}\dot I)$ and
$\dot{\log j}=C_{ia}\partial_i\dot\chi_a$. The term involving $h$ includes both the weight evaluation and the evaluation of the same fixed $\ell_*$. It cannot be discarded when the physical shape changes its registration.

## The two adjoints include the entire polar tails

Let $\mathcal H$ consist of periodic $H^1(\Omega)$ functions with zero angular mean on the left boundary. Denote by $E\eta$ their exact harmonic extensions to both half-cylinders: the nonzero Fourier mode $m$ decays by $\exp(-|m|\,\text{distance})$ and the zero mode is constant. The right and left boundary means need not agree. Define
$$
 \mathfrak b(f,\eta)=\int_\Omega\nabla f\cdot A\nabla\eta\,dp
    +\sum_{\pm}\int_{S^1}f(x_\pm,u)|\partial_u|\eta(x_\pm,u)\,du .
                                                               \tag{4}
$$
The fixed left mean removes the constant kernel. Uniform ellipticity on the compact cylinder gives coercivity by Poincare's inequality, with the trace quadratic forms nonnegative.

For $a=1,2$ solve, using this *same* bilinear form,
$$
 \mathfrak b(\psi_a,\eta)
   =\int_{\mathcal C}\left(q\,C_{ia}\partial_i(E\eta)
                          +h_a E\eta\right)\,dp,\qquad \eta\in\mathcal H .
                                                               \tag{5}
$$
This includes the true tail contribution to the mismatch. It is not a zero boundary approximation. For the regular spherical ends, $\chi$ is affine plus exponentially decaying Fourier modes, $j\to1$, $\rho$ and $\rho_*$ have the regular spherical pole behavior, and $e$ stays bounded. With the chosen weight, $q,h$ decay exponentially at both ends. The harmonic extension is bounded from the boundary $H^{1/2}$ trace space to the weighted $L^2$ and gradient spaces needed in (5). This follows mode by mode from the exponential formula; its zero modes are controlled by the core $H^1$ norm. Consequently the right side is a continuous linear functional on $\mathcal H$. Coercivity gives the unique two adjoints. Tail integrals may equivalently be assembled as boundary linear functionals, without adding infinite-cylinder unknowns.

Differentiating the original two harmonic equations, with their fixed gauges, yields
$$
 \mathfrak b(\dot\chi_a,\eta)
       =-\int_\Omega\nabla\eta\cdot\dot A\,\nabla\chi_a\,dp.       \tag{6}
$$
The variations outside $\Omega$ are precisely the harmonic extensions of their traces, because $\dot A=0$ on both ends. One can justify differentiation in the energy space directly by subtracting the two coercive weak equations and using the derivative of the bounded coefficient matrix. Symmetry of (4), followed by (5) and (6), eliminates every chart variation from (3).

## The actual Cartesian stress

Set
$$
 T=\sum_{a=1}^2\operatorname{sym}
          \big(\nabla\psi_a\otimes\nabla\chi_a\big),\qquad
 S=\tfrac12(t-T:A)I^{-1}+d\,I^{-1}TI^{-1}.                      \tag{7}
$$
Then
$$
 \boxed{\displaystyle
 \dot{\mathcal J}=\int_\Omega S:\dot I\,dp
                =2\int_\Omega (DX\,S):D\dot X\,dp .}
                                                               \tag{8}
$$
For the first equality use
$$
 \dot A=d\left[\tfrac12\operatorname{tr}(I^{-1}\dot I)I^{-1}
                    -I^{-1}\dot I I^{-1}\right]
$$
in
$\tfrac12t\,I^{-1}:\dot I-T:\dot A$.
For the second use
$\dot I=(D\dot X)^TDX+(DX)^TD\dot X$.
Thus the final physical stress uses first Cartesian derivatives; it needs no derivatives of curvature. Although the final integral is on the core, the polar changes of registration have already entered its two adjoints. In particular keeping the true cap metric fixed does not justify ignoring its new scale in the common chart.

For any number of true Cartesian columns $V_m$, their derivatives are obtained by projecting the one retained stress:
$$
 \partial_{a_m}\mathcal J=2\int_\Omega(DX\,S):DV_m\,dp.
$$
The geometric derivatives of each column must be actual derivatives of its whole spatial field. With a finite Galerkin chart, the same algebra gives the derivative of the corresponding finite objective if (5) uses the same stiffness matrix, quadrature, tail representation and gauge as the forward solves. It then remains a finite derivative and not a continuum error certificate.

If a post-chart translation $c\in\mathbb R\times S^1$ is an optimization variable, its derivative is simply $\partial_c\mathcal J=\int_{\mathcal C}h\,dp$, because $D\chi$ does not change. The two corresponding constants must not be independently fixed at both radial ends.

## One reference for many worlds

For a reference perturbation $\dot\ell_*(y)$, with the worlds and charts fixed,
$$
 \dot{\mathcal J}_{\rm reference}
   =-\int_{\mathcal C}\omega(y)\Phi'(\log\rho(y)-\ell_*(y))
                                   \dot\ell_*(y)\,dy .
$$
For several times with fixed positive weights, these expressions add while there is only one $\ell_*$. In the unrestricted quadratic case the minimizing reference log-factor is their weighted mean at the *same* common coordinate. In a prescribed finite linear space it is the corresponding weighted projection. If this minimization is solved accurately, its stationarity removes the derivative of the fitted reference from the derivative of the minimized objective; the physical gradients (8) still use each world's full chart response.

This provides an economical way to change actual whole surfaces and one common general metric together. It does not substitute a separate metric per time. A final construction must still demonstrate the common tensor bound on the entire sphere and all times, convergence with the reference and parameter range fixed, an actual global chart, the material displacement, unmarked shape displacement, and the complete two-sided normal tube.

## The complete finite metric tensor uses the same two adjoints

The scalar objective has an immediate extension that includes the actual anisotropy of a finite coordinate map. This matters before its harmonic-coordinate discretization has converged. Set
$$
 K=\rho_*(\chi)^{-1}C^TIC
$$
and replace $\Phi(e)$ in (1) by a differentiable function $\Psi(K)$ of the full symmetric positive matrix. Write $D=\partial\Psi/\partial K$, a symmetric matrix. For example
$$
 \Psi(K)=\tfrac14\|K-I_2\|_F^2,\qquad D=(K-I_2)/2.                \tag{9}
$$
The objective is zero precisely when the full relative tensor is the identity. This implication does not assume that the finite chart is exactly conformal; it still requires an actual global diffeomorphism for the common material interpretation.

The direct metric stress and the chart-gradient and chart-value sources are now
$$
 R_0=\frac{j\omega}{\rho_*}CDC^T,\qquad
 F=j\omega C(\Psi I_2-2DK),\qquad
 h=j\big(\Psi\nabla\omega-\omega(D:K)\nabla\ell_*\big).           \tag{10}
$$
The row and column convention for $F$ is $F_{ia}$, as in (5). Solve the same two adjoints with right side
$\int_{\mathcal C}(F_{ia}\partial_iE\eta+h_aE\eta)\,dp$.
Their $T$ is unchanged from (7), and
$$
 S=R_0-\tfrac12(T:A)I^{-1}+dI^{-1}TI^{-1},\qquad
 \dot{\mathcal J}=2\int_\Omega(DX\,S):D\dot X\,dp.              \tag{11}
$$

To check every term, put $Z=\dot B C$. Then
$$
 \dot K=\rho_*^{-1}C^T\dot I C-Z^TK-KZ
              -K\,\nabla\ell_*\cdot\dot\chi .
$$
Contraction with $D$, combined with
$\dot j=j\,C_{ia}\partial_i\dot\chi_a$ and the derivative of the weight,
gives (10). Eliminating the chart responses uses (5)--(6) exactly as before.
For the original log-area functional,
$\Psi(K)=\Phi(\tfrac12\log\det K)$ and
$D=\tfrac12\Phi'K^{-1}$; (10) reduces to (2)--(3), verifying the scalar specialization.

The reference-log derivative is
$-\int_{\mathcal C}j\omega(D:K)\dot\ell_*(\chi)\,dp$, and the two post-chart
shift derivatives are again $\int h\,dp$. The full-tensor objective is not
quadratic in $\ell_*$, so the earlier log-mean elimination is specific to the
log-area quadratic objective. For the finite implementation, the actual
$K$, common reference and full response operator must be used consistently
in both the adjoint and any directional check.


## 10. A fixed general tensor on the common sphere

The common reference need not be a scalar multiple of the standard
cylindrical metric. Let \(G(y)\) be one positive \(C^1\) tensor, fixed
throughout the physical variation and at every time. Write
\[
 C=(D\chi)^{-1},\qquad H=C^TIC,\qquad R=G(\chi)^{-1},
 \qquad
 \Psi(H,G)=\frac14\operatorname{tr}\bigl((RH-\mathrm{Id})^2\bigr).
\]
Although \(RH\) need not be symmetric in the displayed coordinates, it
is similar to the positive symmetric relative tensor. Thus \(\Psi\)
is the sum of the squared relative spectral errors divided by four.
It is invariant under simultaneous changes of the material tangent
basis. The integration density \(\omega(y)\,dy\) is fixed independently,
as before.

The two symmetric derivatives, in the original common coordinates, are
\[
 D_H=\frac12(RHR-R),\qquad
 D_G=\frac12(RHR-RHRHR).
\]
Indeed, differentiating \(R=G^{-1}\) gives \(\delta R=-R\,\delta G\,R\);
cyclic invariance of the trace then gives
\(\delta\Psi=D_H:\delta H+D_G:\delta G\).
No derivative of an eigenvector or matrix square root is required.

For an actual coordinate variation, set \(Z=\delta(D\chi)C\). Then
\[
 \delta H=C^T\delta I\,C-Z^TH-HZ,\qquad
 \delta[G(\chi)]=G_{,a}(\chi)\,\delta\chi^a .
\]
The first identity separates the physical metric variation from the
coordinate-gradient variation. The second is the evaluation of the
same frozen field at the moved coordinate. In particular it is present
even when there are no optimization variables for the reference.

The two chart loads are now obtained from
\[
 \boxed{\quad
 F=j\omega\,C\bigl(\Psi\,\mathrm{Id}-2D_HH\bigr),\qquad
 h_a=j\bigl(\Psi\,\omega_{,a}
                    +\omega\,D_G:G_{,a}\bigr).
 \quad}                                                   \tag{26}
\]
Here \(F_{ia}\) pairs with \(\partial_i\delta\chi^a\); in general
\(D_HH\) must retain this order. The direct physical metric stress is
\[
 R_0=j\omega\,C D_H C^T.                                    \tag{27}
\]
Using (26) in the same two whole-cylinder adjoint equations, including
both exact harmonic tails, and eliminating the conductivity variation
gives exactly
\[
 \boxed{\quad
 S=R_0-\frac12(T:A)I^{-1}+d\,I^{-1}TI^{-1},\qquad
 \delta J=2\int_\Omega (DXS):D\delta X .
 \quad}                                                   \tag{28}
\]
The boundary operator, gauge, number of adjoint right sides and
physical support assumptions are unchanged. This is a general
two-component coordinate adjoint, not a claim that a nonconformal
finite map has become conformal.

As a check, take \(G=\rho_*\mathrm{Id}\). Then
\(D_H=(K-\mathrm{Id})/(2\rho_*)\) and
\(D_G:G_{,a}=-\tfrac12(K-\mathrm{Id}):K\,(\log\rho_*)_{,a}\).
Equations (26)--(28) reduce to the complete scalar-reference tensor
formulas above, including their sign.

A simultaneous change of the *one* reference by a symmetric field
\(\dot G(y)\) has the separate variation
\[
 \delta_G J=\int j\omega\,D_G:\dot G(\chi)\,dp.
\]
A field obtained once by combining the nine saved anchor tensors is a
legitimate fixed reference after it has been selected. Recomputing it
independently for each candidate would be a different optimization
problem and would require its reference variation or an applicable
envelope argument. A separate tensor at each time would not satisfy
the task.

One useful globally defined choice is an arithmetic mean \(H_0\) of
the anchor tensors, multiplied by a positive scalar constructed from
the eigenvalues of their pairs with \(H_0\). With \(n\) anchors and
\(p>0\), the normalized choice
\[
 G=\frac12\left[
 \left(\frac1{2n}\sum_{i=1}^n
       \operatorname{tr}[(H_0^{-1}I_i)^p]\right)^{1/p}
 +
 \left(\frac1{2n}\sum_{i=1}^n
       \operatorname{tr}[(H_0^{-1}I_i)^{-p]\right)^{-1/p}
 \right]H_0
\]
uses the trace of each indicated matrix power. Positive
eigenvalues make this smooth as a function of the positive tensors,
including at repeated eigenvalues. The same expression in every
coordinate chart defines one tensor on the entire sphere. Identical
anchors return their common tensor exactly. The unnormalized
\(p=1400,n=9\) expression used in the earlier numerical comparison
instead multiplies identical anchors by
\(\cosh(\log(18)/1400)\); it must not be carried as an unexplained
nonzero error floor into a machine-precision claim.

The actual two spatial derivatives of the reference above can be
formed from the first and second Cartesian derivatives of the
anchor maps. The independent implementation
[r939_recover_a_single_tensor_and_both_true_material_derivatives_from_all_nine_world_two_jets.py](../scripts/r939_recover_a_single_tensor_and_both_true_material_derivatives_from_all_nine_world_two_jets.py)
provides both the original and normalized conventions. These
formulas establish the derivative and a legal fixed-target choice;
they do not establish a small uniform common-metric error, global
reach or a completed flex.


## 11. An exact spectral merit that emphasizes the largest tensor errors

The full quadratic objective in the first physical experiment had
accurate derivatives but allowed a large pointwise error to increase.
It is legitimate to change the scalar spectral function while retaining
the same physical world, target and two-coordinate operator. For a
positive relative tensor \(K\), set
\[
 \Psi_{\alpha,s}(K)=
 \frac{e^{-s}}{\alpha}
 \operatorname{tr}\!\left[
   \exp\!\left(\frac{\alpha}{2}(K-\mathrm{Id})^2\right)
   -\mathrm{Id}\right],\qquad \alpha>0 .
\]
The shift \(s\) is one fixed numerical scaling, not a candidate-dependent
quantity. This function is nonnegative and vanishes exactly at
\(K=\mathrm{Id}\). Its matrix derivative is the entire spectral function
\[
 D_K=e^{-s}(K-\mathrm{Id})
            \exp\!\left(\frac{\alpha}{2}(K-\mathrm{Id})^2\right).
\]
Repeated eigenvalues cause no singularity. If \(WGW^T=\mathrm{Id}\) and
\(K=WHW^T\), the physical and reference derivatives are
\[
 D_H=W^TD_KW,\qquad
 D_G=-RHD_H=-D_HHR.
\]
The two expressions for \(D_G\) agree and are symmetric. This follows
either from differentiating the invariant trace function of \(RH\), or
from the spectral representation in a \(G\)-orthonormal basis. Substituting
these derivatives and this \(\Psi\) in (26)--(28) gives exactly two
adjoints again. The code uses the symmetric average of the two displayed
forms of \(D_G\) solely to remove floating-point asymmetry, and uses
\(\operatorname{expm1}\) for the value near zero error.

This merit does not by itself turn quadrature samples into a uniform
certificate. There is, however, a precise route from a certified
integral and a certified spatial-time modulus to a uniform bound.
On a compact domain with positive measure \(\mu\), let
\(e(z)=\max_i|\lambda_i(K(z))-1|\), let its modulus be \(m_e(r)\), and
suppose every radius-\(r\) ball in that domain has measure at least
\(v(r)>0\). For \(E=\max e\), a ball around a maximizing point satisfies
\(e\ge E-m_e(r)\). Nonnegativity elsewhere and the contribution of
the one largest-error eigenvalue imply
\[
 J_{\alpha,s}\ \ge\
 \frac{e^{-s}v(r)}{\alpha}
 \left\{\exp\!\left[
 \frac{\alpha}{2}(E-m_e(r))_+^2\right]-1\right\}.
\]
Consequently
\[
 E\le m_e(r)+
 \sqrt{\frac{2}{\alpha}
 \log\!\left(1+\frac{\alpha e^s J_{\alpha,s}}{v(r)}\right)} .
\]
The domain may be the sphere times the full time interval if the
measure and modulus include time. A finite nine-time quadrature
does not supply that hypothesis. In the immediate computation the
new function is used to choose better physical directions, and the
independent uniform metric and geometric gates remain mandatory.


## 12. Choose the target before the common registration to retain the hard caps

Averaging tensors in different cap registrations can lose an exact
intrinsic constraint of the cap. For example, the two metrics
\[
 g_1=\frac4{(1+|z|^2)^2}|dz|^2,\qquad
 g_2=\frac{4a^2}{(1+a^2|z|^2)^2}|dz|^2
\]
both have Gaussian curvature one. Their arithmetic mean has curvature
\[
 K_{\frac12(g_1+g_2)}(0)=
       \frac{2(1+a^4)}{(1+a^2)^2}.
\]
For \(a=2\) this is \(34/25\). Expanding their conformal factors to
second order at the origin and applying
\(K=-(2\lambda)^{-1}\Delta\log\lambda\) proves the displayed value.
Thus the average of differently registered copies of a round cap
does not automatically provide a reference compatible with an
unchanged round cap. The earlier finite general-tensor comparison
remains a legal comparison; it supplies no such compatibility claim.

There is a consistent target choice for the present compact physical
variations. First use the **original shared cap coordinates** to form
one positive metric \(\bar g\) from the nine chosen actual tensors
\(I_i\). The normalized mean of section 10, or their arithmetic mean,
returns the exact common tensor wherever all \(I_i\) coincide. Hence
\(\bar g=r(x)^2\mathrm{Id}\) on both retained polar ends. It extends
over the original sphere and retains the exact cap metric.

Next solve just one new reference coordinate equation, with the same
fixed Galerkin space, harmonic tails and zero post-chart constants,
using \(\bar g\). Let its certified globally invertible solution be
\(\chi_*\), and fix
\[
 G(y)=(D\chi_*(p))^{-T}\bar g(p)(D\chi_*(p))^{-1},
 \qquad p=\chi_*^{-1}(y).
\]
This is one tensor on the common sphere, selected once before any new
physical step. All subsequent physical coordinate equations use the
same zero post-chart constants. If all actual \(I_\tau\) were equal to
\(\bar g\), uniqueness of that *same finite* Galerkin equation would
give \(\chi_\tau=\chi_*\), and their relative tensors would be exactly
\(G\). This consistency statement holds for the fixed finite
coordinate space. It does not require calling the finite map exactly
conformal, and it introduces no reference error floor merely from
having used that coordinate space.

For the actual evaluation let \(C=D\chi_*^{-1}\), and let
\(C_{i,ac}\) denote the second derivatives of its inverse. Both target
derivatives are
\[
 G_{ab,c}
 =\bar g_{ij,k}C_{kc}C_{ia}C_{jb}
  +\bar g_{ij}C_{i,ac}C_{jb}
  +\bar g_{ij}C_{ia}C_{j,bc}.
\]
They need only the actual Cartesian two-jets of the frozen anchor
worlds and the two-jet of the one reference map. The reference fields,
their one new two-right-side coordinate solve, and all evaluation
queries are retained separately from the subsequent physical worlds.
The zero coordinate constants are a new material registration; old
marked-displacement witnesses are therefore not transferred without
checking them again. Positive reference-chart determinant, common
metric convergence and the physical tube remain separate requirements.


## 13. Use the retained forward factors for uniform full-tensor bands

The two-adjoint construction above differentiates an integrated merit.
For a uniform constraint, keep the same actual physical world, frozen
general tensor, finite coordinate space and entire-end boundary energy.
Let \(P=DX\), \(I=P^TP\), \(A=\sqrt{\det I}\,I^{-1}\), and let \(c_a\)
be the two solved coordinate coefficient vectors. For an actual compact
Cartesian change \(V_m\), put
\[
 \dot I_m=P^TDV_m+(DV_m)^TP.
\]
The exact conductivity variation is
\[
 \boxed{\quad
 \dot A_m=\tfrac12\operatorname{tr}(I^{-1}\dot I_m)A
       -\sqrt{\det I}\,I^{-1}\dot I_m I^{-1}.
 \quad}                                                       \tag{13.1}
\]

Differentiate the complete two-coordinate weak equation itself. Its
right-hand side for the response of component \(a\) is
\[
 M\dot c_{a,m}
   =-\int_{\rm core} D\varphi^T\dot A_m\,D\chi_a\,dx\,du.       \tag{13.2}
\]
The compact physical columns and their first two jets vanish at the
hard-cap boundaries and on both ends. Consequently \(\dot A_m=0\)
there, and the exact Fourier end energy has zero variation. Its
nonzero unvaried contribution is still part of the same matrix \(M\).
Thus the already factored full forward matrix solves every column of
(13.2). The entire-tail response is the harmonic extension of these
same coefficient responses; setting the material-coordinate response
to zero on a hard physical cap would be incorrect.

Write \(B=D\chi\), \(C=B^{-1}\), \(H=C^TIC\), and evaluate the one fixed
target \(G\) at \(y=\chi(p)\). For any linear combination of the physical
columns,
\[
 \begin{split}
  \dot y&=\varphi\dot c,& \dot B&=D(\varphi\dot c),&
  Z&=\dot B C,\\
  \dot H&=C^T\dot I C-Z^TH-HZ,&
  \dot G&=G_{,a}\dot y^a.                                    \tag{13.3}
 \end{split}
\]
The second equation in (13.3) is present even though the definition of
the target is frozen: the physical material map moves its evaluation
point. These formulas apply also to the entire tails, where
\(\dot I=0\) but generally \(\dot B\ne0\) and \(\dot G\ne0\).

For a fixed requested error \(e\ge0\), the finite first-variation band
is the pair of affine matrix inequalities
\[
 (1-e)(G+\dot G)\preceq H+\dot H
                \preceq(1+e)(G+\dot G).                     \tag{13.4}
\]
At any actual evaluated material point choose a fixed ray \(v\) with
\(v^TGv=1\). Put \(u=Cv\) and \(h=Hv\). The upper support row has left
side
\[
  2(Pu)\cdot(DV\,u)
   -2h\cdot(\dot B\,u)
   -(1+e)(v^TG_{,a}v)\dot y^a
\]
and upper bound \((1+e)v^TGv-v^THv\). The lower row is the negative of
the same expression with \(1-e\), with bound
\(v^THv-(1-e)v^TGv\). No derivative of \(v\) occurs.

Whiten each of the two current affine matrices with a fixed
\(WGW^T={\rm Id}\). A negative eigenvector supplies a separating ray
\(v=W^Tq\); after it is chosen, that ray is kept fixed while forming
the linear row. This is valid at repeated eigenvalues. The eigenvector
is a witness for a matrix inequality, not a differentiable spectral
coordinate.

A phase slack \(\rho\ge0\) in these normalized support rows means
adding \(\rho G\), with the **base** \(G\), to each of the two matrices
in (13.4). It is not a replacement reference tensor and does not prove
a finite tolerance \(e+\rho\): the term involving both a changed bound
and \(\dot G\) would be of second order. Dense separation must scan
the core and both entire-end quadratures at the chosen \(\rho\).
The physical bending and trust constraints remain hard rows.
Minimizing a positive physical Riesz norm within the relaxed rows
selects a finite direction only.

The registered implementation saves each new column response and its
right-hand side before the quadratic master, saves every master and
witness, and checks (13.3) by solving two genuinely displaced physical
worlds. It keeps the original target definition and all previously paid
target-query fields. A candidate is accepted only after solving its
actual nonlinear coordinate equation and reading a strictly smaller
maximum full relative-tensor error together with the current sampled
physical curvature, both ordered-ball signs, and diameter gate.
Neither (13.4), a phase-LP certificate, nor a finite collection of
samples proves the continuous completion conditions.


## 14. A reference supplied by one actual frame and its coupled variation

An independently fitted positive tensor need not be intrinsically
compatible with the required physical thickness. Section 12 already
gives an elementary example in which averaging two round-cap metrics
changes Gaussian curvature. This observation does not by itself
exclude any numerical tensor in the present run. In particular the
large curvature of a different pooled reference must not be transferred
to the normalized original-coordinate reference used here.

A direct alternative in the next candidate problem is to choose one
actual material time \(a\), and use its true induced metric as the
common reference. In the same common coordinates as the other frames,
write
\[
 G_X(y)=H_a(p_a(y)),\qquad
 H_a=C_a^TI_aC_a,\quad p_a=\chi_a^{-1},\quad C_a=(D\chi_a)^{-1}.
                                                               \tag{14.1}
\]
Every candidate then has one reference metric, supplied by its actual
anchor frame. If the anchor frame has a proved principal-curvature
bound \(B\), the Gauss equation gives \(|K_{G_X}|\le B^2\).
This removes a possible incompatibility of an independently fitted
reference; it does not prove an isometric motion exists.

The anchor physical world and its coordinates may vary jointly with
the other worlds while optimizing candidates. All Cartesian
coefficients remain in one specified vector space. At a current
non-anchor source point \(p\), first compute \(y=\chi_\tau(p)\) and
\(p_a=\chi_a^{-1}(y)\). A dot on \(H_a(p_a)\) in the next display means
the change at that fixed anchor source point, including the change of
\(C_a\). Differentiating the inverse map yields
\[
 \boxed{\quad
 \delta[G_X(\chi_\tau(p))]
   =(\delta H_a)_{p_a}
       +G_{X,j}(y)\bigl(\delta\chi_\tau^j(p)
                       -\delta\chi_a^j(p_a)\bigr).
 \quad}                                                        \tag{14.2}
\]
The two terms involving the maps cannot be omitted. Indeed
\(\delta p_a=C_a(\delta\chi_\tau-\delta\chi_a)\), while
\(\partial_{p_a}H_a\,C_a=\partial_yG_X\).

Formula (13.2) provides the anchor coordinate response as well as the
other frames' responses. The same finite response can be evaluated at
every inverse-anchor query point. Formula (13.3), evaluated there,
then gives \(\delta H_a\). Thus (14.2) requires no new independent
reference coefficients or independent fitted tensor derivatives.
It uses the actual anchor two-jet, its map two-jet, and its complete
physical-column coordinate responses.

The upper fixed-Rayleigh row of section 13 acquires the extra term
\[
 -(1+e)\left\{v^T\delta H_a v
          -(v^TG_{X,j}v)\delta\chi_a^j\right\};
\]
the lower row acquires the negative of this expression with \(1-e\).
The original current-frame target-evaluation term is retained, giving
exactly the combined variation (14.2). This is a coupled finite
candidate problem, with one actual induced reference for each
candidate.

A decrease of this jointly changing candidate error must not be
reported as a decrease against the old frozen mean tensor. After a
candidate is selected, (14.1) defines the single metric to be frozen
for the required full-time, fixed-parameter refinement. Neither
choosing an anchor nor changing it between separate candidate designs
is a substitute for that final fixed-metric test.
