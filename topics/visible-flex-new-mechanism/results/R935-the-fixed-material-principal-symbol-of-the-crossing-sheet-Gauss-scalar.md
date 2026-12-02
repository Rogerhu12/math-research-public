# R935. The principal symbol of the fixed-material Gauss scalar through a parabolic latitude

The mixed-longitude construction in [the unit Gauss closure result](R935-one-scalar-unit-rotation-closure-on-crossing-Gauss-sheets-of-the-octic.md) extends across zero signed Gauss area. On a regular interior cylinder the equation has an explicit first-order system. The sign of the discriminant of its two nontrivial characteristic speeds depends only on the curvature of the given material, also at finite target-normal displacements within the chart.

## Material frame

Use material latitude $\ell$ increasing south to north and longitude $q$ of the original Gauss map $n$. Write $p(q,\ell)=n_z$, $u_0=\sqrt{1-p^2}$, $k=p_\ell$. The fixed octic and its positive radial-profile ring modifications have
\[
 X=(\rho(\ell)\cos\phi/\sqrt{P_x},\,\rho(\ell)\sin\phi/\sqrt{P_y},\,\sin\ell),\qquad
 q=\arg(\sqrt{P_x}\cos\phi+i\sqrt{P_y}\sin\phi).
\]
Here $\rho>0$ off the poles and $P_x,P_y>0$. Let
\[
 e=(p\cos q,p\sin q,-u_0),\quad h=(-\sin q,\cos q,0),\quad n=(u_0\cos q,u_0\sin q,p).
\]
The horizontal tangent $X_q$ is perpendicular to the nonzero horizontal component of $n$, and the chosen increasing longitude gives
\[
 X_q=Lh,\qquad X_\ell=A e+B h,\qquad L>0,\quad A=-\cos\ell/u_0<0 .
\]
Thus $X_q\times X_\ell=-LA n$. The relation $n_q\cdot X_\ell=n_\ell\cdot X_q$, obtained by differentiating $n\cdot dX=0$, gives $b:=B/A=p_q/u_0^2$.
In fact if $h_0=(\cos^2 q/P_x+\sin^2 q/P_y)^{-1/2}$ then $b=-p\,\partial_q\log h_0$. To see this, write $p=a/\sqrt{a^2+\cos^2\ell\,h_0^2}$ with $a$ depending only on $\ell$, and differentiate. The oriented Gauss area equals $dq\wedge dp=k\,dq\wedge d\ell$, so the intrinsic curvature is $K_g=k/(-LA)$. All of $p,k,L,A,b$ below are evaluated at the old material point $(\chi(Q,\ell),\ell)$ unless an explicit argument is shown.

## Equivalent scalar system

Use target normal longitude $Q$ and material latitude $\ell$ as independent coordinates. Let $q=\chi(Q,\ell)$, $c=\chi_Q>0$, $d=\chi_\ell$, and $\nu=(\sqrt{U}\cos Q,\sqrt U\sin Q,P)$, $U=1-P^2>0$. The rotation $R$ sends $n$ to $\nu$. Its relative spin $\alpha$ sends $e,h$ respectively to $\cos\alpha\,e_\nu+\sin\alpha\,h_\nu$ and $-\sin\alpha\,e_\nu+\cos\alpha\,h_\nu$. Equality of the oriented area forms and parallelism of this tangent-plane identification give
\[
 P_\ell=kc,\qquad \alpha_\ell=p d,\qquad \alpha_Q=p c-P. \tag{1}
\]
Indeed the sphere-frame spin connection in angle-height coordinates is $p\,dq$, so the relative parallelism condition is $d\alpha=p\,d\chi-P\,dQ$. Its exterior derivative vanishes by the first equation. On a cylinder one must also impose its angular period and choose the additive spin. For a smooth map covering both poles with degree-one longitudes, that period is zero by its limit at a pole. In an evolution from an interior latitude it suffices to impose the last equation with its angular period there. Its $\ell$ derivative then holds by the first two equations and equality of mixed derivatives.

