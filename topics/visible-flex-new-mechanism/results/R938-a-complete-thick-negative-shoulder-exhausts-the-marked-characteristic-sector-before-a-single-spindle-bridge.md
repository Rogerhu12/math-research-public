# A complete thick negative shoulder exhausts the marked characteristic sector before a single spindle bridge

**已证明（完整负肩、独立解析正盘及其严格余量）；整张等距桥与合格闭族仍未构造。**

There is a fixed choice of a whole, exactly isometric spindle shoulder with the following simultaneous properties. It has the transported marking disk required for the static construction, consumes the full angular width of its large-radius circular inlet arc, has both absolute principal curvatures below $3.48$, lies in the world ball of radius $1.209$, and has injective signed material normals for $|d|\le .25$ with strict room. It uses physical radial arclength $0\le s\le .24$ and its lower reflection. It is an alternative to the previously frozen clock. This removes an obstruction to designing the next radial interval. It does not produce the rest of a sphere. [Single-static reduction](R938-a-single-thick-spindle-bridge-with-a-quarter-turn-hairpin-waist-suffices-at-every-phase.md) · [Propagation from the true plateau](R938-a-turning-plateau-can-move-rigidly-on-a-true-negative-shoulder-and-cannot-cross-a-positive-material-annulus.md)

## Inlet and clock

Use $R=2.56/\pi$ and the smooth, even turning-density window $Q_0(\delta)$ of period $\pi$, viewed at angular distance $\delta\in[0,\pi/2]$ from a transverse axis. Its core is one through $.09$, it vanishes from $.12$, and its mean is $\mu_0=.21/\pi$. Choose any one pair
$$
 .10\le \alpha\le .14,\qquad .003\le\beta\le.005,\qquad
 f=\alpha\cos^{128}\delta+\beta\cos^4\delta,\quad
 Q=Q_0+(1-Q_0)f,\quad \mu=\langle Q\rangle .
$$
Set $\rho=.36+.64Q/\mu$, $\varrho=.36+.64/\mu$. The waist radius of curvature at turning angle $\theta$ is $R\rho(\theta)$, with normalized true arclength $u$ of period $2\pi$. Since $f<1$, $Q'=Q'_0(1-f)+(1-Q_0)f'<0$ after $.09$ in the open quarter, so only the intended pair of circular arcs remains. On $[.12,.14]$, where the former baseline was exactly $.36$, $\cos^{128}\delta\ge(1-16\cdot .14^2/2)^8>.25$. Thus the actual change in normalized radius of curvature exceeds $.21$ on that entire angular interval. On the rest of the old interval the $\cos^4$ term gives a second, wider variation. Positive loss of the exact circular subarc alone would give no distance to a quantitative obstruction.

Here $\cos^{128}\delta\le e^{-64\delta^2}$. The normalizing mean satisfies
$$
 \mu_0\le\mu\le\mu_0+\tfrac{2\alpha}{\pi}{e^{-64(.09)^2}\over128(.09)}+\tfrac38\beta<.074,
 \qquad 9.00<\varrho<9.94 .
$$
In particular the plateau arclength $.18\varrho$ exceeds $\pi/2$. For the macro bound let $C=\cos\delta-\sin\delta$. The original distribution $Q_0/\mu_0$ has $\langle C Q_0\rangle/\mu_0>.9370$. Its decrease under the new normalization is at most $\langle (Q-Q_0)(1-C)\rangle/\mu_0$, since $C\le1$. For the first summand use $1-C\le \delta+\delta^2/2$, integrating the linear part from $.09$ and the quadratic from zero against $e^{-64\delta^2}$. For the second use the exact quarter integral with $\cos^4$. This bounds the decrease by
$$
 {1\over\mu_0}
 \left\{ {2\alpha\over\pi}\left({.60\over128}
       +{\sqrt\pi\over8\cdot64^{3/2}}\right)
       +\beta\left({3\over8}-{2\over3\pi}\right)\right\}<.0191 .
$$
The support formula $h(\theta)=R\int_0^\pi\rho(\theta+\xi)\sin\xi\,d\xi/2$ yields the new axial support difference
$R(.64)\pi\langle C Q\rangle/(2\mu)>.7518$. The two opposite axial chords give this as a lower bound on the material displacement after best ambient registration at the quarter phase. Also $.36R\le h\le R(.36+.32\pi)<1.114$. The source for the original distribution, the axial chord argument and the support normalization is the [original turning-mass waist](a-broad-turning-mass-plateau-supports-the-entire-marked-quarter-phase-with-both-poles-free.md).

