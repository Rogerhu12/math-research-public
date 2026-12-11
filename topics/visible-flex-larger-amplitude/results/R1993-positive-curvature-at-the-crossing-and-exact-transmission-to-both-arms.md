# R1993 Positive curvature at the crossing and exact transmission to both arms

## A cap with a fixed metric and a quantitative tube

Fix $0<g<1$, $0<a<\pi/2$, $m>0$, $R=1.0002/(1-g\sin^2 a)$, and define
$$
 f(s)={\rm sign}(s)\sin\!\left(\min\left(a,\frac{(|s|-m)_+}R\right)\right),\qquad U=m+Ra.
$$
Take $0<\lambda,\mu\le1$ with $\lambda\mu=g$. On signed material coordinates x and y put
$$
 F=(X_\lambda(x),X_\mu(y),H-D_\lambda(x)-D_\mu(y)),\qquad
 (X_\lambda',D_\lambda')=(\sqrt{1-\lambda^2 f^2},\lambda f)
$$
with zero integration constants. Every such cap has the same first form
$$
 dx^2+dy^2+2g f(x)f(y)\,dx\,dy,
$$
with positive Gaussian curvature $g f'(x)f'(y)/(1-g^2 f(x)^2 f(y)^2)^2$ in the open products of active arcs. The central flat and coordinate strips have the original Cartesian material registration. This changes the intrinsic geometry at the intersection of the extensions of the two bends, where R1977 excludes a flat rectangle.

The entire graph has the two tangent-ball inequalities of radius $1.0002$. Each coordinate plane curve has increasing downward tangent angle $\alpha(s)=\arcsin(\lambda f(s))$ and $\alpha'\le1/R$ almost everywhere. Its inward offset through R moves in its tangent direction with speed $1-R\alpha'\ge0$, so each of its tangent lines supports the offset on the same side. Equivalently the original convex graph contains its inner tangent disks on the solid side. Thus each coordinate chord $V_i$ satisfies $2|N\cdot V_i|\le |V_i|^2/R$ for the full unit normal N since its coordinate plane projection is a multiple of the respective plane normal, of length at most one. The only common component of the two chords is vertical and the vertical fraction is at most $\lambda\sin a$ and $\mu\sin a$ respectively. Hence
$$
 2|N\cdot(V_1+V_2)|\le (|V_1|^2+|V_2|^2)/R
          \le |V_1+V_2|^2/1.0002 .
$$
This controls all graph normals, including one-sided limits at the seams. It makes no assertion about other pieces not on this graph.

## Arm equations

Use $d,Q,w=1.004/Q,L$ and $q\in[0,Q]$, $h,c,S,A,C,C_s,Y$ in the belt convention of R1925. Use $\lambda=g^{(1-q/Q)/2},\ \mu=g/\lambda$ and exchange the two axes for negative phase. At the end of the rising angle write $X=X_\lambda(U),Z=D_\lambda(U),\alpha=\arcsin(\lambda\sin a)$. Follow the long arm by a straight of length f at that angle, unit turn up to $\beta$, straight b and unit turn to $\psi=\arccos(-q)$. The terminal radius and height are $A+\sin\psi,C+\cos\psi$. The exact equations are
$$
 b=L-U-f-\psi+\alpha,\quad
 b\cos\beta=A-X-f\cos\alpha+\sin\alpha,\quad
 H=C+Z+f\sin\alpha+\cos\alpha+b\sin\beta.
$$
Here f without an argument denotes the plateau length.

For the short arm use $X_1,Z_1,\eta$ analogously with $\mu$, $P=\arccos q$. After U use a straight t, turn up to j, straight e, turn to $r=\max(j,P+q)$ and reverse to P. The target is $Y+\sin P,C_s+\cos P$. Put
$$
 d_1=L-U+\eta+P-2r,\quad
 t=\frac{Y+2\sin P-X_1+\sin\eta-2\sin r-d_1\cos j}{\cos\eta-\cos j},
 \qquad e=d_1-t.
$$
With $V=C_s+2(\cos P-\cos r)$ the last height equation is
$$
 H=V+Z_1+\cos\eta+t\sin\eta+e\sin j .
$$
On both sides of the switch $t'=e\sin j/(\cos\eta-\cos j)$ and the right side has derivative $-e\sin((j-\eta)/2)/\sin((j+\eta)/2)$ in j. Hence a bracket with $e>0,\eta<j<\pi$ is unambiguous, including at the switch by continuity. Taking $r\ge P+q$ also gives $V\ge C$ when $cS\le1$ since $\sin(P+s)\ge h$ for $0\le s\le q$. This prevents the short straight from beginning inside the upper belt ruling.

As parametric pieces, the central graph extends in material coordinates to the square of half-width $U+\min(f,t)$, including both plateaus. The arms extend past that square in true transverse Cartesian strips of width less than m. Their registrations agree on the overlaps. This constructs an immersed network whenever the lengths and turn inequalities hold. Further checks are needed for global thickness, filling the openings and smoothing.

## Numerical shoots

Three distinct Sobol screens use 16-point Gauss integration for X. The following outputs are exploratory.

* Run 48792483467, job 150008925659, first allowed both plateau lengths to vary and used $r=\max(j,P)$ before the ruling allowance. It estimated a feasible height range for each arm, screened the two ranges and tested overlap at 41 phase magnitudes. Of 32768 inputs each for the original and varying belt dimensions, 3819 and 48 survived respectively. This was a height test. Its span score using both plateau coordinates at one height does not give a diameter theorem.
* Run 48792886588, job 150010304276, took the stated ruling allowance, prescribed f, bisected the short height directly and used a rectangular diameter screen. Of 65536 inputs each in the same two categories, 0 and 89 survived at 81 phases. This bisection could skip roots outside the decreasing branch.
* Run 48793601573, job 150012805633, first bracketed with the positive short-straight requirement, targeted the angle a near the long circular bend, widened the plateaus and used boxes at three heights. At the terminal phase 22842 original and 1103 changed inputs out of 131072 each passed the screen. There were 18906 survivors in total on 101 phases. Original-size row 53169 had $(g,a,m,f)$ approximately $(.00449319,.631902,.00160909,1.12433)$ and minimum sampled half-width 1.60282. Changed row 159563 had $g=.0354523$ and minimum sampled half-width 1.26904. These widths refer to the parametric cap, before checking its interaction with the surrounding walls.

Artifacts 16526106827, 16526478953 and 16526107909 contain the selected JSON files, with respective SHA256 values
`24b6d8121b2c783196e20b1f3cd839d4e221dead6d957fa56d8d761689c80326`, `7cab0f4375118e69a42636f509034b3d673e1d95c319a1f09de42af9094bd42c` and `d49e16581725d96479acd08d83d90231fc9e87a952b1473f0b3ff660b8a74c7f`, and the underlying NPZ arrays. Restore the sources from the [two-arm](../notes/r1993-136.json) and [wide-plateau](../notes/r1993-137.json) manifests with the R1839 loader. The first producer is also the imported module in both subsequent runs.
