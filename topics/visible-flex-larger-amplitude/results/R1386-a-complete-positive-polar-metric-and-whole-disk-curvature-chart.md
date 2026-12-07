# R1386. A complete positive polar metric at the first positive cut of the wide-waist shoulder

The wide-waist shoulder diagnostic at $s=.635968087$ has circumferential radius about $.99018177$, slope $-.45005$ measured **outward from the pole**, and intrinsic curvature $.06391903$. The following formula applies to the entire box
$$.990\le r_b\le .991,\qquad -.451\le p_b\le-.449,\qquad .063\le K_b\le.065.$$
It gives a smooth positive radial disk with those exact intrinsic boundary data. A genuine section of the shoulder uses its own unrounded values. The three displayed decimals select the reproducible numerical example below.

Put $A=\arccos p_b$, $q_b=\sin A$, $d=.35$, and $\rho_b=q_b/(r_bK_b)$. Write $S(u)=\beta(u)/(\beta(u)+\beta(1-u))$ for the smooth increasing step, with $\beta(u)=0$ at $u\le0$ and $\exp(-1/u)$ otherwise. Define
$$P(\alpha)=1-S((\alpha-.085)/.015),\qquad
 B(\alpha)=S((\alpha-A+.003)/.002).$$
Over $0\le\alpha\le A$ set
$$I=\int P\cos\alpha\,d\alpha,\quad
 J=(\rho_b-d)\int B\cos\alpha\,d\alpha,\quad
 c=(r_b-dq_b-J)/I,\quad
 \rho=d+cP+(\rho_b-d)B.$$
All integrals without limits here run from $0$ to $A$. With $s$ the outward meridian arclength, define
$$r(\alpha)=\int_0^\alpha\rho(t)\cos t\,dt,\quad
 z(\alpha)=\int_0^\alpha\rho(t)\sin t\,dt,\quad
 s(\alpha)=\int_0^\alpha\rho(t)\,dt,\qquad
 g=ds^2+r(s)^2d\theta^2.$$

The elementary bounds $.892<q_b<.894$, $d<\rho_b<14.35$, $I\ge\sin(.085)>.0848$ and $-.003(.451)(14.5-d)<J<0$ give $0<c<8.24$. Both inequalities for $q_b$ follow by squaring. The estimates $\sin(.085)>.0848$, $\sin(.10)>.099$ and $\tan(.10)<.101$ follow from $t-t^3/6\le\sin t\le t$ and $\cos t\ge1-t^2/2$. In particular $s$ is a strictly increasing smooth parameter. From $0$ to $.085$ the meridian lies on a sphere of radius $d+c$ and has a smooth regular pole. The difference $r-d\sin\alpha$ gains only the nonnegative pole-bump integral until $A-.003$. On the final negative-cosine interval it decreases to $r_b-dq_b>0$. Thus $r\ge d\sin\alpha>0$ throughout the punctured disk. Strict increase of $z$ there and polar regularity give an embedded surface of revolution. Its principal curvatures have magnitudes $1/\rho$ and $\sin\alpha/r$, both at most $1/d=20/7$. Its intrinsic curvature is $K=\sin\alpha/(\rho r)>0$.

In fact $K>.013$ on the whole disk. Up to $.10$ one has $\rho<8.59$ and $r\le8.59\sin\alpha$. On the intermediate interval $\rho=d$, $\sin\alpha>.099$. On the terminal interval $\rho<14.5$, $\sin\alpha>.892$. In these last two estimates use the following radius bound. The maximum occurs at $\pi/2$ and is at most
$$r_b+d(1-q_b)+.003(.451)(14.5-d)<1.049.$$
The full axial depth is bounded by
$$z(A)\le d(1-p_b)+\tan(.10)[r_b-dq_b+.003(.451)(14.5-d)]
               +.003(14.5-d)<.621.$$
Here the pole bump contributes at most $\tan(.10)$ times its positive radial contribution. The rim bump contributes at most its length times its maximal excess over $d$.

At the joining circle $r(A)=r_b$, $r_s(A)=\cos A=p_b$, and $r_{ss}(A)=-\sin A/\rho_b=-K_br_b$. Hence the warp and the metric match through order two with any incoming smooth radial metric having precisely those data, after reversing the shoulder coordinate. The two smooth pieces form a $C^{2,1}$ metric on a compact seam neighborhood. Higher jets need not agree for the literal two-bump choice. To match a retained smooth metric germ, use its meridian normal angle on a short interval at the cut: $\alpha=\arccos r_s$ is a smooth coordinate since $K>0$ and $|r_s|<1$. Its radius of curvature is $\rho_{\rm old}=\sin\alpha/(Kr)$. On a sufficiently short collar of width $\epsilon\le.003$ this remains strictly between $d$ and $14.5$. Replace $(\rho_b-d)B$ by a smooth cutoff of $\rho_{\rm old}-d$, equal to the latter on a neighborhood of $A$ and zero before $A-\epsilon$, and use the corresponding $J$ in the same formula. The original bounds still apply. Equality of $r(A)$ and of $dr/d\alpha$ on the end neighborhood gives equality of the warps and their arclength germs. This is a distinct frozen metric if the inserted germ changes.

