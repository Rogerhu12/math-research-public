# R387. A true bounded-curvature planar stopping shoulder at small slope and the complete first variation of its physical seam

**已证明。** Astra-exact-a95a6ced-20261205.

Fix one actual original [R347](R347-unconditional-whole-negative-continuation-of-the-genuine-positive-correspondence.md) cap. Normalize its geodesic radius to one, direct its meridian into the missing side, and fix the angular orientation and signed normal so that $c=aC<0$. Write $h=aM$, $A=\mathrm{II}_{ss}$, and use the material mean $\Pi$. Write $c_0,h_0$ for its entire genuine waist rows, $d=a''(0)>0$, and $\lambda_0=-\Pi c_0$. The [R352](R352-angular-analyticity-of-the-genuine-turning-trace-and-whole-periodic-waist.md) regularity gives every finite angular order for this fixed input. Its physical quarter, position period and reflection are the ones of the given cap. The R347 waist bounds used in [R384](R384-an-actual-finite-strength-zero-of-the-first-physical-waist-row.md) give $1\le\lambda_0<1.02$; the upper follows also from the quoted $.99<\lambda_0<1.01$ there, and the lower is Fenchel. No smallness of $h_0$ is required for the construction below.

For every fixed $k>0$ and all sufficiently small $\eta>0$ there are two genuine rotational-metric pieces on the two sides of the same material circle with the same radial metric two-jet. The first retains this entire cap. The second has physical thickness $\epsilon=\eta/k$, begins at slope $\eta$, ends at an exactly planar convex geodesic, and has bounded principal curvatures uniformly as $\eta\downarrow0$. Its inner spherical tangent-arclength density is proportional to that of the first piece. In each fixed finite angular $C^j$ norm their full material mixed discrepancy satisfies
$$
 h_{\rm in}-h_{\rm out}
 =h_0+\eta\,\partial_\theta\left(\frac{h_0^2/d+\lambda_0-1}{c_0}\right)
 +O_j(\eta^2).
$$
There is no change of either component's material angular coordinate across this comparison. These are independently realized pieces. The formula does not assert that they sew, or that the complete assembly has the required reach.

### The true incoming cut

First choose a smooth continuation of the radial profile with $a''=d$ on the new side of the waist and the original waist value and slope. Matching $a,a',a''$ suffices for the common metric and immersion two-jets. The material Gauss and Codazzi equations are
$$
 A=\frac{h^2-aa''}{ac},\qquad
 c_s=h_\theta/a+a'A,\qquad (ah)_s=aA_\theta .
$$
They propagate the true analytic angular data on a small negative-side interval; the spatial periods transport by the physical frame and position equations. This is the strict negative Cauchy problem in R347 and [R349](R349-actual-radial-metric-descent-at-every-nonplanar-periodic-waist.md). Insert a bridge of length $b=\eta^4$ whose $a''=d(1-x)$, $0\le x\le1$, uses its normalized length. Start it at $s_1=\eta/d-b/2$ so its final slope is *exactly* $\eta$. Its initial $a''=d$ and terminal $a''=0$. All $a,a',a''$ are uniformly bounded in this short continuation. For analytic initial angular data the material first-order equations have an analytic Cauchy majorant uniform for this bridge: their solved right side is affine in the first angular derivatives with analytic coefficients in $(c,h)$ on a fixed $c<0$ gap, depending on $s$ only through the bounded $a^{-1},a',a''$. The standard analytic Cauchy estimate with decreasing angular strip (equivalently its coefficient majorant) needs no radial derivative of $a''$. Thus over length $b$ its costs in any specified finite angular norm are $O_j(b)$ on a smaller fixed strip. On the preceding constant-$d$ interval the fixed smooth solution has uniformly bounded second radial derivatives in each specified finite angular order near zero. Taylor's formula in the displayed equations gives at the actual bridged seam
$$
 a_{\rm in}=1+O(\eta^2),\quad
 c_{\rm in}=c_0+O_j(\eta),\quad
 h_{\rm in}=h_0+\eta\,\partial_\theta\left(\frac{h_0^2}{d c_0}-\frac1{c_0}\right)+O_j(\eta^2).
$$
In particular $D_\eta=(c_{\rm in}^2+\eta^2)^{1/2}$ tends to $-c_0$ with an $O_j(\eta)$ error, $\lambda_g=\Pi D_\eta=\lambda_0+O(\eta)$, and $D_\eta$ has a uniform positive lower bound.

### Uniform true mixed solution

For trial $\alpha\in[.92,1.02]$ take $c_\alpha=-(\alpha^2D_\eta^2-\eta^2)^{1/2}$ and $B_0=-1/c_\alpha$. This prescribed row has uniform upper and positive lower bounds in absolute value and uniform bounds at each required angular order, also after one $\alpha$ derivative. On $s=\epsilon z$, $z\in[0,1]$, prescribe $a'=\eta L(z)$, $L=1-3z^2+2z^3$, $D_0=-L'=6z(1-z)$. Thus $a''=-kD_0$, and both endpoints have $a''=0$. On this entire shoulder $a-a_{\rm in}=O(\epsilon\eta)$.

