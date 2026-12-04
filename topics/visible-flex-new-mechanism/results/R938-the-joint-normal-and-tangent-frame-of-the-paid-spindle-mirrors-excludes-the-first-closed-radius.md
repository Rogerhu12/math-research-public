# The joint normal and tangent frames of the two registered spindle mirrors exclude their first closed radius

**分类　已证负结果，有向实算。** A closed $C^2$ isometric embedding that retains both physical meridians and the complete rational radius specified by field `24607d2200f6386c25d674f78b8e094855a61c868b891e9fee205f6d5a3eb45c`, with the prescribed upper and lower pole heights, cannot have reach at least one tenth of its diameter. One registered latitude already excludes it. The four mirror endpoint displacements, the earlier whole-interval quarter-chord clearance, and a whole-interval bound on the radial tangent displacement are compatible with this exclusion.

The physical meridians start at the stored dyadic positions and heading angles and integrate the stored turning polynomials with respect to physical arclength $s$. The coefficient list in the archive specifies $p$ as a piecewise rational polynomial through $p''$. The two poles are at the stored heights $\pm H$. The quarter has physical length $l=\pi p/2$. All measurements below refer to this mathematical definition. The two shoulder and disk approximations used to choose the initial data have distinct approximation errors.

## A necessary condition on one true latitude

Orient the two orthonormal material tangents by $T=X_s$, $e=X_u/p$ and take $N=e\times T$. Write $\ell,m,n$ for the signed second form in the $(e,T)$ directions. With $y$ physical arclength around the latitude, $K=-p''/p$ and the Gauss–Weingarten equations give
$$
 T_y=(p'/p)e+mN,\qquad N_y=-\ell e-mT .
$$
Use $\Delta$ for terminal minus initial values between the two mirrors, and set $R=\Delta T-(p'/p)\Delta X$. If principal curvatures have magnitude at most $B$, then $|K|\le B^2$ and $|m|\le d=(B-K/B)/2$. The scalar inequality $|R|\le dl$ follows by integration.

On a positive-curvature latitude the second form has one definite sign $\sigma$ on its whole connected circle. Its eigenvalues lie in the interval with endpoints $\sigma K/B$ and $\sigma B$. Thus with $c=\sigma(B+K/B)/2$ the first coordinate row of the shifted shape satisfies $(\ell-c)^2+m^2\le d^2$. The vectors $N_y+c e$ and $T_y-(p'/p)e$ are orthogonal at each point and each has magnitude at most $d$. Integration in one common Cartesian frame therefore requires
$$
 \big\|[\,\Delta N+c\Delta X,\ R\,]\big\|_{\mathrm{op}}\le d l.
$$
For arbitrary curvature sign the unconditional estimate uses the columns $N_y/B$ and $mN/d$, when $d>0$. Their operator norm is at most one. Cases with $d=0$ retain the separate scalar and Gauss tests.

The two mirror tangents are $(\sin\theta_0,0,\cos\theta_0)$ and $(0,\sin\theta_1,\cos\theta_1)$. Increasing angular direction gives $N_0=(\cos\theta_0,0,-\sin\theta_0)$, $N_1=(0,\cos\theta_1,-\sin\theta_1)$. Both coorientations agree with the signed plane normals in the original donor records. In particular $X_{ss}=\theta_i' N_i$ on each geodesic mirror. The signed test uses the first meridian curvature whenever its sign is enclosed away from zero. An uncertain sign requires failure for both choices. Reversing the normal everywhere leaves the operator norm unchanged.

## Directed result on the frozen radius

The lower diameter from prescribed opposite positions was $D_0>2.4121377274691484$. Reach at least $D/10$ would imply principal curvature at most $10/D\le10/D_0$. The reader used an upward enclosure of $10/D_0$, and separately tested the radius $.25$. It integrated both actual mirror positions with bounded midpoint remainders, enclosed the exact $p,p',p''$ on all 816 cells by Bernstein coefficients, and bounded the largest singular value through the two-column Gram eigenvalue. The input data and material stations were the same for both budgets.

| Curvature budget | Lower margin $dl-|R|$, all cells | Lower margin $B^2-|K|$, all cells | Largest tested lower defect from projection of $R$ | Strict lower defect for the joint operator, in units of length |
|---|---:|---:|---:|---:|
| $B=10/D_0$ (upward enclosure $<4.145700258373$) | $.25612697398$ | $7.0734068824$ | $-.1511093310$ | $3.45286624808$ |
| $B=4$ | $.11219971178$ | $5.8865762501$ | $-.0257237243$ | $3.96975530959$ |

The joint witness in both rows is the midpoint of cell 15 in span 0,
$$
 s=\frac{227921062902244775902679998458845}{166153499473114484112975882535043072}
 \simeq .00137175.
$$
The defect is the lower bound on the normalized matrix norm minus $l$. Either positive value gives an exclusion with all intervening surface positions free. The negative numbers for the separately tested projections are lower bounds from a finite search. The scalar margins and Gauss margins are certified over the entire radial interval.

This also excludes any sequence proved to converge to an exact embedding with the stated registered data, material metric and thickness. A single $10^{-6}$ error in the first fundamental form, without a corresponding compactness or derivative argument, is outside this conclusion. The former latitude-length experiment sampled such a finite position. Changing $p$ or either physical meridian changes the hypotheses of the directed exclusion.

## Receipt

[Official workflow 47242149831](https://github.com/Rogerhu12/math-research-public/actions/runs/47242149831), job 144735490037, completed with exit code zero on trigger `d184c6ac9cfada8de141d6361b7793c4a176be64`. Inner arithmetic took 1,939,190,432 ns; the outer receipt covered 2,219,295,935 ns including the inner work. The sole input was the paid 7,646-byte meridian field. No bridge or cap solve, optimization, full-latitude arclength reconstruction or repeat of the earlier 408-cell quarter-chord comparison was performed.

- Reader blob `3d6d27312b98476e5d36f7adbb67649bd1cbcb10`, exact polynomial helper `6ed06bb15cb41ce0eeac6c2b03827893e7ba41d5`, configuration `a448cfeebf1240bbb7752e3b8dc1307940b031e8`, workflow `3957a5242bd7cb24ed0a785ab04c837979685811`.
- [Artifact 15791683014](https://github.com/Rogerhu12/math-research-public/actions/runs/47242149831/artifacts/15791683014), 2,555 bytes, ZIP SHA-256 `5621fd6d23e3c7b0ac290d3332b0ddf52f4213d713d557e5fd44d1e3abc149f4`.
- Configuration SHA-256 `18207db78acffb76c65bd8b2d59ddbe5569f64ae4ac1701ea031a1e3cd2e41d0`.
- `summary.json`, 3,573 bytes, SHA-256 `1a786476ffdac17269d2bd3ee389cf32ad28f0e5a04b6edc2b7e31b3479a8050`.
