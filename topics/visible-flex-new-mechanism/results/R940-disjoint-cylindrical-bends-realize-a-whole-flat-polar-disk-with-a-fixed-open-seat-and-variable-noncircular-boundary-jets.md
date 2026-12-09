# Independent cylindrical bends on a whole flat polar disk

The frozen [rotating reference](R940-the-frozen-elliptic-target-has-one-exact-thick-closed-revolution-sphere-and-a-separate-nonround-physical-realization-problem.md) has an intrinsically Euclidean polar disk of radius $R_f=.30+.05L<.570$, with $L=5.392686272331862\ldots$. It is possible to prescribe its embedding exactly on this whole disk while varying physically nonplanar full outer boundary jets and retaining the original material disk of radius $.30$ as a flat open seat.

Choose the four oriented material directions $n=(\pm1,0),(0,\pm1)$ and put $h=.41$. The four regions $n\cdot q>h$ in the disk are pairwise disjoint, since $\sqrt2h>.570$. For each $n$ choose a real curvature parameter $k_n$. For $s\ge0$ let
$$
A_n(s)=\int_0^s\cos(k_n v^2)\,dv,\qquad
B_n(s)=\int_0^s\sin(k_n v^2)\,dv .
$$
In horizontal coordinates $q$ and vertical unit direction $e_y$, put $s_n=(n\cdot q-h)_+$ and
$$
F(q)=q+H e_y+\sum_n\big[(A_n(s_n)-s_n)n+B_n(s_n)e_y\big].
$$
At $s=0$, both correction terms and their first two derivatives vanish, so this is one $C^2$ position on the closed disk. At most one term is active. On its region the derivative sends $n$ to $\cos(k_n s_n^2)n+\sin(k_n s_n^2)e_y$ and fixes the horizontal tangent perpendicular to $n$. Hence the full Gram is the Euclidean identity everywhere for every parameter. The two principal curvatures there are $0$ and, up to sign, $2k_n s_n$. They vanish continuously at each joining chord. The world is exactly its original plane on $|q|\le h$. Taking equal coefficients on antipodal directions and unequal $x$ and $z$ coefficients retains both mirrors while producing boundary heights with several angular harmonics. In particular these are explicit admissible traces for the [flat-disk degree condition](R940-a-flat-disk-cannot-carry-a-single-nonrigid-angular-mode-in-both-height-traces-on-its-entire-circular-boundary.md).

For $|k_n|\le2$ the focal product at radius $.95$ is at most $.95\cdot 4(.570-.41)=.608$. Also $|k_n|s_n^2<.052$, so each active region has positive horizontal projection derivative. Its projected points remain in their own half-plane $n\cdot q>h$ and the other coordinate is unchanged. The base region projects to itself. Thus this disk is embedded; a global two-sided tube once sewn into a sphere still requires checking the complete object. Its exact height change at the outer edge of each region is the corresponding $B_n(R_f-h)$ and is positive for positive $k_n$.

For a broader class, use any collection of half-planes disjoint on this disk. Choose $C^1$ angle functions with zero value and first derivative at each joining chord and replace $k_n v^2$ by those functions. The same proof gives full metric and focal bounds directly by their angular derivative. The remaining nonflat annulus must match the *entire* resulting circular-edge position and transverse derivatives on one side and the nonround cylindrical shoulder on the other. The cap formula allows those boundary data to vary in a single frozen metric; it does not solve the annular continuation.

To evaluate a physical trial analytically, $A_n,B_n$ are Fresnel integrals and their first two derivatives are displayed above. On the actual 131-step input, the canonical search also includes two signs of the wider single-axis cylindrical bend issued from $|q_x|=.30$ or $|q_z|=.30$ as physical directions. A linear combination in that search is evaluated by its actual three-entry Gram. The exact simultaneous two-axis family proved here instead uses the disjoint threshold $.41$.

## A boundary prescription which gives the interior by a single position formula

