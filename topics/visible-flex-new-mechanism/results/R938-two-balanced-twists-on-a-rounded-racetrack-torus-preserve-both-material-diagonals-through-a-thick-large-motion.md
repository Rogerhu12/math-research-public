# Two balanced twists on a rounded racetrack torus preserve both material diagonals through a thick large motion

**Proved on 2026-12-04.** The first and last images belong to a continuous $C^2$ family on one entire torus. For every time and every point its reach is at least $.535$. Its initial diameter is below $4.394$. At one common later time its material displacement is greater than $1.405$ and its unmarked Hausdorff displacement exceeds $.031$. Two components of its first fundamental form equal the same two functions throughout the motion. For the one fixed diagonal metric used below the whole relative spectral error is less than $.563$. A pair of the marks proves that the displayed motion still has error greater than $.36$ for any common metric. Releasing the actual interior geometry, the marked endpoints, or both is necessary to go further.

## The two closed coordinates

In the $(r,z)$ plane take the stadium formed by the parallel set of radius $a=.55$ of the segment $\{R\}\times[-L/2,L/2]$, with $R=1.10$ and $L=2.45$. Its outer and inner straight sides have radii $r_o=1.65$ and $r_i=.55$. Denote its positively traversed unit-speed boundary by $P(s)$, starting at the bottom of the outer side and moving upwards. Give the circle of length $2L+2\pi a$ its original arclength coordinate $s$. Replace $P(s)$ by the periodic convolution
$$
(r(s),z(s))=\int_{-1}^{1}{15\over16}(1-u^2)^2P(s-.003u)\,du .
$$
Convolution preserves each straight side beyond $.003$ of its joining points. It moves the curve by at most $.003$ and keeps it inside the convex stadium. The mollified speed is at least $\cos(.003/a)$. Its curvature is nonnegative: in the cross product of the averaged tangent and the averaged second derivative the integrand is the nonnegative original curvature times the cosine of a turn of at most $.006/a$. The tangent still turns once and the curve bounds a convex disk. Its curvature is at most $1/[a\cos^2(.003/a)]$.

