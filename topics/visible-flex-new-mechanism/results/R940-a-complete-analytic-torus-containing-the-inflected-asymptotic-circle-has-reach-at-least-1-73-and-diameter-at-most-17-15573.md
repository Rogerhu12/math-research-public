# A complete analytic torus with reach at least 1.73 and diameter at most 17.15573

**Proved.** Let $c=\cos 2t$, $s=\sin 2t$, $e_r=(\cos t,\sin t,0)$, and set
$$ b=4/5,\quad d=3/20,\quad h=9/50,\quad \rho=44/25,\qquad
\Gamma(t)=[5+c+d(1+c)^2]e_r+b s[1+h(1+c)]e_z. $$
Let $N$ be the normalized analytic vector $(\Gamma'\times\Gamma'')/\cos t$, extended through the two zeros of $\cos t$. Define $\Lambda=\Gamma+\rho N$. The surface $S_0=\partial(\Lambda+\overline B_\rho)$ is an analytic embedded torus. Its reach is at least $1.73$; its diameter is at most $17.15573$. Thus its reach exceeds one tenth of its diameter by at least $.014427$. The construction specifies a physical initial metric on a whole closed surface.

## Directed curvature and chords of the axis

The analytic extension used in the executable proof has no divisions by $\cos t$. With $x=1+c,\ p=1+2dx,\ r=4+x+dx^2$, write $A=24d-5-17dx$, $Z_1=2b[(1+h)c+h(2c^2-1)]$ and $Z_2=-4b(1+h+4hc)$. The components of the unnormalized vector in the cylindrical frame are
$$2\sin t(r Z_2+4Z_1p),\quad 2\cos t[Z_1 A+2(1-c)p Z_2],\quad 2\cos t[8(1-c)p^2-r A].$$
These follow by differentiating the stated spine. Its normalization and the first two derivatives of the resulting $\Lambda$ were evaluated by 110-bit interval second-order arithmetic. On 8,316 accepted boxes covering the whole parameter circle, all normalizations exist, $1<|\Lambda'|^2<144$ and $|\Lambda'\times\Lambda''|^2/(|\Lambda'|^2)^3<4/49$. The remaining box count is zero.

For distinct points of a $C^2$ regular curve let $D=Q-P$, $a=D\cdot T_P$, $b_\perp=|D-aT_P|$, $n=(D-aT_P)/b_\perp$. Federer’s normal-ball quotient is $F=|D|^2/(2b_\perp)$, interpreted as infinite at nonzero tangential chords. For a smooth embedded curve its normal-ball reach is the infimum of these quotients. This also follows from the uniqueness of nearest points to the curve up to the first contact of a normal ball. Along the source arclength,
$$\partial_P F=(a/b_\perp)(-1+F n\cdot T'_P).$$
A value strictly below the minimum curvature radius cannot arise by convergence to the diagonal, by the uniform second-order Taylor expansion. An off-diagonal minimum below that radius must have $a=0$. There $F=|D|/2$, and stationarity at $Q$ makes $D$ perpendicular to $T_Q$ as well. Thus exclusion of doubly perpendicular chords shorter than $6.98$, together with the strict curvature inequality, gives axis reach at least $3.49$. The chord checks below also establish embedding without presupposing it.

Partition one turn into 4096 cells. At their midpoints the position and tangent are rounded to integers on scale $10^5$ after each component is enclosed within one unit of its integer representative. Over a whole cell their Euclidean errors are at most 923 and 265 integer units respectively, using the interval speed and curvature bounds. For cell-index separation at most $4096/8$, the two points are joined by an arc of length at most $24\pi(1/8+1/4096)<7\pi/2$. Along every such arc of positive length $L$, $D\cdot T_{\rm start}\ge \sin(2L/7)/(2/7)>0$, by integrating the tangent bound. Others either have length at least $6.98$, or fail a perpendicularity equation by a strictly positive directed margin. A zero self-crossing chord would fail each exclusion and is thereby ruled out.

Of all 16,777,216 ordered cell pairs, 4,198,400 use the short-arc argument, 9,622,670 have sufficient chord length, and the remaining 2,956,146 fail source perpendicularity. No unclassified pairs remain. The maximal integer distance between position representatives, with both cell errors added and rounded upwards, yields $\operatorname{diam}\Lambda\le13.63573$.

## The closed surface and its distinguished material circle

Because $\rho<\operatorname{reach}\Lambda$, the normal circle bundle maps regularly and injectively onto $S_0$. It is a torus; a periodic frame is given by $N$ and its orthogonal around the unit axis tangent. Any point at distance less than $\min(\rho,3.49-\rho)$ from $S_0$ has a unique centerline foot and positive radial distance less than $3.49$. The unique distance minimizer on $S_0$ is the point on that same ray at radius $\rho$. Indeed, equality in the distance-to-axis Lipschitz bound forces collinearity and the same unique axis foot. This proves the stated surface reach; the diameter follows by adding $2\rho$ to the axis diameter.

Along $\Gamma$ put $T=\partial_s\Gamma$ in genuine arclength, $e=N\times T$, and $N_s=-\tau e$. The actual tube parametrization is
$$Y=\Lambda-\rho\cos u\,N+\rho\sin u\,E,\qquad E=(e+\rho\tau T)/\sqrt{1+\rho^2\tau^2}.$$
It satisfies $Y(s,0)=\Gamma(s)$. With $II=N\cdot d^2Y$, the shape entries in the orthonormal frame $(T,e)$ along this material circle are $0,\tau,1/\rho-\rho\tau^2$. This distinguishes the true circular tube about $\Lambda$ from the separate normal-section surface about $\Gamma$.

There is a geometric test for shape change from this initial surface. Every point of $S_0$ has an absolute principal curvature $1/\rho$. If a later surface retains the same circle and tangent plane but at a point changes the last displayed entry from $l_0$ to $l_0+a$, the characteristic polynomial there is $z^2-(l_0+a)z-\tau^2$. Provided $a\ne0,-2l_0$, neither $z=1/\rho$ nor $z=-1/\rho$ is a root. Consequently that later image cannot be rigidly congruent to $S_0$; compactness then gives positive unmarked separation. This test requires the changed curvature on the actual later surface. It gives no prescribed material-amplitude bound.

Native 47950580513, job 147087299887, artifact 16118464593 (474 bytes), SHA-256 f29e87c4a94ea14e1da8e2ef2896bfa762b202cb021cd953a5ad260fc0edb9da. [Directed axis checker](../scripts/r940_certify_the_entire_positive_radius_tube_about_the_new_inflected_axis_by_exact_double_critical_chord_exclusion.py)
