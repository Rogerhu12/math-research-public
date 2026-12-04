# Strict thickness, diameter, material amplitude and image motion on the archived 2228 sphere

Fix the archived 2286 spline and 2228 multiplier by the two SHA-256s in [the interval input reader](../computations/c9e73f4a_mobile_embedding.py). Use the original exact arclength integral on the rolled disk and its lifting collar; the twenty-point Gauss rule in the floating evaluator approximates this integral. There is a strong closed $C^2$ movie with $D<2.566299$, $\delta_{\rm mat}>.51840466>.202D$, $\delta_E>0$ and all-time reach at least $100000/389666>.1D$. The whole fixed-target metric test and its solver refinement remain open. With $C=3.89666$ the complete unmarked surface has $|\kappa_i|<C$. Here are the definitions and the directed finite verification.

The original whole sphere is embedded by the [published direction-map interval certificate](../notes/2026-12-05-c9e73f4a-mobile-embedding.md), reproduced in run 47438129889, job 145408466296. Its exact coefficient and seam checks are reused here.

**World and seams.** The half-shoulder is a cubic Fourier curve times the archived scalar cubic even-Fourier multiplier, after adding the given rolled correction to the unmultiplied curve. It is enough to check the upper quarter, since the three coordinate reflections preserve the curvature magnitudes. The input reader checks the exact polar rim jets, waist reflection jets and angular parity. The multiplier is constant $1$ to second order at the cap, and has even radial extension through the waist. The true polar disk has principal curvatures $0$ and at most $.58$ in magnitude. Its polar-coordinate origin is evaluated in the developed plane. Thus the shoulder, waist and cap exhaust the closed surface.

**Finite coefficients.** The [packet generator](../computations/c9e73f4a_curvature_packet.py) takes the exact union of the raw and multiplier knots and adds the start/end of both taper and radial-stop pieces. On each of the 59 closed segments rescale $t=l+(r-l)s$. For the endpoint values $v,w$ and the two endpoint derivatives $d,e$ with respect to $s$, the power coefficients are $v,d,3(w-v)-2d-e,2(v-w)+d+e$. They are evaluated with rational de Boor arithmetic and bracketed by adjacent IEEE-754 numbers on export. The width $r-l$ is exported as an independent interval, so even adjacent near-coincident knots are preserved. The quarter angle is partitioned into 64 closed cells. For harmonics through 26 the sine and cosine at each exact cell midpoint are enclosed with 35-digit interval arithmetic. All in-cell trigonometric values follow from angle addition and Taylor polynomials at residual arguments of magnitude below $.42$. The cosine degree-18 and sine degree-19 truncation remainders are bounded by $.42^{20}/20!$ and $.42^{21}/21!$. The scaled degree-18 exponential uses $|x|\le.375$ and error at most $e^{.375}.375^{19}/19!$. All three are below $10^{-24}$; the added $2\cdot10^{-19}$ enclosure covers these truncations in addition to operation-by-operation directed rounding.

**Rolled part.** In the upper quarter let $d,\eta,c$ be the exact binary64 archived parameters printed as `ramp=.02975`, `eta=.017`, `curvature=.58`. Put $v=\mathrm{clip}((z-\eta)/d,0,1)$, $o=(z-\eta-d)_+$ and $F(v)=v^4(5/2-3v+v^2)$. The positive turning angle is $\alpha=cdF(v)+co$. The correction has developed derivatives $J_x'=-\sin\alpha$, $J_z'=\cos\alpha-1$. Differentiating these expressions through order three uses $\alpha'=cS(v)$ and $\alpha''=30cv^2(1-v)^2/d$, with $S(v)=v^3(10-15v+6v^2)$. In the ramp the pointwise primitive is enclosed by integrating $-cdF$ and $-(cdF)^2/2$ exactly and adding their respective nonnegative remainders at most $d(cd/2)^3/6$ and $d(cd/2)^4/24$. The constant-curvature tail is integrated by sine and cosine differences. The two needed integrals are
$$
 \int_0^v F = v^5/2-v^6/2+v^7/7,\qquad
 \int_0^v F^2 =25v^9/36-3v^{10}/2+14v^{11}/11-v^{12}/2+v^{13}/13 .