Use exactly the material Lagrangian change in [R386](R386-a-finite-amplitude-planar-stop-and-its-single-complete-physical-seam.md): $c_*=(\Pi_\xi 1/B_0)^{-1}$, $\zeta_\xi=c_*/B_0$, $i=\xi_\zeta=B_0/c_*$ (as a function of $\zeta$), $B=B_0 b_1$, and $\Theta=\xi(\zeta)+\delta W$, $\delta=\epsilon\eta$. The $\xi$ coordinate is the initial material angle. Here $W=Y/\eta$ in R386 and $C_d=b_1^{-2}$. The exact equations are
$$
 (a^2b_1^{-1}W_z)_z+a c_*^2D_0[b_1(i+\delta W_\zeta)]_\zeta=0,\qquad
 (C_d)_z=2\epsilon\eta^3 La C_d W_z^2+
  2\eta^2 LD_0 c_*^2(i+\delta W_\zeta)^2 .
$$
Prescribe $C_d(0)=1$, $W(0)=0$ and natural flux zero at $1$. The latter is precisely the zero entire mixed row at the outer geodesic. These equations depend on the first piece only via $D_\eta$ and scalar metric data. In particular the construction imposes no restriction on its $h_0$ beyond the genuine cap regularity.

For clarity, the requisite uniform inverse is elementary in this scaling. Use angular Sobolev index $m\ge8$ (raise it by any required fixed finite number) and the norm
$$
 E_m(W)=\|W_z\|_{L^2H^m}+
             \|\sqrt{\delta D_0}\,W_\zeta\|_{L^2H^m},\quad W(0)=0.
$$
Take the frozen form with coefficients $a^2$ in the radial part and $a c_*^2\delta D_0$ in the angular part. These depend only on $z$ and scalars, are uniformly coercive in $E_0$, and commute with angular derivatives. Lax--Milgram, applied also to angular differences (or Fourier modes), gives a uniform inverse at $E_m$ for radial/weighted-angular dual coefficients in their corresponding $L^2H^m$ norms and a volume source in $L^2H^m$ by radial Poincare.

Put $b_*=(1+\eta^2 B_0^2(1-L^2))^{-1/2}$. On a fixed $E_m$ ball of radius $R$, write $Z=\sqrt{\delta}W_\zeta$, so $\sqrt{D_0}Z\in L^2H^m$. The explicit integrating factor in the second equation gives
$$
 \|b_1-b_*\|_{C_zH^m}\le C_R(\eta^2\sqrt{\delta}+\epsilon\eta^3),
 \qquad \|b_1-1\|_{C_zH^m}\le C_R\eta^2 .
$$
Indeed its $W$-independent integral is exactly $\eta^2 B_0^2(1-L^2)$. The integrated cross and square terms in $\sqrt\delta Z$ cost $C_R\eta^2(\sqrt{\delta}+\delta)$ using the $D_0$ weight; the exponent costs $C_R\epsilon\eta^3$. Dividing differences of these products and composing the positive scalar inverse square root give the first bound times $E_m(\Delta W)$ for the difference of $b_1$ on the ball. The same estimates hold for one explicit parameter derivative at fixed $W$ by differentiating the smooth fixed coefficients and the positive integrating factor. The $\zeta$-circle is fixed for this derivative; all derivatives of $i$ required here follow by inversion of its uniformly positive smooth clock.

In the first equation use $a c_*^2D_0 b_*i$ as known angular flux and integrate its angular derivative against the undifferentiated test. This has bounded volume dual norm independent of $\eta$. The other angular terms relative to the frozen form are $(b_1-b_*)i$ and $(b_1-1)\delta W_\zeta$, with the common $a c_*^2D_0$ factor. Pairing with the weighted angular test divides the first bound by $\sqrt\delta$; the cost is $O_R(\eta^2+\epsilon\eta^3/\sqrt\delta)=O_R(\eta^2)$ for fixed $k$. The second costs $O_R(\eta^2)$. The radial residual $(b_1^{-1}-1)W_z$ has the same bound, as do all their Lipschitz constants on the ball. Fix $R$ above twice the uniform linear response to the known source and then $\eta$ small. Contraction yields the whole mixed solution with $E_m(W)\le R$. Differentiating this contraction (the frozen inverse depends smoothly and uniformly on the scalar $c_*$) bounds $E_m(W_\alpha)$ uniformly as well. All these estimates are uniform for $k$ in a fixed compact subinterval of $(0,\infty)$; the smallness threshold may depend on $m$, the fixed cap, and that interval. A single sufficiently high finite $m$ suffices for the immersion. Uniqueness in the low ball identifies all higher fixed-order constructions on their common parameter intervals.

