# R1491 — one closed two-window sphere with exact meridian balance, macroscopic material separation and a continuous normal tube

**Status.** There exists an exactly specified C² embedded sphere with two circular cylinder windows, two reflection meridians of exactly equal proper length, diameter \(D<3.185143858\), and reach at least \(319/1000\). A quarter-arclength material shift has displacement modulo every Euclidean rigid motion greater than \(0.20649575D\). The construction and all geometric bounds hold on the same continuous parameter box containing the exact balancing root. A common-metric, image-changing movie remains open.

This is a new rationally specified input. Neither a floating balancing root nor any later physically corrected shoulder is substituted for it. In particular the later \(\sigma=-.695477\ldots\) word is outside this certificate.

## 1. The actual closed map

All terminating decimals in the formulas denote rationals. Put \(S=\pi/2\). Define
\[
J(t)=\begin{cases}0&t\leq0,\\35t^4-84t^5+70t^6-20t^7&0<t<1,\\1&t\geq1,\end{cases}
\qquad I(t)=\int_0^t J(v)\,dv.
\]
Thus \(I=0\) on the left, \(I=t-1/2\) on the right, and \(J(1-t)=1-J(t)\).

The waist normal angle is \(0\leq\phi\leq S\). Set
\[
l=.44,\quad h=2.45,\quad \epsilon=.008,\quad w_0=.07,\quad
\theta=S(h-1)/(h-l),\quad b=\theta+w_0,
\]
\[
\mu={\theta-\epsilon b/2\over1-\epsilon},\quad d_0=b-\mu,\qquad
\rho(\phi)=l+(h-l)\left[(1-\epsilon)J\!\left({\phi-\mu+d_0\over2d_0}\right)
+\epsilon J(\phi/b)\right].
\]
Its quadrant integral is exactly \(S\). Define
\[
q(\phi)=\int_0^\phi\rho(v)\,dv,\quad
\Gamma_x(\phi)=\int_\phi^S\rho(v)\sin v\,dv,\quad
\Gamma_y(\phi)=\int_0^\phi\rho(v)\cos v\,dv .
\]
The two planar reflections complete a strictly convex, regular, closed waist. Its speed is \(\rho>0\), so \(q\) is its true arclength, with full period \(2\pi\). The constant-radius portions around the two short-axis marks have radius \(h\) and width
\[
W=2h(S-b)>1.8014105077584754>S.
\]

Put \(\lambda=-.10\) and \(\chi=(1-\lambda)\phi+\lambda q(\phi)\). Since \(1-\lambda+\lambda\rho>0\), this is a global azimuth preserving both reflection axes. For \(0\leq\alpha\leq S\), put
\[
E=.006,\quad d=.16,\quad
\psi={Sd\,I((\alpha-E)/d)\over S-E-d/2},\quad
x=\sin\psi,\quad c=\cos\psi,
\]
\[
R=c(1+.7x^2+.2x^4),\quad o=Rc^4,\quad b_0=R(1-c^4),\quad
u=\sigma x^2c^3,\qquad -.35\leq\sigma\leq-.30.
\]
With \(w=19/16\), the actual Cartesian map is
\[
F_{xy}=o\Gamma+b_0(\cos\chi,\sin\chi)
+u\big(\cos\chi(1+2w\sin^2\chi),-\sin\chi(1+2w\cos^2\chi)\big),
\]
\[
F_z=1.58\sin\alpha-.265xc^2+.15xc^2(1-1.15x^2)\cos(2\chi).
\]
Complete by both planar reflections and equatorial reflection. On \(\alpha\leq E\), this is precisely the waist translated vertically. Thus the two circular subarcs give actual circular cylinder patches, with a common exact straight cylinder collar.

At the pole, \(\psi\) is affine in \(\alpha\), ends at \(S\), and \(c/\cos\alpha\) has a positive smooth even radial extension. The non-\(\Gamma\) terms have the usual compatible Cartesian polar harmonics. The \(\Gamma\) remainder is order five times a C² angular field, hence has zero Cartesian two-jet. The polar tangent is a positive horizontal isomorphism. The cylinder gives the equatorial matching. This proves a closed connected C² material domain; regularity and injectivity of the remaining shoulder are established below by the continuous certificate.

## 2. An exact balancing root, not a numerical replacement

