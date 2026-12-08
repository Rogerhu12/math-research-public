# A positive material chart at every time of the complete periodic spline torus

At each of the 65 equally spaced times take the fixed $81\times73$ world coordinates of the five-step normal-graph family. Fit the unique periodic cardinal quintic spline that interpolates those floating-point values, then freeze the resulting binary64 coefficients. Apply the same construction to the displacement of its anchored harmonic material chart, including the actual time-dependent material translation. Between consecutive times linearly interpolate the complete coefficient arrays. Write these two explicit maps as $Y_t(x)$ and $U_t(x)=x+d_t(x)$. The material map is $F_t(y)=Y_t(U_t^{-1}(y))$. Both splines are $C^4$ in space and vary continuously in this topology. This specifies a new family at the intermediate times. Its proof uses its own world and chart data.

The raw little-endian world coefficients have SHA256 **31055e5b445c872dc8d88a5406c769f3d82e4dd9e2060543b35ea64547bf2e21**, and the chart coefficients have SHA256 **b2b6be436372b0fcd43c64976fc333f0bab8ea4d03b529fed30c6f1864137281**. Each file is 9,224,280 bytes in $(65,81,73,3)$ order, with the third chart displacement component zero.

## Whole-time material identification

On each periodic cell the six consecutive control values in either direction are converted to Bernstein degree five by rational coefficients. For the basis centered at index $l=-2,\ldots,3$, the coefficient numbered $k$ in the positive unit cell is
$$
 {1\over120}\sum_{j=0}^{3-l}(-1)^j{6\choose j}
              (3-l-j)^{5-k}(4-l-j)^k .
$$
Time has Bernstein degree one. Bounds on the first derivatives follow directly from the control differences. The interval proof adds the two derivatives of the identity map to the derivatives of the periodic displacement. Every time and material cell passed with $\det DU_t>0.473$ and $\|DU_t\|_F<4.256$. Since the displacement is periodic, $U_t$ has degree one. A positive local diffeomorphism of the compact torus with that degree is a global diffeomorphism. Its inverse has differential norm below 10 everywhere. The inverse varies continuously in $C^2$, giving a single registered material torus for the full time interval.

Every Bernstein control of the entire initial world surface was enclosed on all $81\cdot73$ cells. Bounding the diameter of the resulting 212,868 control vectors and using the convex hull property compares the upper squared diameter with the lower endpoint of the squared rational $2658/1000$. Thus $D_0\le2658/1000$ exactly. The outward decimal printout is 2.658000000000019.

## Focal and double-contact criteria

The first spatial proof uses the six genuine Bézier jets at a common space-time cell. In a locally conditioned parameter basis, positivity of both $G+r\,II$ and $G-r\,II$ gives regularity and a focal radius at least $r$. The first pass at $r=2658/10000$ made 7,715,746 tests and certified 3,691,901 leaves. It saved the full addresses of 355,188 surviving cells. The world and material arrays are retained for independent verification.

For a regular compact surface, once every signed focal inequality is strict, the nonlocal obstruction at a smaller radius is a chord perpendicular to both tangent planes. Here is the argument for this particular test. First rule out distinct parameters with zero chord. Compactness then makes the immersion an embedding. For a choice of signed unit normal $N_p$, minimize
$$
 \rho(p,q)={|q-p|^2\over2\langle q-p,N_p\rangle}
$$
over strictly positive denominators. Uniform second-order expansion at the diagonal bounds its diagonal lower limit by the focal radius. At a positive minimum below that radius let $d_T$ be the component of $q-p$ tangent at $p$. Differentiation at $p$ gives $(I-\rho S_p)d_T=0$. Invertibility forces $q-p=2\rho N_p$. Differentiating at $q$ then gives $q-p\perp T_q$. Conversely, the global two signed rolling-ball inequalities bound $\rho$ below. Distinct nearest points at distance less than $r$ would violate one of those inequalities, by expanding their two equal distances to the normal center.

A material rectangle near the diagonal admits a separate test. Enclose the entire straight segment between the two lifted material coordinates in that rectangle. If the symmetric product of the differential at any two points of the rectangle is positive definite, integrating the differential along the segment gives a nonzero chord with positive dot product against the initial tangential direction. This single condition treats distinct arbitrarily close points. The remote pair test uses the actual distance and the four dot products of the chord with the two tangent bases.

