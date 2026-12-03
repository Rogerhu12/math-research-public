# A genuine noncircular shoulder turns smoothly through zero Gaussian curvature into an explicitly developed flat annulus

**Status: proved for a true annulus extending the actual shoulder. The two new widths are chosen sufficiently small; no closed polar cap or quantitative maximal continuation is asserted.**

Start with the **actual entire** mild near-stadium shoulder at $t_0=.50$ on $p=1+.07t^4$, including its position and frame at all angles. Keep the fixed metric on its complete earlier interval. There is a smooth continuation of its meridian profile and its physical immersion through a strictly positive transition strip to a positive-length flat annulus. There the angular scale grows affinely, the normal is constant along the explicitly determined generators, and the mixed component is nonzero on an open set. The three shape traces, the registered position and the normal of every point on the flat annulus are given below from its incoming full ring. On both reflected shoulders and the central waist the extended normal fibers are jointly regular and injective for any prescribed $r_0<.32$ after choosing the two new widths sufficiently small. The previously obtained positive angular area transport remains strictly positive on both new strips. The result ends at a real free boundary, without a completed spherical cap. [Physical starting collar](R938-the-full-half-length-true-shoulder-has-a-signed-tube-to-its-first-focal-distance.md) · [Quantitative signed area](R938-finite-positive-round-disk-area-transport-on-the-actual-negative-shoulder.md)

## A material coordinate that remains regular when the two characteristic speeds coalesce

Use the true meridian arclength $t$ and periodic waist coordinate $u$ of period $2\pi$, with $dt^2+p^2du^2$. Write $q^2=p''/p$, $k=p'/p$, $c=pp'$, $L=pl$ and take the sign with positive inlet $l$. For $L>0$, the two complete Codazzi equations and Gauss give
$
 L_t=m_u+p'n,\qquad m_t=((m^2-q^2)/L)_u-2k m,\qquad
 n=p(m^2-q^2)/L.                                                   \tag{1}