Let \(L_0(\sigma)\) and \(L_1(\sigma)\) be the true proper lengths of the two northern reflection meridians, each from its waist axis mark to the pole. Their horizontal coordinates are respectively
\[
o\Gamma_x(0)+b_0+u,\qquad o\Gamma_y(S)+b_0-u,
\]
and their heights are \(1.58\sin\alpha-.265xc^2\) plus or minus \(.15xc^2(1-1.15x^2)\). The kernel integrates the difference of their actual Cartesian speeds.

The complete interval budgets enclose
\[
L_0(-.35)-L_1(-.35)\in[-.005697554722225107,-.004308216588077408],
\]
\[
L_0(-.30)-L_1(-.30)\in[.008480527461360415,.009845383681612689].
\]
Continuity and the intermediate value theorem give some exact \(\sigma_*\in(-.35,-.30)\) with \(L_0=L_1\). On the embedded surface these mirror curves are geodesics: they are fixed curves of intrinsic reflection isometries. No uniqueness of \(\sigma_*\) is required.

## 3. Continuous diameter and the full Euclidean material quotient

For every point and every \(\sigma\) in this same interval the complete coordinate cover gives
\[
|F_\sigma|<3.185143858/2,\qquad D_\sigma<3.185143858.
\]
The same waist primitive enclosure gives
\[
\Delta=\Gamma_x(0)-\Gamma_y(S)
\in[.6577186982924582,.6585988447073767].
\]
A quarter-arclength shift carries the two opposite first-axis material marks to the two opposite second-axis marks. Their source and target chord lengths differ by \(2\Delta\). If any \(A\in E(3)\), including an orientation-reversing motion, matched both marks with error at most \(e\), the triangle inequality would give \(2\Delta\leq2e\). Consequently
\[
\inf_{A\in E(3)}\sup_p|F_\sigma(\kappa p)-AF_\sigma(p)|
\geq\Delta>0.20649575D_\sigma.
\]
This uses actual labeled chords and a continuous upper bound on the initial diameter, not a point-cloud diameter.

One can extend \(\kappa\) through a smooth shift \(q\mapsto q+tS\zeta(\alpha)\), with \(\zeta=1\) near the waist and zero near the poles, matched across the equator. This gives a strong spatial-C² material rechart movie with the same image and tube at every time. It does not supply the required fixed metric away from the shift collar, and its image quotient is zero. It is only an explicit realization of the material-separation statement.

## 4. The full normal-tube implication

We give the global argument, because absence of focal points by itself is insufficient. Let \(F:S^2\to\mathbb R^3\) be a C² immersion with continuous unit normal \(N\), and suppose, uniformly,
\[
F\cdot N>\tau>0,\qquad I+\tau II>0,\qquad I-\tau II>0
\]
as quadratic forms, where either consistent sign convention for \(II\) gives the same two tests. The eigenvalues imply \(\tau|\kappa_i|<1\). Thus every offset \(F_t=F+tN\), \(|t|\leq\tau\), is an immersion with the same oriented normal. Moreover \(F_t\cdot N>0\).

Radial projection \(F_t/|F_t|:S^2\to S^2\) is therefore a local diffeomorphism. Its compact domain makes it a covering of the whole target sphere, and simple connectedness makes it a diffeomorphism. In particular every offset is embedded. More is true. On a fixed unit ray write \(F_t(p_t)=r_t v\). Differentiating and taking the scalar product with \(N(p_t)\) gives
\[
r_t'={1\over N(p_t)\cdot v}>0.
\]
The tangent derivative contributes zero. Hence the offsets meet each ray in strictly ordered points, and the entire normal map \((p,t)\mapsto F(p)+tN(p)\) is injective on \(|t|\leq\tau\). A point at distance less than \(\tau\) from the compact surface has a nearest point, and its displacement is normal. Injectivity gives a unique nearest point. Therefore reach is at least \(\tau\). This also establishes the initial embedding without a separate point-cloud check.

## 5. One full continuous certificate for all balancing parameters

Take \(\tau=319/1000\). The certificate covers each of
\[
[-.35,-.3375],\ [-.3375,-.325],\ [-.325,-.3125],\ [-.3125,-.30].
\]
Ordinary patches cover \(0\leq\alpha\leq23/16\). The genuine polar coordinate \(v=\cos\psi\) covers \(0\leq v\leq.16\); at the ordinary cutoff its upper bound is .14054999656228864, so the patches overlap.

