# An exactly closed angular coordinate with the prescribed R924 circumference on the whole bridge

Keep the material annulus $[0,47/40]\times\mathbb R/(2\pi\mathbb Z)$, the same R924 coefficient $D(s)>0$ and both original Enneper open collars. The following construction applies to every angle, and gives $|Y_\phi|=D(s)$ throughout the full bridge. The other two metric equations and all cross-angle, cap and remaining shoulder contacts have their original meanings.

**Scope of this construction.** The exact angular identities below do not solve the mixed metric. [The complete fourfold-covariant mixed-metric obstruction](R938-a-mixed-metric-obstruction-for-fourfold-covariant-closed-rings.md) excludes an exact bridge of this class between the two prescribed tilted collars. Its proposed full-shell search was not launched. [Three angular moments with a positive material registration](R938-three-angular-moments-and-positive-material-registration-on-every-circle.md) removes that particular symmetry restriction while keeping exact closure and circumference.

## Closure by the actual Enneper symmetry

Write $\alpha=\pi/2$ and let $S$ rotate horizontal vectors by $\pi/2$ and reverse their vertical component. Then $S$ is orthogonal, $S^4=I$, and $I+S+S^2+S^3=0$ on all of $\mathbb R^3$. The unit angular tangent of the unscaled Enneper world is
$$
 b(r,\theta)=\frac{(-\sin\theta+r^2\sin3\theta,\ \cos\theta+r^2\cos3\theta,\ -2r\sin2\theta)}{1+r^2}.
$$
This is $E_\theta/[r(1+r^2)]$. The conformal Enneper metric gives $|b|=1$ (or expand the three squares); $b(r,\theta+\pi/2)=S b(r,\theta)$ and $b(r,\alpha)=-e_x$ for every $r$.

Let $t$ be any $C^2$ unit vector field satisfying $t(s,\phi+\pi/2)=S t(s,\phi)$, with its derivatives matching across the quarter seams. Let $\gamma(s)$ be a true hard-to-hard central curve, and let $G(s)\in SO(3)$ be $C^2$. Define on the universal cover
$$
 Y(s,\phi)=\gamma(s)+D(s)G(s)\int_\alpha^\phi t(s,\theta)\,d\theta .
$$
The integral over each period is $(I+S+S^2+S^3)$ times the integral over one quarter, hence is exactly zero. This statement is unchanged by differentiation in $s$. Thus $Y$ and its derivatives through second order descend to the material cylinder, with $Y_\phi=D Gt$ and $|Y_\phi|^2=D^2$. At each $s$ this gives a regular closed curve. Injectivity of any one curve or of the whole map requires further evidence. The quarter rotation in ambient space is conjugated by $G(s)$ and can vary with $s$.

On the left collar take $\gamma=E(r_l(s),\alpha)$, $G=I$, $t=b(r_l(s),\phi)$ and the actual $D=r_l(1+r_l^2)$. On the right collar take the true tilted translated centre-line $\gamma=v+\lambda O E(r_r(s),\alpha)$, $G=O$, $t=b(r_r(s),\phi)$ and $D=\lambda r_r(1+r_r^2)$. The integral fundamental theorem then gives exactly both entire open Enneper worlds, including the single right translation. It gives both positions, all first derivatives and all second derivatives there in the same registered clock.

For the following ideal axial statement choose an already constructed $C^3$ unit-speed central curve with the two true hard germs. Its tangent is $C^2$. Parallel transport in its normal planes from the left gives a $C^2$ frame, and a $C^2$ normal-plane rotation matches the actual prescribed right frame on the right hard collar. Choose also a $C^2$ reference frame with second column $-e_x$ and first column equal on each collar to that Enneper meridian’s **materially directed** unit tangent before the fixed tilt. These endpoint vectors lie in the $yz$ plane and can be joined there by any smooth angle interpolation matching both collar germs, including their orientations. For the actual R924 formulas $r_s=1/[\lambda(1+r^2)]>0$ on each collar with its own scale. The reference-frame construction does not assume their signs agree on other inputs. Taking $G=F_{\rm actual}F_{\rm ref}^T$ gives exactly $I$ and $O$ on the respective collars and makes $Y_s=\gamma'$ and $Y_\phi/D=G(-e_x)$ orthonormal on that specific axis. The analytic R924 length-normalized central meridian supplies such a choice on its actual open collars. Independently, R938 gives a positive-radius complete smoothed hard-end central meridian on its proved germs. The endpoint residuals of the measured 32-coordinate shooting trajectory are nonzero. In the finite input the central curve uses the actual right-registered Cartesian position interpolation, and its axial $E,F$ are read on that curve rather than transferred from an ideal shooting orbit.