More general admissible edge frames can also be selected directly. Suppose a region in the flat material disk has coordinates
$$x(u,v)=(1-v)p(u)+vq(u),\qquad 0\le v\le1,$$
where $p,q$ are given boundary curves and these straight nondegenerate chords cover the region without overlap. Use a $C^2$ frame $R(u)\in SO(3)$ on the material three-space whose first two coordinate directions represent the flat plane. Let $b(u)$ be the prescribed spatial edge value and impose
$$ b'=R p',\qquad R'(q-p)=0.$$
The single formula $F(u,v)=b(u)+R(u)[x(u,v)-p(u)]$ now has $F_u=R x_u$ and $F_v=R x_v$. Thus *every* Gram entry is the given flat metric, with no numerical interior solve. The opposite edge has position $b+R(q-p)$ and the same spatial frame. If multiple regions meet, value, first and second physical derivatives must match across each seam. For an actual $C^2$ surface, its frame $R=(F_x,F_z,N)$ in flat Cartesian coordinates has derivative of rank at most one, since all three derivatives of the frame are linear functions of the rank-at-most-one second form. Consequently the integral of every smooth one-form on $SO(3)$ around its boundary frame loop is zero, by Stokes applied to the pulled-back differential. This gives exact tests even for mixed angular modes.

The four sector bends above use parallel chords within each sector and a common plane elsewhere. To choose curved arrangements one can take any noncrossing family of material chords and integrate $R'=R[\omega(u)(q-p)/|q-p|]_\times$, with $[\cdot]_\times$ the cross-product matrix. Physical normal data for adjoining nonflat annuli still require solving their own compatibility and reach constraints.

## An exact polar disk whose bend reaches every open outer arc

Fix any disk radius $R>.30$. Choose an even $N\ge4$ such that $h=R\cos(\pi/N)>.30$. Use the $N$ outward normals to a regular inscribed polygon and that same $h$ in the sector construction. These open circular segments are precisely the parts lying beyond the polygon edges. Their interiors are disjoint, every open arc of the outer circle meets a segment, and only the $N$ vertices lie in none. The sum of the $N$ position corrections is still $C^2$ since all corrections vanish through two derivatives along their chords. For instance the complete target flat disk has $R=.30+.05L$ and allows $N=4$ with the actual common threshold $R/\sqrt2$. This choice removes the small planar arcs left by the rational $.41$ trial.

On a sector centered at $\theta_i$ the true signed chord offset on the boundary is $s=R[\cos(\theta-\theta_i)-\cos(\pi/N)]$. The height trace is $H+B_i(s)$ and the radial derivative is $B_i'(s)\cos(\theta-\theta_i)$. Equivalently $w_\rho\sin(\theta-\theta_i)=-w_\theta\cos(\theta-\theta_i)/R$. Any $C^2$ function $B_i$ with vanishing value and first two derivatives at zero, $|B_i'|<1$, and $|B_i''|/\sqrt{1-B_i'^2}\le1/r$ supplies a physical profile: take $\phi_i=\arcsin B_i'$, integrate the positive horizontal cosine, and the resulting flat sector has both principal curvatures bounded by $1/r$. Antipodal parameters can be paired to retain the two original coordinate mirrors. The actual nonzero modes on its boundary need not be isolated Fourier modes.

## The outer edge remains close to the rigid central seat under a fixed curvature ceiling

Suppose an exactly flat material disk of radius $R$ is embedded as a $C^2$ surface, is its original plane on $|q|\le r_p$, and $\|\mathrm{II}\|\le 1/r$ in its true metric. Put $d=R-r_p<\pi r/2$. Each radial material segment outside $r_p$ is a world unit-speed geodesic, issuing in the original outward horizontal direction. Its tangent angle from that direction and its normal angle from the original normal are each at most length divided by $r$. Integration gives a horizontal radial shortfall at most $d-r\sin(d/r)$ and an absolute departure from the original horizontal plane at most $r(1-\cos(d/r))$. These bounds apply to every admissible polar embedding and can be combined with the measured nonflat annular boundary positions. They do not constrain the arbitrary rigid placement of the whole disk. In the present target $d=.05L<.270$ and $r=.95$, so the height departure is less than $.039$ and the radial shortfall less than $.0037$.