The conformal radius is specified by $x(A)=1$, $d\log x/d\alpha=\rho/r$, giving $g=\lambda(x)^2(dx^2+x^2d\theta^2)$ with $\lambda=r/x$. On the round pole piece $x$ is a constant times $\tan(\alpha/2)$ and $\lambda(0)>0$. The [Python evaluator](../computations/6b811939_wide_positive_polar_metric.py) uses these regular pole formulas, split quadrature and split DOP853 integration. Its rational assertions check the common budget constants. The rounded representative returned pole sphere radius $7.82002378317$, pole curvature $.01635248849$, total polar meridian length $1.43166214338$, axial depth $.56406198968$, and maximum radius $1.03999016959$. Its calculated rim radius and curvature were $.990181770000019$ and $.063919029999999$. The analytic bounds above hold independently of those floating-point values.

The entire disk satisfies the overhanging-cap hypotheses of [the adjacent topic's R371, Part II](../../visible-flex-exact-nearby/results/R371-global-full-curvature-charts-on-positive-rotational-disks.md). With $m$ measured from pole toward waist, prescribe the full projected direction $P_{\ge4}\{(l+n)/2-\Re[e^{2i\theta}((l-n)/2-i m)]\}$ from a proposed shoulder. R371 produces a genuine regular polar immersion for this metric and datum. Its two low directional coefficients and the complementary full boundary function must agree with the actual shoulder. The principal curvature, depth and radius estimates here refer to the explicit rotational reference. The matched nonrotational cap and the completed closed body's reach have to be checked on their own geometry.

## Complete positive-disk equation and computable boundary graph

The complete [spin solver](../computations/larger_positive_spin.py) uses the outward meridian frame U and positive angular frame E. Write
\[
a=(l-n)/2+i m,\qquad H=(l+n)/2,\qquad p=dr/ds.
\]
Since ds/dx=r/x, the two physical Codazzi equations combine as
\[
x a_x+2pa-i a_q=xH_x+iH_q.
\]
For a Fourier coefficient with integer frequency k this is
\[
x a_k'+(k+2p)a_k=xH_k'-kH_k.
\]
Polar regularity is imposed before differentiating: with t=x²,
\(a_k=x^{|k+2|}b_k(t)\) and \(H_k=x^{|k|}h_{|k|}(t)\).
In particular k=-2 is the free constant traceless tensor at the pole. The Gauss equation is \(H^2-|a|^2=K\). On the boundary R371's prescribed curvature is
\[
\widetilde C=H-\Re(e^{-2iq}a).
\]
Its cosine modes 4 through 2J+2 prescribe one boundary row for each negative even spin mode. The mean, cosine 2 and the complete complementary directional row are actual outputs.

The executable represents b and h by Chebyshev interpolants in t. The Gauss equations retain modes through 2J, while the direct full-angle diagnostic also sees the omitted product modes. H is an independent truncated unknown; finite collocation does not make the full Gauss equation exact. The solver develops actual Cartesian coordinates by the meridian Gauss-Weingarten equations and computes their Gram and principal curvatures from the actual derivatives. Every reported check below is sampled floating arithmetic. A final closed object still needs full-field and whole-domain certification.

### Whole sources and literal reproduction

| Entire source | Bytes | Git blob | SHA-256 |
|---|---:|---|---|
| 6b811939_wide_positive_polar_metric.py | 5599 | 3d62c0507c0b7f733b08778c6bb824baa473d5a9 | 15fd2c7c9e3d912eeab4e508bbc4a19d4f43176d32288b1c155f764d151c04a1 |
| larger_positive_spin.py | 8740 | ceaa3ac38e805fb92f91ef2d0aa2ac036a8423d3 | 010677e64bc6a88f98e63ee0ba857b54093677d7ce37819a71efc0088851b7e5 |
| larger_positive_spin_linear_audit.py | 2334 | 33250b0446021182ba256b57d8266c545ed414fa | 73a1f9e666a89a7bbe83363c60ae29c5954ab5d60b484997c59895c09ad399f6 |
| r1381_sphere_mixed.js, independent reference | 8356 | d430031dcdd1614f21db819d7e774a791b27ba7e | d99b271d9c1160768c05210d1b6e1ff68d3b5e7af25c5eb96660466453b5b964 |

The first program supplies the metric proved above. The spin program's literal tests use its separately specified round or polynomial metrics; its base version does not silently substitute the compact metric above. A caller must provide that same complete metric to its `SpinDisk` interface. NumPy 2.3.5 and SciPy 1.17.0 were used in root's actual runs.

```bash
python3 6b811939_wide_positive_polar_metric.py
python3 -B larger_positive_spin.py --case reference --ref /absolute/path/r1381_sphere_mixed.js --j 8 --nr 18
python3 -B larger_positive_spin.py --case sphere --j 4 --nr 11
python3 -B larger_positive_spin.py --case sphere --j 9 --nr 18 --f .2 -.04 .01
python3 -B larger_positive_spin_linear_audit.py /absolute/path/larger_positive_spin.py
```

For the reference test the complete old Robin program specifies R=.8716684, p=.17139786, mixed coefficients -.20477403 and -.0628507, then seven zeros, with radial order 12. Only its boundary projected directional data initialize the new problem; the spin Newton seed is the rotational solution. The 21 interior reference latitudes are used only for the subsequent comparison. Root independently executed the complete source at J=8,nr=18: retained residual 1.1368683772161603e-13, full-angle Gauss 2.290834189011548e-11, physical Codazzi 1.170093081817187e-13, actual Gram 2.823899123576723e-11, minimum principal curvature .9071295535185862, actual maximum curvature 1.4082460981281635 and full reference-II difference 1.062414822783353e-9. These are whole-disk samples of that separate reference object.

The overhanging round test has R=.9901817704162154 and p=-.45005292169285915. With zero projected input, root obtained actual Gram 3.073030770747816e-11 and Gauss 6.661338147750939e-16; this integrates through p=0. With fixed nonzero input f4=.2,f6=-.04,f8=.01 and J=9,nr=18, the actual Gram was 3.609631559411127e-11, full-angle Gauss 1.8292192205393576e-9, minimum principal curvature .667786925677899 and actual maximum curvature 1.2179711064841363. Returned directional mean/cosine 2 were .9287015308410362/-.03926957564362456. Neither is a match to the strong shoulder.

For an independent analytic phase and pole check, a spherical metric has A=(1-p)/(1+p). Linearization about its umbilic reference gives \(\delta H=0\) and
\[
a_{-2}=-\epsilon\left(\frac{1+A x^2}{1+A}\right)^2,\qquad
\delta(l,m,n)=\left(\frac{1+A x^2}{1+A}\right)^2
(-\cos2q,\sin2q,\cos2q)
\]
for f4=epsilon. This follows by integrating \(x a_{-2}'+(-2+2p(x))a_{-2}=0\) and imposing the boundary datum; all other first-order modes vanish. The [independent audit](../computations/larger_positive_spin_linear_audit.py) compares this expression to central differences of complete nonlinear solutions. As epsilon decreases .004,.002,.001, root's maximum errors were 6.997223e-6,1.749308e-6,4.373262e-7 at p=.17139786, and 1.443116e-5,3.607753e-6,9.019360e-7 at p=-.45005292169285915. The factor near four is the expected second-order central-difference error; both low directional first variations tend to zero.

This result supplies an entire admissible positive metric, a genuine positive-disk equation, and actual independently reproduced disk diagnostics. The negative shoulder, full complementary boundary function, both low outputs, common Euclidean pose and the closed body's geometry remain to be solved together.

## Actual public reproduction of all four whole sources

[Public run 47802341193](https://github.com/Rogerhu12/math-research-public/actions/runs/47802341193), job 146571353718, completed successfully on 2026-12-07 at 10:40:02 UTC. Its actual pull/read 2235f12524160415f5d23e0f4cba29d0c40c940d produced empty differences for the root, topic and definition README files. Root read the full scientific stdout, all four source checks and artifact metadata. The actual environment was Python 3.13.18, Node 22.23.5, NumPy 2.3.5 and SciPy 1.17.0.

| Reference disk order J / nr | Actual-coordinate Gram | Full-angle Gauss | Full reference-II difference |
|---|---:|---:|---:|
| 5 / 12 | 6.001463871491034e-10 | 1.2118861647536505e-7 | 1.11046728479e-7 |
| 8 / 18 | 2.8232312057921364e-11 | 2.2909008023930255e-11 | 1.06241548892e-9 |
| 11 / 22 | 2.8207655462575873e-11 | 2.4424906541753444e-15 | 1.04568864678e-9 |

The unchanged reference input is fixed throughout these three discretizations. The final actual maximum and minimum principal curvatures were 1.4082460981276497 and .90712955350186. The reference comparison levels off near its independent older solver's error. The separate fixed nonround overhanging input returned Gram 3.6111669091684905e-11 and full-angle Gauss 1.8292192205393576e-9. Metric evaluation, the round overhang and both analytic linearization cases reproduced the independently executed findings above.

Artifact 16052046237 contains 13 complete runtime files, 4,485 ZIP bytes, uploader SHA-256 2eb0aabce374330a77c59579116e417074a5769f8a505b9a22e5d0ee18691e23. This receipt uses the actual job outputs and provider metadata; no separate local ZIP download is claimed. These computations establish numerical checks for the stated complete disk sources and their separate literal inputs. They do not match a positive cap to the strong negative shoulder.