$$
The radius extension $\rho+\min(x,\rho/8)+b\tanh((x-\rho/8)_+/b)$, using the archived binary64 `radial_stop=.08` for $b$, and the original quintic width taper are composed with this world, including their first three derivative intervals. Where a third derivative jumps, both one-sided values are enclosed. The lifted map is $C^2$.

**Curvature inequalities.** In $(s,u)$ write $S=X_s,T=X_u,N=T\times S$, $g=dX^{\mathsf T}dX$, $B_{ij}=N\cdot X_{ij}$. Once $|N|>0$, both principal curvatures have magnitude strictly less than $C$ iff the two symmetric matrices $C|N|g\pm B$ are positive definite. The [interval checker](../computations/c9e73f4a_curvature_bound.cpp) brackets the leading diagonal and determinant for each sign. It uses outward binary64 interval arithmetic with contraction disabled, checks nonzero area before division, and differentiates the actual trigonometric and cubic products through total order three. A scalar check $f>0$ is accepted either by its direct range or by the mean-value enclosure
$$
 f(s,u)\in f(s_0,u_0)+[f_s]\,(s-s_0)+[f_u]\,(u-u_0)
$$
on its closed box. Here $u$ is the physical angle in radians. This remains valid for continuous piecewise $C^1$ scalar checks with the one-sided derivatives enclosed, by absolute continuity along the coordinate segments. Remaining boxes are bisected without gaps. Every constructed interval and all 15 returned value/derivative intervals are checked for finite ordered endpoints. A depth limit or missing positive range returns failure; it never counts as a proof.

The fifth scalar checked by the same rule is $(2566299/2000000)^2-X\cdot X$; both rational division and squaring are rounded outward. The whole cap also satisfies $|X|^2\le p^2+\rho^2<1.107$, since $0<x\le p<1.048$, $\rho<.086$ and the absolute rolled $z$ coordinate cannot exceed its developed value in magnitude. It follows that the initial unmarked diameter is less than $2.566299$. The locally reproduced full pass covered all 59 segment indices, 160798 tested boxes and 82287 terminal boxes, maximum binary depth 14. Every one of the five lower bounds was strictly positive; the smallest reported accepted bound was $1.114087759975555\cdot10^{-15}$ in the rescaled coordinates. These rows use rescaled coordinate units; their minimum does not measure a principal-curvature gap. The coefficient packet was 1193334 bytes, SHA-256 `cc39260da065e83f9243b9592447b08daa60aaecf30f6dc6c9a1d57854f63224`. The complete 59-row output was 4660 bytes, SHA-256 `ecc6127b14734ccf19a32cfd53dd1e0074e69aafc98d521fca5f543a30499e45`. The generating Python source was 1904 bytes, SHA-256 `1d2b79249d0f96433b230e4d2c7cb6d5e7a166771f88636b20f91e723a2cec3a`; the C++ source was 9450 bytes, SHA-256 `3520fcc6d3223b2ba808be88a07a34d5a300aa8ca996d9d7e8d323e986555987`. The 2335-byte inner-support verifier had SHA-256 `0d08c1ae805453daac64ec2160a2cff94e2a430d8b77325be61e986a52d59576`.

With [the complete inner support check](../computations/c9e73f4a_inward_support.py), $A=\mathrm{diag}(a,1,1)$, $a=$ binary64 `0x1.398cfc3eb92fcp-2`, $R=.25663$, the whole surface obeys $(A(X-Rn))\cdot n>.0023$. The checked minimum was $.0023115623656491386$, with true pole lower bound $.2382203779825215$. Since $n^{\mathsf T}An\le1$, [R723-A](R723-directional-normal-flow-support-reach.md) gives
$$
 \operatorname{reach}(X)\ge \min(R+.0023,1/C)=100000/389666>.256630037 .
$$
This conclusion includes all near, far, reflected and cap-to-shoulder pairs.

