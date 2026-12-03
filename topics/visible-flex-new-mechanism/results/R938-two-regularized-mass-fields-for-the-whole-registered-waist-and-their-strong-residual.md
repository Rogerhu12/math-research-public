# Two regularized mass fields for the whole registered waist and their strong residual

**状态：已证明的等价方程及后验残差比较；新有限参考的全连续有向验证与闭帽仍待完成。**

The marked initial curve is the original wide waist of radii and smoothing parameters $(R,b,\epsilon)=(.31,.21,.15)$. Its arclength is $2\pi$, its curvature is $\kappa>0$, and its two mirror planes and spatial position are fixed. Use the original uncut metric $dt^2+p(t)^2du^2$, with $v=p'$, $p(0)=1$, $v(0)=0$. In the following $t$ is material meridian distance, $u$ is registered arclength, and $x$ is periodic normalized turning mass. The [previous comparison](R938-a-turning-angle-mass-coordinate-for-comparing-the-whole-true-Cauchy-development-to-the-certified-position.md) used a potential interpolated in $u$. One can instead construct the comparison fields directly in $x$.

## Evolution on a fixed material circle

Put $q=\sqrt{p''/p}$, $B=vp''$, $a=\langle L\rangle_u$, $x=a^{-1}\int_0^uL$, where $L=p\ell>0$ and $\ell,m,n$ are the second form in the orthonormal longitude and meridian frame. Brackets without a subscript below average in $x$. Set
$$
 C=1/L,\qquad Y=p^2m/L,\qquad J=\langle C\rangle=1/a,\qquad
 Z=vp''C^2-\frac{v}{p^3}Y^2,\qquad h=-\mathcal PZ,
$$
where $\mathcal Pf(x)=\int_0^x(f-\langle f\rangle)$. Both $C$ and $Z$ are even and $Y$ is odd, with period $\pi$. If $p''>0$, the two equations are
$$
 C_t+hC_x+\frac J{p^2}Y_x=ZC,\qquad
 Y_t+hY_x+Jpp''C_x=ZY.                                      \tag{1}
$$
Indeed $r=C+Y/(p^2q)$, $s=C-Y/(p^2q)$ have transport velocities $h\pm qJ$. Since $Z=Brs$ and $(p^2q)'=D p^2q$, adding and subtracting their actual equations gives (1). Conversely, $h_x=-Z+\langle Z\rangle$ and integrating the first row gives $J'=J\langle Z\rangle$. Thus $u_x=C/J$ has mean one. Normalizing $u(t,0)=0$ gives the unique registered label, with
$$
 u_t=-hC/J-Y/p^2.
$$
This last equation follows by differentiating in $x$ and by odd reflection at $x=0$. Consequently at fixed $u$ one has $x_t=h+JY/(p^2 C)$. The recovered physical fields
$$
 L=1/C,\qquad m=Y/(p^2 C),\qquad n=Y^2/(p^3 C)-p''C
$$
obey Gauss and both Codazzi equations by the reverse transformation. Integrating the skew Euclidean frame equations from the actual marked waist recovers the position with the same metric, on every slab of regular continuation. Periodicity fixes the angular monodromy from the closed waist by flatness. This argument uses the whole initial frame and position.

Writing $A=C/J$ and $M=Y/J$ also gives
$$
 A_t+\partial_x(hA+JM/p^2)=0,\qquad
 M_t+\partial_x(hM+Jpp''A)=0.
$$
In particular $A=u_x$; the mean of $M$ vanishes. These identities supply independent checks on a finite solution. The coefficients of (1) extend through $p''=0$, but its characteristic matrix there has an upper Jordan block if $J>0$. Ordinary strictly hyperbolic continuation applies on compact subslabs with $p''>0$. At the initial waist use the exact smooth solution already constructed across $t=0$; a subsequent zero or sign change of $p''$ needs its own continuation proof.

The initial conditions for (1) are $Y=0$ and $C=1/\kappa(u_0(x))$, with $x=\int_0^{u_0}\kappa$. In particular $J(0)=1$. These conditions preserve the original exterior waist and its material labels in every spatial or temporal refinement.

## Residual of an independently specified pair

For finite, sufficiently smooth $\widehat C,\widehat Y$ with the same parities define $\widehat J,\widehat Z,\widehat h$ by the same integral formulas. Define $E_C,E_Y$ as the entire left sides of (1) minus their right sides. Then the diagonal defects are exactly
$$
 E_r=E_C+E_Y/(p^2q),\qquad E_s=E_C-E_Y/(p^2q),
\quad
 (\log\widehat J)'=\langle\widehat Z\rangle+\langle E_C\rangle/\widehat J.        \tag{2}
$$
No derivative of a solved-for Gauss principal curvature is required. If fields are piecewise time polynomials, use both one-sided residuals on closed neighboring cells. For the actual waist $q/t$ tends to a positive constant. Specifying $\widehat Y(0)=\widehat Y_t(0)=0$ implies $E_Y=O(t)$ for $\widehat C_t$ bounded, since $h=O(t^3)$ for bounded states, $pp''=O(t^2)$ and $v=O(t^3)$. If also $\widehat Y_{tt}(0)=0$ then $E_Y/q\to0$. Smooth angular bounds here are taken on a fixed finite polynomial field, or are uniform in a sequence when convergence is claimed. Initial angular projection error must be carried into both initial comparison norms.

Use $U,V,d$ of the previous comparison with $d=|\log(J/\widehat J)|$, and bounds $M_0\ge\max(|r|,|s|,|\widehat r|,|\widehat s|)$. Now
$$
 d'\le BM_0U+|\langle E_C\rangle|/\widehat J,\qquad
 b_0=q\widehat J(e^d-1)+(\pi/2)BM_0U
$$
bounds the largest characteristic speed discrepancy. The second bound follows directly from the quarter-circle primitive of the product difference. Therefore the same integral and supremum comparison equations hold with $b_0$ above and $E_1=\langle|E_r|+|E_s|\rangle$, $E_\infty=\max(\|E_r\|_\infty,\|E_s\|_\infty)$. The positive logarithmic mass drift appears only in the $d$ row. A directed comparison with $V<\inf\widehat C$ keeps $C>0$ and bounds both diagonal states. On subslabs where $p''>0$ and hence the Gaussian curvature is negative, the already proved transported derivative equations then continue the true solution. At $t=0$ compare with the constructed solution and take the limit from positive times.

For fields of angular degrees $K$ in $e^{2ix}$, $Z,h$ have degree at most $2K$ and both complete residuals have degree at most $3K$. Thus one may compute these residuals without dropping unretained angular equations. For a fixed time polynomial pair only the known scalar coefficients $p,p',p''$ and the explicit angular primitive intervene. A numerical time integration generates one finite comparator. Inter-node residual and initial-data enclosures and a directed comparison are needed to prove exact continuation. The original certified position and this new pair have different finite definitions; the same true metric and true marked Cauchy data underlie both.