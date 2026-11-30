# Complete executable contract for the R1228 short ellipse enclosure

The only program is scripts/resume_20261130/r1228_short_ellipse_closed_geometry_certificate.py, 11683 bytes, SHA-256 7c1f958d1b465a9ce3f10631d4ec057114bcc4230da9b3525efa04b1bbd692f6, Git 1ba784c37ee4dbd6ea5f6de1a389d2346c28c9d9. Execute the original Python 3 standard-library entry once with --out followed by an empty output directory. Store the complete two gzip streams, full-certificate.json, standard output, error output, exit code, and immutable identities. The expected full count is 512 true lower-quadrant angular boxes and 262144 ordered rows containing two separate physical pair bounds, for 524288 bounds in total. The two Euclidean horizontal reflection signs at each station are taken in the worst direction, and the upper curve is obtained by the actual quarter-turn plus vertical reflection. The result covers the two complete spherical closures and all directions of their diameters through these symmetries and convexity; it does not make a cap isometry assertion. This certificate has not been locally evaluated.

## Static field and interval equations

The axes are $9/5,1$, ruling width $37/20$, and inward-center distance $r=81/200$. The inherited annular metric is $dw^2+f^2dq^2$, where $f$ is the true ellipse perimeter divided by $2\pi$. The two clocks and actual position integration are exactly the R1226 equations with these constants. At the certified amplitude $t=1$,
$$
 h^2=2.12+1.12\cos2u,\quad \rho=3.24/h^3,\quad
 p'=(\rho(u+\pi/2)-\rho(u))/L,\quad p(0)=0 .
$$
The first octave has 256 equal intervals of width $\pi/1024$. Its reflection gives all 512 intervals of the first quadrant; the two spatial reflection planes and opposite-end symmetry generate all remaining stations in space. The upper obstacle in the scalar equation is $B=.29\sin2u$. As in R1226,
$$
 p\le k(c)\sin2u,\quad k(c)=[1.12(1/h+1/h_{\rm rot})-.384]/L,\quad c=\cos2u .
$$
This follows by integrating $h-h_{\rm rot}=2.24\cos2u/(h+h_{\rm rot})$ and $h+h_{\rm rot}\le2\sqrt{2.12}$. The code checks the sufficient supersolution inequality
$$
 k(c)[1+4C\tan C-(4C^2+4C\tan C)c^2]<4C-\tan C+4C^2\tan C\,c^2,\quad C=.29
$$
on every such interval. The clamp and concavity establish $0\le\phi\le B$ with $|\phi'|\le .58$. Uniqueness and analytic amplitude dependence follow from the same coercivity as R1226, since $\arctan(\sup k)+.29<\pi/3$. All these estimates remain valid down to zero shape amplitude. For strict geometrical margins it suffices to certify the member $t=1$ and use actual strong continuation on a single interval $1-\eta\le t\le1$.

Symmetry gives $\phi'(\pi/4)=0$. The two genuine integrals, each monotone in the trial function, are
$$
 d(u)=\tanh\int_u^{\pi/4}\frac{p+\tan\phi}{1-p\tan\phi},\qquad
 \phi(u)=\int_0^u d .
$$
Starting with the barrier box, the code encloses both integrals on every entire cell and intersects the enclosure with the preceding one. All 24 rounds contain the actual solution regardless of any contraction-rate claim. The second half of the quadrant reverses $d$ and exchanges the two ellipse densities. Set $Z=d$, $\ell=\sqrt{1-Z^2}$, $a=-\ell/(\cos\phi-p\sin\phi)$. Besides the raw $\phi,\phi'$ enclosures, $\tau=Z/\ell$ and $|\tau'|=(p\cos\phi+\sin\phi)/[\ell(\cos\phi-p\sin\phi)]$ are enclosed. The global comparison $1-\sup|\tau|^4-\sup|\tau|^2\sup|\tau'|^2>0$ certifies the two simple zeros of $N(u_*)\cdot N(v)$ by the longitude derivative, for every pair of true angles. For $k_0(u)=-\int_0^u p|a|$ and $k_m=k_0(\pi/2)$, the two extended compensated $w$ levels are $r k_0(u)$ and $L+r[k_0(u)-k_m]$. The program checks
$$
 \rho+w(\rho_{\rm rot}-\rho)/L-r|a|(1+p^2)>0
$$
at both levels on every full cell. Affinity in $w$ and all quadrant symmetries then give the complete supporting-core proof of R1226 at this actual radius.

## World points, material chord, and whole convex completion

In the original centered physical space the lower exit has
$$
 -x'=\rho[\cos\phi\sin u-\sin\phi\,Z\cos u],\quad
 y'=\rho[\cos\phi\cos u+\sin\phi\,Z\sin u],\quad
 -z'=\rho\ell\sin\phi .
$$
Use $x(\pi/2)=y(0)=0$ and $z(0)=[-L\ell(0)+\int_0^{\pi/2}\rho\ell\sin\phi]/2$ from the exact exchange of the two exits. The three position integrals enclose the true coordinates on every cell. The opposite major and minor material chords are $2x(0),2y(\pi/2)$; their actual half-difference is lower bounded directly by the integrals. It is not replaced by the axis difference of the initial planar ellipse.

Set $P=(x-r\ell\cos u,y-r\ell\sin u,z-r Z)$. All interior inner centers are affine along a ruling. Hence the diameter of their complete convex hull is the maximum of the endpoint pair distances. Write $x_i,y_i,z_i$ for upper bounds on the absolute components in each box, and $d_{ij}$ for the upper bound on the absolute difference of the two signed $P_z$ intervals. The two upper squared distances tested for every ordered $i,j$ are
$$
 (x_i+x_j)^2+(y_i+y_j)^2+d_{ij}^2,\qquad
 (x_i+y_j)^2+(y_i+x_j)^2+(z_i+z_j)^2 .
$$
The first covers two ends of the same kind by the spatial mirrors, and the second covers the pair exchanged by $(x,y,z)\mapsto(-y,x,-z)$. Adding $2r$ to the upper diameter of this hull bounds the entire closed convex parallel body. Denote this upper bound by $D_*$ and the independently enclosed half-chord lower bound by $a_*$. The two final strict tests are $10r>D_*$ and $5a_*>D_*$. No inferred whole-sphere numerical tolerance enters these comparisons.

All raw interval endpoints are integers in units of $10^{-18}$. Multiplication and division round both endpoints outwards and square roots use the exact integer square root. Machin's identity is evaluated by the alternating tangent-inverse series. The local sine/cosine Taylor remainders follow from the derivative bound one on real arguments; midpoint widening uses their unit Lipschitz constants. The exponential enclosure uses $e^2<8$ and its positive Taylor remainder. All raw squared pair bounds are integer multiples of $10^{-36}$. The summary includes both worst-pair addresses, all six signed comparison margins, full exact row counts, compressed file identities, and SHA-256 of the decompressed original JSON lines.

## Conditions beyond the arithmetic

A strictly positive return permits a small true extension of the band past both rims and an origin-centered planar patch on each convex cap, with the diameter reserve measured against $D_*$ above. Smoothing the convex completion away from the protected band, adding a small saddle on a real planar face, and marking the two actual rims must preserve the same strict margins and the original band jets. Those operations, the closed-surface displacement proof, and the continuing common-metric cap problem are separate mathematics. Only after these steps can the final R1228 claim strong $C^2$ closed comparison bodies with global reach, a noncongruent marked-seam shape and the required true material displacement. The unproved common metric on their caps remains explicit.