## A single marked material movie

Use the original common material angle on the two mirrored halves and in the true polar disks; in disk Cartesian coordinates its shift is the ordinary planar rotation. The native circle action $\psi_\tau:(t,u)\mapsto(t,u+\tau)$, with the analogous disk formula, is smooth across the native latitude seams and at the poles. Thus $X\circ\psi_\tau$ is strongly $C^2$-continuous for $0\le\tau\le\pi/2$. The same conclusions below apply to any other strong material action that agrees with the native rotation on the positive polar core and takes the same waist antipodes to one another at quarter time. These two conditions must be checked if changing the material action.

On the physical positive pole $x=p$ the disk $r<\eta$ is exactly planar. Use the three centers and radii $(.004,0;.0006),(0,.004;.0007),(-.003,-.002;.0008)$ in its physical $(y,z)$ coordinates. They have disjoint support in $r<.01$. On that core replace the material plane by $(p-B(q),q)$, with $B=10^{-8}\sum_i(1-|q-q_i|^2/r_i^2)_+^{5/2}$. Rotate this graph rigidly through the native angle at time $\tau$, agreeing with $X\circ\psi_\tau$ on an open collar. This defines the entire closed material map $F_\tau$ in every phase, strongly continuously in $C^2$. Inward normal segments of length at most $10^{-8}$ lie in the original closed body by the unmarked tube. Convex hull therefore gives $D_{\rm marked}\le D_{\rm unmarked}$.

For each graph profile the maximum slope is at most $(15\sqrt3/16)10^{-8}/r_i<.0000271$. Its Hessian norm is at most $5\cdot10^{-8}/r_i^2<.139$: the unit-scale radial and tangential eigenvalues are $5(4v^2-1)\sqrt{1-v^2}$ and $-5(1-v^2)^{3/2}$ for $v\in[0,1]$. The graph principal curvatures are bounded by the same Hessian norm. On the transported cores $n_x\ge(1+.0000271^2)^{-1/2}$ and $|n_\perp|\le.0000271$. In particular $n^{\mathsf T}An\le .3063+.0000271^2$. As $p>1.047$, throughout the changed patch
$$
 (AX)\cdot n-R\,n^{\mathsf T}An
 \ \ge\ .3062(1.047-10^{-8})(1+.0000271^2)^{-1/2}
          -.01(.0000271)-.25663(.3063+.0000271^2)>.23.
$$
All unchanged points retain their already enclosed support and curvature. [R723](R723-directional-normal-flow-support-reach.md) therefore gives the same $\operatorname{reach}\ge100000/389666$ for the whole marked movie, including every mixed near or far pair.

The exact archived waist-axis bounds from the input reader are $a>1.11260911$ and $b<.59420445$. The quarter phase interchanges the two antipodal waist pairs whose distances are $2a,2b$. For any $Q\in E(3)$ and supremum material error $e_Q$, the original pair’s aligned endpoints differ from its time-quarter endpoints by at most $e_Q$ each. Hence $2e_Q\ge 2a-2b$ even for reflections, and $\delta_{\rm mat}>.51840466$. The diameter bound above now gives $\delta_{\rm mat}>.202D_{\rm marked}$ and $\operatorname{reach}>.1D_{\rm marked}$.

Each original image is $C^{2,1}$; its finitely many smooth pieces have matching second jets and bounded one-sided third jets. The three new graph rims are exactly the failure locus of image $C^{2,1}$ regularity, since the transverse second derivative has nonzero square-root leading term there. Their unequal radii force the three centers to match individually under any endpoint congruence. The centers are noncollinear, so this congruence would restrict to the native quarter-turn on the plane $x=p$, allowing also composition with reflection through that plane. Both choices send $Q_0=(p,-\eta,0)$ to $(p,0,\pm\eta)$. The former has a planar image neighborhood; every neighborhood of the latter contains a rolled point of nonzero principal curvature, since the prescribed curvature ramp is strictly nonzero immediately beyond $|z|=\eta$. All three markers miss these neighborhoods. This rules out every endpoint congruence. Compactness of $O(3)$ and bounded translations along any sequence of finite Hausdorff errors imply $\delta_E>0$.

