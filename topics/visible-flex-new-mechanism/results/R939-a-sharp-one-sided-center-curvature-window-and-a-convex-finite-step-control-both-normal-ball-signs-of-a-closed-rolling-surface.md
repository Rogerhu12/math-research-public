# A sharp center-acceleration window controls both signed normal offsets of a closed rolling surface

**已证明。** Let the center sphere $C$ have strictly convex horizontal sections on a compact annular region, described by their positive support $h(z,\phi)$ in horizontal normal direction $n=(\cos\phi,\sin\phi,0)$. Set $e=n_\phi$, $p=h_z$, $a=\sqrt{1+p^2}$, $b=h_{z\phi}$, $\rho=h+h_{\phi\phi}>0$ and $N=(n-p e_z)/a$. The actual surface is $X=C+r_0N$, where $C=hn+h_\phi e+ze_z$. For a desired two-sided rolling radius $0<r\le r_0$, put $\alpha=1/(r_0+r)$.

In the orthonormal tangent frame $e,(pn+e_z)/a$, the differential of the outward normal of $C$ is
$$
 S_C=\frac{1}{a\rho}
       \binom{1}{-b/a}(1,-b/a)
       -\frac{h_{zz}}{a^3}\begin{pmatrix}0&0\\0&1\end{pmatrix}.
$$
Indeed $C_\phi=\rho e$ and $C_z=pn+be+e_z$. Differentiating $N$ along these two columns gives the displayed matrix. Its first diagonal entry is positive. The Schur complement of $S_C+\alpha I$ gives the exact strict condition
$$
 h_{zz}<\alpha\left(a^3+\frac{b^2}{a^{-1}+\alpha\rho}\right).                 \tag{1}
$$
At a center principal value $v$, the outward offset at $d$ has differential $1+dv$ in the corresponding direction. Thus (1) is necessary and sufficient for regularity of *all* outward parallels $C+dN$, $0\le d\le r_0+r$, on this region. At $d=r_0$, $v/(1+r_0v)$ lies strictly between $-1/r$ and $1/r$ for every finite center principal curvature meeting (1).

Suppose the matching cap and waist pieces complete a closed immersed oriented sphere of class $C^2$, with the same regularity of all these parallels. Suppose that for some positive diagonal $A=\operatorname{diag}(1,1,\lambda)$ the centers satisfy $N\cdot AC>0$ everywhere. Then the complete sphere $X$ has an injective signed normal tube for $|s|\le r$. The additional support condition on this annulus reduces to $h-\lambda zp>0$; one may choose $\lambda>0$ sufficiently small whenever $h$ is uniformly positive and $zp$ bounded. On hard caps the same choice must work through the poles. A compact portion with $C_h\cdot N_h>0$ permits every sufficiently small $\lambda$. Near each polar tip it suffices to have $C_h\cdot N_h\ge0$ and $C_zN_z>0$. The actual original wide shoulder has the strict horizontal support verified in [the true center charts](R939-the-original-wide-shoulder-has-two-positive-center-height-and-longitude-charts-and-fits-a-smaller-initial-diameter-budget-on-every-retained-normal.md).

For the proof, along $Y_d=C+dN$ one has $N\cdot AY_d=N\cdot AC+d\,N\cdot AN>0$. Project $Y_d$ onto the unit sphere along the integral curves of $y'=Ay$. Each nonzero curve meets that sphere once. For each $d$ the projection is a local diffeomorphism by the strict support and regularity just proved. Compactness and simple connectivity of the target make it a global diffeomorphism. On each fixed projected ray write its point as $\exp(t(d)A)y_*$. The normal component of the derivative in $d$ is one, so $t'(d)=1/(N\cdot AY_d)>0$. This proves injectivity on the entire signed interval for $X$ by setting $d=r_0+s$. The nearest-point characterization gives reach at least $r$. This uses the signed-flow argument of [the complete annulus criterion](R938-two-interior-normal-tests-suffice-with-rim-data-and-one-support-inequality-closes-the-sphere.md). If material registration is performed by outer height, retain the separate condition $1-r_0h_{zz}/a^3>0$ for the actual surface $X$. Regularity and the signed-flow proof allow the far offset $C+(r_0+r)N$ to turn back in physical height.

## A convex step with the true base value and derivative

Fix a scalar $y$ on each constraint and set $f(p;y)=(1+p^2)^{3/2}-y^2/\sqrt{1+p^2}$. For every $p,b,\rho$ with $\rho>0$, completing the square gives
$$
 a^3+\frac{b^2}{a^{-1}+\alpha\rho}
 \ \ge\ f(p;y)+2yb-\alpha y^2\rho .
$$
Use $y=b_0/(a_0^{-1}+\alpha\rho_0)$ at the original field. This minorant agrees in value and first differential there for arbitrary variations of $p,b,\rho$. A globally valid lower quadratic for $f$ is
$$
 f(p_0;y)+f_p(p_0;y)(p-p_0)-\tfrac12 M_y(p-p_0)^2,\qquad
 M_y=\max\{0,\,2y^2/(5/2)^{5/2}-3\}.
$$
Indeed $(a^3)''=3(1+2p^2)/a\ge3$, while $(1/a)''=(2p^2-1)/a^5\le 2/(5/2)^{5/2}$. Placing the quadratic term on the left in (1) yields a convex second-order cone constraint in the **finite new** support and its derivatives. This is a sufficient finite-step constraint at every amplitude where it is imposed.

A sharper convenient choice is $M_y=0$ throughout $|y|\le5.9$. For $p^2\le1/2$, $f''\ge0$ directly. For $t=p^2>1/2$, convexity is equivalent to $y^2\le 3(1+2t)(1+t)^2/(2t-1)$. The global minimum occurs at $(1+\sqrt{13})/4$, between $1.151$ and $1.152$, and the minimum exceeds $5.9^2$. For larger parameters the quadratic bound above applies. These conditions permit mixed turning $b$ to increase the allowable $h_{zz}$ while retaining a check on all principal directions. A computation on finitely many heights, angles or times still needs whole-cell enclosures to establish the continuous hypotheses.