[Original whole-time run 48047672293](https://github.com/Rogerhu12/math-research-public/actions/runs/48047672293), job 147412937073, source ced5f3924306022dcd123cc297a4fe2f67ba9083, trigger e90734d5a9fd92759252750a4ce3fcf8a2e25e6b, artifact 16161484349, 15,838,259 bytes, SHA256 **8f459ccdcbcc7ba780a71bc835086dc74b40e08d085f6d6f98e1902818f75a58**. At the end of this first pass the full thickness and common-metric tests remained open. The later sections settle the thickness and the metric lower bound for this registration.

## Completion of both focal inequalities on every space-time cell

Only the 355,188 unresolved addresses of the first pass were restored. On each subcell the two first derivatives and three second derivatives were expressed in the same degree-five Bernstein basis, at both endpoints of its time interval. In one variable the elevated derivative coefficients are $i(c_i-c_{i-1})+(5-i)(c_{i+1}-c_i)$, with the endpoint terms interpreted by their zero factors. This preserves the correlations between all five jets.

Use an orthonormal material frame of the actual midpoint jet. Write $T'=T+E$, $E=AT+bN$, $B$ for the midpoint second form and $D=\delta X_{ij}-\Gamma_{ij}E$ for the covariant second increment. If $\|A\|_F<1$, put $v=\|b\|/(1-\|A\|_F)$. The exact new unit normal has normal component at least $1-v^2/2$ and differs from $N$ by at most $v$. For either sign the new curvature pencil is bounded below by
$$
 I+A+A^\top\ \pm r(B+D\cdot N)
 -r\bigl(\tfrac12\|B\|_Fv^2+\|D\|_Fv\bigr)I.
$$
Here the Frobenius norm on $D$ counts its mixed slot twice. The Gram remainder $EE^\top$ is positive semidefinite. Finite reserves and interval orthonormalization use the same actual midpoint. The linear matrix is tested on every one of its 72 space-time Bernstein coefficients after paying the conservative scalar remainder. Convexity of positive semidefinite matrices passes the certificate to the entire cell, simultaneously in material and time. This specializes the finite six-jet reserve to a spatial and temporal enclosure.

The new pass certified **358,268 positive leaves, zero outstanding**. Together with the preceding leaves it proves that $Y_t$ is an immersion and $|\kappa_i|<1/r$ everywhere for every time, at $r=2658/10000$. The material diffeomorphisms preserve this statement. [Run 48050940401](https://github.com/Rogerhu12/math-research-public/actions/runs/48050940401), job 147424168492, source 977af805c2be8d1c3074d03b98957b632bbe883a, artifact 16162663365, 1,501 bytes, SHA256 **d922519da17f675b45580901aab415c3aad30dd1ceb9515b284476aed6ef9e48**.

The independent pair-cover pass on these same maps visited 39,710,858 hierarchy pairs and 133,969,294 fine cases. It discarded 10,997,953 remote cases by squared distance and 63,982,962 by a signed tangent derivative, and certified 921,945 near-diagonal blocks by integration of the material differential. It saved 8,534,489 remaining addresses. The final section treats them all. [Run 48048866188](https://github.com/Rogerhu12/math-research-public/actions/runs/48048866188), job 147417066888, source 63f6d830e65bbea7990f670d89768c81fb431277, artifact 16162963315, 35,968,014 bytes, SHA256 **4c93dd64e95005b04e4f5db63a31146938954be119336619b438b8b16341135a**.

## Signed motion and a material tensor at a certified inverse point

Both endpoint maps use the same globally invertible chart family above. The actual chosen material labels are rational. For each candidate inverse point the quintic splines and their first derivatives can be evaluated by rational arithmetic on dyadic control coefficients. The residual in the target torus, multiplied by the verified global inverse Lipschitz bound of 10, bounds the position error back in raw material coordinates. The physical first-derivative bound follows from the actual range of the frozen control vectors. After rounding the physical coordinates to integer multiples of $10^{-8}$, the total error per world point is at most $1.402\cdot10^{-8}$.

For each orientation sign, fix nonnegative integer weights on a finite set of material labels. Eliminate translations by weighted centering. For orientation-reversing motions reflect the last coordinate before maximizing over unit quaternions. The maximum alignment term is the largest eigenvalue of the real symmetric four-dimensional quaternion matrix built from the centered cross-covariance. Exact rational positivity of the four leading principal minors of $\beta I-K$ proves the residual bound. Twelve material points for the positive sign and ten for the negative sign give respective lower bounds **0.83369797197** and **1.17078997197**, after deducting the two endpoint position errors. The two material motion bounds exceed $0.31365600D_0$ and $0.44047762D_0$, respectively. A terminal physical chord exceeds 2.79308139552, giving a Hausdorff change modulo every isometry above **0.06754069776** in world length, hence above $0.02541D_0$.

The same map admits a direct common-metric test. At $y=(9793/11000,38379/43000)$ take the fixed material vector $w=(-501250651,498749349)/10^9$. The two exact inverse residuals are below $2.22\cdot10^{-29}$. Rational derivatives and the coefficient-difference Hessian bounds give
$$
 {|D F_1(y)w|^2\over |D F_0(y)w|^2}>2.71203586345.
$$
For this material registration any common relative tensor tolerance must therefore exceed **0.46121210204**. This test keeps both the actual world images and the material chart fixed. The separate eight-step Cartesian family has different images and a distinct measured tensor defect.

[Run 48051543148](https://github.com/Rogerhu12/math-research-public/actions/runs/48051543148), job 147426233568, source eb1bce17ce5daafab92babdc717b101704e6a3e8, artifact 16164110042, 1,812 bytes, SHA256 **c4a8fa3a96cfc127b4b87beebe2b0cfba4edf2dc51283c682e8f02c8a245ffb6**.

## Closing the last remote pairs and the complete normal tube

The remaining material-box pairs corresponded to 236,518 ordered clusters across the 64 time slabs. For a pair of raw parameter rectangles, choose a common continuous lift through the periodic coordinates. Along each straight material segment $x(\sigma)=(1-\sigma)p+\sigma q$, its velocity is $D Y_t(x(\sigma))(q-p)$. A rectangular range table bounds the two diagonal Gram terms and the signed off-diagonal term throughout each traversed range. These interval upper speeds, summed over dyadic subdivisions when necessary, give an upper bound on the true world-surface path length for *all* endpoint choices in the two rectangles and *all* times in the slab. The two parameter-ordered rectangular routes give further valid upper bounds. The test compares with the lower interval endpoint of the exact number $\pi(2658/10000)$.

If any such material path has length below $\pi r$, the intrinsic distance $L$ on the compact immersed torus is also below $\pi r$. A unit-speed minimizing geodesic exists independently of prior injectivity of the world immersion. Its spatial unit tangent turns by at most $s/r$ by the already proved focal bound. Its chord therefore has dot product at least
$$
 \int_0^L \cos(s/r)\,ds=r\sin(L/r)>0
$$
with the initial tangent whenever the parameters are distinct. This excludes a zero chord and excludes a chord perpendicular to both tangent planes.

**All 8,534,489 previously unverified pair boxes pass this strict short-path test. No unresolved material pair remains.** Each passed at the original cluster level. No older hierarchy comparison or focal calculation was repeated. Thus the compact world immersion is injective at each time, hence is an embedding. The quotient argument above then proves both signed global rolling-ball inequalities. In particular
$$
 \operatorname{reach}(F_t(T^2))\ \ge\ 2658/10000
 \ \ge\ D_0/10\qquad (0\le t\le1).
$$
The initial squared diameter was compared against the *lower* endpoint of the square of the exact rational $2658/1000$. The decimal 2.658000000000019 is the outward printout of that rational bound. The degree-one registered closed $C^4$ family therefore satisfies the continuous embedding, material motion, physical image change and global thickness conditions on this one object. Its specified material tensor still has the strict lower error 0.46121210204 above. Constructing the common intrinsic metric requires changes to that registration, to the world images, or both.

[Final whole-time pair run 48051774394](https://github.com/Rogerhu12/math-research-public/actions/runs/48051774394), job 147427034311, source 8432d20a4792df60263148b4cc8933a7e7453201, trigger d29f3781bb8644d32e0bef53e2e12293f52594f4, artifact 16162158954, 843 bytes, SHA256 **cdfa6df064fa3957f902f905380c65eb3ad8a2e4274b15c7b7d16b40d7f622f5**. The initial driver had a compilation-only name conflict and executed zero pair tests. The corrected run used the original stored pair addresses and world-control hashes.
