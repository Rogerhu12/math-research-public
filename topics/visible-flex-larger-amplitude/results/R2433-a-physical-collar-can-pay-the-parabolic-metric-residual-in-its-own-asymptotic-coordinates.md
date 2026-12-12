# R2433. A physical collar can pay the parabolic metric residual in its own asymptotic coordinates

Let $\Gamma$ be a smooth material circle in the interior of a regular disk, with collar coordinates $(s,n)$, $\Gamma=\{n=0\}$, and $s$ periodic. Let $F$ be the current smooth immersion and $G$ a smooth positive target metric. There is a compactly supported physical position correction which attains all three entries of $G$ on the entire circle. On any closed subarc where the newly registered curve has nonzero normal curvature, two further jets can also make **the same corrected surface** parabolic on the arc, prescribe its transverse Gaussian curvature derivative, and give its own asymptotic waves a remaining target tensor of order $O(|n|)$ in *every* asymptotic component. These are local material and metric statements; estimates for the full disk and for preserving curvature depend on the size of the resulting correction.

**Register the real circle.** Denote $C(s)=F(s,0)$, $v=|C'|$, $v_0=\sqrt{G_{ss}(s,0)}$, and $\alpha=\int v_0/\int v$. The orientation-preserving lift $\phi$ defined by $\int_0^{\phi(s)}\alpha v=\int_0^s v_0$ descends to the circle. With a fixed centre $c$ put $\gamma=c+\alpha(C\circ\phi-c)$. Its material speed is exactly $v_0$. Let $\tau=\gamma'/v_0$, and choose a smooth unit vector $e(s)\perp\tau$. The normalized perpendicular projection of the old $F_n(s,0)$ works whenever it is nonzero; alternatively use the intrinsically transverse old vector at the same point $\phi(s)$, since then the new tangent is parallel to $F_s(\phi(s),0)$. Set
$$
 Z={G_{sn}\over v_0}\tau+
       \sqrt{G_{nn}-{G_{sn}^2\over G_{ss}}}\,e .
$$
Prescribing $Y(s,0)=\gamma$ and $Y_n(s,0)=Z$ realizes the entire target first form at the circle. The two vectors are independent.

**Put the new parabolic curve at the same place.** Take $N$ along $\gamma'\times Z$ and set $E=N\cdot\gamma''$, $M=N\cdot Z'$. On an arc with $|E|\ge e_0>0$ let $r=-M/E$ and $a=2\gamma'\cdot Z'-\partial_n G_{ss}$. In the basis $(\partial_s,\partial_n)$ choose $U=Y_{nn}$ by the three scalar equations
$$
 \gamma'\cdot U=\partial_n G_{sn}-Z'\cdot Z-ar,\quad
 Z\cdot U=\tfrac12(\partial_n G_{nn}+ar^2),\quad N\cdot U=M^2/E .
$$
These determine $U$ uniquely. With $H=Y^*e_{\mathrm{Eucl}}-G$ the identities along $n=0$ are
$$
 H=0,\qquad \partial_n H=a(ds-r\,dn)^2,\qquad
 \mathrm{II}_Y=E(ds-r\,dn)^2 .
$$
In particular the new surface has $K_Y=0$ and transverse null direction $\nu=r\partial_s+\partial_n$; the first derivative of the residual annihilates its own null direction.

**Prescribe a simple crossing.** Only the value of $N\cdot Y_{nnn}$ is needed. In $\partial_n K_Y=\partial_n[\det(\mathrm{II}_Y)/\det(G)]$ at $n=0$, its coefficient is $E/\det(G)$. Every other term is already known: $Y_{ssn}=Z''$, $Y_{snn}=U'$, and $N_n$ follows from $\mathrm{II}_Y$ and the first jet. Thus one smooth scalar choice gives any prescribed smooth nonzero $\partial_n K_Y$ on the arc. Here the denominator derivative drops out because the numerator vanishes there.

On the resulting negative-curvature side, use the two entering characteristic labels of R2429 for the **new** $Y$. Its two asymptotic coordinate vectors are $O(|n|^{-1/2})$ in the smooth material chart and have the form $c_i(s,n)|n|^{-1/2}\nu+O(1)$ with bounded $c_i$, extending $\nu$ constantly in $n$ at fixed $s$. Taylor expansion gives $H=n a(ds-r\,dn)^2+O(n^2)$ in the regular chart. Its first term costs only $O(|n|)$ on those coordinate vectors because $ds-r\,dn$ annihilates $\nu$. The second also costs $O(|n|)$ by their length bound. In particular any nonnegative diagonal loads requested from this residual have physical roots $O(\sqrt{|n|})$, consistent with the necessary R2429 rate. Their signs and the other finite-wave requirements must be checked for the physical candidate.

**Realization and family dependence.** Extend the three prescribed jets by adding to $F$ a cutoff times the ordinary Taylor polynomial
$$
 (\gamma-F|_\Gamma)+n(Z-F_n|_\Gamma)
 +\tfrac{n^2}{2}(U-F_{nn}|_\Gamma)
 +\tfrac{n^3}{6}(V-F_{nnn}|_\Gamma),
$$
with $N\cdot V$ as above and any smooth tangential components. Take the cutoff equal to one near the arc and zero outside its collar. The first metric correction can cover the whole circle, while smooth cutoffs restrict the second and third jet conditions to closed subarcs with positive noncharacteristic margin. At the arc the new map is immersed, hence also on a sufficiently thin inner neighborhood; regularity and bounds in the outer transition require a separate check. Smooth time-dependent data with uniform margins give the same construction over a compact time interval. If the original position already realizes $G$ and has the prescribed simple parabolic arc, choosing its original normal side and curvature derivative gives zero correction there.
