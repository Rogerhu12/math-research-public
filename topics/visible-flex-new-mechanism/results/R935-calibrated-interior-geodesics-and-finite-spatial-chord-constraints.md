# R935. Prescribed interior meridians and oblique geodesics as finite spatial constraints

Use the fixed broad-shoulder material `5c34bc481cb0e49d647619d1a2c44b82974a53a7c1f94f913509ceef1daa0f04` on the complete upper annulus. Write $ds=m(y)dy$ and use its original material longitude $p$ in radians. On a band $I=[a,b]$ in that annulus the metric is $ds^2+D(s)^2dp^2$. Extend $s$ by its two constant endpoint values onto the two components outside the annulus. This gives a globally 1-Lipschitz scalar for intrinsic length. Every radial segment with constant longitude consequently realizes its full-shell intrinsic endpoint distance.

Fix $a<s_0<s_1<b$, a real $j$ with $|j|<\min_I D$, and define
$$
 c(s)=\sqrt{1-j^2/D(s)^2},\qquad
 \alpha=\int_{s_0}^{s_1}\frac{j}{D(s)^2c(s)}\,ds,\qquad
 L=\int_{s_0}^{s_1}\frac{ds}{c(s)} .
$$
The increasing radial path with this angular rate joins $(s_0,p)$ and $(s_1,p+\alpha)$ and has length $L$. Assume $|\alpha|\le\pi$. For any other path inside the band the lifted angular increment is $\alpha+2\pi n$. The one-forms $c(s)ds\pm j\,dp$ have pointwise dual norm one. Integrating the form whose angular term is nonnegative gives length at least
$$
 \int_{s_0}^{s_1}c(s)ds+|j|\,|\alpha+2\pi n|
 \ \ge\ \int_{s_0}^{s_1}c(s)ds+j\alpha=L.
$$
If the path leaves the band, the global radial scalar gives a lower bound
$E=\min(s_0+s_1-2a,2b-s_0-s_1)$.
Hence the original full-shell distance $d$ satisfies $\min(L,E)\le d\le L$. When $E\ge L$ equality follows for every material longitude. No uniqueness of a minimizing geodesic or separate hypothesis on the curvature of this band is required. The construction can use different bands, lengths, signs and values of $j$ while retaining this one material. It includes radial paths across the whole annulus as a separate, exact case with $d=s_1-s_0$.

Suppose a closed embedded candidate has reach at least $r>0$ and all its Gram eigenvalues relative to this one prescribed metric lie in $[1-\eta,1+\eta]$, $0\le\eta<1$. Its physical intrinsic distance $d_X$ is between $\sqrt{1-\eta}\,d$ and $\sqrt{1+\eta}\,d$. For two physical points of chord length $b_X<2r$, the closed-set positive-reach metric-distortion theorem of [Boissonnat, Lieutier and Wintraecken (2019), Section 2, Lemma 3](https://doi.org/10.1007/s41468-019-00029-8), also used in [R919](R919-intrinsic-reach-control-for-a-complete-spatially-corrected-shell.md), gives $d_X\le2r\arcsin(b_X/(2r))$. Combining this with $b_X\le d_X$ gives the two necessary inequalities
$$
 2r\sin\!\left(\frac{\min(\sqrt{1-\eta}\min(L,E),\pi r)}{2r}\right)
 \ \le b_X\le\sqrt{1+\eta}\,L .
$$
For $b_X\ge2r$ the lower inequality is automatic. If $j=0$ use the exact radial distance in both bounds. One may choose $r=.03$ times the known separation of the two held centers, which is $47/20$ for the present shell, independently of changes to the other points or the sampled diameter. The full physical test still uses the true candidate diameter. A failed necessary inequality concerns that particular placement of the two material points at the tested tolerance.

For a finite *postregistered* Cartesian tensor-spline increment $Z$, the modified chord is exactly $v+(B_1-B_0)q$ where $v=X_1-X_0$ and the two $B_i$ act on the same spatial coefficient array. The upper chord bound is a convex ball. Fixing the original unit chord $e=v/|v|$ and imposing $e\cdot[v+(B_1-B_0)q]\ge\ell$ gives a sufficient convex condition for the lower chord bound. At $v=0$ with $\ell>0$ this inner approximation lacks a preferred orientation and the solver must retain the coincident labels explicitly, or supply a spatial direction from an independent reference. It cannot discard a collision and report it as a passed chord.

The implementation samples material interiors at several scales and solves for one complete two-dimensional spatial field shared by all chords. Its sparse cuts solve both constraints together, re-evaluate all sampled nonlinear chord lengths, and reconstruct the actual full shell before checking the Gram, ordered normal balls, curvature, diameter, fixed disks and registered phase displacement on separate grids. The material integrals in the finite sampler are computed twice using Gauss quadrature split at the defining pieces. This yields a numerical accuracy observation. A certified exclusion requires directed enclosures of both integrals and the physical endpoint distance at the same labels. Finite short chords do not furnish the full metric or reach certificate.

For a specified finite endpoint increment $\alpha_0\in[-3,3]$, the same argument works without identifying it with a numerically integrated $\alpha$. For paths staying in the band the lower bound is $\int c(s)ds+|j\alpha_0|$; for the upper bound, append an arc on the ending parallel of length at most $D(s_1)|\alpha_0-\alpha|$. A directed consumer evaluates the three integrands, the escape cost and the endpoint radius using restricted Bernstein controls, rational arithmetic and outward integer square roots. It reports intrinsic distance bounds for the declared continuous interpretation of the stored finite material polynomials. Physical endpoint positions have a separate numerical and enclosure identity.

For two distinct points on one parallel at $s=s_0$ with short angular lift $a_0$, the material arc has length $D(s_0)|a_0|$. In a band $a<s_0<b$ put $d_*=\inf_{[a,b]}D$. Each of the two closed one-forms $\pm d_*\,d\phi$ has dual norm at most one. Every path staying in the band therefore has length at least $d_*|a_0|$ after taking the shortest angular lift. A path leaving the band has length at least $2\min(s_0-a,b-s_0)$ by the same global radial-coordinate argument. These statements cover same-latitude witnesses without requiring that the parallel is itself a geodesic.