The ordinary frame rotates already differentiated Cartesian vectors by the waist normal angle. If \(d_\chi=1-\lambda+\lambda\rho\), the exact first two waist derivatives in that frame are
\[
\Gamma_\chi=(0,\rho/d_\chi),\qquad
\Gamma_{\chi\chi}=(-\rho/d_\chi^2,(1-\lambda)\rho_\phi/d_\chi^3).
\]
No numerical cancellation is used for the exact cylinder. The polar frame is \(A=F_v,V=F_\chi/v\); representative second derivatives are
\[
F_{vv},\quad (F_{v\chi}-F_\chi/v)/v,\quad
(F_{\chi\chi}+vF_v)/v^2.
\]
The subtracted terms are tangent and leave \(II\) unchanged. Horizontal terms are explicit \(v^k\) times angular fields for \(k=1,3,5,7,9\). The degree-one field is a constant circle, so its apparent second-derivative singularities vanish identically. The height is
\(1.58\cos(\arcsin(v)/\mathrm{vel})+v^2f(v^2,\chi)\), with \(\mathrm{vel}=S/(S-E-d/2)\). The inequalities \(1\leq\arcsin(v)/v\leq(1-v^2)^{-1/2}\) and \(\cos a\leq\sin a/a\leq1\) supply finite enclosures at the pole itself.

With the correctly oriented raw normal \(n\), each box checks
\[
F\cdot n-\tau|n|>0
\]
and both diagonal entries and determinant of
\[
|n|\,\begin{pmatrix}A^2&A\cdot V\\A\cdot V&V^2\end{pmatrix}
\ \mathbin{\pm}\ \tau
\begin{pmatrix}F_{11}\cdot n&F_{12}\cdot n\\F_{12}\cdot n&F_{22}\cdot n\end{pmatrix}.
\]
These are exactly the preceding support and focal hypotheses in a regular frame.

Native run **48305662326**, job **148309295256**, completed the original four-parameter-box, maximum-depth-20 budget naturally: **649402** tested boxes, **324086 ordinary + 871 polar accepted leaves**, **zero undecided**. The minimum certified support numerator was **.00020644073078401735**; the minimum of all tested positive focal principal minors was **1.8504862073220752e-7**. The complete 344-byte terminal return has SHA256 **546661e1520f9ccf6b74a31512758aeb9b19322f4c535b66ec6dc066da81a18a**. Thus the same exact balancing sphere has
\[
\operatorname{reach}(F_{\sigma_*})\geq.319>.1D_{\sigma_*}.
\]

## 6. Arithmetic, complete budgets and reproduction

The no-dependency balance kernel uses the original full budgets: 8192 angular primitive cells, 32768 meridian cells at each parameter endpoint, and a 512×512 position cover over the whole parameter box. The root session independently executed that entire budget and obtained the same signed endpoint, diameter, window and material bounds. The tube kernel uses 32768 primitive cells and the adaptive complete covers above; the root session read both complete source files and the full native terminal log.

Each elementary interval operation expands endpoints by \(2^{-47}(1+|x|)\); all operands are bounded far from overflow. Square roots are independently checked by interval squaring. \(S\) is enclosed using 30 alternating terms in \(8\arctan(1/5)-2\arctan(1/239)\), with the one-sided first omitted term. Sin/cos endpoints use degrees 29/28 with a symmetric \(10^{-23}\) remainder on the bounded quadrant. Monotonicity and the exact dyadic subdivision fractions enclose entire cells. No sampled quadrature value is substituted for a continuous bound.

Whole pure-source objects in this repository:

- **ba480a58884bfe77387229b9455e824f3a8cb99e**, 11942 bytes: complete original proof and \`double_window_balance_certificate.js\`.
- **c8907247b19bda3dc2bd9dac9cf4952633574975**, 14486 bytes: \`balance_arithmetic.js\`, \`whole_window_focal.js\`, and the complete polar/interval algorithm.
- **f712c3d4ed9f8e37bff0abcd0e593a8b303af682**, 21129 bytes: actual new mother source and its finite search history, not used in place of the continuous proof.

After materializing the complete source objects with their stated Git blob identities, run \`node double_window_balance_certificate.js\` and \`node --max-old-space-size=3400 whole_window_focal.js\`. Full terminal returns and source identities remain accessible through the native run. Runtime subdivision arrays are not repository inputs.

The result supplies one common closed geometric receiver with both exact windows, exact mirror balance, strict material amplitude and a strict normal tube. It does not establish a fixed-g moving isometry, a positive image quotient, 1ppm all-time Gram control, or the same-input \(10^{-11}\) refinement.
