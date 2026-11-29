# The arithmetic flat-pole sphere admits a global second-order bending fixed on an open set

**Proved: a second-order jet, not an exact finite family.** The background and complete pole-regular kernel are those of [the arithmetic flat-pole sphere](R150-supplement-closed-flat-pole-sphere-arithmetic-modes-and-open-grip.md).

On the arithmetic sphere of the previous construction there are global $C^2$ fields $Y,Z$, a nonempty open set $U$, and a fixed metric $g$ such that $Y|_U=Z|_U=0$, $Y$ is a nonrigid infinitesimal bending, and the embeddings $F_\epsilon=F_0+\epsilon Y+\epsilon^2 Z$ satisfy $F_\epsilon^*e=g+O(\epsilon^3)$ uniformly. The second-order Gauss and Codazzi equations include their true polar boundary conditions. This is a second-order jet of isometric embeddings. Exact isometry for a nonzero $\epsilon$ requires higher-order work.

## Nonzero angular modes

Use $w=1/b,\ w''=Pw,\ a=(1+w'^2)^{-1/2},\ p=-aw',\ \gamma=pa/b,\ \partial_\tau=h^2\partial_x$, and $q=1-(5/4)^2\operatorname{sech}^2x,\ P=h^4q,\ h_{xx}=h\operatorname{sech}^2x/4$. The exact orthonormal second form is encoded by $B=abN-a^2,\ Q=b^2M,\ L=a(Pa^2-PB+W)/b^3$, where
$$
 B_\tau=Q_\theta+\gamma W,\quad Q_\tau=-P B_\theta+W_\theta,\qquad
 W=(P B^2+Q^2)/(a^2+B).
$$
Use formal coefficients $B=\epsilon B_1+\epsilon^2B_2,\ Q=\epsilon Q_1+\epsilon^2 Q_2$ and set $W_2=(P B_1^2+Q_1^2)/a^2$. All equations in this proof are polynomial coefficient identities at the baseline, so no uniform positivity assertion about $a^2+B$ is necessary.

Impose angular period $2\pi/M$ with $M=98$. The waist-even kernel in that period has positive frequencies $m=M(1+4j),\ j\ge0$. Indeed these are the multiples of 98 in $2\bmod 8$. On any fixed arc of length less than $2\pi/(4M)$ one can prescribe an arbitrary smooth real waist trace by a real kernel field. On the arc prescribe a smooth periodic real phase $\psi(4M\theta)=-M\theta$, extend it smoothly to the circle, and let $H$ be holomorphic on the disk and smooth up to its boundary with imaginary boundary part $\psi$. Then $e^{iM\theta}e^{H(e^{4Mi\theta})}$ is strictly positive there. Divide the desired trace by this factor there, extend the quotient smoothly as a real function of $4M\theta$ and take it as the real boundary part of a smooth holomorphic $G$. Taking the real part of the preceding factor times $G(e^{4Mi\theta})$ does the job. Use nested arcs with compact containment when extending local data. A nonzero kernel seed $f$ which vanishes on an arc is obtained using $G=i$. The Taylor expansion has the desired frequencies and cannot have identically zero real boundary value, since this would give a constant holomorphic function with a zero of positive order.

Take $B_1(0,\cdot)=f,\ Q_1(0,\cdot)=0$ and the regular kernel solutions $V_m=y_m/h,\ Q_{1,m}=V_m'/(im)$, times the coefficients of $f$. Here $V_m''=m^2PV_m$ and $y_m$ are the previously normalized associated Legendre functions. $B_1$ is even in $x$, $Q_1$ odd. For every fixed number of $x,\theta$ derivatives, all these fields and their derivatives are $O((1+|x|)^C e^{-M|x|/4})$ as $|x|\to\infty$. This follows from the previous bound $ |y_m|+m^{-1}|y_{m,x}|\le Cm e^{-m(|x|-X)/2}$, the differentiated ODE, rapid decay of the waist coefficients and $|x|\ge2X$. All angular derivatives satisfy the bound. The metric coefficients and their $x$ derivatives have the previous exponential orders up to polynomial factors, directly by their scalar ODEs.

At order two,
$$
 B_{2,\tau\tau}+P B_{2,\theta\theta}=R,\qquad R=W_{2,\theta\theta}+(\gamma W_2)_\tau .
$$
For the nonzero angular part set $B_2^\perp=y/h$, where
$$
 {\cal L} y=-\frac{R-\langle R\rangle_\theta}{h^3\operatorname{sech}^2x},\qquad
 {\cal L}=-\Delta_{S^2}-(5/4)^2(-\partial_\theta^2)+1/4 .
$$
The right side is even in $x$, and its angular frequencies are multiples of $2M$, since both factors of every product have odd multiples of $M$. No nonzero frequency here is in the even resonant set. The global complement inverse gains one spherical Sobolev derivative. The source and all its $\theta$ derivatives belong to $C^{12}(S^2)$: $a^{-2}$ costs $O((1+|x|)^C e^{2|x|})$, the displayed $\operatorname{sech}^{-2}x$ costs another $O(e^{2|x|})$, $\partial_\tau,\gamma,P$ have at most polynomial cost, and each derivative in a smooth auxiliary polar chart costs at most $O(e^{|x|})$ times finitely many $x,\theta$ derivatives and bounded trigonometric factors. Products initially decay as $e^{-M|x|/2}$, which pays all those costs with margin. Thus $y$ and all its angular derivatives are at least $C^8$ globally. Its Taylor polynomial through order three at each auxiliary pole vanishes: a polynomial in planar polar coordinates of total degree at most three has angular orders at most three and the zero harmonic was removed. Consequently $y,\partial_x y=O(e^{-4|x|})$ at both ends, also after angular differentiation. Recover
$$
 Q_2^\perp=\partial_\theta^{-1}\bigl(B_{2,\tau}^\perp-\gamma(W_2-\langle W_2\rangle_\theta)\bigr)
$$
using the periodic zero-mean primitive. This gives both first-order equations at every nonzero harmonic by the displayed scalar equation. It is odd in $x$. The coefficients $B_2^\perp/(ab),Q_2^\perp/b^2,a(-P B_2^\perp+W_2-\langle W_2\rangle_\theta)/b^3$ all tend to zero at both ends, using $b\asymp |x|e^{-|x|}, a\asymp e^{-|x|}/|x|$.

## The mean closes at both poles

Set $\overline Q_2=0,\ \overline B_2(\tau)=\int_0^\tau\gamma\langle W_2\rangle_\theta\,d\tau$. In particular the mean waist angle is unchanged. The regular endpoint value is exactly zero. For each real normalized radial mode $V=V_m$,
$$
 \left(\frac{-w^2V'^2/m^2+2ww'VV'-w'^2V^2}{2(m^2-1)}\right)'
       =ww'(PV^2+V'^2/m^2).
