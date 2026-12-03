# One shallow spherical receiving rim, six physical meridians, and three projected moments on a shared material

The [excluded broad pulse](R938-the-mean-latitude-shape-excludes-the-short-broad-pulse-before-any-spatial-fit.md) is replaced at the design stage. Retain the three genuine waist cylinders of the broad construction at phases $0,1/2,1$, with $R=2.56/\pi$ and height $.18$ above the waist. The upper receiving piece is a portion of the **same sphere** of radius $S=.35$ in all three poses, with meridian tangent $(-.8,.6)$ at the rim of cylindrical radius $P=.21$. Its rise is $S(1-.8)=.07$. Its changing vertical placement is one scalar $H_\lambda$ per phase. A horizontal reflection supplies the opposite receiving disk. This is a different polar metric from the excluded pulse.

## The physical meaning of the six one-dimensional fields

Write $\rho=Lx,\ 0\le x\le1$, $v=-p_\rho=\sin\beta$. Each of the six mirror meridians has the actual waist tip radius $r_{j,0}$ and the registered angular curvature $\kappa_{j,0}$ of that same waist. In its radial plane, set
\[
 r_j=r_{j,0}-L\int_0^x\sin\theta_j\,dx,\qquad
 z_j=.18+L\int_0^x\cos\theta_j\,dx,\qquad
 \theta_{j,x}=g_j\beta_x,\quad g_j>0.
\]
The outward normal specified on this curve is $(\cos\theta_j,\sin\theta_j)$. With the positive shape sign $S=dN$, the unit meridian has curvature $n_j=g_j\beta_x/L$. A mirror meridian has mixed curvature zero, and prescribing
\[
       \ell_j=\frac{\cos\beta}{p\,g_j}
\]
solves $\ell_j n_j=-p_{\rho\rho}/p$ at every station where $p>0$, including turns where $\beta_x=0$. The two entries and the normal supply the required spatial second derivatives of any mirror surface along the curve: $X_{\rho\rho}=-n_jN$, $X_{\rho u}=p' e$, and $X_{uu}=-pp'T-p^2\ell_j N$. This gives real unit-speed curves in the common world coordinate system and consistent shape data along them, without implying existence of a full two-dimensional immersion. At $x=0$ take $\beta=0,\ \beta_x=0,\ \theta_j=0,\ g_j=(R\kappa_{j,0})^{-1}$. At $x=1$ take $\beta=\theta_j=\beta_*=\arcsin(.8)$, $\beta_x=L/S$, $g_j=1$. Then $p=P$ gives both curvatures $1/S$. The still nontrivial terminal position equations are $r_j(1)=P$ at each of the six distinct tips and $z_{2i}(1)=z_{2i+1}(1)$ for each phase. Only if the latter two heights agree is there one spherical rim joining both axes in the recorded pose.

**Seven monotone scalar constraints.** Let $w=64x^3(1-x)^3$. First put $v=\tanh(b+\zeta w)$, where $b(0)=b_x(0)=0$, $b(1)=\operatorname{atanh}(.8)$ and $b_x(1)=L/P$. Then $\beta_x(1)=L/S$. For $L>R-P$, $\int v\,dx=(R-P)/L$ determines exactly one real $\zeta$. The derivative is $\int w(1-v^2)>0$ and the two infinite limits are $-1,1$ by dominated convergence. Set $p=R-L\int_0^xv$; the complete right pole is then a single smooth spherical cap with the same meridian two-jet at the seam. This defines a positive material only when the interior $p$ stays positive; trial vectors violating that requirement are reported.

For each tip take $g_j=\exp(c_j+\sigma_j w\beta_x)$ with the prescribed endpoint log gains in $c_j$. The derivative of $\int_0^1\beta_x g_j$ with respect to $\sigma_j$ is strictly positive, namely $\int_0^1 w\beta_x^2g_j$. There is an open interval where $\beta_x>0$, since $\beta(1)>\beta(0)$. In the limit $\sigma_j\to+\infty$ its positive contribution tends to infinity and the negative part is bounded. As $\sigma_j\to-\infty$ the integral tends to $-\infty$ if a negative interval is present, and otherwise to zero by dominated convergence. Thus it takes the desired value $\beta_*>0$ exactly once. These roots impose all six real end headings. The implicit derivatives used by the scientific code follow by differentiating the same integrals. The cubic zeros of $w$ retain the endpoint gains and their smooth first jets.

## What can be paid before solving for a Gauss map