Radial Poincare gives $W\in C_zH^m$, so $\Theta_\xi=1+O(\delta)$ in $C_zH^{m-1}$. Integrating the first equation back from its zero end flux gives $W_z$ uniformly bounded in $C_zH^{m-2}$; use the just-obtained unweighted bound on $W_\zeta\in C_z H^{m-1}$. The same holds for one $\alpha$ derivative. The smooth increasing material clock inverts with these bounds. The original $u=-a\Theta_s=-a\eta W_z$ and $h=cu$ therefore give $h=O_j(\eta)$ in physical coordinates by taking $m$ sufficiently high. The recovery formula $c=-1/(B_0 b_1\Theta_\xi)$ gives $c$ bounded above and away from zero, and $A=h^2/(ac)+kD_0/c$ is uniformly bounded. The physical mixed curvature is $h/a$, the angular curvature is $c/a$, so both principal curvatures are uniformly bounded. For each fixed $\eta>0$ the equations give the radial derivatives required for the $C^2$ developed piece just as in R386.

### Exact physical period and seam expansion

In physical material coordinates uniformly over this shoulder,
$$
 c_s=h_\theta/a+a'A=O_j(\eta),\qquad c(z,\theta)=c_\alpha(\theta)+O_j(\eta\epsilon).
$$
These estimates hold also differentiated in $\alpha$ at the level of differences $c-c_\alpha$. The outer slope and whole mixed row are zero. Thus $L_{\rm end}=-\Pi_\theta c(1)=\alpha\lambda_g+O(\eta^2)$, also in $C^1_\alpha$, because $-c_\alpha=\alpha D_\eta+O_j(\eta^2)$. At $.92$ and $1.02$ the mean turn brackets $1$ for all sufficiently small $\eta$, using $1\le\lambda_0<1.02$. Its derivative in $\alpha$ is positive. The unique actual unit-turn selection satisfies $\alpha=1/\lambda_g+O(\eta^2)$. Its planar terminal waist is strictly convex and closes: its same-signed angular curvature is quarter periodic with total turn $2\pi$, so four quarter-rotated displacements sum to zero. Propagating Gauss--Weingarten back gives the true frame and position periods of the full selected shoulder.

Integration of the other Codazzi equation in the common physical angle now gives
$$
 h_{\rm out}=-\frac1{a_{\rm in}}\partial_\theta
 \int_0^\epsilon\frac{h^2-aa''}{c}\,ds
 =-\eta\,\partial_\theta(1/c_\alpha)+O_j(\eta^3).
$$
Indeed the integral of $h^2/c$ is $O_j(\epsilon\eta^2)$, $a-a_{\rm in}=O(\epsilon\eta)$ and $c-c_\alpha=O_j(\epsilon\eta)$, while $\int|a''|ds=\eta$ and $\int a''ds=-\eta$. All the remainders before the final derivative are controlled one angular order higher. In particular this cubic remainder concerns the prescribed actual $c_\alpha$ at the actual bridged cut; replacing it by $c_0/\lambda_0$ costs $O_j(\eta)$ in that row and therefore $O_j(\eta^2)$ in $h_{\rm out}$. Combining the two genuine input expansions proves the stated complete-function formula. The uniform curvature bound is for these constructed shoulders and is not a numerical global tube or diameter bound for a sewn closed surface.

### The sharp asymptotic principal-curvature budget of the stop

Uniformly on the whole material shoulder its shape matrix tends in maximum norm to $\operatorname{diag}(kD_0(z)\lambda_0/c_0(\theta), c_0(\theta)/\lambda_0)$. Indeed $c\to c_0/\lambda_0$, $a\to1$, $h\to0$ and $a''=-kD_0$. Continuity of the operator norm of real symmetric matrices and $\max D_0=3/2$ give the actual limit
$$\lim_{\eta\downarrow0}\sup_{z,\theta,i}|\kappa_i|=\max\left\{\frac{3k\lambda_0}{2\min|c_0|},\frac{\max|c_0|}{\lambda_0}\right\}.$$
For any $L>\max|c_0|/\lambda_0$ one may take $0<k<2L\min|c_0|/(3\lambda_0)$ and then all sufficiently small $\eta$. In particular the unbridged R384 input has $1/2.01<|c_0|<1.107/.0569$: its $\rho=-v_{\rm old}/a_0<2.01$ and $\rho>(.0899-.033)/1.107$, with $|c_0|=1/\rho$ in these units. There $1\le\lambda_0<1.01$. For $k=.30$ the limiting radial peak is $<(3/2)(.30)(1.01)(2.01)<.914$, whereas the limiting circumferential peak is at least one because $\Pi|c_0|/\lambda_0=1$. Thus this common fixed choice of thickness rate achieves the exact limiting circumferential peak on every such input. This concerns the constructed shoulder only.