$
All time derivatives in (1) hold $u$ fixed. Follow the actual angular transport $u=y(x,t)$ with $y(x,t_0)=x$ and $y_t=V=-m/L$. The symbols in the next equations denote functions of the fixed initial label $x$. Set $G=L y_x,\ P=1/L,\ Q=qP$. Equations (1) are equivalent, while $y_x>0$ and $q>0$, to
$
 \begin{split}
 Q_t&=(q/G)V_x+(q'/q-c(V^2-Q^2))Q,\\
 V_t&=(q/G)Q_x-(2k+c(V^2-Q^2))V,\\
 G_t&=c(V^2-Q^2)G,\qquad y_t=V.                                  \tag{2}
 \end{split}
$
Indeed the mass equation is $L_t+(LV)_u=cL(V^2-q^2/L^2)$. The momentum equation is $(LV)_t+(LV^2-q^2/L)_u=-2kLV$. Subtracting $V$ times the mass equation from the momentum equation gives the second equation of (2); the first uses $P=y_x/G$. Equivalently one has the nonsingular identities
$
 P_t=V_x/G-c(V^2-q^2P^2)P,\qquad
 V_t=(q^2/G)P_x-(2k+c(V^2-q^2P^2))V.                            \tag{3}
$
The initial values are $G=L$, $P=1/L$ and $V=-m/L$ at every actual outlet label. This coordinate change imposes no condition on $|m|/q$.

## An arbitrarily short cutoff with uniform angular regularity

Fix a smooth nonincreasing $\rho$ on $[0,\infty)$, identically one near zero, strictly positive on $[0,1)$ and zero from one onwards. For $\delta>0$ set
$
 q(t)=q_{\rm old}(t)\rho((t-t_0)/\delta),\qquad
 q_{\rm old}(t)=\sqrt{.84t^2/(1+.07t^4)} .
$
From the true data at $t_0$ solve $p''=p q^2$. The profile agrees with the old one on an open interval and is smooth positive, with $a=p'(t_*)>0$ at $t_*=t_0+\delta$. After $t_*$ it is $p(t)=p_*+a(t-t_*)$. On any fixed short interval after $t_0$, $q,p,p^{-1},c,k$ are bounded independently of small $\delta$; the positive part of $q'/q$ is bounded by that of $q'_{\rm old}/q_{\rm old}$ wherever $q>0$.

Here is a uniform local existence argument. For $t<t_*$ system (2) is symmetric hyperbolic in $(Q,V,G)$, with symmetric off-diagonal principal coefficient $q/G$ between the first two rows and zero principal part in the last row. Impose $G\ge\min G(t_0)/2$ as an initial bootstrap. After up to $j$ angular derivatives the term $(q'/q)Q$ contributes $(q'/q)\|\partial_x^j Q\|_2^2$ in the energy. Only its bounded positive part enters any upper bound. No derivative falls on $q$ in the circular integration by parts or angular product estimates. For clarity the principal top-order cross terms sum to $-\int(q/G)_x\,\partial_x^j Q\,\partial_x^jV$, and the commutators have the usual product bound by the $W^{1,\infty}$ norms of the fields, the bound on $G^{-1}$, and their $H^j$ norms. Smooth polynomial zero-order terms in $V,Q,G$ have the same type of estimate. Thus $H^3$ energy obeys a scalar upper differential inequality on a fixed norm ball, with a constant independent of $\delta$; positivity of $G$ also follows uniformly by its scalar exponential equation. For all sufficiently small $\delta$, local smooth existence at positive $q$ and this inequality continue the solution on $[t_0,t_*)$. At every higher finite order the already bounded $H^3$ norm and $G^{-1}$ give a linear upper inequality for the high energy by the same tame product estimates; the time of existence does not shrink with the order. The ordinary local theorem is used only on compact intervals strictly before the vanishing coefficient, where adjoining the clock as a scalar equation gives a regular smooth symmetric system. [Arthur E. Fischer and Jerrold E. Marsden, *New theoretical techniques in the study of gravity* (1973), §3, p. 313](https://www.cds.caltech.edu/~marsden/bib/1973/01-FiMa1973/FiMa1973.pdf#page=5) · [Tosio Kato, *The Cauchy problem for quasi-linear symmetric hyperbolic systems*, *Archive for Rational Mechanics and Analysis* 58 (1975), 181–205](https://link.springer.com/article/10.1007/BF00280740)

For $t<t_*$ recover $P=Q/q$ by its nonsingular equation in (3), starting at $1/L(t_0)$. The higher angular estimates for $V,G,Q$ and this linear equation bound $P$ and its time derivative in every angular norm, uniformly in $\delta$ at each fixed order. The same holds for $V_t,G_t$ from (2). In particular $P,V,G$ differ from their initial functions by $O(\delta)$ in every fixed angular norm, and $P>0$ for small $\delta$. Differentiating $y_t=V$ gives $y_x=GP>0$, since both sides have derivative $V_x$ and agree initially. They give a degree-one angular diffeomorphism for each time. These fields have smooth angular limits at $t_*$ and $Q=qP\to0$. Equations (3) with the $G$ equation extend to the zero endpoint without division by $q$. Because all angular derivatives converge and $q^2$ is smooth and flat there, differentiating this nonsingular system successively in time makes all jets match the flat continuation below. The true second form is now
$
 l=1/(pP),\qquad m=-V/P,\qquad n=p(V^2/P-q^2P).
$
It satisfies Gauss and both Codazzi equations throughout. The resulting Gauss--Weingarten system continues the original immersion with the same periodic material labels: flatness preserves the original identity frame-and-position holonomy by conjugacy. The frame and position stay $O(\delta)$ close to their incoming data in each fixed angular norm, by direct integration of their bounded equations.

The true incoming mixed component is nonzero somewhere. In the signed-area identity the inlet-side derivative at $t_0$ satisfies $\mathcal B'>3.94p'=.1379$ and is $-E\int S\cdot e_\theta\,m$, where $E=1+pp''-p'^2<1.211$ and $S$ is the mean-zero primitive of $pl e_\theta+pp'me_r$. Thus the integral with the minus sign exceeds $.1138$. It depends continuously on $p,p',L,m$ uniformly in angle. Throughout the short change these converge uniformly to the inlet values as $\delta\downarrow0$, and $E\ge1-p'^2>.998$ for small $\delta$. Hence $\mathcal B'>.10$ throughout the new transition and for a short positive interval on its flat side. In particular the outgoing shear is genuinely nonzero on an open set, where the earlier chart $|m|<q$ necessarily ceases to apply. This positive area increment has no claim to exhaust the remaining round-disk deficit.

## Exact conical propagation in position as well as in shape

Reset $x$ to the actual periodic $u$ label on the flat inlet, so $y(x,t_*)=x$, $G_*=L_*$ and $V_*=-m_*/L_*$. On $q=0$, $C(x)=p^2VG=p_*^2V_*G_*$ is constant along each generator. With $D(x)^2=G_*^2+C^2/p_*^2$ one has
$
 G^2=D^2-C^2/p^2,\qquad
 y=x+\frac{\arcsin(C/(Dp_*))-\arcsin(C/(Dp))}{a}.              \tag{4}
$
The first identity follows from $(G^2)_t=2p'C^2/p^3$ and the second by integrating $y_t=C/(p^2G)$. All inverse sines take their principal values; $G_*>0$ makes their arguments strictly interior. Equivalently set $\theta(x)=\arctan(m_*/l_*)\in(-\pi/2,\pi/2)$ and $\lambda=p_*/p$. Then
$
 y=x-\frac{\theta-\arcsin(\lambda\sin\theta)}a,\quad
 y_x=1-\frac{\theta_x}{a}
 \left(1-\frac{\lambda\cos\theta}{\sqrt{1-\lambda^2\sin^2\theta}}\right). \tag{5}
$
In particular a positive-width full annulus always exists. These formulas continue to any specified further $p\ge p_*$ for which $y_x$ stays positive. The factor in parentheses increases from zero toward one as $p$ increases; hence checking its last value suffices at labels with $\theta_x>0$, and labels with $\theta_x\le0$ impose no loss. The state is $P=y_x/G,\ V=C/(p^2G)$ and the three actual shape values follow from the preceding formulas. This is an affine *intrinsic* meridian profile, with a genuinely nonaxisymmetric physical development.

For the full position let $e_*,T_*,N_*$ denote the incoming circumferential, meridional and oriented normal vectors. The characteristic direction $T+pVe$ lies in the kernel of the shape operator; both Weingarten components vanish there, so $N=N_*$ along this line. Intrinsic differentiation in $dt^2+p^2du^2$, using $y_t=V$ and $V_t=-(2p'/p+pp'V^2)V$, gives
$
 \frac{d^2}{dt^2}X(y(x,t),t)=-pp'V^2\frac{d}{dt}X(y(x,t),t).
$
The velocity is therefore $G_*/G$ times the initial $T_*-\tan\theta\,e_*$. Integration gives the actual rigidly registered points
$
 X(y(x,t),t)=X_*(x)+\frac{\cos\theta}{a}
 \big[\sqrt{p^2-p_*^2\sin^2\theta}-p_*\cos\theta\big]
 (T_*-\tan\theta\,e_*).                                         \tag{6}
$
In particular all incoming positions and normal lines are used. No independent per-meridian rigid placement is allowed.

## The new two-sided collar has a true normal tube

Fix $0<r_0<.32$. Choose $r_0<r_1<r_2<.32$. Up to $t=.50$ the original signed normal map is injective, including pairs in different shoulders and the cylinder, and its proof gives a neighborhood of the $.50$ seam in the extended original immersion for every $|d|\le r_2$. Indeed all these fiber heights at $.50$ are below $h+.50+.32(.035/.30)<h+.538$, inside the old common level slab on the $.65$ extension; the lower limit is also strictly above $h$. Compactness makes these strict height margins uniform. The original normal map is regular there, so it gives a single collar chart $(u_{\rm old},t_{\rm old},d_{\rm old})$ covering a neighborhood of the entire seam for $|d|\le r_1$.

During the cutoff the actual second form in its orthonormal frame is, uniformly up to $O(\delta)$, the incoming matrix with its $(2,2)$ entry increased by $(q_0^2-q^2)/l_{.50}$, where $l_{.50}$ is the original $.50$ circumferential shape coefficient and $q_0=q_{\rm old}(.50)$. This follows directly from (3) and $ln-m^2=-q^2$. The old continuation in the definition of $q$ changes $q_0$ by $O(\delta)$, so the estimates hold between the old matrix and its flat endpoint matrix up to $O(\delta)$. The maximal eigenvalue of the latter rank-one positive matrix is $l+m^2/l$. At $.50$, writing $r,s$ for the original characteristic states, this equals
$
 \frac{2}{p(r+s)}+\frac{p q_0^2(r-s)^2}{2(r+s)} .
$
The function is convex on $r+s>0$ (quadratic divided by a positive affine variable, plus a reciprocal). On the enclosing square $[.32,3.357]^2$ it is bounded by its vertex maximum. Here $p=1.004375$, $p q_0^2=.21$; the high/high vertex is $1/(.32p)<3.12$, the low/low vertex is $1/(3.357p)<.30$, and each mixed vertex is less than $.82$ by substitution. The old least eigenvalue exceeds $-.21(3.357)>-.71$. By monotonicity of both extreme eigenvalues under increasing the $(2,2)$ entry, the new shape has absolute principal magnitudes $<3.125$ for sufficiently small $\delta$. This remains true for a positive width of the explicit flat continuation. Therefore the actual map $\Phi=X+dN_{\rm out}$ on the new portion has nonsingular differential for the full compact range $|d|\le r_1$.

It remains to compare distinct offsets and old and new footpoints. Treat the upper seam; its lower counterpart is disjoint by the strict height margins. Express the new $\Phi$ in the old normal chart just described. As the widths shrink, uniformly over $|d|\le r_1$ the value and its $u,d$ derivatives converge to those of the old seam. For the angular derivative this uses $X_u=pe$ and $(N_{\rm out})_u=pl e+pmT$, which involve the two coefficients $l,m$ that remain close, independently of the varying meridional $n$. Thus for each fixed new $t$ the map $(u,d)\mapsto(u_{\rm old},d_{\rm old})$ is $C^1$ close to the identity on the periodic strip. Its lift has derivative within $1/2$ of identity for sufficiently small widths and is injective by integration along line segments. Choose $r_0<r'<r_1$ and shrink again: its image contains all $|d_{\rm old}|\le r'$ (by the boundary degree or contraction of the lifted near-identity map), while every $|d|\le r_0$ maps strictly inside that region. At fixed such $(u_{\rm old},d_{\rm old})$, the derivative $\partial t_{\rm old}/\partial t$ is positive. It is the ratio of the joint Jacobian and the transverse $u,d$ Jacobian with consistent order; neither vanishes and its sign is positive on the original seam. Consequently every new interior point has $t_{\rm old}>.50$, and each fixed pair of old transverse labels is encountered once at a prescribed $t_{\rm old}$. This proves injectivity on the new portion. A point of that old collar chart with $t_{\rm old}>.50$ has no earlier normal representation in the compact original domain, by the original common-height proof. Other heights or the reflected lower slab are disjoint. This establishes the claimed jointly injective two-sided fibers for every $|d|<r_0$.

The source metric agrees exactly with the original shoulder through $.50$ and then changes once by the specified smooth profile. Phase translation of the waist labels preserves this entire new warped annulus. Formulas (4)–(6) supply actual moving labels and positions for a later mixed cap computation. They do not close its positive-curvature polar end or transfer the full diameter and reach of an unconstructed closed surface.
