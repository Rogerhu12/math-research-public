# The signed polar donor and the larger shoulder satisfy the horizontal support condition for a complete normal tube

The hard pieces of the [signed polar annulus](../notes/2026-12-04-47399551849-two-complete-annuli-on-the-saved-signed-polar-metric-and-the-lower-transverse-curvature-peak.md) satisfy the horizontal support and local curvature hypotheses for a radius $r=.344$ normal tube. They also extend, at every rigid yaw of the upper donor, to a $C^2$ closed sphere of diameter below $3.44$ with centered support greater than $.344$ and the original material quarter discrepancy greater than $1.1534$. These are statements about the analytic donors and a geometric filling. The available near-isometry and curvature checks of the independently constructed numerical annulus still fail.

## The two diagnostic inequalities on the complete annulus

Write $X_h,N_h$ for horizontal projection. The [closed-pole normal-coordinate theorem](R938-two-interior-normal-tests-suffice-with-rim-data-and-one-support-inequality-closes-the-sphere.md) gives reach at least $r$ for a complete regular $C^2$ immersed sphere with two axial poles of respective normals $+e_z,-e_z$ separated vertically by at least $2r$, provided
$$
 |\kappa_i|\le1/r,\qquad N_h\ne0,\qquad X_h\cdot N_h\ge r|N_h|^2
$$
away from the poles, with the curvature bound also at the poles. For $|d|<r$, each offset is regular with normal $N$. Its cylindrical projection has positive local Jacobian because $(X_h+dN_h)\cdot N_h>0$. The projection has one sheet, first near the top pole and then throughout the connected open height cylinder. At fixed height and azimuth its radius increases at speed $1/(e_R\cdot N_h)$, and the available $d$ form an interval because the two extreme heights are $H_++d,H_--d$. This supplies the global injectivity across unequal offsets used here.

For the free bridge in physical coordinates $X=(R(z,\phi)e_R,z)$, let $v=R_z$, $a=R_\phi/R$ at fixed physical height. Its outward unit normal is $(e_R-a e_\phi-v e_z)/\sqrt{1+a^2+v^2}$. Hence the exact horizontal support test is
$$
 R\sqrt{1+a^2+v^2}\ \ge\ r(1+a^2).
$$
It contains no term proportional to the absolute height $z$. With $q=1/R$ a sufficient convex condition on each horizontal section is
$$
 r\sqrt{q^2+q_\phi^2}\le1 .
$$
For a coordinate chart with height fraction $y$, the derivative here is $q_\phi|_z=q_\phi|_y-(z_\phi/z_y)q_y$. At any fixed physical sample the derivative of the exact margin $X_h\cdot N_h-r|N_h|^2$ under an arbitrary physical variation is $\delta X_h\cdot N_h+(X_h-2rN_h)\cdot\delta N_h$. Either condition is useful even when the full centered support $X\cdot N$ of the bridge is negative.

## The true shoulder and the complete nonround polar disk

Retain the two [larger marked shoulders](R938-a-larger-relieved-waist-and-its-complete-negative-shoulder-pay-the-material-amplitude-of-every-thick-completion.md). With their notation $a_0=|e_h|\le1$, the same horizontal support computation at zero offset gives
$$
 a_0 X_h\cdot N_h\ge .37(.983)-1.655(.0121)(.1831)>.359 .
$$
Thus $X_h\cdot N_h-.344|N_h|^2>.015$, also after the waist reflection. Every actual shoulder principal curvature has absolute value below $2.722<1/.344$.

For the upper polar disk allow the closed parameter box
$$
 1.0725\le b\le1.0728,\quad .5146\le q_c\le.5150,\quad
 .7895\le h\le.7899,\quad 1.7107\le H\le1.7111.
$$
It contains the selected signed donor of run 47399551849. Put $S=b/h$, $\alpha=h q_c$ and $d(\eta)=\sqrt{1-h^2\sin^2\eta}$. In latitude and longitude about the horizontal axis the physical disk and its unit normal are
$$
 X=(S E(\eta,h^2), b\cos\eta\sin\psi,H-b+b\cos\eta\cos\psi),
 \qquad N=(h\sin\eta,d\sin\psi,d\cos\psi),
