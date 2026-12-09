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