In these coordinates $T=X_q c$ and $V=X_\ell+X_qd$ are the material tangent vectors. The remaining scalar is
\[
 \mathcal R=\frac{R^{-1}\nu_Q\cdot V-R^{-1}\nu_\ell\cdot T}{|T\times V|}.
\]
For completeness, if $R^{-1}\partial_i R$ has axial vector $\omega_i$, parallelism makes $\omega_i$ tangent to $X$. The body-frame curl of the rotated form equals $\omega_Q\times V-\omega_\ell\times T$ and is normal. Since $dn_Q\cdot V-dn_\ell\cdot T=0$ and $R^{-1}d\nu=dn+\omega\times n$, its normal component is the negative of the numerator of $\mathcal R$. Thus (1) and $\mathcal R=0$ close $R\,dX$ exactly. On the whole sphere a smooth closed vector one-form is exact, provided the local constructions fit across charts.

Put $C=\cos\alpha$, $S=\sin\alpha$, $v=P_Q$ and $D=UC+vS$. In the old $e,h$ frame, $\sqrt U\,R^{-1}\nu_Q=(-v C+US)e+(v S+UC)h$ and $\sqrt U\,R^{-1}\nu_\ell=-P_\ell C e+P_\ell S h$. Thus
\[
 \mathcal R=
 \frac{A\{C(bU-v)+S(U+bv)\}
             +L\{D d-S k c^2\}}{\sqrt U\,L|A|c}. \tag{2}
\]
At the reference $bU-v=0$. Wherever $D\ne0$, (1) and (2) are equivalent, when $\mathcal R=0$, to
\[
 \chi_\ell=F=\frac{k c^2 S-(A/L)\{C(bU-v)+S(U+bv)\}}{D},\qquad
 P_\ell=kc,\qquad \alpha_\ell=pF, \tag{3}
\]
with the angular parallel constraint in (1) on one latitude. Every statement also applies pointwise in a separate family parameter while the reference metric remains fixed.

## Principal part and the change of type

For the order-one symbol take derivatives in (3) with respect to $c,v$, holding the undifferentiated fields fixed. Direct calculation gives
\[
 F_c=2kcS/D,\qquad F_v=\frac{(A/L)U-kc^2 S^2}{D^2}.
\]
For the second equality, the terms multiplied by $A/L$ reduce to
$(C-bS)(UC+vS)+S\{C(bU-v)+S(U+bv)\}=U$.
In $\partial_\ell(\delta\chi,\delta P,\delta\alpha)=M\partial_Q(\delta\chi,\delta P,\delta\alpha)+\text{lower order}$, the three rows of $M$ are $(F_c,F_v,0),(k,0,0),p(F_c,F_v,0)$. The angular constraint determines the nonconstant part of the spin. The two roots of the physical $2\times2$ block are
\[
 \mu_\pm=\frac{kcS\ \pm\sqrt{k(A/L)U}}{D},\qquad
 (\mu_+-\mu_-)^2=\frac{4k(A/L)U}{D^2}. \tag{4}
\]
These are the eigenvalues of $M$. Real characteristic curves of this convention have slope $dQ/d\ell=-\mu$. Positive $K_g$ gives a nonreal conjugate pair. Negative $K_g$ gives two distinct real roots. Where $k=0$, the block is a nonzero rank-one nilpotent matrix, since $F_v=(A/L)U/D^2\ne0$. At a simple material zero this gives a change of type. For the radial-profile octic the zeros of $k$ are latitude circles because the numerator of $p_\ell$ has a strictly positive longitude factor. Thus their material locations are independent of the configuration. In general their mixed-coordinate locations are the preimages under $q=\chi$ of the given material zero set.

Equations (2)–(4) require $c>0$ and the regular interior angular chart. At a pole one must pass to the smooth polar disk construction. At $D=0$ the scalar (2) still makes sense whenever its denominator is nonzero, while solving it for $d$ can fail. At the reference $D=U>0$ in the open cylinder. The elliptic cap pair in (4) precludes assuming a stable Sobolev initial-value march through the cap. The formulas supply neither a nonlinear inverse nor a nonzero-load solution.

For a polar-sensitive evaluation one can use $P=p(Q,\ell)+H_Q$, where $H$ is the integrated signed-area potential of the global chart. Then $P_Q=p_q(Q,\ell)+H_{QQ}$ and
\[
 U=u_0(Q,\ell)^2-2p(Q,\ell)H_Q-H_Q^2 .
\]
Here $u_0^2$ is evaluated directly from the squared horizontal radius of the original normal. Together with $P_\ell=kc$ this avoids differentiating a height close to a unit endpoint. Independent differentiation of the reconstructed target map still measures the error of a spatial discretization.