Set $p_*(s)=R[1+(s/R)^4/64]$ and $q_*=\sqrt{p_*''/p_*}$. Choose any fixed smooth nondecreasing cutoff $\chi$ equal to zero up to $s=.005$ and one from $s=.03$. Put $q=(1-\chi)q_*+.46\chi$ up to $.03$, thereafter $q=.46$ through $.24$. This is nondecreasing: $q_*$ increases and is below $.46$ on the transition. Define $p''=q^2p,\ p(0)=R,\ p'(0)=0$. The exact quartic holds on the first open interval, with $p''(0)=0$. Positive-integral comparison with the constant-$.46$ clock gives
$
 R\le p\le R\cosh(.46s)<.823,\qquad 0\le v=p'\le R(.46)\sinh(.46s)<.042.
$
This is one rotational reference $g=ds^2+p^2du^2$.

## True complete shoulder

The published regular quartic inlet applies to the actual positive smooth waist curvature. Its unscaled angular variables $r_+,r_-$ start at $\rho$; indeed $p(0)\ell(0)=1/\rho$, with $\ell$ the inward circumferential second form on the orthonormal frame. Use its diagonal equations in angular time $d\tau=q\,ds$, with $A=\partial_\tau\log(p^2q)\ge0,\ B=pvq,\ B\,d\tau=v\,dv$. Positive comparison gives
$
 .36\le r_\pm\le(1/144-v^2)^{-1/2}<13.91 .
$
The upper comparison uses the weaker initial bound $12$. Continuation through the smooth rise of $q$ also requires a gradient estimate. In the two transport equations, differentiating the left side introduces the products $\pm (r_+)_{u}(r_-)_{u}$. Multiplication by $r_++r_-$ cancels these products exactly with the derivative of that weight along the corresponding characteristic. Thus $(r_++r_-)(r_\pm)_u$ solve a coupled linear transport system with coefficients bounded in terms of $A,B,r_\pm$ on every closed positive-time interval. Grönwall controls the first gradients, after which differentiating the smooth equations controls higher orders. The initial quartic already provides the solution up to the start of that interval. Arbitrarily steep but fixed smooth cutoffs may enlarge the finite Grönwall constant. The integrated space frame and position are periodic by the true inlet and radial compatibility. [Diagonal system, weighted gradients and true frame](R938-an-exact-full-J12-waist-shoulder-with-a-quantified-three-tenths-normal-strip.md)

The actual orthonormal entries with inward orientation are
$
 \ell={2\over p(r_++r_-)},\quad m=q{r_+-r_-\over r_++r_-},\quad
 n=-p''{2r_+r_-\over r_++r_-}.
$
Hence $0<\ell<3.410,\ |m|\le.46,\ -2.43<n\le0$. The positive eigenvalue is at most $(3.410+\sqrt{3.410^2+4(.46)^2})/2<3.48$; the negative one has magnitude at most $2.43+.46=2.89$. Write $T=X_s,\ e=X_u/p,\ \nu=e\times T$ for the outward normal. Then $T_s=-n\nu,\ e_s=-m\nu,\ \nu_s=me+nT$. Initially $T=e_z$ (the vertical unit vector), so $|T_h|\le2.43s,\ |X_h-\gamma|\le2.43s^2/2,\ |X_z|\le s$, with horizontal projection indicated by a subscript $h$. These bounds place both mirror shoulders in $B(1.209)$.

The long plateau supports the same true rigid disk through the quarter-turn on the first quartic subinterval. For its circular comparison at later $s$, the exact characteristic slope is
$
 |du/ds|={\varrho q\over\sqrt{1-\varrho^2v^2}},\qquad
 |\kappa_{\rm rad}|={\varrho p''\over\sqrt{1-\varrho^2v^2}}<1.91 .
$
There is no singular slope on this shoulder. On the final $.21$ alone the integral of the slope exceeds $\varrho(.46)(.21)=.0966\varrho>.09\varrho$. Thus a point on the outer rim cannot have both backward characteristics entirely inside that original circular arc. This exhausts the **forced circular-comparison wedge**, not the full Cauchy problem. All outer traces are those of the actual solution from the entire waist. It does not follow that noncircular states are arbitrary there or that a later positive region is automatically compatible. [Sharp propagation for an exact $C^2$ competitor](../../visible-flex-larger-amplitude/results/R918-a-rigid-shoulder-characteristic-wedge-forces-an-overlong-terminal-cap-chord.md)

## Global normal map of the joined strip

