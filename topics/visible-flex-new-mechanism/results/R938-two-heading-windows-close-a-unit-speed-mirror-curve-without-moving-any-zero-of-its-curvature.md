# Two heading windows close a unit-speed mirror curve while preserving every zero of its curvature

**Proved quantitative endpoint correction.** The correction acts on the tangent heading. A meridian can revisit the same heading many times, and its curvature can vanish or change sign anywhere in the transition. A diameter-normalized bound on the absolute curvature and a net turn give explicit constants. This strengthens the earlier [two-support endpoint correction](R938-two-local-turning-angle-bumps-close-the-true-position-of-each-spindle-mirror-at-its-registered-rim.md) for the two registered planar meridians of the spindle bridge.

Let $Q'=T(\theta)=(\sin\theta,\cos\theta)$ in physical arclength $0\le s\le L$, with $\theta\in C^1$, $f=\theta'$, $|f|\le B$. Fix the initial point and lift of the heading. Suppose $D=|\theta(L)-\theta(0)|\ge0.8$, and let $t=\operatorname{sign}(\theta(L)-\theta(0))(\theta-\theta(0))$. The desired terminal position is $Q_B$ and the desired terminal heading is $\theta_B=\theta(L)+d$. Choose a $C^2$ step $\chi$ equal to zero below $.675$ and one above $.775$, with $|\chi'|\le18.75$ (the quintic smoothstep suffices). Define two bumps
$$
 \psi_j(t)=\sin^4(\pi(t-a_j)/w)\quad (a_j\le t\le a_j+w),
 \qquad (a_1,a_2,w)=(.10,.50,.15),
$$
extended by zero. They have disjoint supports in heading space and vanish on both end collars. The positions in $s$ of individual visits need not be ordered.

Use the corrected heading $\widehat\theta=\theta+d\chi(t)+b_1\psi_1(t)+b_2\psi_2(t)$. The endpoint heading is already exact for all $b$. The terminal position error at $b=0$ has Euclidean norm at most $e=|Q(L)-Q_B|+L|d|$. Write $m_j=\int_0^L\psi_j(t(s))\,ds$. If $G_j'=\psi_j$, then
$$
 B m_j\ \ge\ \int_0^L\psi_j(t)|t'|\,ds
 \ \ge\ |G_j(D)-G_j(0)|=3w/8 .
$$
The two columns of the derivative of the terminal position at zero are the integrals of $\psi_j N(\theta+d\chi)$, where $N=(\cos\theta,-\sin\theta)$. On both windows $\chi=0$. The acute-or-obtuse ambiguity is absent: every heading difference between the two windows has the same orientation and absolute value in $[.25,.55]$. The double-integral determinant therefore has absolute value at least $m_1m_2\sin(.25)$. Since the operator norm is at most $\sqrt{m_1^2+m_2^2}$, its least singular value is at least
$$
 j=\frac{3w\sin(.25)}{8\sqrt{2}B}.
$$
The bilinear norm of the second parameter derivative is at most $L$, since $\psi_1^2+\psi_2^2\le1$. If $2Le<j^2$, the contraction in the cited endpoint lemma gives $|b|\le2e/j$ and an exact terminal position. The actual corrected curve is the integral of $T(\widehat\theta)$ from the same initial point, and has the same length $L$.

The signed rate is multiplied pointwise by $1+z(s)$, where
$$
 |z|\le\gamma=18.75|d|+\frac{3\sqrt3\pi}{4w}\frac{2e}{j}.
$$
For $\gamma<1$, all zeros and all strict sign intervals of $f$ are preserved, including zeros at which a lower bound for $|f|$ on a chosen spatial interval would be unavailable. If $f\ell=K$ with continuous prescribed $\ell$, take $\widehat\ell=\ell/(1+z)$ everywhere, including at zeros. Both end rates and both end values of $\ell$ are unchanged. A fixed strict budget $B$ is retained wherever $|f|(1+\gamma)\le B$ and $|\ell|\le B(1-\gamma)$. Outside the supports of the derivatives the old rates are unchanged. Uniform changes of both planar positions and frames are at most $Lh$ and $h$ in Euclidean and operator norm respectively, where $h=|d|+2e/j$. These last two bounds also hold for terminal targets given by rigorous intervals after using worst-case $e,d$.

For example, take $B\le4.10$, $L\le .902$, and each of the two position coordinates and the heading in error by at most $5.03\times10^{-14}$. Then $j>.00239$, $e<1.17\times10^{-13}$, $h<9.81\times10^{-11}$ and $\gamma<2.68\times10^{-9}$. This uses the discrepancy size attained for the finite rim in [run 47269520437](../notes/2026-12-04-47269520437-the-moved-spindle-rim-passes-the-coupled-latitude-frame-tests-along-the-entire-meridian.md). Applying the numerical constants to another pair of true hard collars also requires their own end discrepancy bounds, compatible end metric and second jets, and their net heading change. The [registered .55 meridian data](R938-the-returned-wide-rim-admits-two-curvature-bounded-mirror-meridians-of-the-same-explicit-length.md) illustrate the size of the net turn. The two position corrections can be made independently in their mirror planes on the same $p,L$. This is a statement about endpoint closure and its effect on the curves; a whole intervening surface requires its own construction.

A direct stability estimate is available for the [coupled latitude frame and chord test](R938-one-spatial-rotation-error-pays-the-entire-quarter-frame-and-the-world-displacement-of-the-same-latitude.md). In the notation of that result, write $a=\alpha/2$ for the half arc and $t_*$ for the positive variance scale. For fixed material $p,p'$ and fixed curvature branch, $\|\delta A\|\le2h$ and
$$
 |\delta(C+pAk)|\le 2Lh+2pah+2ph|k|\le (2L+3pa)h.
$$
Here $|J(\pm a)|\le a$, and $|k|$ is the norm of the mean of $E(-t)J(t)$, at most $a/2$. The operator norm of the four-column perturbation is bounded by $h\sqrt{4+[(2L+3pa)/(p t_*)]^2}$. This compares the same necessary test before and after the spatial change. It gives no independent control of the off-mirror first form or of ordered normal balls on a completed surface.
