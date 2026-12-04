# A local comparison on the negative shoulder at the two diagonal witnesses

Use the previously proved exact negative shoulder with $R=2.56/\pi$, $q=\sqrt{p''/p}$, $0\le q\le0.46$, $v=p'$, and endpoint $s_*=0.24$. Its waist is the specified $\alpha=0.12,\beta=0.004$ relieved turning density $\rho$. Only material points $|u-\pi|\le0.05$ on the outlet are needed. The full geometric shoulder theorem gives $R\le p<0.823$, $0\le v<0.042$ and a smooth positive solution of the two diagonal characteristic equations starting from $r_+=r_-=\rho$. [Actual shoulder and its metric](R938-a-complete-thick-negative-shoulder-exhausts-the-marked-characteristic-sector-before-a-single-spindle-bridge.md)

Write $\tau(s)=\int_0^s q$. In the trapezoid
$$
 |u-\pi|\le 0.05+0.37[\tau(s_*)-\tau(s)]
$$
both diagonal fields lie between $0.36$ and $0.361$. Indeed the inlet half-width is less than $0.05+0.37\,(0.46)(0.24)<0.091$. Since $du/d\theta=\rho\ge0.36$, this is contained in $|\theta-\pi|<0.253$. The original localized plateau window vanishes there. With $x=|\theta-\pi|$ the remaining window is $0.12\sin^{128}x+0.004\sin^4x$. From $\mu\ge0.21/\pi$ one obtains $0.36\le\rho<0.3602$. The characteristic speeds in $\tau$ are $r_-$ and $-r_+$. At an upper maximum the mixing term with $A=\partial_\tau\log(p^2q)\ge0$ is nonpositive and the reaction is bounded by $B_0 r_{\max}^3$, where $B_0\,d\tau=v\,dv$. The scalar comparison with initial maximum $0.3602$ is
$$
 r_{\max}\le(0.3602^{-2}-v^2)^{-1/2}<0.361<0.37 .
$$
Before either field could reach $0.37$, backward characteristics stay in the trapezoid. The comparison therefore prevents a first departure there. Apply the comparison first at a small positive time, use continuity at the smooth inlet and send this time to zero. The lower bound $0.36$ also follows directly from the global positive comparison. [Diagonal equations and positive comparison](R938-an-exact-full-J12-waist-shoulder-with-a-quantified-three-tenths-normal-strip.md)

Fix an outlet label from the smaller interval. At its true initial position $\gamma$ take the outward horizontal normal $n_0$ to the waist and its forward unit tangent $e_0$. The comparison uses a circular arc with radius $R\rho_0$, where $\rho_0=0.36$. It shares that initial point and frame. Its spatial radial path and frame along this material label are
$$
 X_c=\gamma+\rho_0(p-R)n_0+Z e_z,\quad
 T_c=\rho_0v n_0+\sqrt{1-\rho_0^2v^2}\,e_z,\quad e_c=e_0,\quad
 Z=\int_0^s\sqrt{1-\rho_0^2v^2}\,ds .
$$
In the inward-normal convention its $m_c=0$ and $n_c=-p''\rho_0/\sqrt{1-\rho_0^2v^2}$. The true fields have $m=q(r_+-r_-)/(r_++r_-)$ and $n=-p''\,2r_+r_-/(r_++r_-)$. Both $2r_+r_-/(r_++r_-)$ and $\rho_0/\sqrt{1-\rho_0^2v^2}$ are between $0.36$ and $0.361$. Hence $|m|\le0.46\,(0.001)/0.72$ and $|n-n_c|\le0.823(0.46)^2(0.001)$. The norm of the difference of their skew spatial-frame generators is less than $0.000663$. Both frames are orthogonal. Duhamel integration with the common initial frame gives, for the whole radial interval,
$$
 \|F-F_c\|_{\rm op}\le0.000663s,\qquad
 |X-X_c|\le0.000663s^2/2 .
$$
The same estimate holds after switching both frames to the consistent outward normal. A material geodesic tilt is one common orthogonal rotation of the first two frame columns, so it incurs at most the same operator error in its unit tangent.

For an endpoint-only enclosure, the nondecreasing solution of $p''=q^2p$ and $q=0.46$ throughout the last $0.21$ give
$$
 R\cosh(0.46\cdot0.21)\le p(s_*)\le R\cosh(0.46\cdot0.24),\quad
 0.46R\sinh(0.46\cdot0.21)\le v(s_*)\le0.46R\sinh(0.46\cdot0.24).
$$
Also $s_*\sqrt{1-(0.36\cdot0.042)^2}\le Z\le s_*$. The waist itself can be enclosed by one-dimensional monotone integration. On a quarter turn, put $Q(\theta)$ equal to the actual window and $A=0.36+(0.64/\mu)\int_0^{\pi/2} Q(\theta)\sin\theta\,d\theta$. Both $Q$ and $Q\sin\theta$ are increasing. Thus their endpoint Riemann sums enclose both $\mu=(2/\pi)\int Q$ and $A$. At $u=\pi+\varepsilon$, let $x\ge0$ satisfy $|\varepsilon|=\int_0^x\rho$. The initial point is
$$
 \gamma=R\bigg(-A+\int_0^x\rho\sin t\,dt,\;-\operatorname{sgn}(\varepsilon)\int_0^x\rho\cos t\,dt,\;0\bigg).
$$
Here $n_0=(-\cos x,-\operatorname{sgn}(\varepsilon)\sin x,0)$ and $e_0=(\operatorname{sgn}(\varepsilon)\sin x,-\cos x,0)$. The inlet bound $0.36\le\rho<0.3602$ already encloses $x$ and both short integrals without another shooting problem. These formulae compare the exact analytic shoulder and any independently supplied finite trace at the required labels. Their application to a particular saved witness must include the true spindle-end error and compare to the witness's measured positive excess.