Here $e_z,T_z,\nu_z$ in scalar expressions denote vertical **components**. The angular distance of $T$ to the vertical is bounded by $2.43s$, so $T_z>.83$ and $|\nu_z|\le|T_h|\le.5832$. Initially $e_z=\nu_z=0$. Since $|e_z|\le\int_0^s q\le sq(s)$ and $|m|/|n|\le1/(2pq\cdot .36)$ whenever $q>0$, we obtain
$
 \nu_{z,s}=m e_z+nT_z<0,\qquad |e_z|\le Q|\nu_z|,\qquad Q=.46(.24)=.1104.
$
The first statement uses $.24/(2R\cdot .36)<.41<T_z$; the second integrates $e_{z,s}=-m\nu_z$ using that $|\nu_z|$ is increasing. Put $a=|e_h|>.9978$, so $|e_z|<.065$. Each horizontal ring projection is strictly convex: its tangent has winding one by continuation from the waist and $[e_h,(e_u)_h]=-v\nu_z+p\ell T_z>0$. Let $\widehat e=e_h/a$, let $n_h^*$ be its outward horizontal unit normal, and write $X_h=h n_h^*+b\widehat e$. At a fixed normal azimuth the plane support increases at $h_s=T_h\cdot n_h^*=-\nu_z/a\ge0$. Thus $h\ge.36R>.293$ on every ring, and $|b|\le1.184$ by the horizontal position bound.

At a signed offset $|d|\le.25$ write $Y=X+d\nu$. Its horizontal angular derivative divided by $p(1+d\ell)$ is $e_h+\beta T_h$, with
$
 |\beta|=\left|{dm\over1+d\ell}\right|
 =|d|q\,{|r_+-r_-|\over r_++r_-+2d/p}\le .115 .
$
The cancellation in the last inequality uses $\min(r_+,r_-)\ge.36>.25/R$. In the horizontal frame the $n_h^*,\widehat e$ components are $(T_z/a,-e_z\nu_z/a)$ for $\nu_h$ and $(-\nu_z/a,-e_zT_z/a)$ for $T_h$. For the first interior test set $w=\nu_z^2\le.341$. Then
$
 a\,Y_h\cdot\nu_h
   \ge .293\sqrt{1-(1+Q^2)w}-.25+(.25-1.184Q)w>.027 .
$
The right side is concave and the asserted inequality holds at both endpoints. For the azimuth test, taking the determinant in the same orthonormal frame gives
$
 [Y_h,e_h+\beta T_h]
 =h(a-\beta e_zT_z/a)+dT_z+b\beta\nu_z/a-d\beta e_z.
$
The two terms $dT_z+b\beta\nu_z/a$ are at least $-\sqrt{.25^2+(.115\cdot1.184/.9978)^2}$ since $T_z^2+\nu_z^2\le1$. The entire determinant exceeds
$
 .293(.9978-.115\cdot.065/.9978)
 -\sqrt{.25^2+(.115\cdot1.184/.9978)^2}-.25\cdot.115\cdot.065>.003 .
$
Also $[\nu_h,e_h+\beta T_h]\ge T_z-.115|e_z|>.81$. The full offset area has positive sign since $.25(3.48)<1$. These are the four tests for all points and offsets, with winding one at both rims by homotopy to the waist. Reflection keeps them on the lower side with the increasing vertical material coordinate. The normal theorem proves injectivity for the whole combined strip including distinct materials and distinct offsets. Strict bounds on the compact ranges admit a slightly larger offset than $.25$. This conclusion is about the strip's material normal lines; it does not include the free boundary normal cone. [Global normal injectivity from rim and interior tests](R938-two-interior-normal-tests-suffice-with-rim-data-and-one-support-inequality-closes-the-sphere.md)

## Exactly what remains for one fixed complete object

Take the already explicit nonrotational material disk with spindle parameter $h=.94$, spherical scale $S=.35$, rim $P=.21$ and pole height $H=1.22$ on the vertical axis. The radius on the unit material sphere is $\alpha_0=\arccos(.8)=\arcsin(.6)$. In the exact published parameterization $z=\sin r\sin u$, $\varphi=\arg(\cos r+i\sin r\cos u)$ are a rotated spherical chart with $|z|\le.6$. The material pole is an ordinary point on the auxiliary spindle's equator. In Cartesian material coordinates $(r\cos u,r\sin u)$ the factors $\sin r/r$ and $\cos r$ are analytic functions of $r^2$. The embedding and its full Cartesian jet are therefore regular at the material pole. The two principal curvatures there are $h/S$ and $1/(hS)$, so this cap cannot be a surface of revolution about its material polar axis. On the whole cap the two positive principal curvatures are less than $3.68$. The explicit position gives $X,f=-X_r/S,e=X_u/P,N$ and all second derivatives on the complete rim, at their true material labels. The same source proves that all signed surface normal lines are disjoint through any radius strictly below $1/3.68$. [Full position, pole and rim data for the exact spindle cap](R938-three-genuinely-different-spatial-polar-caps-on-one-round-metric-and-their-complete-receiving-traces.md)