For $F=Y_s\cdot Y_\phi/D$, one has $F_\phi=U+Y_s\cdot Gt_\phi$, with $U=D_s$. In particular an angular correction of $t_\phi$ at $\alpha$ can impose $F_\phi=0$ there if $G^T\gamma'$ is perpendicular to $t$. Choose any perpendicular target $v$ with $\gamma'\cdot Gv=-U$, and let $a=t(s,\alpha)\times(v-t_\phi(s,\alpha))$. Rotating $t$ by $\exp(\chi(y)\sin y\,\widehat a)$ near $y=\phi-\alpha=0$, with $\chi=1$ near zero, changes the first angular derivative by exactly $a\times t=v-t_\phi$. Choose the change supported in one quarter and extend all four copies by conjugation with $S$. When the target already equals the hard trace take $a=0$ there. This is an optional axial condition, independent of the following explicit complete family.

## A direct infinite angular family with an exact primitive

Let $r(s)>0$ and $c(s)\in\mathbb C$ with $|c|<1$. For $y=\phi-\alpha$ set
$$
 z=e^{4iy},\qquad h=\frac{1-c}{1-\bar c},\qquad
 \zeta=e^{i\phi}\,h\,\frac{1-\bar c z^{-1}}{1-cz}.
$$
At real material angles $|\zeta|=1$, $\zeta(s,\alpha)=i$, and $\zeta(s,\phi+\pi/2)=i\zeta(s,\phi)$. Use $t=b(r,\arg\zeta)$, evaluating sines and cosines as the imaginary and real parts of the powers of $\zeta$; no inverse argument branch enters the world. A real $s$-dependent postrotation about $-e_x$ can be absorbed into $G$. These four real fields (two for the pole, one latitude, one physical frame rotation) keep the angular length and closure exactly. Set $c=0$, the latitude to the genuine Enneper radius, and the additional rotation to zero on both open collars.

The actual field uses $c=.62(u+iv)/\sqrt{1+u^2+v^2}$ for two real bounded radial profiles, so $|c|<.62$ uniformly. The argument of $\zeta$ need not be monotone in $\phi$. It is the tangent direction in the formula; the registered material angle itself remains $\phi$.

For $n=1,2,3$ write $I_n(y)=\int_0^y\zeta(s,\alpha+t)^n\,dt$ and $m=n-4k$. None of these $m$ vanish. Direct expansion of the numerator gives
$$
 I_n=e^{in\alpha}h^n\sum_{k=0}^n{n\choose k}(-\bar c)^k
 \left[\frac{e^{imt}}{im}\,{}_2F_1(n,m/4;1+m/4;c e^{4it})\right]_{t=0}^{t=y}.
$$
Indeed the absolutely convergent binomial series for $(1-c e^{4it})^{-n}$ integrates termwise. The hypergeometric factor has coefficient $(n)_j(m/4)_j/[(1+m/4)_j j!]$, and $(m/4)_j/(1+m/4)_j=m/(m+4j)$. The displayed expression is a primitive of the full rational angular tangent. No finite Cartesian Fourier cutoff enters even for nonzero $c$. Every compact pole disk strictly inside $|c|=1$ also gives locally uniform convergence after the needed derivatives. The enclosed spatial integral is
$$
 V=( -\Im I_1+r^2\Im I_3,\ \Re I_1+r^2\Re I_3,\ -2r\Im I_2)/(1+r^2).
$$
The identical primitive gives $Y_{ss}=\gamma''+(DG)''V+2(DG)'V_s+DG V_{ss}$, $Y_{s\phi}=(DG)'t+DGt_s$ and $Y_{\phi\phi}=DGt_\phi$. These derivatives belong to the same continuous world. Numerical special-function evaluation, radial source interpolation, and the represented $SO(3)$ frame all incur their own floating error; the physical job checks the derivative of the represented primitive on two grids.

The proposed, unlaunched finite fit keeps the complete initial hard-to-hard source and varies the four real fields with compact radial controls. Its requested measurements were $|Y_s|^2-1$, $Y_s\cdot Y_\phi/D$ and the angular Gram as an independent implementation check. Its local proposal still needs the two complete physical models on both material meshes, true principal curvatures, both ordered sphere signs, phase witnesses and the other two registered shoulders. Exact angular closure and prescribed circumference alone do not solve those remaining conditions.
