# Distances from one interior point to both hard rims constrain every rotational registration

**Proved.** Let a closed embedded $C^2$ sphere $S$ have reach at least $r>0$. Let $C_0,C_1$ be disjoint smooth embedded circles, and let $p$ lie in the open annular component between them. Suppose this annulus has a material identification with $0\le s\le L$, $u\in\mathbb{R}/2\pi\mathbb{Z}$ taking its two rims to the two end latitudes. Assume the induced metric $I$ is between $(1-\varepsilon)g$ and $(1+\varepsilon)g$, where $g=ds^2+P(s)^2du^2$, $P>0$, and $0\le\varepsilon<1$. The complete extremization below needs no angular registration on either circle. Write $a=\sqrt{1-\varepsilon}$ and $b=\sqrt{1+\varepsilon}$.

Choose any finite chain $p_0,\ldots,p_N$ on the sphere, with $p_0\in C_0$, $p_N\in C_1$, and $d_j=|p_j-p_{j-1}|<2r$. The chain points need not lie on the same material meridian. Define
$$U=\sum_j2r\arcsin(d_j/(2r)).$$
The metric-distortion theorem of Jean-Daniel Boissonnat, André Lieutier and Mathijs Wintraecken, *The reach, metric distortion, geodesic convexity and the variation of tangent spaces* (2019), Theorem 1, gives $d_S(p_0,p_N)\le U$. The function $s$ on the annulus, extended as a constant on each complementary cap, is globally $1/a$-Lipschitz in intrinsic distance. Indeed its gradient bound applies within the annulus, while each excursion into a cap starts and ends at the same value. Equivalently, every crossing contains a subarc from one rim to the other within the closed annulus. Thus $aL\le U$. Independently, the two arcs of the material meridian through $p$ join $p$ to the respective circles at a total $I$-length of at most $bL$. [Published proof of the metric-distortion theorem](https://doi.org/10.1007/s41468-019-00029-8).

Hence
$d_S(p,C_0)+d_S(p,C_1)\le (b/a)U.\tag{1}$$

For $X\in C_i$ let $T_i(X)$ be the unit conormal tangent to $S$ and pointing from $C_i$ into the annulus. Put $D=p-X$, $d=|D|$, and, for any unit world vector $w$, set
$$\theta=\arccos(w\cdot T_i(X)),\qquad
m=\min(d,r\theta),\qquad
A_r(\theta,d)=m-r[\sin\theta-\sin(\theta-m/r)].$$
For any choice of nonempty direction sets $W_i(X)$, including choices varying discontinuously with $X$, define
$$H_i(p)=\inf_{X\in C_i}\max\left\{|p-X|,\ \sup_{w\in W_i(X)}\big[w\cdot(p-X)+A_r(\arccos(w\cdot T_i(X)),|p-X|)\big]\right\}.$$
Then the following necessary inequality holds for every admissible radial profile and every angular boundary identification,
$$H_0(p)+H_1(p)\le (b/a)U.\tag{2}$$

For the proof take a shortest geodesic on the entire closed surface from $C_i$ to $p$, parametrized at unit speed. Its length is positive. First variation with a free initial point on $C_i$ makes its initial velocity perpendicular to that circle. Its initial velocity enters the annular side. A start toward the cap side would require a later crossing of $C_i$ to reach $p$, and deleting that prefix would shorten the path. This argument allows later visits to the other cap. Reach at least $r$ gives ambient geodesic curvature at most $1/r$. At arclength $t$ the velocity therefore makes angle at least $(\theta-t/r)_+$ with $w$. Integrating the projected velocity gives the lower bound $w\cdot D+A_r(\theta,d)$ on the geodesic length, since its length is at least $d$. At the minimizing initial point this holds simultaneously for every chosen $w$. Taking the infimum over the entire circle and using (1) proves (2). The integral definition of $A_r$ shows it is nondecreasing in both $d$ and $\theta$ on their stated ranges.

**Tolerance in world positions.** Let a test anchor move by at most $\delta$ while remaining in the annulus, with both hard boundary geometries fixed. For each rim cell with center position $X$, position radius $e$, center conormal $T$ and conormal angle radius $\alpha$, set
$$d_-=(|p-X|-e-\delta)_+,\qquad
h_- =\max\left(d_-,\ \sup_{w\in W}\big[w\cdot(p-X)-e-\delta+
 A_r((\arccos(w\cdot T)-\alpha)_+,d_-)\big]\right).$$
The minimum of these lower bounds over a complete cover of the rim is valid for the moved anchor. If the chain endpoints stay on their selected hard rims and each other chain point moves by at most $\delta_j$, replace $d_j$ by $d_j+\delta_{j-1}+\delta_j$. The resulting right side of (2) remains valid whenever every enlarged edge is shorter than $2r$. Consequently a strict reversed inequality rules out every closed completion retaining these positional neighborhoods, the specified two rims and the stipulated lower reach. It does not require closeness of the interior normals or a common labeling of the anchor. A rigorous exclusion uses an upper estimate on the crossing chain and lower estimates over both entire rims. Sampling the rims gives an upper estimate of the nearest-rim distance.
