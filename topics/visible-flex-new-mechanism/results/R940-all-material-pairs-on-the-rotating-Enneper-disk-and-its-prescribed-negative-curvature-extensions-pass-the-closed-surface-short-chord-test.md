# All material pairs on the rotating Enneper disk and its negative-curvature extensions pass the closed-surface short-chord test

The reach bound on a closed surface imposes a cross-time test on any fixed hard labels. If a pair has spatial chord $b<2r$ in one frame, then its intrinsic separation in that frame is at most $2r\arcsin(b/(2r))$. For an exact common material metric this also bounds its chord in every other frame. This is the metric-distortion characterization of reach of Jean-Daniel Boissonnat, André Lieutier and Mathijs Wintraecken, *The reach, metric distortion, geodesic convexity and the variation of tangent spaces*, Journal of Applied and Computational Topology 3 (2019), Theorem 1. It is a necessary test for a proposed closed completion even when the hard patches alone have only their ordinary normal strips.

**Exact phase extrema.** Write the Enneper map as $F(z)=(z-\bar z^3/3,\operatorname{Re}z^2)$, apart from a rigid position. Let the material phase act by $z\mapsto e^{i\tau}z$ and optionally rotate the whole upper piece; a common ambient motion cancels from its chords. For two labels $z,w$ let $s=|z-w|$, $m=(z+w)/2$ and $d=(z-w)/2$. Denote by $b,B$ the true least and greatest chord lengths over all phases. Direct expansion gives
$$
 B^2-b^2=s^4/3,\qquad
 b^2/s^2=1-s^2/6+2|m|^2+|m^2+d^2/3|^2 .
$$
Indeed the only variable term in the squared chord is the real part of $e^{4i\tau}[(z^2-w^2)^2/2-2(z-w)(z^3-w^3)/3]=-e^{4i\tau}(z-w)^4/6$. Away from the diagonal these extrema occur during a complete quarter turn. At $s=0$ the test holds by equality.

For $|z|,|w|\le1$, the displayed expression is bounded below by $(1-s^2/12)^2$, since expanding its final square gives the additional lower bound $2|m|^2(1-|d|^2/3)+|m|^4\ge0$. Thus $b\ge s-s^3/12$. This polynomial is nondecreasing on $[0,2]$ and takes the value $1.056$ at $1.2$, so $b<1$ forces $s<1.2$.

Set $T=s+s^3/12<\pi/2$. The upper Taylor bound $\sin T\le T-T^3/6+T^5/120$ gives $\sin T\le s-s^3/12$: it suffices that $(1+s^2/12)^3-1\ge (s^2/20)(1+s^2/12)^5$, whose left side is at least $s^2/4$ and whose right side is smaller for $s<1.2$. Therefore $\arcsin(s-s^3/12)\ge s+s^3/12$. The function $\arcsin(x)^2-x^2$ is increasing on $[0,1]$. It follows that $\arcsin(b)^2-b^2\ge s^4/3$ and hence $B\le\arcsin b$. The function $2r\arcsin(b/(2r))$ is decreasing in $r$ for $2r>b$. We have proved, on the whole disk $|z|\le1$,
$$
 b<2r,\quad 0<r\le\tfrac12
 \quad\Longrightarrow\quad B\le 2r\arcsin(b/(2r)).
$$
Using the shortest chord and longest chord gives the test for every actual phase pair.

**Complete transfer to the altered disks at the current hard window.** Here $q_{\rm cover}=.8662$, the new outer material rim is $.866166$, and $r=.4997$. Suppose one of the actual upper disks has a chord shorter than $2r$. Its position on every material label, after the same phase and pose as its Enneper comparison, differs by at most $2\,10^{-8}$. The corresponding original chord is therefore below 1 and its original minimum $b$ is below 1. Its material separation satisfies $s<1.2$. The material straight line between the labels has exact Enneper length
$$
 L_0=\int_{-1/2}^{1/2}s(1+|m+t(z-w)|^2)\,dt
    =s(1+|m|^2+s^2/12).
$$
For $s\le .85$ this is at most $.85(1+.8662^2)<1.49$. For $.85\le s<1.2$ use $1>b^2\ge s^2(1-s^2/6+2|m|^2)$ to obtain $L_0\le s/2+1/(2s)+s^3/6<.6+1/1.7+.288<1.48$. In each known hard disk the actual length of this path is below $1.50<\pi r$. This uses the exact original metric for the four smooth fixed-density sectors, $|\sigma-\sigma_0|<9\,10^{-11}$ for the new prescribed-density family, or the relative Gram bound $.361400$ ppm for the literal finite Cartesian face.

The actual complete disk in every case is compact with strictly convex intrinsic boundary. Its intrinsic distance $\ell$ is realized by a unit-speed geodesic in the disk and $\ell\le1.50$. Its spatial acceleration has magnitude at most $2<1/r$. Project the chord along the tangent at half arclength: the integrand is bounded below by $\cos(|s-\ell/2|/r)$ throughout the path. Thus the observed spatial chord has length at least $2r\sin(\ell/(2r))$. Since $\ell<\pi r$, we conclude $\ell\le 2r\arcsin(b_{\rm obs}/(2r))$. For the two smooth exact families the same intrinsic distance bounds every other phase, including a different choice of the allowed smooth traces on that very same fixed metric. For the finite Cartesian representatives, distances between two metrics which each have relative spectral error at most $\epsilon$ about their common reference differ by a factor at most $\sqrt{(1+\epsilon)/(1-\epsilon)}$. This yields the corresponding finite-tolerance necessary test. No uniform additive position penalty was charged at the diagonal.

These are tests on two upper hard labels. Pairs with one fixed lower label, full intrinsic registration of the free annulus, and existence of the closed surface remain separate. The proof uses the actual inner geometry and applies with the [new finite-checked thin lower window](R940-the-certified-thin-eccentric-lid-preserves-the-four-C2-saddle-disks-and-the-new-fixed-metric-goursat-disk-at-the-actual-shifted-height.md) without requiring another sample grid.