$$
where $E(\eta,h^2)=\int_0^\eta d(s)\,ds$, $|\eta|\le\alpha$ and $|\psi|\le q_c$. The underlying polar radius is at most $\alpha$. The curvature radii along the meridian and parallel are $b d/(h^2\cos\eta)$ and $b\cos\eta/d$. They are both at least $b\cos\alpha>.98$. The only point with $N_h=0$ is the regular top pole. Elsewhere
$$
 \frac{X_h\cdot N_h}{|N_h|^2}
 =\frac{b E(\eta,h^2)\sin\eta+b\cos\eta\,d\sin^2\psi}
        {h^2\sin^2\eta+d^2\sin^2\psi}.
$$
This is a weighted mean of $b E/(h^2\sin\eta)$ and $b\cos\eta/d$. The first is at least $b/h^2$, since $d(s)\ge\cos s$ here. The second exceeds $.98$. The zero-weight limit is taken at $\eta=0$. This proves the claimed pole-side margin on the whole disk. It survives yaw about the vertical axis and reflection across the waist. The transferred inequalities include a narrow open collar by the strict curvature and horizontal margins on the rim.

## A complete geometric filling at every yaw

The [waist inradius calculation](../notes/2026-12-04-47392278846-a-full-star-shaped-sphere-retains-the-true-larger-shoulder-and-the-entire-nonround-disk-at-every-world-azimuth.md) gives horizontal support greater than $.4395$ at every shoulder rim azimuth. The top shoulder rim lies between elevations $.983(.30)$ and $.30$. The complete shoulder has $|X|<1.683$. On the polar disk the horizontal distance is at most $S\alpha=bq_c<.553$ by the meridian length from the pole, and its height is at least $H-b+b\cos(hq_c)\cos q_c>1.49$. For an upper bound on $|X|$, let $s\in[0,1]$ be its normalized polar distance. The unit-vector latitude at the pole satisfies $\cos\eta\cos(h\psi)=\cos(s\alpha)$. Since $h<1$ and $|\psi|<\pi/2$, the physical height is at most $H-b+b\cos(s\alpha)$. Hence
$$
 |X|^2\le (bq_c s)^2+(H-b+b\cos(s\alpha))^2 .
$$
The derivative of this right side divided by $2s$ is $b^2q_c^2-b\alpha^2(H-b+b\cos(s\alpha))\operatorname{sinc}(s\alpha)$, an increasing function. The maximum is bounded by the two endpoint values. Here $1-\cos\alpha>.081$, so $H-b+b\cos\alpha<1.625$ and $|X|<1.718$ everywhere. Both bounds follow also from the alternating quadratic and quartic cosine estimates on $[0,.52]$.

Consequently all pairs of rays from the origin at the opposing rims have separation greater than $\arctan(1.49/.553)-\arctan(.30/.4395)>.61$ radians for every yaw. With $Y=\arcsin(.344/|X|)$, the shoulder rim lies between $.20$ and $.71$, and the polar rim between $.20$ and $.24$. Their largest possible difference is less than $.51$. On an individual rim use the convex gauge for its own hard piece as in the [collar-preserving radial extension](R938-the-larger-marked-shoulder-and-a-true-nonround-polar-disk-admit-a-complete-star-shaped-sphere-with-strict-centered-support-and-diameter-budget.md). The shoulder cylinder contains the $.4395$ ball. The cap support body contains the $b$ ball centered at the origin: its supports are at least $b$, as follows from $E(\eta,h^2)\sin\eta+d\cos\eta\ge1$ and $(H-b)N_z>0$. For the displayed inequality, differentiate on $\eta\ge0$ to obtain $\cos\eta[E-h^2\sin\eta\cos\eta/d]\ge0$ using $E\ge\sin\eta$ and $d\ge h^2\cos\eta$. The full convex extension of the polar profile uses the same fixed meridian and parallel curvature radii and the tangent-plane support construction of that theorem.

Each single-rim gauge therefore gives Lipschitz constant strictly below one for $Y$. The strict cross-rim margin above gives the same property on the union and on sufficiently narrow retained true collars. Extend $Y$ across the remaining spherical annulus by the collar-preserving extension and smoothing from the cited proof. The strict hard radius bounds allow the full graph to stay inside $|X|<1.72$ and the positive field gives $X\cdot N>.344$. Reflection preserves the two original shoulders, including the material quarter discrepancy. On an arbitrary proposed free annulus it remains necessary to verify its own regularity, actual curvature, the horizontal test (or a direct tube proof), and its metric. The first complete signed polar graphs and their deformed successor have separate numerical outcomes.
