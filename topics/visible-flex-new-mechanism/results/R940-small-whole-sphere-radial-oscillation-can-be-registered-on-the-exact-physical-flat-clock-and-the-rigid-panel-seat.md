# Registering an approximate radial metric on the true physical moving seat

Use the physical equatorial flat cylinder of circumference $P_0$ and half-height $H_{\rm phys}$, and its strictly narrower seat containing the complete moving panel. Write $\sigma=2\pi/P_0$, $H=\sigma H_{\rm phys}$, and $w=x+it=\sigma(s+iy)$ in its complex flat coordinate. Take the complete normalized Green chart of the [full-sphere test](R940-one-weighted-Green-test-on-the-whole-reflected-sphere-controls-its-uniform-rotational-metric-without-prescribing-the-two-interior-traces.md), with its increasing angular phase. Write $g=P^2g_{\rm round}$ in that chart. Assume true bounds $0<m\le P\le M$, $\sup u\le U$ on the upper physical cylindrical strip, and let $\Delta=\sup_{\rm latitudes}\operatorname{osc}P$. An upper bound on $U$ can for example be supplied by a true bound on the Green trace at the outer end of the cylinder.

The holomorphic lift of the Green chart on the strip is $\Theta+iu=w+b(w)$, where $b$ is periodic. The flux period is $2\pi$. By reflection $b$ is real on the equator; normalize the prescribed material phase by $b(0)=0$. There $1+b'=u_t=1/(\sigma P)>0$ and the mean of $u_t$ is one. Hence $\|b'\|_{t=0}\le\epsilon_0=\Delta/(\sigma m^2)$. Throughout the upper strip, $|1+b'|=\cosh(u)/(\sigma P)$, so $M_1=1+\cosh(U)/(\sigma m)$ bounds $|b'|$. The three-lines inequality on the periodic strip yields, on $|t|\le a<H$,
$$
\|b'\|_\infty\le\eta=\epsilon_0^{\,1-a/H}M_1^{a/H},
\qquad \|b\|_\infty\le(\pi+a)\eta.
$$
One can apply the maximum principle directly to the subharmonic $\log|b'|$ with its affine majorant, taking the zero case separately. The bound for $b$ follows by a vertical path and a horizontal path of length at most $\pi$. It does not require derivatives of an approximate shape at the interface.

Choose thresholds $0<h_1<h_2<h_3<h_4<a<H$, with the entire physical moving indentation and its rigid registration collar inside $|t|<h_1$. Take a smooth even cutoff $\chi$ vanishing on $|t|\le h_1$, equal to one on $|t|\ge h_2$. Inside the actual waist replace the old chart by $\widetilde W=w+\chi(t)b(w)$, using the original chart elsewhere. Set
$$
B=(\pi+a)\eta,\qquad k=\eta+\|\chi'\|_\infty B.
$$
When $B<\min(h_3-h_2,a-h_4)$ and $k<1$, this replacement is orientation-preserving wherever it changes the chart. It is unchanged in a neighborhood of the seam. It is homotopic to the original degree-one sphere map, hence is a global diffeomorphism under the stated smooth physical regularity. On the entire inner band its material height and angular arclength are exactly $t$ and $x$. This includes the circular seat and the two physical macro markers at their actual phases.

Define $p_{\rm flat}(v)=\sigma^{-1}\cosh v$, with $v$ the Mercator height in the *new* material sphere. Define a radial target factor $p_*(v)$ equal to $p_{\rm flat}$ for $|v|\le h_3$, equal to the mean $\bar P(v)$ over the original Green-chart latitude for $|v|\ge h_4$, and a smooth convex interpolation on the intermediate interval. Use $g_*=p_*^2g_{\rm round}$. This metric is exactly the required flat material metric throughout the full seat. The complete relative eigenvalue error of the static embedding in this registration is at most
$$
\max\left\{(1-k)^{-2}-1,\quad
\left(\frac{1+\eta}{1-\eta}\right)^2-1,\quad
2\Delta/m+(\Delta/m)^2\right\}.
$$
On the changed chart strip one has $|v|\le h_2+B<h_3$ and the comparison reduces to the two derivative singular values of $\widetilde W$ against the flat physical metric. In the unchanged chart, any point at $|v|\le h_4$ is physically within $|t|<a$. Indeed the upper material curve $t=a$ has $u\ge a-B>h_4$ and the harmonic minimum principle on its polar side gives the same lower bound there; reflect for the other hemisphere. Thus throughout these complete latitudes $P=p_{\rm flat}(v)/|1+b'|$ and every interpolated target is within the same range around $p_{\rm flat}$. Farther away the pure longitude mean gives the final term. No polar-coordinate singular inverse is used at a pole.

For one fixed approximate static candidate, composing it with the rotations of this radial $g_*$ preserves the same error bound for every material time. On the true circular weak arc the panel and its isometric rigidly moving collar use the unchanged material formula; its exact intrinsic panel metric replaces that disk of the target. Actual tube, diameter, material displacement and unmarked noncongruence must still be provided for that very assembled physical family under the panel theorem. These conclusions make a sufficiently small true whole-sphere test useful even with nonzero *artificial inner-cut* trace energies. They do not provide such a test value, prove that the infimum vanishes, or provide refinement to machine accuracy for one frozen target. The estimate can be very conservative when the seat nearly fills the available flat band.
