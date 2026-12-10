# R1592. A common rigid registration of an entire thick material waist and its two collars

Consider the **same fixed metric throughout a motion**, starting at one of the six [R1585](R1585-bounded-unit-waist-response-of-two-regular-bending-modes.md) or six [R1589](R1589-the-four-dimensional-second-bending-and-its-vertical-obstruction.md) surfaces. Normalize its circular geodesic waist to radius 1. No smoothness in time is needed for the following test. Suppose the material reflection in the waist is realized by an actual plane mirror at the other snapshot as well, and the latter is an embedded $C^2$ isometric realization with reach at least $D_0/10$. **No collection of marked points in the entire closed strip**
$$
 |s|\le .19\quad\text{on R1585},\qquad |s|\le .24\quad\text{on R1589}
$$
can witness the required displacement. Here $s$ is signed meridional distance to the waist. With the additional symmetry that the material half-turn acts on the waist as central inversion, the excluded strips grow to $|s|\le .28$ and $|s|\le .32$, respectively. With the two vertical material mirrors realized, they include $|s|\le .28$ and $|s|\le .35$, respectively.

The first statement does **not** require vertical mirrors, an antipodal pairing, an angular bandwidth or a curvature derivative bound. The last two estimates compare even two different noncircular realizations satisfying the same respective tube and waist conditions. An arbitrary constant change of material phase is allowed in the first two comparisons. In the last one the material axes must correspond (quarter turns are allowed). The numerical thresholds here use the **original** lower bounds for $D_0$; if starting at a different embedding one must justify those bounds afresh. The estimates find an upper bound using one rigid motion for the entire strip. They do not bound a global minimax error from above by a restricted error, or exclude witnesses involving points outside the strip.

## The waist data available for free

Set $L=\pi/2$ and let $\tau$ be a common lower bound for the reach being used. For the comparison with the circle only the target needs the reach bound. In waist arclength $q$ the embedded plane curve has speed one and period $2\pi$. Meridians start orthogonally to the waist plane by the material reflection. In particular the mixed second fundamental coefficient there is zero. These facts use an actual ambient mirror, not just the intrinsic involution.

Write $K_*$ for the intrinsic Gaussian curvature of the waist. Assume it is constant and nonzero. By the Gauss equation the angular normal curvature never vanishes. The curve, being a plane geodesic, has precisely its absolute value as curvature. By simplicity the tangent turns once after choosing the orientation; its lift has derivative
$$
 k\le\kappa(q)\le C,\qquad C=1/\tau,\qquad 0< k\le |K_*|\tau .
$$
Indeed the other principal curvature is bounded in absolute value by $C$ from the normal tube. Thus $k\le 1\le C$ is necessary. Equivalently write $\gamma'(q)=i e^{i\phi(q)}$ with $\phi'=\kappa$ in an oriented copy of the plane. Plane orientations may be chosen independently, since full Euclidean registrations are allowed.

## From a circle, with no other symmetry

Put $T=\gamma'$ and use complex Fourier coefficients with the average integral. Closure gives $T_0=0$. Positivity of $\kappa-k$ gives an $L^1$ estimate, with normalized measure,
$$
 \|T'-ikT\|_1=1-k,\qquad |T_n|\le (1-k)/|n-k| .
$$
For $0<k<1$, put
$$
 S(k)=\sum_{n\ne0,1}\frac1{|n(n-k)|},\qquad
 Z(k)=\sum_{n\ne0,1}\frac1{(n-k)^2}.
$$
After putting the material centroid of the target curve at the origin, rotate the initial unit circle so its derivative's coefficient 1 has the phase of $T_1$. This registration, independent of the mark, gives
$$
 \sup_q|\gamma(q)-Re^{iq}|
 \le (1-k)S(k)+1-\sqrt{\max(0,1-(1-k)^2 Z(k))}=:B_0(k).
$$
Indeed the nonprincipal position coefficients are absolutely summable with sum bounded by the first term. The last two terms bound $1-|T_1|$ by Parseval. If the first coefficient vanishes the choice of phase is immaterial.

For the positive part of $S$ use $1/[n(n-k)]\le1/[n(n-1)]$ for $n\ge2$; for the negative part use $1/[n(n+k)]\le1/[kn(n+1)]$ for $n\ge1$. Telescoping gives $S\le1+1/k$, and $Z\le\pi^2/3$. Thus $B_0<.519$ for $k=.80$ and $B_0<.552$ for $k=.79$. The latter follows for instance from $.21(1+1/.79)<.476$ and $1-.21^2\pi^2/3>.924^2$.

