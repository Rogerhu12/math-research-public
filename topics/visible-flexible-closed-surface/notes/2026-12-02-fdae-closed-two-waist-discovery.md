# A closed torus with independently prescribed cylindrical waists and a first fixed-metric continuation

**Numerical evidence and exact geometry.** This is the actual discovery/fixed-metric chain. The final 170-coefficient field now has its own complete marked geometry and normal tube in [R9002](../results/R9002-closed-two-waist-torus-geometry-and-elliptic-branch.md). That result also proves that its C² neighborhood cannot contain an exact realization of the specified fixed g. The finite-grid refinements below are real, but provide no vanishing-error conclusion. Reproduction sources are in [the session two-waist directory](../Astra-visible-flex-fdae9923-20261202/two-waist/).

## Closed position family

Set $p=.70$, $b=.23$, $H=.11$ and $L=1.90$. In the complex horizontal plane, define the centrally normalized closed curve $C$ by
$$
 C'(u)=ip\exp(iu+ib\sin2u),\qquad C(u+\pi)=-C(u).
$$
The derivative is antiperiodic across $\pi$, so the additive normalization exists and the curve closes. Its tangent turns strictly monotonically through $2\pi$. The inner cylinder $X=(C(u),z)$, $|z|\le H$, has metric $p^2du^2+dz^2$, and curvature radius at least $p/(1+2b)$. The outer cylinder is a concentric circle of radius $r(1)$ and the same vertical height interval.

On $0\le y\le1$ put $\phi(y)=\pi y^2(3-2y)$,
$$
 r(y)=p+L\int_0^y\sin\phi(v)\,dv,\quad
 z(y)=H+L\int_0^y\cos\phi(v)\,dv,\quad
 q(y)=1-10y^3+15y^4-6y^5 .
$$
In the frame $(e_r(u),e_\theta(u),e_z)$ the initial connecting shell is
$$
 X_0(y,u)=(r(y),0,z(y))+q(y)(\Re(e^{-iu}C(u))-p,\Im(e^{-iu}C(u)),0).
$$
Allow Cartesian position corrections in this rotating frame. Radial and vertical components use $w_j(y)\cos(2m u)$ for $m\ge0$, circumferential components use $w_j(y)\sin(2m u)$ for $m\ge1$, where $w_j(y)=64 y^3(1-y)^3 P_j(2y-1)$ and $P_j$ is the ordinary Legendre polynomial. All coefficients are independent. Reflect the completed upper shell across $z=0$ to obtain the lower shell and attach both cylinders.

The four seams identify actual positions and both derivatives. Indeed $q$ has zero first and second endpoint derivatives, $\phi'$ vanishes at the endpoints, and the corrections have zero endpoint two-jets. The meridian velocities at the two cuffs are $+L e_z$ and $-L e_z$. Also $z(1)=H$ by $\phi(1-y)=\pi-\phi(y)$. Cylinder height supplies a regular collar coordinate. Hence this defines a $C^2$ map from a closed torus, independently of immersion or embedding checks for any particular coefficients.

For phases $0\le h\le\pi/2$ use $F_h(y,u)=R_{-h}X(y,u+h)$, with the same prescription on the inner cylinder. The round outer cylinder stays fixed pointwise. If an image-changing family is required, four disjoint, distinct-Hölder-order marker disks can be attached strictly inside the static outer cylinder as in R395. Their metric would be the common static induced metric there. The numerical fields below use an unmarked cylinder. On these actual unmarked images the motion is exactly a rigid rotation, so $\delta_E=0$. A marked successor still requires its own separation, diameter and reach checks.

## Exact material witness for every closed shell

Reflection symmetry gives $C(0)=X>0$ and $C(\pi/2)=iY$ with $Y>0$. Antisymmetry and reflection give
$$
 X-Y=2p\int_0^{\pi/2}\cos u\,\sin(b\sin2u)\,du
 \ge \frac{4pb}{3}-\frac{16pb^3}{105}>.21336885.
$$
Here $\int\cos u\sin2u\,du=2/3$ and $\int\cos u\sin^32u\,du=16/35$ on the displayed interval. The two antipodal material points on the inner cylinder have distances $2X$ and $2Y$ at the endpoint phases. A rigid alignment moving both by at most $d$ implies $2|X-Y|\le2d$, also for orientation-reversing alignments. Thus $\delta_{\rm mat}>.21336885$ for every choice of shell coefficients. The $5\%$ whole-surface ratio would follow from any independently established $D<4.26737$. The exact cylinder has no interior focal distance below $.70/1.46$, but this lower bound applies only to the cylindrical portion.

## Discovery and fixed-metric continuation

The normalized residual uses all three components of the first form. In the moving frame the actual derivatives are $X_y$ and $X_u+e_z\times X$. Reflection makes the mean mixed component zero. At the discovery stage the angular means of $E,G$ are recomputed after each nonlinear change. The two discovery levels therefore concern different metrics. Adding both signed principal-curvature contacts in a simultaneous nonlinear solve yields the following finite-grid results. The Gram column gives the maximum of the spectral norm relative to the appropriate diagonal metric on 63 by 49 independently offset points.

| Real coefficients | Angular/radial counts | Gram | Coefficient SHA-256 |
|---:|---:|---:|---|
| 32 | 2/4 | .03004645084997929 | 7369c8858cb0a08212135b1493b293f9da0ec620f794318af44886e0029e334b |
| 66 | 3/6 | .026878646281349915 | 0077e35ff34503f2745bd719d5503f66f77346312b9d914eab12e796ed85ff70 |