Let $y=\langle N_z\rangle_u$ and $h=\langle(\operatorname{tr} S)N_z\rangle_u$ denote desired scalar averages in material angle. The planar waist has true enclosed area $A_\lambda$, fixed circumference $2\pi R$ and complete turn $2\pi$. The upper cap must pay $\int N_z\,dA=A_\lambda$, $\int(\operatorname{tr}S)N_z\,dA=2\pi R$ and $\int KN_z\,dA=\pi$, inclusive of the true spherical disk. The vertical cylinder contributes zero to each. The spherical disk contributes $\pi P^2,\ 2\pi P^2/S,\ \pi(1-.8^2)$, respectively. On the annulus begin with $y_0=v$ and $h_0=(\cos\beta/p+\beta_\rho)v$. The identities $-(p^2)'/2=pv$ and $-(p\cos\beta)'=pv(\cos\beta/p+\beta_\rho)$ show that this $h_0$ already pays the trace moment and $y_0$ pays the Gauss moment. Its total area projection would be $\pi R^2$.

For a free smooth endpoint-clamped $f_\lambda$ put $y_\lambda=v+f_\lambda+w(c_\lambda+d_\lambda K)$. Take the two moments of the correction against the positive measure $p\,d\rho$ and against $Kp\,d\rho$. The coefficient matrix is $\int wp(1,K)^T(1,K)\,d\rho$. Its determinant is positive because $K$ is continuous and $K(0)=0$, $K(1)=1/S^2$. Choose the two coefficients so these moments are $(A_\lambda-\pi R^2)/(2\pi)$ and $0$. The scalar moment payments hold for each original physical area and all three planes are registered with the two meridian reflections. This construction of scalar averages does not provide a unit normal field.

Several pointwise constraints test that distinction. With $|S|\le B$, $|y_\rho|\le B\sqrt{1-y^2}$ by Jensen's inequality. For a mirror-symmetric sought field with positive $\ell_j$, a positive-$K$ latitude has $2\sqrt K\le\operatorname{tr}S\le B+K/B$. At nonpositive curvature use $-(B+K/B)\le\operatorname{tr}S\le B+K/B$. If these two bounds are $a,b$, then $|h-(a+b)y/2|\le(b-a)/2$ by applying the corresponding pointwise bound to $(\operatorname{tr}S-(a+b)/2)N_z$. For a solution in the increasing normal-longitude chart, write $du=j\,d\alpha$. The equation $Y_\rho=v'j$ for the vertical component $Y$ yields
\[
 0\le \langle Y^2\rangle_\alpha-v^2
   =2\int_0^\rho v'(\xi)(y(\xi)-v(\xi))\,d\xi\le1-v^2.
\]
The variance constraint uses this chart; it is not offered as a coordinate-independent exclusion when the Gauss longitude folds.

**Actual low-curvature waist arcs.** If both eigenvalues of $S$ lie between $-B$ and $B$, their difference is at most $B-K/B$. For fixed determinant $K$ this follows by maximizing $|t-K/t|$ over admissible eigenvalues, or by direct endpoint comparison on the positive and negative intervals; for $K=0$ one eigenvalue vanishes. Thus $|m|\le(B-K/B)/2$. Integrating the weak Codazzi identity over any fixed arc $I=[u_0,u_1]$ and then in meridian distance gives at every subsequent positive-$K$ circle
\[
 \frac{|p''|}{B}\le
 R\,\fint_I\kappa_{\lambda,0}\,du+B\int_0^\rho |p'|\,d\xi+
 \frac1{|I|}\int_0^\rho(B-K/B)\,d\xi .
\]
For $C^2$ an approximation of the arc indicator by smooth functions gives the two endpoint fluxes by continuity. Fine true angular curvature is taken from the turn of the analytic waist at both arc endpoints; a sampled minimum over widths or starting points only tests the displayed inequality at those real arcs. The full-period and known-right-end signed mean bounds are imposed independently. The positive-curvature contracting energy of the previous result can be read on sign-confirmed intervals.

The numerical files distinguish a fixed integration rule for the seven scalar roots and the two moments from fresh Simpson evaluations at 65, 113, 257 and 769 material stations. An exact implicit-root field and its finite integration-rule realization are different definitions until their quadrature errors are bounded. The retained sphere has $|X|\le H_\lambda+.07$ when its centre height $H_\lambda-.28$ is nonnegative; maximizing the squared norm on its latitude gives this directly. The computational checks also record the total area of the reflected material, both ordered ball inequalities of the six spatial curves, their actual two-ended positions, the whole radial no-shortcut comparison and the radius about the common origin along those curves. The unconstrained material angles, compatibility of the three poses through every intermediate phase, full-body normal injectivity and the common closed position map remain to be solved.
