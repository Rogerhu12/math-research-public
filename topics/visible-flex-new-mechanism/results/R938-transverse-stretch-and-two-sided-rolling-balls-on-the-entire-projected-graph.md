# R938. A transverse stretch bound and two-sided rolling balls on the entire projected graph

Use the actual double-buffer target and the broad polar first connector from *A uniformly regular horizontal projection on the first buffered bridge*. Let $P$ denote its two horizontal coordinates and $Z$ its physical height. The disk, connector and tilted hard annulus are included through the **outer** tilted circle $r_+=65/2048$. The other two shoulders and the stationary piece have their own pair tests.

## A better lower stretch with no condition on the height

At zero horizontal controls keep exactly the notation $p,\psi,v,p_x|_\theta$ of the preceding construction. Set $k=r_l^2/3$. Direct differentiation of the unrotated complex projection gives
$$
 \left|\frac{(p_l)_\theta}{p_l}\right|
 =\frac{4k|\sin4\alpha|}{1-3k^2+2k\cos4\alpha}
 \le \frac{4k}{\sqrt{(1-k^2)(1-9k^2)}}<1.15 .
$$
The maximum in the middle inequality follows by differentiating in $\cos4\alpha$ or completing the square. At the right the numerator of the corresponding ratio is $|\Re(\bar P P_\alpha)|$ and the denominator is $\Im(\bar P P_\alpha)$. The two relative errors $.005,.008$ of the real tilted profile give $(.005\cdot1.008+.008)/.986<.014$. The mixed $p_\theta/p$ is a convex weighted combination of the two ratios at the same physical angle. Also $p_x|_\theta>.118$: where $\chi_l$ or $\chi_r$ is nonzero its term has factor $>.88\cdot .219$ or $>.88\cdot .98$, while the middle one has factor $>(1/8)/(47/40-2\delta)>.118$. Here and below the last coefficient multiplies $1-\chi_l-\chi_r$.

Use the orthonormal planar frame of the observed azimuth. For a horizontal displacement of unit length write $(h_r,h_\theta)$ for its two Euclidean components. Its material inverse is **exactly**
$$
 dx=[h_r-(p_\theta/p)h_\theta]/(p_x|_\theta),\qquad
 D\,d\phi = (D/\psi_\phi)[h_\theta/p-\psi_s\,dx].
$$
Thus $|dx|\le\sqrt{1+1.15^2}/.118<13$. The argument differences from the basic azimuth give
$|\theta_r-\theta_l|\le\arcsin(.005)+\arcsin(.8^2/3)<.23$.
For instance $\sin(.0051)>.005$ and $\sin(.216)>.8^2/3$ by $q-q^3/6$. On the left
$$
 |(\theta_l)_u|\le (2r/3)/[(1+r^2)(1-r^2/3)]<.45
$$
using $.75<r<.8$. On the right the unit spatial arclength gives $|(\theta_r)_u|\le 1/p_r<.92$.
The derivative $\psi_s$ is the sum of the three terms with weights $\chi_l,\chi_r,1-\chi_l-\chi_r$ and coefficients $(1-v)(\theta_l)_u$, $v(\theta_r)_u$, $(\theta_r-\theta_l)/(L-2\delta)$, respectively. The denominator $L-2\delta$ exceeds one.

On the left support $x\le e+w$ one has $D\le1.20+1.73x+.405x^2<1.425$, $\psi_\phi>.29$ and $|\psi_s|<.45$. Off both supports $D<2.72$, $\psi_\phi>.29$ and $|\psi_s|<.23$. On the right support $\psi_\phi>.88\cdot.97>.85$, $D<2.72$ and $|\psi_s|<.92$. Inserting $p>.59$ in the inverse formula gives $|D\,d\phi|<38,44.1,44$ on the three regions, respectively. Therefore throughout the actual first bridge,
$$
 \sigma_{\min}([X_s,X_\phi/D])\ge\sigma_{\min}([P_s,P_\phi/D])>1/47 .
$$
This holds for every height with the hard boundary data, including the vertical variations in the spatial code. The displayed numerical constant is for the zero horizontal controls. It exceeds the former registered field's observed $.0030946$ transverse stretch on its supplementary mesh. The two fields are different physical inputs.

The same inversion works for controlled horizontal maps. Write $C$ for the sum over the two radial polynomials of the absolute Fourier coefficients times their frequency. With $q=1/4+B^2$ the shape satisfies $|\partial_\theta\log q|\le2C$. Differentiating its normalized cumulative integral gives $\sigma_\theta=\sigma(1-\sigma)$ times the difference of the two means of $\partial_\theta\log q$ on $[0,v]$ and $[v,1]$, hence $|\sigma_\theta|\le C$. Consequently $|p_\theta|/p<1.15+(.71/.59)C$. Together with the previous paper's positive lower bound on $p_x|_\theta$ and angular derivative, this gives an explicit control-dependent inverse bound as soon as the chosen warp's $|\psi_s|$ is bounded. Vertical coefficients do not enter.

## A local test sufficient for all ordered points on this whole piece