Without the curvature contacts the 66-coefficient field reaches .02458132, but sampled $|k|=5.12098$ and a known outer-circle diameter $2r(1)\simeq3.24708868$ give a product of about 16.63. That field cannot supply positive numerical evidence for $10\%$ reach. The curvature-restored 66-coefficient field gives sampled $|k|=2.88761$ and sampled $2\max|X|=3.39392$. These observations do not prove a bound on reach or diameter.

Fix once and for all the two angular means induced by the curvature-restored 66-coefficient field on both reflected shells, plus the prescribed cylindrical metrics. The generator evaluates the analytic cylinder by the absolutely convergent Bessel expansion with indices $-14$ to $14$ in floating point. At this numerical truncation the 61-point periodic angular mean is exact in exact arithmetic for the resulting finite trigonometric polynomial. The ideal analytic cylinder differs by the discarded Bessel tail. No subsequent field redefines the reference metric.

The first fixed-target nonlinear fit has 112 real coefficients (4/8), 41 actual evaluations, and coefficient SHA-256 9778936cce94b04fcd6a635b19e9312af3f852287e4f369cb5263546fc3f81a4. On the original independent grid its relative peak is .025732375248801176. Next, a 153-coefficient (5/9) contact solve keeps the 18 by 14, 23 by 18, 31 by 24 and 63 by 49 grid families, adds 37 by 27, and minimizes the true spectral contacts by constrained linear programming with a nonlinear line search. Five accepted steps lower the joint maxima from .02573237525 to .02362422528, .02078500426, .01936900953, .01851886110 and .01742380878. Its coefficient SHA-256 is 472b0ed38af6c05c019c61914eacffa493a0086b248d0682f63a0141e317ce6f. A separate 71 by 53 offset grid exposes a maximum .017457228938808897 and $|k|=2.88254077012$, which the following layer retains.

A fourth actual layer releases ten radial modes at the same five angular harmonics, for 170 nonzero-coordinate slots. It retains the previous five mesh families and the 71 by 53 audit grid. Nine accepted physical steps lower the joint peak to .015140021406617491. The new 83 by 59 offset grid reports .015137256046843513 and $|k|=2.88520498169$. The coefficient digest is e4d7446353dc167f2885ff152104815f77396acd90d8badf888b95d636134954. This is still more than four orders above one part per million.

### Whole-surface diameter and material certificate for the 170-coefficient field

The exact rational audit `diameter_bound.py contact10.npz` pays $D\le3.961$ and therefore $\delta_{\rm mat}/D>.053867$ for the 170-coefficient closed map. This audit uses the ideal curve defined by the exact tangent equation, together with the selected binary coefficients as exact dyadic rationals. It includes the upper and reflected lower shells, both cylindrical portions and every longitude.

Indeed $C(u)-p e^{iu}$ is antiperiodic over $\pi$ and its derivative has norm at most $p b|\sin2u|$. Integration over a half-period gives $|C(u)-p e^{iu}|\le pb$. Also $\phi(1-y)=\pi-\phi(y)$, and on the first half $\sin\phi\le\phi$. Hence the positive meridian radius is bounded via $\int_0^y\phi=\pi(y^3-y^4/2)$ up to $y=1/2$. Beyond that use both the reflected full integral bound and the first-half bound plus $y-1/2$. The height satisfies $H\le z(y)\le H+L\min(y,1-y)$. All upper evaluations take $\pi<22/7$.

On each of 512 equal rational cells, write each correction component as a sum of angular harmonics, with individual scalar polynomial coefficients $a_m(y)=\sum_j c_{jm} w_j(y)$. At the cell midpoint evaluate all Legendre recurrences exactly. The elementary $|(64y^3(1-y)^3)'|\le12$, the Markov inequality $|P'_j|\le j^2$ on $[-1,1]$, and $|P_j|\le1$ yield $|a'_m|\le\sum_j|c_{jm}|(12+2j^2)$. Thus the sum over harmonics of midpoint absolute values plus their half-cell derivative radii bounds each component throughout that cell for all angles. The monotone weight $q$ supplies the bound $q(y_{\rm left})pb$ for each of the two horizontal source corrections. The sum of squared component bounds encloses the squared position norm in that cell. The cylindrical bounds are $(p+pb)^2+H^2$ and $r(1)^2+H^2$. Exact rational comparison on all cells, worst upper shell cell 406 with zero-based numbering, gives $4\sup|X|^2\le(3961/1000)^2$. Combining it with the exact $X-Y$ above proves the stated material ratio. The calculation proves a ratio for the actual selected map independently of the pending embedding and reach questions.

The fixed rotational phase law transfers every global angular estimate to all times analytically. Evaluation on finitely many sampled longitudes and latitudes remains a finite-grid measurement. The subsequent R9002 pays the complete normal tube and sharper diameter; whole-domain Gram and vanishing-error refinement remain unproved, and the local exact-realization obstruction is now explicit.

## Reproduction

Use Python with NumPy 2.3.5, SciPy 1.17.0, and one BLAS thread. The three retained scripts are the generator, fixed-contact continuation and exact diameter check. Coefficient hashes above refer to little-endian double coefficient vectors, with indices ordered by radial degree, angular harmonic, and Cartesian component. Do not commit generated arrays.

```sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
python torus_pilot.py --output curved.npz --max-nfev 70 --curvature-weight 1
python torus_pilot.py --max-nfev 50 --curvature-weight 1 --fixed-reference curved.npz --level 4,8,31,24 --output fixed84.npz
python fixed_contact.py --reference curved.npz --parent fixed84.npz --output contact.npz
python fixed_contact.py --reference curved.npz --parent contact.npz --output contact10.npz --radial 10 --angular 5 --include-prior-audit --steps 9 --trust .002
python diameter_bound.py contact10.npz
```