Its material distance from the pole is at most $l=.35\arcsin(.6)<.22524$. Since $N(\mathrm{pole})=+e_z$ and $dN$ has positive eigenvalues, the vertical coordinate along any unit meridian is concave as long as $N_z>0$. Indeed $N$ turns by at most $3.68 l<\pi/2$ and $|X_{ss}|\le3.68$. Thus this disk stays below $H$, above $H-2l^2$ and inside $B(1.241)$ about the common world origin. The horizontal radius never exceeds $l$. Every point of every signed disk offset through $.25$ has height at least $1.22-2l^2-.25>.86$, while every protected shoulder offset has $|z|\le .24+.25=.49$. Both true caps, reflected to top and bottom, and the complete true shoulder therefore have disjoint signed material tubes, with room between these three pieces.

It remains to choose one bridge length and one positive profile between the true shoulder clock and the spherical clock. At the disk seam, oriented towards the pole, it must take $p=P$, $p'=-.8$, $p''=-P/S^2$. Positive smooth extensions of the two clock germs and a smooth convex interpolation give a metric with the prescribed germ at each seam. **Select the whole profile once.** A sufficient remaining object is an isometric annular position on this metric with all physical two-jets agreeing with the two chosen donor germs, respecting the half-turn and the waist reflection after full assembly, keeping the sphere inside a ball of radius $1.25$, and proving the closed sphere has a normal tube with strict margin above $D/10$. The latter condition includes the bridge's own offsets and every pair joining a bridge to a retained piece or to its reflected bridge. Physical rim position and frame matching are necessary even if both scalar metrics match. A fit that varies the target metric with the accuracy does not give a fixed-metric refinement.

For a bridge meeting these conditions, the waist supplies a material displacement greater than $.7518>.3(2.50)$ and the one preserved swept disk plus the strict reach margin allow a single fixed marker. The known static reduction then yields all times and a positive image change. No existing annular fit supplies this isometric, thick bridge for the new input. In particular sector exhaustion gives a finite stopping point for one exact uniqueness argument. Quantitative stability of nearly circular data on later intervals and compatibility with the chosen nonrotational disk still constrain the bridge.

## Registration when the pole height is released

Keep the same cap shape $h=.94$ and prescribe the last meridian jet $(p,p',p'')=(.21,-.8,-.21/.35^2)$. The pose can be determined *after* solving the bridge. Suppose exact Gauss and Codazzi hold on a regular annulus, the true shoulder gives its registered initial circle and frame, and its two mirror symmetries are realized in the same world planes as the waist. At the receiving circle compare the orthonormal circumferential and mixed second forms $\ell,m$ to those of the explicit positive disk, in the same material parameter and with the same choice of normal. Their equality on the whole circle suffices for all the extrinsic seam data. In fact $\ell>0$ for the inward second-form convention used above, and $K=1/.35^2$ determines $n=(K+m^2)/\ell$. The Euclidean frame and position connection has trivial holonomy on the cylinder since it is flat and the true initial circle is registered and closed. At the receiving end align the physical frame and position at a *single* material point. Its angular Gauss–Weingarten equations now have identical coefficients, so the same rigid motion aligns the complete rim. The three matching shape entries and common metric jets then match every physical second jet. This is the reconstruction in [the free-meridian theorem, §§2–3](a-free-meridian-volterra-chart-eliminates-the-whole-angular-mean-gauss-and-selects-its-positive-cap.md).

In this mirror class the registering motion conjugates the disk's two marked-plane reflections to the respective physical reflections. Indeed the two maps agree on the fully framed rim, where position and orthonormal frame at one point determine the isometry. Its axis intersection is therefore the vertical line through the common world origin. Retain the branch with the outward pole normal $+e_z$ and read the resulting height $H$ on this line. Every $H\in[.85,1.22]$ keeps exactly the donor budgets just proved. The registered disk satisfies $|X|\le\sqrt{H^2+l^2}<1.241$ and the entire upper disk's signed $.25$-tube has height $\ge H-2l^2-.25>.49$; the joined shoulder tube has $|z|\le.49$. The lower reflected disk obeys the corresponding inequalities. Thus the common radius budget and the protection of the three retained pieces require an interval check on the realized height. The bridge and all its signed normals still require their own full spatial check. With approximate Gauss–Codazzi data the registered position, frame, second-jet discrepancies and pole are measured independently.