The entire projected disk is convex. Its outer boundary is the tilted Enneper circle $P=\lambda(cX+dZ,Y)$ in the plane at $r=r_+<.033$, with the usual yaw at any other phase. In addition to $|P'-i\lambda re^{i\alpha}|<.008\lambda r$, its true second derivative satisfies
$$
 |P''+\lambda re^{i\alpha}|\le\lambda r[(1-c)+3r^2+4dr]<.015\lambda r .
$$
The signed tangent turning rate has numerator $\det(P',P'')\ge(\lambda r)^2[1-.008-.015-.008\cdot .015]>0$. Its regular simple boundary has degree one and strictly increasing tangent direction through one turn. Equivalently each support direction has one maximum and one minimum by that tangent turn. It bounds a convex planar disk. The positive polar graph and the two hard pieces fill that disk exactly once. These facts hold for all the controlled projected maps of the preceding construction. Write the entire glued surface as $(y,h(y))$. Its true open seams give the same $C^2$ graph across them.

Suppose along every straight horizontal line in the disk the planar section has absolute curvature at most $K>0$. Write its height as $u(l)$ in horizontal arclength. Its tangent angle satisfies $-\pi/2<\vartheta<\pi/2$ and
$$
 \left|\frac{d}{dl}\sin\vartheta\right|
 =|u''|/(1+u'^2)^{3/2}\le K .
$$
Start at $l=0$ and orient the line toward any other chosen point of the disk. The lower branch of the disk of radius $1/K$ above the source tangent has initial angle $\vartheta_0$ and slope with tangent sine $\sin\vartheta_0+Kl$ up to its rightmost point. The section's tangent sine is at most that value. Sine and slope have the same strict order on this branch, so integration from the common start shows the section stays below the lower circle branch. After its rightmost horizontal coordinate the open disk contains no point on the vertical line. For the disk below, its upper branch has tangent sine $\sin\vartheta_0-Kl$ and the same reasoning puts the section above it. This proof covers every distance, including the limiting vertical tangency of a circle. Interchanging the endpoints gives the reverse source order.

The three-dimensional source normal has projection on the vertical section plane perpendicular to its tangent. The length of that projection is at most one. Therefore the planar inequality $2|\nu\cdot d|/K\le |d|^2$ implies $2|N\cdot d|/K\le |d|^2$ for the actual three-dimensional chord $d$. Taking $K=1/\tau$ gives all four open-ball inequalities, for either source order and either sign, on the complete projected disk. It covers pairs across different angular and radial charts and across the two real hard rims. Pairs involving any point outside this disk retain their separate tests.

This requirement is compatible with both hard surfaces at $\tau=.12$. For any unit surface tangent $T$ the corresponding section curvature is
$$
 |\kappa_{\rm sec}(T)|=|II(T,T)|\,|T_h|/|N_z|\le\max_i|\kappa_i|/|N_z| .
$$
On the original Enneper disk the last expression is $2/(1-r^4)<3.4$ even out to $r=.8$. On the tilted ring $|\kappa_i|=2/[\lambda(1+r^2)^2]$ and $N_z\ge[c(1-r^2)-2dr]/(1+r^2)>.98$, so it is below $.06$. Neither calculation certifies the free connector's curvature. Its whole angular and radial domain must satisfy the same sufficient inequality before the pair conclusion may be used.

## A two-jet polynomial and actual finite height changes

For the actual material columns and any nonzero two-vector $a$, let $J=dX$, $J_h=dP$, $W=X_s\times X_\phi$, $H_a=\sum a_i a_jX_{ij}$. Since $W_z>0$ the line direction $J_h a$ is nonzero. The squared section curvature bound is exactly the homogeneous binary sextic inequality
$$
 K^2 W_z^2 |J a|^6 - (W\cdot H_a)^2 |J_h a|^2\ge0 .
$$
This follows by normalizing $Ja$ in the preceding formula. It uses only the six physical jets and has no division by a small projected chord. It is unchanged under any orientation-preserving material reparametrization, up to its positive degree factors. Certifying the sextic on $a=(1,t)$ and $a=(t,1)$ for $-1\le t\le1$ covers every line direction. Interval subdivision may include both true material coordinates when verifying a continuous field.

For an independent spatial step with $P$ fixed, $h$ and its material derivatives are affine in the vertical coefficients. At a horizontal unit direction $b$ set $v=(dP)^{-1}b$, $u_b=dZ(v)$ and $u_{bb}=(D^2Z-\nabla h\cdot D^2P)(v,v)$. They are both affine in those coefficients since $(dP)^\top\nabla h=(dZ)^\top$. Fix the current slope $\zeta$. The exact convex function $(1+t^2)^{3/2}$ has tangent slope $3\zeta\sqrt{1+\zeta^2}$. A sufficient pair of affine constraints on a **finite** height step is
$$
 \pm u_{bb}\le K[(1+\zeta^2)^{3/2}+3\zeta\sqrt{1+\zeta^2}(u_b-\zeta)] .
$$
At the current height the comparison uses the exact right side. Entire-cell bounds on all of these constraints would certify the complete graph-pair result. A row on a finite material grid certifies only the listed line at that point. A change in the horizontal map requires its actual new $P$ and direction conversion. The remainder of the closed shell, all three metric equations and the held-set displacement remain independent requirements.

