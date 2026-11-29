# R867. The four characteristic marks of the Enneper rim and one exact radius-design equation

## 1. A one-sided test at the actual rim

Let the annulus metric be $d\ell^2+D(\ell)^2d\phi^2$, with $\ell$ increasing from the Enneper disk into the shoulder. Set $dx=d\ell/D$, $x(0)=0$, $W=D^2$, $u=(\log D)_x=D_\ell$, $K=-D_{\ell\ell}/D$. Assume $D>0$, $D$ is $C^2$ up to the inner rim on the shoulder, and its one-sided third derivative at the rim exists (equivalently here the right derivative of $K$ exists). The marked Enneper disk has $T=3/4$, horizontal coordinate $\zeta-\bar\zeta^3/3$ and height $\Re\zeta^2$. Both the position and the first and second spatial derivatives join its actual hard traces in the material chart.

Use the normal orientation of R866. For the second fundamental form in $(x,\phi)$ set $H=(II_{xx}+II_{\phi\phi})/(2W)$ and $q=(II_{xx}-II_{\phi\phi})/2-iII_{x\phi}$. On the inner rim, $H_0=0$ and $q_0=2T^2e^{2i\phi}$. Suppose that a $C^2$ isometric immersion has $q,H$ continuous up to this boundary and that $q_\phi,H_\phi$ exist and extend continuously from the shoulder through a relative neighborhood of each of the four marks
$$
 \phi_k=\pi/4+k\pi/2,\qquad k=0,1,2,3 .
$$
Their limiting values equal their boundary angular derivatives, by integrating in $\phi$ locally. For the scalar conclusion it suffices to have this extra regularity near any one such mark. A $C^3$ immersion on the closed moving side suffices. A $C^2$ immersion whose three components are finite trigonometric polynomials in this actual material angle with fixed finite degree in a rim neighborhood also suffices. Indeed $n=(F_x\times F_\phi)/W$ in an oriented exact immersion and $II_{ij}=n\cdot F_{ij}$. Each of these fields is then finite Fourier in $\phi$ with continuous radial coefficients. This criterion concerns the final material chart; finite Fourier degree in an auxiliary angle before a nonlinear inverse map does not by itself give the criterion.

The two Codazzi identities and Gauss give
$$
 (\partial_x+i\partial_\phi)q=W(\partial_x-i\partial_\phi)H,\qquad
 -KW^2=|q|^2-W^2H^2 .
$$
These identities apply distributionally to a $C^2$ isometry. For the first identity one differentiates $n\cdot F_{ij}$ in the weak sense, cancels the third derivatives of $F$ by commutation, and uses the continuous derivatives of $n$. The same cancellation follows by smoothing $F$ in an interior chart and passing to uniform limits of its two-jet. Put $V=q-WH$. Its radial derivative is the continuous function
$$
 V_x=-i(q_\phi+WH_\phi)-W_xH
$$
on each of the stipulated neighborhoods. The fundamental theorem for this distributional derivative first gives the radial integral on almost every angular line, and continuity extends it to the marked line. There $V(0)=q_0$, $V_x(0+)=-i(q_0)_\phi=2q_0$. Since $\Re q_0=0$, $\Re V(x)=o(x)$. In particular $2WH\Re V=o(x)$, with no radial derivative of $H$ required at this point. Thus
$$
 -KW^2=|V|^2+2WH\Re V=(1+4x)|q_0|^2+o(x).
$$
Consequently
$$
 K_x(0+)=4(1-D_\ell(0))K(0),\qquad
 \boxed{\ D_{\ell\ell\ell}(0+)=(4-3D_\ell(0))\,D_{\ell\ell}(0)/D(0)\ }.       \tag{1}
$$
All four marks give the same real scalar for a rotational metric. Reversing the unit normal leaves (1) unchanged. This is a compatibility of the actual Gauss and Codazzi equations at a direction with vanishing azimuthal normal curvature. Positive-azimuthal-curvature reduction in R766, integrated defects in R768, the hard two-jets of R860, and the two-sided Hopf moments in R866 serve different purposes. Equation (1) here is used to test the specific central quintic and its actual radius-design coordinates. Continuity of the second fundamental form alone gives no bound on the angular derivatives used in the proof.

## 2. Test of the undeformed R860 quintic

For the inner Enneper traces, write
$$
 D_0=T(1+T^2)=75/64,\qquad d_0=\frac{1+3T^2}{1+T^2}=43/25,\qquad
 e_0=\frac{4T}{(1+T^2)^3}=12288/15625 .
