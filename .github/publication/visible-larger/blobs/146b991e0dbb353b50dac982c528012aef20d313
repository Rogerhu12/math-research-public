# R1076. Closed spatial rings with the true Run134 angular metric, an explicit Lorentz normalization and a scalar inverse arclength

There is a finite angular representation on the actual clamped mast annulus in which all three components of the closure vector and the angular entry of the true initial metric are satisfied identically. The reference remains the native finite frame of Run134. The two rigid pieces have their original poses, their actual rim labels, and their original complete spatial two-jets. The construction admits strictly nonplanar rings and gives direct formulas for both remaining Gram entries. No new computation or numerical normal-tube estimate accompanies the construction.

## The finite native input and its two unchanged Gram rows

Use \(a=1.02,\ b=4.65,\ e(q)=(\cos q,\sin q,0)\). Write \(U(r)\) for the normalized quaternion of the actual finite Run134 frame and \(S(r)\) for its rotation. Specifically the native donor integrates its stated Bishop equation on its original nodes, stores a quintic Bernstein-Hermite interpolant of the unnormalized quaternion, and evaluates the normalized interpolant and its own two derivatives. This description assumes the original quaternion polynomial does not vanish on the radial interval. A rigorous certificate about its floating coefficients requires the corresponding normalization bound. No identity for the smooth original ODE between finite nodes is used below.

Let \(Z_\alpha\) be vertical rotation and \(K(r,\alpha)=Z_\alpha S(r)Z_{-\alpha}\). The input represents the following actual native annulus and the initial metric is taken from its zero-time position:
\[
 X(r,q,\alpha)=rK(r,\alpha)e(q),\qquad F_0(r,q)=rS(r)e(q).
\]
This agrees with the literal call native_jets in r1070_positive_mast_world.py. At the inner rim the realized mast frame is \(Z_\alpha S(a)Z_{-\alpha}\). At the outer rim the fixed housing frame is the identity. The prescribed end quaternion first and second derivatives vanish because the finite donor uses zero angular velocity and its zero derivative at both end nodes. Normalization preserves those two derivative conditions. Thus the native annulus has the two common rim jets used by the original rigid pieces in their physical charts. If an implementation represents the finite nodal data with a nonzero roundoff discrepancy, that discrepancy remains a measured or enclosed numerical quantity.

Define the material angular-velocity vector by \(S^t S_r v=\omega(r)\times v\). For the native position \(K^tK_r v=(Z_\alpha\omega)\times v\). Direct differentiation gives
\[
 G^0_{qq}=r^2,\qquad G^0_{rq}=r^2\omega_z,\qquad
 G^0_{rr}=1+r^2\big(|\omega|^2-(\omega\cdot e(q))^2\big).
\]
At positive phase \(q\) in the last expression is replaced by \(q-\alpha\). The other two native entries are unchanged. In particular the finite reference can have \(\omega_z\ne0\) between nodes even when the ideal input ODE has zero axial angular velocity. None of the subsequent formulas sets the finite mixed target to zero.

## A closed ring from a nonclosed three-dimensional velocity