On the transported disk the sole change to each induced first form is the fixed tensor $dB\otimes dB$. Adding that same tensor to a proposed common target $g$ preserves any existing relative spectral error bound. The preceding material, image and thickness conclusions are strict geometry on one movie. They do not supply the required $10^{-6}$ whole-movie fixed Gram bound, its fixed-input refinement, or the corresponding completed mesh delivery. Local proof-run outputs and source identities are recorded above. The separate public Actions reproduction has passed, with its full actual return recorded below.


## Public reproduction entry

The workflow [.github/workflows/visible-larger-c9e73f4a-thick-world.yml](../../../.github/workflows/visible-larger-c9e73f4a-thick-world.yml) is 7711 bytes with SHA-256 `ea366d6f0375cd20a1fe8714ffc90af2e9258fefd7330789e2866a34060b90a2`. It restores both original ZIPs and members by their full SHA-256, enforces the complete tracked topic budget, constructs the packet, and executes the following complete checks with Python 3.12, NumPy 2.3.5 and mpmath 1.3.0:

```sh
python computations/c9e73f4a_curvature_packet.py step3.json shape4.json packet.txt
g++ -O2 -std=c++17 -ffp-contract=off computations/c9e73f4a_curvature_bound.cpp -o whole-bound
./whole-bound packet.txt
python computations/c9e73f4a_inward_support.py step3.json shape4.json
```

It also checks the marker, diameter and material inequalities by exact rational arithmetic. Every radial-piece index must occur exactly once with finite strictly positive bounds. Source identities, the full interval rows and all analytic budgets are kept in the public artifact. The actual complete public return is recorded next.


## Actual complete public return

Commit `fe7015c5136e731c337292e3b2b6e3e11d4bbaae`, [run 47445703598](https://github.com/Rogerhu12/math-research-public/actions/runs/47445703598), job `145434493591`, artifact `15899736976`. The root read the complete 46821-character official log, including every row 0 through 58, and the official artifact metadata. All 59 pieces passed: 160798 tested boxes, 82287 leaves, depth at most 14, smallest positive scalar enclosure `1.1140877599755549e-15`. This is the full partition, including its waist and actual rolled-collar cells. The packet and the complete 4660-byte output have exactly the local SHA-256 identities recorded above.

The independent whole inner-offset run returned support `.0023115623656491386` and true-cap support `.2382203779825215`, using 96 angular cells and 156 radial checks. Exact rational checks gave reach margin `266933/1948330000000` beyond one tenth of the strict diameter bound and material margin `6131/500000000` beyond `.202` times that bound. The marked-patch support bound was `24198535663180559778738171/100000000000000000000000000`. These margins cover the same movie and the fixed marker height `1/100000000`.

The uploaded ZIP is 207572 bytes, official SHA-256 `90e3e9724eb45cc9844154ae4c8e21d443e7fd381be77be398086c9c9f2756c6`. Its manifest records all four complete source hashes given above and these additional full output identities:

| Full artifact member | Bytes | SHA-256 |
|---|---:|---|
| analytic-budgets.json | 370 | `e12b07ae5117e3a1f93613ad34af9cdfd56d4dea621e48036a133d3be3a3e01a` |
| inputs.json | 613 | `aafc87bcd3b661a259dae9540cc9816f132ed8e9b59ad07fd27c549a679b6cf8` |
| inward-support.json | 188 | `45fb5300b03d7c47b233be2af56a23fa922acb385a09586fb03f9cf4008d714b` |

The actual runtime was CPython 3.12.16, NumPy 2.3.5, mpmath 1.3.0 and g++ 15.2.0 with floating-point contraction disabled. The complete untruncated tree census was 199990769 tracked topic bytes at this commit. The archive digest here comes from the official upload and metadata; a separate local ZIP rehash is not asserted. The original fixed-target metric problem, its actual fixed-input refinement and the final complete material meshes remain unresolved.