## Between different shapes without matching vertical mirror planes

Assume $\gamma_i(q+\pi)=-\gamma_i(q)$ after centering both curves, $i=1,2$. This hypothesis is only about the labeled waist. It follows that $\phi_i(q+\pi)=\phi_i(q)+\pi$. The difference $\phi_2-\phi_1$ is periodic with period $\pi$. Its oscillation is at most $\pi(1-k)$, since any increment on a subinterval of the period is bounded above by the integral of $\phi_2'-k$ over that period. Rotate the first waist so the new difference has range $[-2d,2d]$, $d\le \pi(1-k)/4$. Set
$$
 m=(\phi_1+\phi_2)/2,\qquad v=(\phi_2-\phi_1)/2 .
$$
In particular $m'\ge k+|v'|$. On *any* half-period $I$ the variation of $v$ is at least $4d$. The difference of the curves is odd under the half-turn, and the difference of their derivatives is $-2e^{im}\sin v$. Projection in an arbitrary direction $\alpha$ and integration over $I=[q,q+\pi]$ therefore give
$$
 |\langle\gamma_2(q)-\gamma_1(q),e^{i\alpha}\rangle|
 \le\frac{\sin d}{k}\left(2-\int_I|\cos(m-\alpha)|\,|v'|\,dq\right).
$$
Here the integral with $m'\,dq$ equals 2 because $m$ increases through exactly $\pi$. In the $m$ variable the remaining measure has density between 0 and 1 and mass at least $4d$. A density of mass $4d$ minimizes its cosine cost by filling the lowest values first: exchange mass outside the lowest sublevel with the missing mass inside. The integral is thus at least $2(1-\cos(2d))$, also if the optimal interval crosses the cut. This proves
$$
 B_{\rm half}\le\max_{0\le d\le\pi(1-k)/4} \frac{2}{k}\sin d\cos(2d).
$$
Even the simpler upper bound $\pi(1-k)/(2k)$ is below $.393$ at $k=.80$ and $.418$ at $k=.79$. The same rigid map was used at every $q$.

## The whole first quadrant under both material mirrors

Here align the mirror axes and select the positive material quadrant. The tangent can be written $(-\sin\phi,\cos\phi)$ with $\phi(0)=0$, $\phi(L)=L$. In particular
$$
 l(q)=\max(kq,L-C(L-q))\le\phi(q)\le U(q)=\min(Cq,L-k(L-q)).
$$
Let $f(q)=\sin U(q)-\sin l(q)\ge0$. The two coordinates are respectively $\int_q^L\sin\phi$ and $\int_0^q\cos\phi$. For *two* shapes with the stated curvature constraints, the sum of absolute coordinate differences is at most
$$
 \int_q^L f(t)\,dt + \int_{L-q}^L f(t)\,dt.
$$
The second integral uses $l(L-t)=L-U(t)$. For $t\le L/2$, $f(t)\ge f(L-t)$: the angular interval has the same length at both arguments, and its earlier midpoint is smaller. Thus the displayed sum is at most $\int_0^L f$ for every mark. This is a whole-quadrant estimate, not an assumption that the extremal error is axial. By reflection it holds on the entire waist.

Writing $\beta=CL(1-k)/(C-k)$, the integral equals
$$
 \int_0^L(\sin U-\cos U)\,dt
 = (1/k-1/C)(\cos\beta+\sin\beta-1)=:B_{\rm mir}.
$$
In the constant case $k=C=1$ take zero. This is sharp at the curve level: use $U,l$ and complete by both plane reflections; the axial separation equals the bound. For strict $k<1<C$ smooth the piecewise constant curvature by a nonnegative even circular mollifier after even reflection at both ends. This preserves its average, the bounds and the limit of the axial separation. Sharpness for curves does not assert isometric filling of their polar disks.

Use $C=1/.32,k=.80$ and $C=1/.36,k=.79$, respectively. The weaker estimate with $\cos\beta+\sin\beta\le\sqrt2$ already gives $B_{\rm mir}<.386$ and $<.376$.

## From one common rigid motion to a positive area exclusion

Select the remaining sign of the mirror normal so the meridian directions toward the positive half agree at the waist. In each snapshot this is one constant vector at all labels by orthogonality and connectedness. Each meridian is a unit geodesic, so its ambient acceleration has norm at most $1/\tau$. A double integration bounds the discrepancy on the full strip by
$$
 B+s^2/\tau .
$$
This also applies to the original round-waist surface, whose reach is already proved. With $B=B_0,B_{\rm half},B_{\rm mir}$ in order, the three widths above give strict bounds below $.64$ on R1585 and $.72$ on R1589. Hence even the simultaneous registration of *all* points of those strips is too cheap. This test is for exact isometries, with no inference from a merely small $C^0$ metric error to a bound on Gaussian curvature.

## Physical constants on the twelve original boxes

Use the coordinates and the **entire** certified control boxes of the two cited articles. In particular $r(0)=1$, $r=1/g$, $z'=L_* /g^2$ in their variable $t$, $g''+Qg=0$, $g(0)=1,\ g'(0)=0$, where $L_*$ denotes their axial scale. Then $|K_*|=|Q(0)|/L_*^2$. The diameter is needed from **below**. Introduce the companion $y''+Qy=0,\ y(0)=0,\ y'(0)=1$. The Wronskian yields the exact identity $z=L_*y/g$. Each test point contributes the actual antipodal chord
$$
 d(t)=2\sqrt{1+L_*^2 y(t)^2}/g(t).
$$
After the last knot $t=1$ use $w=e^{-B(t-1)}$. For $f=g,y$, write
$$
 P_f(w)=(f(1)+f'(1)/B+(f(1)-f'(1)/B)w^2)/2 .
