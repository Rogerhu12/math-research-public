# All ordered normal balls of the actual signed negative-curvature annulus

Consider the true periodic immersion on $|s|\le 1/64$ obtained from the [corrected rim and signed characteristic bounds](R940-weighted-angular-derivatives-and-signed-characteristic-cones-continue-the-new-negative-curvature-gamma20-band-toward-the-soft-cap.md). Write $r=1.01$. Its two dimensionless principal curvatures are $-x,y$, where $0<x,y<0.764$ and $xy=r^2|K|<0.025$ everywhere. This section addresses pairs within this annulus. Other parts of the closed sphere and the attachment transition have their own contacts.

For a positive symmetric operator with extreme eigenvalues $a,b$, its maximum change of vector direction has sine $(b-a)/(b+a)$. For each of the two signed offset maps $C_\pm=X\pm rN$, the sine bound in this band is less than $0.64$. Indeed set $u=\max(x,y)$, $v=\min(x,y)$; the worse sine is $(u+v)/(2-u+v)$. For $u\le\sqrt{.025}$ this is at most $\sqrt{.025}$. Otherwise use $v\le.025/u$. The resulting expression is increasing from $u=\sqrt{.025}$ to $0.764$, where it is below $0.64$.

Use initial circle arclength $l$ and $v(s)=C(s)/C_0$. Connect two points by a straight line in the unwrapped $(s,l)$ coordinates, staying in the slab. Its unit tangent makes angle $\alpha$ with the increasing $s$ direction. For arclength $\ell$, $d\alpha/d\ell=(C'/C)\cos^2\alpha\sin\alpha$, so its geodesic curvature has absolute value at most $2|C'/C|$. Its space curvature is below $0.77$ by the true focal bound and $|C'/C|<0.032$. If the native angular separation modulo $2\pi$ is at most $64(2\pi/8192)$, its length is less than $0.18$ using $|\gamma_u|<3.564$, $v<1.001$ and $|\Delta s|\le1/32$. For arbitrary positions $t,t'$ along that path, the two vectors $C_+'(t),C_-'(t')$ make angle at most $2\arcsin(0.64)+0.77(0.18)<\pi/2$. Consequently $|C_+(q)-C_-(p)|^2\ge4r^2$. The identity used here is
$$
 |C_+(q)-C_-(p)|^2-4r^2
 =2\int_{u<t} C_+'(t)\cdot C_-'(u)\,du\,dt.
$$
It follows by differentiating the left side along the path and using $N(t)\cdot C_+'(t)=0$. Reversing the path gives the other ordering. At distinct close feet the inequality is strict. The near proof uses the known shape operator and the warped metric of this actual immersion and requires no prior lower bound on its reach.

For far pairs let $E,T,N$ denote the unit meridional, angular and normal vectors. Along a fixed initial angle $E_s=aN$, $T_s=bN$ and $N_s=-aE-bT$. With $k=.764/1.01$, enclose $a,b$ throughout the actual angular characteristic cone. In each signed radial cell use
$$
 C_\pm(s)\in\gamma\pm rN_0+
 s[(1\mp r[a])E_0\mp r[b]T_0]+\overline B_{(k+\sqrt2\,r k^2)s^2/2}.
$$
Here the signed intervals enclose all averages on the segment from zero. The vector remainder follows by two integrations and $|a|+|b|\le\sqrt2\,k$. The true initial $E_0$ is enclosed using its directed distance from the frozen Fourier meridional vector. Positive and negative center trees use 8192 angular by 16 radial cells and outward dyadic world coordinates of denominator $2^{26}$. If interval separation of bounding boxes proves the center distance at least $2r$, the corresponding pair of nodes is discharged. Close nodes use the preceding path estimate. A remaining atomic box is undecided. Ordinary rolling inequalities follow from both ordered center separations by the triangle inequality. The closure of this annulus alone has boundary, so these sphere conditions are stated for its physical feet.


The initial full pair cover discharged 103,394 path nodes and 4,242,556 integer-distance nodes, leaving 24,816,280 undecided atomic pairs. Native 48381778127/J148581422784, artifact 16323249519 (427 B, SHA-256 dc1ff82f7cb4e24e00951551a3b385dd7885ba9cfe78491d533a7c33d3a4f466). For a stronger path estimate let $h=\operatorname{tr}S$. The maximal two signed offset rotations have sines $r\sqrt{h^2+4|K|}/(2\pm rh)$. For fixed $|K|$ each squared sine has only one interior stationary point in the regular range, a minimum. Use the upper $|K|$ and the two directed trace endpoints on each entire angular cell, separately for each offset. The two angular maxima over a path neighborhood plus $0.77$ times the largest material-line length bound the angle between the two offset tangents at any two feet of that path. The initial distance and 63-cell tests are retained.

## Complete actual normal-ball certificate

Native 48382781256/J148585033499, artifact 16324441590 SHA-256 d2199cd652e3b6c67c3cd381870a499e5dd1cedb423111a11ae99a6cbc0f7b1e, completed the full ordered-pair test at source 3b6ef9e4. The directed angular ranges cover 279 to 519 cells, according to the region on the real rim. Among 2,955 visited node pairs, 412 were concluded by the path derivative inner product and 1,066 by outward dyadic coordinate separation. There were **zero unresolved pairs**. The integer test is strict on these boxes since $40804\,(2^{26})^2/10000$ is nonintegral. For distinct near feet, nonzero tangent speed and the strict acute-angle bound also give strict separation. Thus for every two distinct material points $p,q$ in the entire true periodic annulus $-1/64\le s\le1/64$,
$$
 |(X(p)+rN(p))-(X(q)-rN(q))|>2r,\qquad r=1.01 .
$$
Reversing the order controls the other sign. In particular, coincident world positions at distinct material points are impossible. Every normal segment $X(p)+hN(p)$ with $|h|<r$ has $p$ as its unique nearest foot in this annulus. Indeed each ordinary rolling inequality gives
$$
 |X(q)-X(p)-hN(p)|^2
 \ \ge\ h^2+(1-|h|/r)|X(q)-X(p)|^2 .
$$
This proves global injectivity of the straight normal tube on the specified annulus. The open-annulus edges carry additional ambient normal-cone directions if one studies the reach of the annulus as a closed subset. Agreement with the rest of the closed cap and transition still requires cross-foot estimates on the particular installed world.
