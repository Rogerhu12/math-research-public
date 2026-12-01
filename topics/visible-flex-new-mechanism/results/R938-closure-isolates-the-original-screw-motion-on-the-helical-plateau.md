# Closure isolates the original screw motion on the helical plateau

Consider the circular helical reference on an interval of positive length inside its constant-curvature plateau. The longitudinal material arclength is $s$. The transverse arclength $p$ has period $2\pi R$, with $R=.105$. Put
$$
 k=1/.212,\qquad h=1+Rk\sin(p/R),\qquad v=(12/5)Rk,\qquad
 g=h^2\,ds^2+(dp+v\,ds)^2.
$$
Suppose a $C^2$ isometric immersion carries translations of the material variable $s$, wherever both points are on the plateau, to a single Euclidean one-parameter group. The group can be chosen afresh for each immersion. The original circular helical tube is isolated modulo rigid placement among such immersions near its complete transverse circle. Consequently every path of such immersions that is continuous in $C^2$ and begins at the original tube preserves that entire plateau up to rigid placement. The class allows nonplanar closed latitudes, translations, arbitrary screw pitch and a moving screw axis. It places no condition on the continuations into the two caps.

## Two constants determine a periodic Frenet system

The constant-$s$ curves are unit-speed geodesics. Near the initial circle their space curvature $c$ is positive. Choose the spatial orientation once so that their signed axial unit vector is their Frenet binormal $B$. With $T=X_p$, $N=T_p/c$, the [helical metric identity](R938-closed-geodesic-latitudes-evolving-on-the-actual-helical-metric.md) then reads $X_s=vT+hB$. Even at $C^2$ regularity, $B=(X_s-vT)/h$ and $N=B\times T$ are $C^1$. Write $B_p=-\omega N$.

The infinitesimal generator is $X_s=\Omega\times X+b$ for constant spatial vectors $\Omega,b$. In particular $T_s=\Omega\times T$. By differentiating the expression for $X_s$ in $p$ one obtains
$$
 \Omega\cdot N=-h',\qquad V:=\Omega\cdot B=vc-h\omega.
$$
Put $U=\Omega\cdot T$. Differentiating $\Omega\cdot N$ once gives $cU-\omega V=h''$. The two actual screw invariants and the recovery equations are
$$
 a=\Omega\cdot b=vU+hV,\qquad j=|\Omega|^2=U^2+V^2+(h')^2,\qquad
 vc-h\omega=V,\quad Uc-V\omega=h''.
$$
At the original circle, $c=1/R,\ \omega=0,\ U=(1-h)/R,\ V=v/R$. Thus
$$
 hU-vV=-\Delta/R,\qquad \Delta=v^2+h(h-1)>0.
$$
Indeed $v>1$ and $h(h-1)\ge-1/4$. The first two algebraic equations determine the pair $U,V$ smoothly on this branch as functions of $p,a,j$, uniformly around the circle. The other two determine $c,\omega$ with the same nonzero determinant. These periodic functions are smooth even for an entering $C^2$ isometric field. The actual invariants remain near their starting values for immersions close in $C^2$. To see this directly, choose three noncollinear initial points of one latitude. Two independent differences solve $\Omega\times(X_i-X_0)=X_{s,i}-X_{s,0}$ uniquely and continuously for $\Omega$ in this class, and $b=X_{s,0}-\Omega\times X_0$.

Conversely even before imposing position and frame closure, the recovered functions satisfy
$$
 U'=-h'c,\qquad V'=h'\omega.
$$
Substitution verifies the differentiated equations for $a,j$, whose linear system has nonzero determinant. For every sufficiently close $(a,j)$ integrate the ordinary Frenet system and $X_p=T$ around a complete period, with the same fixed point and frame at $p=0$. The endpoint deficits are smooth functions of these two real parameters. Actual immersions require all of them to vanish.

## Two independent closure observations

Write $C=\delta c$, $W=\delta\omega$ at the circular solution. The algebraic equations give $\delta V=vC-hW$ and $\delta U=(h-1)C+vW$. The preceding derivative identities now yield
$$
 vC'=hW'+2h'W,\qquad (h-1)C'+vW'=-2h'C .
$$
With $x=h-1/2$ and $d=\sqrt{v^2-1/4}$ the solution is obtained by integrating in $h$, including through its turning values by continuity. More explicitly, if $Y=(C,W)^T$ and $M$ denotes the displayed constant matrix, then
$$
 Y'={h'\over x^2+d^2}\,(-2x I+2M)Y,\qquad
 M=\begin{pmatrix}-1/2&v\\-v&1/2\end{pmatrix},\quad M^2=-d^2I .
$$
Up to a fixed real change of basis, $Y$ is a fixed vector multiplied by the positive scalar $\Delta(0)/\Delta(p)$ and rotated through
$$
 2\left[\arctan\frac{x(p)}d-\arctan\frac{x(0)}d\right].
$$
Since $Rk<1/2$, the actual $x(p)$ is strictly positive and finite. The range of these angles has length strictly below $\pi$. Every nonzero starting vector therefore has its entire transformed orbit in an open linear half-plane, with a uniform positive projection on a fixed direction. In particular
$$
 \int_0^{2\pi R}C\,dp=\int_0^{2\pi R}W\,dp=0\quad\Longrightarrow\quad C=W=0 .
$$
If $C=W=0$, then $\delta U=\delta V=0$, so $\delta a=\delta j=0$.

For completeness these are the derivatives of two genuine endpoint observations. At the circle set $l=2\pi R$ and write $B_0$ for its constant binormal. From $T'=cN$ one gets $(\delta T\cdot N)'=C$. From $N'=-cT+\omega B$ one gets $(\delta N\cdot B_0)'=-(1/R)\delta T\cdot B_0+W$. Therefore the Jacobian of
$$
 (T(l)-T(0))\cdot N(0),\qquad
 (N(l)-N(0))\cdot B_0+R^{-1}(X(l)-X(0))\cdot B_0
$$
maps $(\delta a,\delta j)$ to the two integrals just computed. It is invertible. The inverse function theorem isolates the true circular values among the simultaneous zeros. Once these values are fixed, the transverse Frenet system gives the original circle and its frame up to rigid placement. The components $(U,-h',V)$ fix $\Omega$ in that frame, and $b=X_s-\Omega\times X$ fixes the translational part. The equivariance identity then gives the original whole plateau in that same rigid placement.

Along a continuous $C^2$ path, the set of times when the plateau is congruent to the initial one is open by local isolation and closed by continuity. In the latter assertion the rigid motions have a converging subsequence after fixing the position and frame at one material point. Thus the set is the entire time interval. Different axial profiles of the actual space curvatures and torsions at different latitudes remain available to a general Cartesian shell. The exact local isometric annuli generated by the full binormal evolution have this freedom. A quantitative near-isometry bound, or a restriction on general cap motion, would require additional estimates.
