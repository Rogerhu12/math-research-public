# Two weak material distances on a free closing cap of the Enneper disk

Take the scale-one Enneper disk of material radius $q=23/20$, with outward normal $N$. At material time $t=7/10$, the opposite points of each weak axial pair have distance $3.2730059131521201514$ to the precision shown. There are compatible **inward and outward** open-ball prescriptions that force both of their intrinsic distances at time zero above this price, on any single closed surface respecting the prescriptions. The closing cap is free. The following values use the physical, unsmoothed ball radii.

| Working radius $R$ | Diameter allowance for the inside-ball hull | Route lower bound, complete center disks | Route lower bound, finite centers | Positive stations × angular directions × radial steps |
|---|---:|---:|---:|---|
| $.49$ | $4.74$ | $3.289438065516$ | $3.28134050$ | $17\times64\times7$ |
| $.50$ | $4.78$ | $3.297864581398$ | $3.28274742$ | $9\times48\times5$ |
| $.50$ | $4.74$ | $3.276447248730$ | $3.27475008$ | $49\times128\times12$ |

### Actual center disks and their reflected outside mates

Write $A_H=F-RN$ and $B_H=F+RN$. At depth $L=1.325$ use the disks $C_j$ of centers lying in the planes $y=\pm y_j$, with $x^2+(z+L)^2\le h_j^2$. In each of 1,800 radial cells and 1,800 angular cells per quadrant, the bounds include the transported physical error of the upper Enneper disk. For an arbitrary exterior point $B$ use
$$
\mathrm{dist}(B,C_j)^2=(|B_y|-y_j)^2+\max(0,\sqrt{B_x^2+(B_z+L)^2}-h_j)^2 .
$$
An analogous maximum with $(|A_y|+y_j)^2$ and $(\sqrt{A_x^2+(A_z+L)^2}+h_j)^2$ gives the new center-pair diameter. Two prescribed inside disks have maximum squared distance $(y_i+y_j)^2+(h_i+h_j)^2$. The all-directions estimate on the original hard inside-ball hull gives $D\le4.468799101$ at $R=.49$ and $D\le4.495494553$ at $R=.50$. Thus both working radii fit the displayed diameter allowances before introducing further centers. [Original obstacle enclosures](../scripts/r940_certify_a_strong_material_distance_barrier_inside_a_wholly_free_cap_on_the_single_large_enneper_disk.py) · [All-direction diameter calculation](https://github.com/Rogerhu12/math-research-public/actions/runs/47767272057)

The orthogonal map $J(x,y,z)=(y,x,-z)$ satisfies $JF(p,u)=F(p,\pi/2-u)$ and $JN(p,u)=-N(p,\pi/2-u)$. Consequently $JC_j$ gives a compatible full disk of **exterior** centers for the whole hard material. Truncating $h_j\le L-R-6\cdot10^{-6}$ keeps all the new inside disks at distance at least $2R+12\cdot10^{-6}$ from all new outside disks, by their respective $z$ coordinates. In the second table row this distance is at least $1.005716$. All three types of opposite ball pairs are now covered, including the pre-existing hard self pairs. This specifies two different ball families on one initial body. Its closing surface may be asymmetric. Every further inward center must clear the new exterior centers by $2R$ and obey the diameter allowance.

For example, consider the extremal extension with inside source set $A$ and zero sublevel set
$$
2R f_A(x)=\min_\mu \big( |x-\bar a|^2+\mathrm{Var}_\mu(a)/2-R^2\big).
$$
An atom at $a$ puts the open $R$-ball of $a$ in the strict negative set. For an exterior center $b$ at distance at least $2R$ from all of $A$, the identity
$$
|x-\bar a|^2+\mathrm{Var}_\mu(a)/2+|x-b|^2
=2|x-(\bar a+b)/2|^2+\tfrac12\int |a-b|^2\,d\mu(a)
$$
puts the corresponding open ball in the strict positive set. The zero sublevel lies in $\operatorname{conv}(A)+\overline B_R$. This construction accommodates all the prescribed balls and the hard zero jets. Regularity, full thickness, topology and the time-dependent common metric require their own estimates.

### Length paid along every connecting route

Set $Y=q-q^3/3$ and use the weak pair in the planes $y=\pm Y$ at $z=-q^2$. Project a boundary path to $(y,\rho)$, with $\rho=\sqrt{x^2+(z+L)^2}$. This map is 1-Lipschitz. At each prescribed transverse station $y$, a disk of inside balls forces
$$\rho\ge \max_j\{h_j+\sqrt{R^2-(|y|-y_j)^2}\}$$
over the indices where $||y|-y_j|<R$. The bound includes the whole planar section from radius zero. The path crosses any increasing finite list of such planes in order, by continuity, even when it backtracks. Add both endpoints $(\pm Y,|L-q^2|)$ and form the upper concave polygon. The sum of lengths of its edges is a certified lower bound. Indeed, project each crossing-to-crossing displacement onto its corresponding oriented unit polygon edge. The coefficient on each interior crossing height is the incoming vertical unit component minus the outgoing one, which is nonnegative by concavity. For the second weak pair apply the same argument to the exterior balls $JC_j$ and the projected path $J\gamma$. A boundary point is excluded from either kind of open ball.

For $n$ equispaced directions and $k$ positive radial steps per finite disk, let $b^2=(R-2\cdot10^{-6})^2-(|y|-y_j)^2$. If $b^2>h_j^2\sin^2(\pi/n)+(h_j/2k)^2$, the entire section through radius $h_j$ is covered by the sampled centers. The nearest angular spoke and the nearest radial sample on it give the stated bound. The outermost samples cover further up to $h_j\cos(\pi/n)+\sqrt{b^2-h_j^2\sin^2(\pi/n)}$. Integer square roots and directed trigonometry give the table, including a two-micron allowance for physical center positions. The terminal price of either actual hard material pair is $2q\sqrt{1+q^4/9-2q^2\cos(4t)/3}<3.273006$. [Two-axis calculation](../scripts/r940_certify_two_oppositely_oriented_material_obstacles_on_a_single_large_enneper_disk_and_their_finite_circular_center_sets.py)

### Complete finite initial bodies measured so far

Without the weak-axis prescription, 9,438 actual centers, $R=.50$, produce a numerically regular sphere with finite-envelope radius $.49554614$ and diameter bound $4.48279794$. With the inward $9\times48\times5$ barrier and all admissible ordinary convex-hull fills, 16,154 centers give diameter $4.76784556$ and radius $.46426375$, short of $.47678456$. The $.49$ branch finished with 61,767 centers, diameter $4.73772170$, finite radius $.45578238$ and spherical topology. These initial fill experiments did not enforce the reflected constraints on all extra centers. The $.50$ branch stopped in a later triangle circumcenter solve after its first complete $9\times48\times5$ fill family. The diameter, barrier proof and the logged finite bodies above retain separate scope. [Original completed and partial bodies](https://github.com/Rogerhu12/math-research-public/actions/runs/47767137905)

The continuous obstacle data are in run 47766721488, artifact 16035549400, SHA-256 `557b61986abf608257488da6a80e49116e65bd7b5ec640ab250d6ec3aaec8a6a`. The all-direction initial diameter is in run 47767272057, artifact 16036208331, SHA-256 `0aefd0287ae94eca469bc537eb3dfd0d8dd114cd2a3b2b1788f15d9ba112070d`. The two-axis certificate is in run 47768194432, job 146458166813, artifact 16036652460, SHA-256 `a62e01f914ca2fdf565c513f477e66f560eea8c1d7681c9dd1ddc74b47f2ee99`. The latter includes the complete integer center lists, every finite choice and both polygonal length certificates. [Two-axis run](https://github.com/Rogerhu12/math-research-public/actions/runs/47768194432)