Regard vectors as pure imaginary quaternions; their Euclidean norm is the quaternion norm. Use the quaternion units \(\mathbf i,\mathbf j,\mathbf k\) corresponding to the three Cartesian axes, with \(\mathbf j=e'(0)\). At fixed \(r,\alpha\) choose a finite antiperiodic half-integer Fourier quaternion \(Q(\xi)\) with no zero. A concrete representation is
\[
 Q=\sqrt r\,{\cal K}(r,\alpha)z(\xi)(1+W(r,\xi,\alpha)),\quad
 z(\xi)=\cos(\xi/2)+\mathbf k\sin(\xi/2),
\]
where \({\cal K}\) is a unit quaternion for \(K\), with the global lift \(z(\alpha)U(r)\overline{z(\alpha)}\). The freely variable \(W\) is a real-quaternion-valued integer Fourier polynomial in \(\xi\), with spatially \(C^2\) coefficients, zero for all \(r,\xi\) at \(\alpha=0\). Its value and radial derivatives through order two vanish at both rims. For example one may multiply all coefficients by a radial window with triple zeros there, or have them vanish in fixed positive-width collars. These conditions concern spatial derivatives of the same word, including the free phase dependence. A global sign change of a quaternion describing the same rotation has no effect on any physical velocity.

Set \(v=Q\mathbf j\overline Q,\ h=|Q|^2=|v|\). These are a vector and a scalar integer Fourier polynomial, even though the spinor \(Q\) itself changes sign after one revolution. Use actual integrals
\[
 E=\int_0^{2\pi}h\,d\xi,\quad p=\int_0^{2\pi}v\,d\xi,\quad
 D=\sqrt{E^2-|p|^2},\quad L_0=2\pi r.
\]
Assume \(E>|p|\), equivalently the direction \(v/h\) is not constant on the ring. The following expressions have no singular axis choice at \(p=0\):
\[
 h_*={L_0\over D^2}(Eh-p\cdot v),\qquad
 v_*={L_0\over D}\left[v+p\left({p\cdot v\over D(E+D)}-{h\over D}\right)\right].
\]
To verify the pointwise identity, take the spatial coordinate parallel to \(p\) when \(p\ne0\). Before the common factor \(L_0/D\) the new time and parallel component are \((Eh-|p|v_\parallel)/D\) and \((Ev_\parallel-|p|h)/D\), respectively. The perpendicular vector is unchanged. The difference of the squared time and squared spatial norm remains \(h^2-|v|^2=0\); the new time is positive. At \(p=0\) the displayed formulas directly give the same result. Applying the same linear map to \((E,p)\) gives \((D,0)\). Therefore
\[
 |v_*|=h_*>0,\qquad \int v_*=0,\qquad \int h_*=L_0.
\]
The mean vector can be nonzero before this transformation. There is no Newton solve for its three components, no change of material longitude, and no adjustment at a single closure seam in these operations.

For a geometric, uniform domain, take \(\sup |W|\le\varepsilon\le1/8\). The unperturbed \(v_0=rK e'(\xi)\) has zero mean. Norm multiplicativity and triangle inequalities give
\[
 r(1-\varepsilon)^2\le h\le r(1+\varepsilon)^2,\quad
 |v-v_0|\le r(2\varepsilon+\varepsilon^2),\quad
 E-|p|\ge L_0(1-4\varepsilon).
\]
Similarly \(E+|p|\le L_0(1+4\varepsilon+2\varepsilon^2)\). Since \(D^2=(E-|p|)(E+|p|)\),
\[
 { (1-\varepsilon)^2\over1+4\varepsilon+2\varepsilon^2}
 \le {h_*\over r}
 \le {(1+\varepsilon)^2\over1-4\varepsilon}.
\]
At \(1/8\) these bounds are \(1/2\) and \(81/32\). They are sufficient bounds on a whole range of freely variable physical rings. The general formulas also apply to larger words when the actually defined \(h>0\) and \(E>|p|\) are established.

## The position and all six spatial quantities

Define the increasing periodic lift and its inverse by
\[
 A(r,\xi,\alpha)=r^{-1}\int_0^\xi h_*(r,u,\alpha)\,du,\qquad
 A(r,\xi(r,q,\alpha),\alpha)=q .
\]
It has \(A(0)=0\) in its angular argument, \(A(\xi+2\pi)=A(\xi)+2\pi\), and \(A_\xi=h_*/r>0\). There is one real inverse with \(\xi(0)=0\), continued by the same lift. For the material point marked \(q=0\) prescribe \(c(r,\alpha)=rK(r,\alpha)e(0)+d(r,\alpha)\). The optional translation \(d\) vanishes identically at zero phase and has a zero two-jet at the two rims. Put
\[
 P(r,\xi,\alpha)=c(r,\alpha)+\int_0^\xi v_*(r,u,\alpha)\,du,\qquad
 F(r,q,\alpha)=P(r,\xi(r,q,\alpha),\alpha).
\]
The mean of \(v_*\) is zero. Every component of \(P\) is a genuine periodic trigonometric primitive. The positive time component has a primitive consisting of one linear part and a trigonometric polynomial. Both can be integrated term by term in exactly the same Fourier representation. Unlike a variable-end numerical quadrature paired with a separately supplied tangent, these are derivatives of one position. The scalar inverse can be bracketed on a full period; an approximate inverse and rounded coefficients in a future computation need their true residual and derivative error controls. The exact-real statement uses the defined inverse.

Here are the ordinary derivatives at fixed physical phase; subscripts of \(P,A\) keep the other original argument fixed. All are evaluated at the one inverse \(\xi\):
\[
 \begin{aligned}
 \xi_q&=A_\xi^{-1}, &\xi_r&=-A_r/A_\xi,\\
 \xi_{qq}&=-A_{\xi\xi}/A_\xi^3,
 &\xi_{rq}&=-(A_{r\xi}+A_{\xi\xi}\xi_r)/A_\xi^2,\\
 \xi_{rr}&=-(A_{rr}+2A_{r\xi}\xi_r+A_{\xi\xi}\xi_r^2)/A_\xi .
 \end{aligned}
\]
Together with the position these give the five remaining components of the six-jet:
\[
 \begin{aligned}
 F_r&=P_r+P_\xi\xi_r,&F_q&=P_\xi\xi_q,\\
 F_{rr}&=P_{rr}+2P_{r\xi}\xi_r+P_{\xi\xi}\xi_r^2+P_\xi\xi_{rr},\\
 F_{rq}&=P_{r\xi}\xi_q+P_{\xi\xi}\xi_r\xi_q+P_\xi\xi_{rq},&
 F_{qq}&=P_{\xi\xi}\xi_q^2+P_\xi\xi_{qq}.
 \end{aligned}
\]
These identities apply at the angular seam by the periodic lift. At radial joins the same \(C^2\) coefficients and matching normalized frame give the same Cartesian two-jets on the two sides. Crucially,
\[
 |F_q|^2 = |v_*|^2(r/h_*)^2=r^2=G^0_{qq}
\]
at every material point and every phase. When \(W=d=0\) the boost is identity, the length scale is one, \(A=\xi=q\), and the spatial primitive is exactly \(rK e(q)\). Vanishing to order two at a rim therefore recovers precisely its value and both native derivatives; the initial phase recovers the entire fixed \(F_0\). The mast and housing outside this annulus keep their prescribed geometry.

## An explicit nonplanar circle deformation

Choose \(W=\varepsilon(r,\alpha)\mathbf i\cos(2\xi)\) and \(d=0\), with the above endpoint and initial conditions, and call \(w=\varepsilon\cos(2\xi)\). Removing the constant-in-\(\xi\) frame \(K\), the unnormalized vector and speed are
\[
 v/r=(1-w^2)e'(\xi)+2w e_z,\qquad h/r=1+w^2.
\]
All horizontal modes of \(v\) have frequencies \(1,3,5\), while the vertical mode has frequency two. Its mean vector is exactly zero and \(E=L_0(1+\varepsilon^2/2)\). The procedure still normalizes total length and enforces the true material angular metric. For any nonzero \(|\varepsilon|\le1/8\) this ring lies in no plane. If a constant vector were orthogonal to all ring tangents, adding its two tangency equations at \(\xi,\xi+\pi\) would force its vertical component to vanish. The remaining horizontal equations require it to be orthogonal to every \(e'(\xi)\). Thus the only such vector is zero. Uniform rescaling or the monotone arclength reparametrization cannot change this fact. This is a family of closed curves in the actual world geometry, including the two prescribed rigid poses, and not merely a list of tangent directions.

## What the mixed and radial equations still require

For the field above let \(m=F_r\cdot F_q\), \(e_1=|F_r|^2\). The true remaining targets are \(m_0=r^2\omega_z\) and \(e_0=G^0_{rr}\) given above. The preserved angular row alone does not control their errors. One further material operation with an explicit global endpoint restriction is available: on each ring replace \(q\) by \(q+\sigma(r,\alpha)\). Then
\[
 \widetilde m=m(r,q+\sigma,\alpha)+r^2\sigma_r,\qquad
 \widetilde e_1=e_1(r,q+\sigma,\alpha)+2\sigma_r m(r,q+\sigma,\alpha)+r^2\sigma_r^2 .
\]
If \(\bar m=(2\pi)^{-1}\int m\,dq\), starting at \(\sigma(a)=0\), the choice
\(\sigma_r=(m_0-\bar m)/r^2\) pays the angular mean of the mixed equation. The far material labels agree only when \(\int_a^b(m_0-\bar m)r^{-2}\,dr\) is an integer multiple of \(2\pi\). A continuous family starting with the original labels has integer zero whenever that endpoint condition holds throughout. The radial derivatives of \(\sigma\) through order two must also match those of the original material labels at both rims; this follows, for example, if the construction is native in true boundary collars and the integral is zero. Without these conditions the operation with one anchored edge does not fix the other edge. A translation depending only on \(r,\alpha\) adds \(d_r\cdot F_q\) to \(m\), with exactly zero ring mean by Cartesian closure. Its effect on the nonconstant mixed modes and on \(e_1\) must still be evaluated in the same material coordinates.

In particular this representation supplies a positive domain, three exact spatial closure moments, complete material two-jets and one full marked Gram row. The two other entries, all principal curvatures, the ordered normal chords, global embedding and the quantitative image conclusions remain separate requirements. Changing the ring dictionary to use this construction is a possible future input. The actual science and budgets of Runs 132, 134, 135 and 136 are unchanged.

Native source identities are r1070_poisson_clock_and_bishop_frame.py (Git b8102fd109cab50faa1e7a6537fc957ca1d1dc68), r1070_positive_mast_world.py (954e64f7923ac69f1af4a80ec83d702c0e82a268), and r1067_rigid_mast_and_fixed_housing.py (06affc2ede9496e1c0ad68adfbdbf4dce259fc50). The complete Run134 original parameters are Git d2a681ead30d4a26c40f815b6de24fe3a4b3e2d2. This proof uses their finite reference-frame semantics, not an independently integrated replacement metric.
