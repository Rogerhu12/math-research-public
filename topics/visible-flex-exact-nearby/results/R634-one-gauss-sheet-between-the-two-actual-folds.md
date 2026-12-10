# A single Gauss sheet between the two physical folds

On the closed annulus from one true turning circle to the other the Gauss map is a homeomorphism onto the intervening spherical annulus with smooth interior inverse. The two Gauss rims have spherical distance greater than $.0128$. This holds on the [original body](R634-all-proximal-normals-of-the-physical-two-turn-annulus.md), the [small patch movements](R634-independent-rigid-motions-on-open-patches-of-the-true-two-turn-annulus.md) restricted to small enough parameters and the [modified northern locks](R634-complete-geometric-bounds-on-the-simultaneously-locked-body.md) throughout their terminal profile family.

## Counting sheets at both true edges

Write $U,V,N$ in the increasing-time frame, $a=V(0)\times V(\pi/3)$ of length $\sqrt3/2$ on the original body. Its two normal rims are increasing longitude graphs by the [parallel filling proof](R634-the-true-normal-and-parallel-tangent-frames-fill-both-entire-caps.md). This persists for the small movements using the original fixed axis. The modified locks retain the southern data. On their new northern rim $a\cdot U>.745$ by the original $.75168$ and frame change below $.0058$, so $|a\cdot V|<.445$. With $Q=1/d>1/1.377>.726$ and $|P|<.357$,
$$
 a\cdot(N\times N_\theta)=Q\,a\cdot U-P\,a\cdot V>.382 .
$$
Also $N\cdot(a\times V)=a\cdot U>0$ and $-X\cdot(a\times V)>0$ by the new position test. Thus the winding is one as for $-X$. Write $b_S,b_N$ for the graphs of $a\cdot N/|a|$ in longitude $\varphi$.

For counting only, fill the southern normal rim homeomorphically on the side above its graph and the northern below its graph. Match the given parametrizations, preserving orientation. Their areas are $2\pi(1-u_S)$ and $2\pi(1+u_N)$ by the connection integral of the parallel filling proof, which uses only the frame equations, angular winding and $Q>0$. Here $u=(\log w)'$. The negative annulus contributes $-2\pi(u_N-u_S)$, so the glued map has degree one by signed area (use piecewise smooth fills in graph coordinates). For any nonaxial direction off both graphs its number $m$ of interior negative preimages is therefore
$$
 m=\mathbf1_{z>b_S}+\mathbf1_{z<b_N}-1.
$$
All these preimages are regular, finite by compactness, with sign $-1$. Nonnegativity forces $b_S\le b_N$. Between the graphs there is one preimage and in the exterior none, including at the two poles by the same count.

At each rim use $(t,\varphi)$ coordinates. The sphere form is $d\varphi\wedge dz$ and its pullback is $-k\,dt\wedge d\theta$, $k=u'>0$ inside. Thus $z_t|_\varphi=k/\varphi_\theta$. Equality of the two heights at any longitude would put the short inward segment from the southern rim strictly above both graphs, contradicting the count. The formula also gives simple folds by the simple zeros of $k$. Interior points cannot map to a boundary graph by openness. The continuous bijection on the compact annulus is consequently a homeomorphism.

## Quantitative separation

The shortest spherical segment between the graphs has open part in the intervening region by minimality. Lift by the inverse just proved. In physical units the smaller singular value of $dN$ is at least $|K|/7.5$ by the upper curvature bound in the cited geometry proofs (for the small movements use the strict margin $7.078+.082571<7.5$). Thus along compact interior portions,
$$
 ds_{\mathbb S^2}\ge |K|ds_g/7.5\ge k|dt|/(7.5w).
$$
Pass to the endpoints using $w<1.728$. The distance is at least $(u_N-u_S)/(7.5\cdot1.728)$ even without monotonicity of lifted time.

The southern join of [R494](R494-complete-geometry-transfer-to-the-final-phase-corrected-threefold-scalar.md) has reference radius $1$ and slope $\sqrt{1-.998^2}$. The log-radius and slope changes are below $.000005670,.000061756$ with further R607 changes below $3.1\,10^{-12},6.03\,10^{-10}$ by the [original scalar comparison](../notes/2026-12-10-e68bc6c3-R634-a-bare-reference-comparison-for-the-closed-physical-middle.md). The slope decreases before the first root over less than $.040$ in conformal time. Hence $u_S<.064$, $w_S<1.004$. In both northern comparisons $w_N>1.44$. The time length is less than $1.562$ since the southern turn is above $4.6714$ and the latest northern time below $6.23+.00131$. Thus
$$
 u_N\ge\frac{\log(w_N/w_S)}{t_N-t_S}>\frac{\log(1.44/1.004)}{1.562}>.230,
 \qquad \frac{.230-.064}{7.5\cdot1.728}>.0128 .
$$

On this open normal annulus put $h(n)=-n\cdot X(n)$. Differentiating gives $X=-\nabla h-hn$ and $\nabla^2h+hI$ equal to the inverse shape in the common tangent plane. Its signature is indefinite. The value and gradient extend continuously over the closed annulus. If the required two positive disks match, their normal maps cover their own spherical regions simply by the same boundary degree count. The overlap then has three spatial branches with matching value and gradient at each corresponding fold. The auxiliary fills above give no positive spatial branch.
