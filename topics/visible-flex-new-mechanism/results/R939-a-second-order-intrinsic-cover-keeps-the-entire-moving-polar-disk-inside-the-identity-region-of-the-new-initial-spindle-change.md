# The upper hard disk remains fixed by the change of initial reference throughout its short time support

The source upper cap at each time has the metric of the spherical disk with $S=1.49$ and cut $\alpha=.723$. The relative order of the 192 angular samples on each of 29 nonpolar material circles, with the pole added separately, is unchanged by the rigid cap motions. Set
$$
d=S\alpha/(2\cdot29)+S\sin(\alpha)\pi/192.
$$
Every point has a grid sample within intrinsic distance $d$. For any interior point select a closest radial ring and the closest angular sample on that ring. On the polar side the actual pole is also a candidate. Since $\alpha<\pi/2$, the minimizing spherical geodesic stays inside the cap. At a rim point a sample on the same rim lies within arclength $d$.

Let $M$ be the maximum of the Euclidean norm $|X|$ on this complete cap. At an interior maximizer the function $|X|^2$ has zero derivative in each tangent direction. On a unit-speed cap geodesic its second derivative has absolute value at most $2(1+BM)$, where $B$ bounds the absolute normal curvature. At a boundary maximizer use the unit-speed rim and its space curvature instead. Thus for at least one sample $X_i$,
$$
M^2\le |X_i|^2+(1+BM)d^2.
$$
The derivation also covers the pole. The two absolute principal curvatures of a spindle cap of shape parameter $h$ are $D/(Sh\cos\eta)$ and $h\cos\eta/(SD)$, where $D^2=1-h^2\sin^2\eta$. For $h\in[.86,1.14]$ and $|\eta|\le.723$ both are less than 2. The geodesic curvature of the intrinsic rim has absolute value $|\cot\alpha|/S<1$. We use $B=4$ for both the geodesic and rim estimates. Rigid motions preserve the bounds.

Take $a_*=1.77905$ and $Q=a_*^2-(1+Ba_*)d^2$. If every $|X_i|^2<Q$, then $M<a_*$. Indeed the function $v^2-Bd^2v$ is strictly increasing on $v\ge a_*$. Also $\min z\ge\min_i z_i-d$. Use the compact increasing switch $\eta(v)=10v^3-15v^4+6v^5$ on $[0,1]$, extended by constant 0 and 1. Multiply the previous early-time activation by
$$
\prod_i\eta((Q-|X_i|^2)/.008)\,\eta((z_i-d-.944)/.01).
$$
The product is one at the original initial value by the earlier complete polar bounds $M<1.771125$ and $\min z>1.374763$. Whenever it is positive the entire polar cap has norm below 1.77905 and physical height above .944. The new ambient radial field is supported at norms above 1.77930 and all new compact focal fields at heights below .94. Both therefore fix a positive-width open neighbourhood of the entire current cap. The lower waist and hard shoulder occupy their fixed original spatial sets during this short initial stage, with the changing lower material angle only indexing the same circles. Their radius is below 1.622406 and their height below .045, while every potentially active new local field is supported above .058. The two hard identifications thus hold throughout the time interval as well as at its endpoints.

The switch is continuous as a map of time into the space of $C^2$ embeddings, and becomes identically inactive by the first positive time anchor. Consequently all eight previously computed positive-time physical samples are exactly the same surfaces as before this early modification. The fixed reference is the actual new initial immersion. This is a hard-geometry and diameter construction. The smooth free-bridge focal bound, full normal tube, and all-time relative material metric still require verification.