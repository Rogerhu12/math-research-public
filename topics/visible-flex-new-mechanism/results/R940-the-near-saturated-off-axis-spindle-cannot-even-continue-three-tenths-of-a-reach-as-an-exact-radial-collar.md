# A near-saturated spindle cannot carry its first radial collar

Use the [off-axis disk and chord lemma](./R940-continuing-both-ends-of-a-short-chord-gives-a-sharp-oblique-gap-for-a-moving-off-axis-spindle-disk.md) with $R=2.25,l=2.37,r=.529$. Suppose it lies on a connected closed embedded $C^2$ surface of reach at least $r$, diameter at most $10r$, and its two short labels $(\pm l,0)$ have intrinsic distance at least $5r$ as in the quarter transport. Then even the first $.30r$ outward from the disk cannot be a continuation with an exact rotationally invariant metric and the same angle. No symmetry of the continuation or prescribed sign for its curvature is assumed.

## Frame and common curvature

Scale by $1/r$, write $P$ for position, and use the assumed metric $dt^2+j(t)^2d\theta^2$ on $[0,T]$, $T=.30$. Write $V=P_t$, $U=P_\theta/j$, $N$ the outer normal,
$$
 N_t=mU+aV,\qquad N_\theta=j(cU+mV),\qquad q=j',\qquad K=ac-m^2 .
$$
Then
$$
 j''=-Kj,\qquad (jc)_t=qa+m_\theta .
$$
These follow by commuting derivatives of $U,N$ using $U_t=-mN$, $U_\theta=-qV-jcN$. They hold distributionally for continuous shape coefficients, giving continuous $j''$ and the two-sided sector flux by integrating and approximating indicators. In particular $K$ is independent of angle. Every two inner unit-ball centers $P-N$ are within eight of one another because the bounded region has the diameter of its boundary and contains the two open balls, by limits from smaller radii.

Both eigenvalues $\lambda_i$ of $dN$ are in $[-1,1]$. Put $E=\max(-K,0)$ and let $\gamma=K$ on positive definite circles and zero otherwise. If $K>0$, the sign of definiteness is constant along that circle. Thus
$$
 1-a\ge c-\gamma+E,\qquad 2|m|\le1+E.
$$
Indeed $(1-\lambda_1)(1-\lambda_2)\ge0$, with negative definite circles covered by $a+c<0$, and $(1-K)^2-(\lambda_1-\lambda_2)^2=(1-\lambda_1^2)(1-\lambda_2^2)\ge0$.

The normal on the disk is $(Z'\cos x,Z'\sin x,-\rho')$. In fact $Z(l)/r>4.343$, by integrating $\sqrt{1-x}\ge1-.521x$ for $0\le x\le.15$ with $x=\sin^2(y/R)/R^2$. The opposite sign already violates the inner-center distance at $y=\pm l$.

## The short endpoints bound the total positive allowance

Put $s=\sin l$, $d=-\cos l$, $\tau=l-\pi/2$. Continue both short labels along the outgoing meridians and then geodesically to time $\tau$. Their intrinsic distance is still at least $5-2\tau>\pi$. Let $v$ be the final chord direction and $b$ its component on the original chord axis. By the signed projection bound of the chord lemma,
$$
 1\le F(b)=(s/r)b+\int_0^\tau g_u(-db)\,du .
$$
Now $F(1)-1=(1+1/r)s-2<.01539$ and $F'(1)=s/r-d^2/s>.58$. Hence concavity gives $b>.9734$. The first normal and the negative of the second initially project by at least $sb-d\sqrt{1-b^2}>.51$ on $v$, so both project by more than $.20$ through $T$.

The angle of either correspondingly signed velocity with $v$ is 1-Lipschitz. When $\gamma>0$, $a\ge K$ and geodesic acceleration is $-aN$ before signing. Thus the angle derivative is at least $.20\gamma$ there and at least $-1+1.20\gamma$ almost everywhere through $T$. Put $G=\int_0^T\gamma$ and $\eta=\min(T,1.20G)$. For $u\ge T$ one can use $g_{u-\eta}$ instead of $g_u$ in the bound for $F$. The tighter concave expression is still maximized at one since the magnitude of the derivative contribution at one from $g_w(-db)$ is $d(\cos w+(d/s)\sin w)$, increasing for $0\le w\le\tau$. Consequently
$$
 .01539>\int_T^\tau(\cos(l-u)-\cos(l-u+\eta))\,du
 =\sin(2.07)-\sin(2.07+\eta)+\cos\eta-1 .
$$
The right side is increasing on $[0,T]$ and exceeds $.01572$ at $.033$. Hence $G<.0275$.

## The two long sectors diverge

Take the sectors of half-width $h=.12$ around each long end and measure angular displacement $u$ from its center. Let $e$ be the signed vertical unit vector toward that end, $X=U\cdot e$, $Y=V\cdot e$, $n=N\cdot e$, with bars denoting sector averages. Set $A=\sin(l/R)$, $B=\cos(l/R)$. Intrinsically the metric is spherical, so at the entrance
$$
 j_0=RA/r\in(3.696,3.697),\quad q_0=B\in(.494,.495),\quad
 |y|=R\arcsin(A\cos u),\qquad \rho^2=B^2+A^2\sin^2u .
$$
These follow by using longitude $x/R$ on the sphere of radius $R$. The meridian and angular derivatives of the latitude yield $Y=Z' B\cos u/\rho>\cos(.47)$ and $|X|=Z'|\sin u|/\rho\le|u|/.494$. Also $0<n=A\cos u/R<.387$. The azimuthal curvature is $rZ'/\rho$ and the longitudinal contribution along the generating curve is positive. Thus $c(0)\ge(r Z'/\rho)(1-\sin^2 u/\rho^2)>.90$, using $.494<\rho<.506$ and $Z'>.922$. Finally $l-|y|\le RA u^2/(2B)$ by the derivative bound for arcsine, so $\overline{(P-N)\cdot e}>4.343-.387-3.697h^2/(6\cdot.494)>3.937$ initially.

By $|K|\le1$, $3.6\le j(t)\le W(t)=j_0\cosh t+q_0\sinh t<4.02$ by the sine and hyperbolic sine variation formulas, and $|q|\le W'$. In particular $\int_0^T(W-j_0)<.049$. With $H=\int_0^T E$, the sector identity now gives
$$
 \int_0^T\bar c\ge
 \frac{.90\cdot3.696 T-.049-T^2/(4h)}{4.02}-\frac{T H}{2h\cdot3.6}.
$$
Indeed $j\bar c\ge .90j_0-(W-j_0)-t/(2h)-\int_0^t E/(2h)$, with the first three terms together positive. Also $Y\ge\cos(.47+T)>.717$, $|X|\le|u|/.494+.387t+t^2/2<.405$ by the unit turning bounds and $U_t=-mN$. Integrating $(P-N)_t\cdot e=Y(1-a)-mX$, the mean gain is at least
$$
 .717\left(\int_0^T\bar c-.0275+H\right)
 -\frac12\left(\frac{Th}{2\cdot.494}+.387T^2/2+T^3/6+.405H\right)>.085.
$$
The coefficient of $H$ after substitution is positive. Thus both opposite mean heights exceed four, impossible for centers within eight. The decimal bounds here can all be obtained by Taylor expansions through degree 22 with remainder at most $12(2.4)^{23}/23!$ for arguments up to $2.4$, and by squaring the positive square-root bounds. This is an exact collar obstruction, with no inference from small Gram error to small curvature error.