Take two nonnegative smooth-enough bumps $a_1,a_2$ of common height $A=.68$. For a starting coordinate $b$ and mass length $l$, take
$$
a_{b,l}(z)=A\,S((z-b)/w)S((b+l+w-z)/w),\quad w=.025 ,
$$
where $S(x)=x^3(10-15x+6x^2)$ on $[0,1]$, extended by $0$ and $1$. Use $(b,l)=(-1.17,1.50)$ and $(.40,.75)$. The supports are disjoint and lie within the exact straight portions of both legs. Their masses are $1.50 A$ and $.75 A$. Let $a_*=a_1+a_2$ and define the angular and height primitives on the whole real line by
$$
f_o'={a_1+a_2\over r_o},\qquad f_i'={a_1-a_2\over r_i},\qquad
H_\tau'=\sqrt{1+(1-\tau^2)a_*^2},\quad -1\le\tau\le1 .
$$
Below both supports set $f_o=f_i=-F/2$, where $F=2.25 A/r_o$. Above both supports both equal $F/2$ since $r_i/r_o=1/3$. Let $\Delta_\tau=\int_\mathbb R(H_\tau'-1)\,dz$ and choose $H_\tau(z)=z-\Delta_\tau/2$ below both supports. Above them it equals $z+\Delta_\tau/2$.

For material angle $q$ and $d=10^{-7}$, put
$$
X_\tau=r(s)e_r(q+\tau f(s))+
       [H_\tau(z(s))+d\cos(2q)]e_z .
$$
Use $f=f_o(z(s))$ on the outer side and $f=f_i(z(s))$ on the inner side. They are equal constants on the two connecting caps. The time interval is linearly identified with $[0,1]$ starting at $\tau=-1$. The small height harmonic gives two distinct nondegenerate upper maxima with vertical outward normal at all times. Strict meridional curvature at the crown and the strictly negative second azimuthal derivative there show that a neighborhood of the north pole has two positive Gauss preimages. The support point of each regular normal gives another lower count of one on the rest of the sphere. Thus $\int K_+\,dA>4\pi$ on every frame.

## Whole thickness and the two displacements

For $d=0$ the image is a surface of revolution. Its meridian consists of precisely the old smoothed caps and lengthened vertical sides. Every planar curvature radius is at least $a\cos^2(.003/a)>.5499$, and every horizontal radius is at least $.55$. Both planar supporting disks of radius $.5499$ are empty, by integrating the radius of curvature minus $.5499$ against the sine kernel along normal arcs of length at most $\pi$. For either disk center the nearest azimuth of any target profile point is the source azimuth, because the disk centers still have positive cylindrical radius. The corresponding balls are empty in three dimensions.

For clarity the $d$ perturbation has an explicit ambient extension on every possible short chord. Set $\lambda=(r-r_i)/(r_o-r_i)$, $\zeta=H_\tau^{-1}(z)$ and
$$
J(r,z)=(1-\lambda)f_i(\zeta)+\lambda f_o(\zeta),\qquad
\Phi(Y)=Y+d\cos[2(\arg Y_h-\tau J)]e_z .
$$
This realizes exactly the asserted material formula, also on both caps. At the physical endpoints $r\in[.55,1.65]$ and for fixed $r,\arg Y_h$ the vertical derivative of $\Phi_z$ is strictly positive. Hence these new images remain embedded. If a perturbed chord has length at most $2(.535)$ then its horizontal segment, unchanged by $\Phi$, has radius at least $\sqrt{.55^2-.535^2}>.127$ throughout. This follows from the squared-norm identity for convex combinations of its two endpoints. On that tube the explicit primitives give
$$
|J_r|<1.70,\quad |J_z|<2.25,\quad |J_{rz}|<1.54,\quad |J_{zz}|<285 .
$$
Indeed the two unshifted primitives lie between $0$ and $1.50 A/r_i<1.86$, $|\lambda|+|1-\lambda|<1.78$, $H_\tau'\ge1$, $|a_*'|\le1.875 A/w=51$ and $|H_\tau''|\le51$. In Cartesian coordinates the extra azimuthal Hessian entry of $J$ is $J_r/r$. Thus the angle $\arg Y_h-\tau J$ has gradient norm below $11$ and Hessian norm below $380$. The map has $|D(\Phi-I)|<.000003$ and $|D^2\Phi|<.00013$ on the segment. The transported normal kills the image of every original tangent. Taylor expansion of the two ordered normal projections consequently bounds their absolute values, multiplied by two, by
$$
{1.000003/.5499+.00013\over(1-.000003)^2}\,|\Phi(B)-\Phi(A)|^2
<|\Phi(B)-\Phi(A)|^2/.535 .
$$
Longer chords satisfy the two inequalities by length alone. These ordered inequalities give uniqueness of nearest points throughout the claimed tube.

Initially the diameter is at most $2a+\sqrt{4R^2+L^2}+2d<4.394$. For the unperturbed initial stadium this first expression without $2d$ is attained before convolution: choose opposite azimuths and the support points on the two radius-$a$ caps in the direction connecting their centers. The same argument after stretching the sides gives a diameter of at least $2a+\sqrt{4R^2+(L+\Delta_\tau)^2}-.006-2d$, using the $.003$ displacement of each generating point. At $\tau=.9$ the two plateaux have total length $2.20$ and imply $\Delta_\tau\ge2.20[\sqrt{1+.19 A^2}-1]>.094$. The strict initial-to-later diameter change exceeds $.063$, giving unmarked displacement $>.031$ under every rigid motion.

For the material bound take two opposite points on each of the outer straight latitudes $z=\pm(L/2-.02)$. Pick the material azimuth on each so that the two initial oriented half-chords both equal $r_o e_x$. The height perturbation does not change these vectors, by its period $\pi$. At the later time their directions have angles $\pm(1+\tau)F/2$ to $e_x$. If all four points fit a rigid registration within $\delta$, each oriented half-chord fits within $\delta$ after the common orthogonal map. Its image of $e_x$ is a unit vector; its maximum distance to two unit targets at spherical separation $(1+\tau)F<\pi$ is at least $2\sin[(1+\tau)F/4]$. Hence at $\tau=.9$,
$$
\delta_{\rm mat}\ \ge\ 2r_o\sin(1.9F/4)>1.405>.3D .
$$

## One fixed metric and a two-point obstruction

Use $g=\operatorname{diag}(|X_s|^2,|X_q|^2)$ in the coordinates above. On the supports $s$ has unit speed in either vertical direction. The two diagonal entries there are $1+a_*^2$ and $r^2+4d^2\sin^2(2q)$ independently of time. Off the supports the two entries are $r'^2+z'^2$ and the same displayed second entry. The only error in the orthonormal frame of this fixed metric is the mixed scalar $X_q\cdot X_s/(|X_q||X_s|)$. On the sides its absolute value is bounded by $A/\sqrt{1+A^2}+2d/r_i<.563$. On both caps it is at most $2d/r_i$.

Keep the upper and lower positively oriented marked endpoints. In the first frame a fixed world azimuth on the outer side joins them along a vertical path with total length at most $2.410001$; its shear contribution to the derivative is at most $2d A/r_o$. At $\tau=.9$ their vertical separation exceeds $2.41+.094-2d$ and their horizontal separation is $2r_o\sin(1.9F/2)$. Their chord therefore exceeds $3.55$. Every common metric with any registration of the rest of the surfaces would require
$$
\varepsilon\ge {3.55^2-2.410001^2\over3.55^2+2.410001^2}>.36 .
$$
The fixed image pair with these marks cannot give the requested accuracy. A successor fitting both endpoint curves must lengthen the true initial path, shorten the later spatial chord or change which points witness the displacement. The preliminary numerical corrections change the actual images and check all three metric entries.

[Complete spatial kernel and common metric](../scripts/r938_correct_the_complete_counter_rotating_racetrack_torus_and_one_metric_in_both_true_material_directions.py).
