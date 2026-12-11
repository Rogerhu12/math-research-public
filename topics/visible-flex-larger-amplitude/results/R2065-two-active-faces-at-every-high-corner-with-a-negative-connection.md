# R2065 Two independent active faces at every high corner with a true negative-curvature connection

The R1997 core has a common open sector of unit-sphere normals **in each of its eight gaps**, even at the exchange of long and short arms. There is a fixed positive spherical area S there. For any prescribed small loss, the closed family can have an additional exact network in each sector carrying positive curvature integral at least S minus this loss. It has two independently actuated faces and R2061 negative collars with a common strip between them. The loss concerns coverage of that sector, not the entire opening. The original R2029 network and its attached R2061 branches can coexist with these pieces.

## A corner surviving the clock

Use the unsmoothed R1997 core of inward unit centres and R1925 coordinates. In the upper positive quadrant take
$$
 P=(A,B,C),\qquad B=a_0-qC/h,\qquad h=\sqrt{1-q^2}.
$$
Here q denotes the absolute inclination and x is the long direction. This point has $r=h(y-Y)+q(z-C_s)=0$ and satisfies both x planes with equality. At height C the short ceiling is at least the high plane value B since $V\ge C$ and the circular ceiling lies above its starting tangent. The additional cap supports have strict clearance by the R1997 box test at C.

The exterior normal cone includes the three rays
$$
 (h,0,-q),\qquad (0,h,q),\qquad(1,0,\ell),\qquad \ell=\cot\beta>0.
$$
The middle one deserves verification. In the angular cut of R1925 the terminal linear test $c(p+qu-x)$ vanishes here, with u the coordinate of that cut. Thus $D\le0$. For neighboring feasible points with $r>0$ one must have $D\ge0$ and $r(4-r)\le D^2$. Since D is locally Lipschitz this gives $r\le O(|X-P|^2)$, proving the proximal normal assertion. The other two rays follow from the planes. Positive combinations have the same local quadratic support, hence are proximal as well. The exterior radius two of the core therefore puts the unit spherical portion with these normals on its true unit level.

Take $0<\delta<\min\ell$ over the compact clock. The direction $(1,1,\delta)$ is strictly inside this cone. Its third coefficient is $c_3=\delta/(\ell+q/h)$, the first is $(1-c_3)/h$, and the second is $1/h$. The rays are independent. The same direction works on exchanging x and y. The point P is continuous in world axes at zero since $A=B$ there. We have a uniform neighborhood of the normalized direction in world coordinates. Use the reflections and lower rotation for the other sites.

Choose a compact spherical rectangle with extra room inside this neighborhood. Its interior normal directions are separated from the prescribed belt and arm strips. In particular for $q>0$ the belt centre line in this corner ends at P at its long wall, with wall normal there, and at zero inclination the belt normals along its turn are horizontal. The cap centres have $z>C$ by R1997. The sites also stay away from the axes. Thus we can reserve enlarged sites through the R1929 smoothing and registration, using the common spherical local distance there. The strict cone margins give uniform open charts by compactness.

## Two facing cells

Write $e_3$ for the selected unit direction and $e_1,e_2$ for a fixed perpendicular orthonormal pair. The original site is
$$
 P+\sin u\, e_1+\cos u (\cos v\, e_3+\sin v\, e_2),
 \qquad |u|\le a,\quad |v|\le b ,
$$
where a,b are fixed small positive numbers. Its area is $S=4b\sin a$. Use the R2061 formulas translated by $P+e_3$. Choose $d>0$ very small and take
$$
 f(0)=f'(0)=0,\quad f''=-\chi(|u|/d)\cos u ,
$$
where $\chi$ rises smoothly from zero to one between 2 and 3. Take even $0\le k\le1$, zero on $|v|\le d$, with the quadratic onset of R2061 and equal to one beyond $2d$. For $u\le-d$ and $u\ge d$ respectively take independent parameters $\lambda_-,\lambda_+$ with $|\lambda_\pm-1|\le d^4$. Integrate X from zero on both sides. In $|u|\le d$ one has $X=u$ and f zero. Interpolate the two $\Gamma$ curves as in R2061 with cutoff derivatives of order $O(d^{-1})$ and $O(d^{-2})$, making no change near the two endpoints.

On $|u|>3d,\ |v|>2d$ the bending is genuine for each changed parameter. The curvature integral there has exact integrand
$$
 K\,dA=-k f''\,du\,dv=\cos u\,du\,dv .
$$
In particular this integral exceeds $S-O(d)$. The first forms are common and the metrics have area density $\cos u+O(d)$ there. Insert the complete R2061 negative collars at $u=\pm d$ facing into the gap, choosing their heights after d. The central plate strip $|v|\le d$ connects them across the gap with a common metric. All these pieces fit together on material open sets. Only parameter area at most $4bd$ inside the rectangle can be left outside this new network. Its actual area is at most $8bd$ for small d by the estimates below. A slightly enlarged rectangle is used for the exterior attachment, chosen first with as small an additional area as desired.

## Keeping the full normal inequalities

On the enlarged site $f=\cos u-1+O(d)$ and $f'=-\sin u+O(d)$. Integration of k in the equations for E and T differs from the original angle by $O(d)$. Thus the positions and first derivatives converge uniformly to those of the sphere. On the two faces the R2061 curvature formulas give
$$
 |\kappa_u|\le1+O(d),\qquad |\kappa_v|\le1+O(d)
$$
since $X'=\cos u+O(d)$ and $1+k f\ge\cos u-O(d)$. In the gap the two $\Gamma$ curves differ by $O(d^4)$ through two derivatives since their second derivative is $-k E/\lambda$. The interpolation therefore costs $O(d^2)$ through two derivatives compared with either cylinder and the same curvature estimate holds. For each fixed d take collar insertions whose additional $C^2$ cost is less than d, as in R2061.

One must avoid bounding all the material second derivatives by these curvature estimates. In fact terms involving $k'$ can be large. Use the signed-distance assembly of R1929 with these sites as additional prescribed local charts. The graph slopes on small tangent charts are small by first derivative convergence. The graph Hessians are uniformly bounded by the principal curvature estimate. Consequently their local distances converge through first derivatives on smaller fixed neighborhoods as there. On shrinking tubes their Hessian norms are at most $1+o(1)$ by the normal offset formula. A partition of unity with fixed buffers blends these functions to the original smoothing while using the exact distances on the reserved rectangles. The cutoff errors are $o(1)$ in the ambient Hessians. Thus the same distinct-limit and coincident-limit argument proves the radius $.999$ inequalities, using the ideal unit reach for the former. One may first use a slightly larger radius below one and then make the small R2029 and planar branch changes. The initial diameter and both witnesses retain their strict margins. The exact material coordinates on each enlarged site can be installed by the local registration of R1929, since their first derivatives converge to the original ones.

This supplies positive curvature of fixed total size on genuine moving faces, joined through actual changes of curvature sign, over the same whole clock. The high-corner networks are additional components of the prescribed region. Their remaining connections to the arms and belt through the free surfaces are not certified isometries.