$$
The right side of (1) is $b_*=4(1-5T^2)/(1+T^2)^5$, strictly between $-1$ and $0$. This fixes precisely one derivative beyond the two already joined by R860.

Let $Q_f(z)$ denote the exact rational value of the binary64 input $z$. The R860 corrected-51 source sets $L=Q_f(1.52)$, $R_b=Q_f(1.05)$, $S=R_b/Q_f(.22)$, $c=1/512$. At the cut the two real incoming slope entries are the original binary lifts $v,v_1$. In arclength the three outer endpoint data for the central radius are
$$
 D_1=R_b-Sc,\quad d_1=(1+v^2)^{-1/2},\quad
 e_1=\frac{vv_1}{S(1+v^2)^2}.
$$
The quintic $D^0$ has endpoint values $(D_0,d_0,e_0),(D_1,d_1,e_1)$ at $0,L$. Reading its first four Bernstein coefficients or taking three derivatives of the Hermite interpolant yields
$$
 b_0=(D^0)'''(0)=
  \frac{60(D_1-D_0)}{L^3}-\frac{36d_0+24d_1}{L^2}
                 +\frac{3e_1-9e_0}{L}.                                        \tag{2}
$$
For explicit strict envelopes use $1.5199<L<1.5201$, $-.133<D_1-D_0<-.129$, $.999<d_1\le1$, $|e_1|<10^{-15}$. The last two also follow from the actual R860/R862 cut bounds $0<p_o=v/\sqrt{1+v^2}<10^{-10}$, $|k_o|=|v_1|/[S(1+v^2)^{3/2}]<1.1\,10^{-8}$ since $|e_1|=|p_ok_o|$. Substituting the rational endpoints separately in all three terms of (2) gives
$$
             -44.4<b_0<-43.8,\qquad -1<b_*<0 .
$$
The undeformed R860 material therefore has no exact isometric shoulder with the seam and regularity of §1. R862 has the same undeformed material when all material coefficients vanish. The test makes no claim that an unconstrained $C^2$ solution is impossible, gives no positive lower bound for a finite $C^0$ Gram tolerance, and leaves the actual R860 and R862 numerical measurements intact. The R860 terminal 439-vector had no frozen design designation.

## 3. Retaining every other design coordinate

Write $t$ for the original material parameter, $m^0=d\ell_0/dt$ and $m_{00}=Q_f(.60)(1+T^2)$. The designed central material is
$$
 d\ell=e^{A(t)}m^0(t)\,dt,\qquad D(t)=D^0(\ell_0(t))e^{B(t)} .
$$
Here $A,B$ use the same R860 radial basis, with independent speed and radius coefficients. On $0\le t<t_0$, the radius exponent is
$$
 B(t)=64Q_f(.30)[t(1-t)]^3\,[1-S_5(t/t_0)]\sum_{j=0}^d y_j T_j(2t-1),
 \qquad S_5(s)=s^3(10-15s+6s^2).
$$
The same window occurs in $A$. Both have value, first derivative and second derivative zero at the inner boundary. In particular $\ell-\ell_0=O(t^4)$, whereas $B(t)=64Q_f(.30)t^3\sum_j(-1)^j y_j+O(t^4)$. This gives the actual right-hand third derivative in the *designed* arclength,
$$
 D_{\ell\ell\ell}(0+)=b_0+C\sum_{j=0}^d(-1)^j y_j,\qquad
 C=\frac{384Q_f(.30)D_0}{m_{00}^3},\qquad 163<C<165 .
$$
All lower intrinsic traces stay fixed. The single exact equation on the radius design is
$$
             y_0=\frac{b_*-b_0}{C}-\sum_{j=1}^d(-1)^j y_j .                     \tag{3}
$$
Its constant belongs to $(.25,.28)$. Once $v,v_1$ and the binary constants are fixed, (2) and (3) specify a real coefficient using the positive square root in $d_1$. A floating approximation to that coefficient needs an enclosure for a strict real reading. Formula (3) leaves all speed coefficients, the other radius directions and all spatial directions free. A certified interval computation can reuse the six stored $D^0$ Bernstein controls directly as $60(C_3-3C_2+3C_1-C_0)/L^3$. For a design-flow step, each $y_j$ direction for $j\ge1$ carries the additional $y_0$ derivative $-(-1)^j$. For a fixed target all material coordinates are held constant. The remaining Codazzi, Gauss, physical pose, both caps, the full world Gram tests and the ordered normal-ball conditions still require their own verification.