$$
The same chord becomes $2\sqrt{w^2+L_*^2 P_y(w)^2}/P_g(w)$, including $w=0$ by continuity. Thus no maximum-location estimate or quadrature is needed.

Here are strict lower bounds in units of $10^{-4}$. The index denotes cell $i$ and local coordinate $(2j+1)/6$ when it equals $3i+j$ with $0\le j<3,\ i<N$; $3N+j$ for $0\le j<96$ denotes the last chart at $w=(2j+1)/192$, and $3N+96$ is the pole.

|family|word|N|index|$10^4 D_0$ lower|$10^4 \lvert K_*\rvert$ lower|
|---|---|---|---|---|---|
|1585|0|8|58|33547|25160|
|1585|1|10|66|32559|27607|
|1585|2|12|71|32669|26842|
|1585|3|14|78|32803|28511|
|1585|4|14|78|32204|28185|
|1585|5|16|83|32874|28820|
|1589|0|16|144|44037|21731|
|1589|1|14|138|36930|21426|
|1589|2|16|144|44452|20344|
|1589|3|20|156|47886|19466|
|1589|4|18|150|44006|19362|
|1589|5|18|150|36506|23015|

The [companion computation](../scripts/r1592/companion.py) uses ball arithmetic at 192 bits on the original boxes. For clarity, the majorant used for both columns in local coordinate $x$ is $2^j|c_j|<10^8$. The degree-three polynomial has coefficients $Q_i$ in $x$. Coefficients through 100 are checked directly; the recurrence for $c_{j+2}$ divides the negative convolution by $N^2(j+1)(j+2)$. The test $4\sum 2^i|Q_i|<N^2\cdot100\cdot101$ propagates the bound. On $[0,1]$ discard the tail after 100 with value error at most $10^8/2^{100}$ and local derivative error at most 102 times this. At each joint multiply the local derivative by $N$ before using it as a $t$ derivative. The existence and regularity of the physical roots come from the earlier articles; the new estimate is on actual chords throughout those boxes.

In particular the first six have $D_0>3.2,\ |K_*|>2.5$; the next six have $D_0>3.60,\ |K_*|>1.92$. Use $\tau=D_0/10$ in $k\le|K_*|\tau$ first, separately in each row. The product of the last two integers in every R1589 row exceeds $790000000$, so $k=.79$ works simultaneously, before weakening the reach bound elsewhere to $.36$. The first six can take $k=.80$ and $.32$. The [numerical note](../notes/2026-12-10-r1592-whole-waist-and-free-receivers.md) separates the directed diameter inputs from searches which actually **change** the meridian and to which these constants must not be transferred.