$$
Expansion with $w''=Pw,\ V''=m^2PV$ proves the identity. Its primitive vanishes at the waist since $w'=V'=0$, and at a pole by the preceding decay. Parseval and $\gamma/a^2=-ww'$ now give $\overline B_2(\tau_\pm)=0$, with integral and sum exchanged by the same decay estimates. Integrating backwards from either pole shows that $\overline B_2$ and its recovered second-form variations tend to zero there with exponential margin. The construction solves the mean equations on both hemispheres, without a free mean adjustment at the waist.

## Exact grip at the jet level

The particular $B_2(0,\cdot)$ just constructed is smooth in $\theta$ by commutation of all angular derivatives with the complement inverse. Use the real kernel interpolation above to add a homogeneous second-order field cancelling this trace on a smaller fixed open arc; this preserves periodicity and polar regularity. Oddness already gives $Q_2(0,\cdot)=0$. Where the domain of dependence of the waist lies inside the arc, strict hyperbolicity near $\tau=0$ gives $B_1=Q_1=0$. The source $W_2$ and its derivatives vanish there. Finite propagation for the forced second-order system then gives $B_2=Q_2=0$ on an open subdiamond $U$.

For completeness, integrate the jets in the ambient trivialization of $F_0$'s oriented orthonormal frame bundle. The Gauss--Weingarten connection with the fixed metric and polynomial second form through degree two has curvature zero modulo $\epsilon^3$ on the twice-punctured sphere, by the just proved Gauss--Codazzi identities. Relative to the reference immersion the coefficients of the positive powers are globally defined continuous matrix-valued one-forms: each is linear in the corresponding second-form variation and the reference tangent isometry, and tends to zero in norm at the poles before trivialization. One integrates $dU_1=A_1,\ dU_2=A_2+U_1 A_1$ in a common consistent connection sign convention. The two right sides are closed in succession away from the poles by formal flatness, and distributionally across the poles by continuity and shrinking circles. Simple connectivity gives global $C^1$ coefficients, normalized by $U_1=U_2=0$ at one grip point. Skew connection coefficients yield $U^\mathsf{T}U=I\bmod \epsilon^3$ for $U=I+\epsilon U_1+\epsilon^2U_2$. Formal torsion-freeness makes each coefficient of $U\,dF_0$ closed there and across the poles. Integrating with zero translational integration constants at the same point yields global $C^2$ fields $Y,Z$ with the stated induced-metric jet. Both fields vanish on connected $U$. Nonzero first second-form variation excludes an infinitesimal rigid motion, and compact $C^1$ embedding openness gives embeddings for small $|\epsilon|$. No finite stroke or quantitative reach estimate is inferred.