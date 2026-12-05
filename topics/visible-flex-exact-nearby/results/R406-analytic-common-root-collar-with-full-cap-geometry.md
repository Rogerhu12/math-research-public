# R406. A positive cap equal to the real oscillator continuation on a whole root collar

Take the frozen R395 root radius and slope, also shared by the entire guarded negative family of [R401](R401-root-jet-preserving-negative-family-and-common-three-orbit-geometry.md) and the self-aligned fractional waists of [R404](R404-three-fractional-fronts-on-their-own-genuine-orbit.md). There is a smooth positive radial metric with all the following properties at once.

- It agrees on a positive-length collar with the actual analytic radial continuation of the negative oscillator. Thus the metric and Gaussian curvature agree across the root to every order. In particular the two simple-root slopes in the same meridional arclength are exactly equal.
- It coincides identically with the [R395 metric](R395-spherical-pole-positive-cap-with-complete-finite-budget.md) outside a chosen sufficiently short root neighborhood. The regular spherical pole, full meridional length $L<1.6856$ and bound $\sup(4K-\Delta K/K)<53.69$ hold.
- The strict-cut full physical mixed-curvature charts and both original primitive boxes of [R399](R399-finite-amplitude-full-physical-mixed-curvature-chart-on-the-R395-disks.md) hold on this new metric, with whole-disk shape bound $7.33$. Its actual angular curvature output may change. Establishing a full seam match still requires using the output of this same new positive metric.

The construction also gives the conditional complete marked geometry for any R404 negative member if its entire root tensor can be matched to this positive cap. The four markers can be distinguished even if the common-turn curvature has no derivative jump.

## Curvature jets in the single arclength coordinate

Let $s=0$ be the turning circle, with $s$ increasing from the negative belt toward the pole. Write $a_+(s)$ for the R395 positive radius and $a_e(s)$ for the analytic continuation of the actual negative radius. The negative oscillator uses $x_*=c^{1/3}$, $c=2/3-.0000993993685275221$, $H=.32$, $V=-2Z_x/3$, $D=H^2+V^2$, and
$$
 a=1/Z,\qquad s_x=\frac{3\sqrt D}{2Z^2},\qquad
 K=-H^2 x(c-x^3)Z^4/D^2 .
$$
The regular real oscillator has $Z>0$, $D>0$ at $x_*$ and $s_x>0$, so the analytic inverse function theorem supplies $a_e$ on some strictly positive arclength interval. The R401 perturbation vanishes on the negative end collar for every $p$, and changing the waist changes no radial metric data. Thus **the same extension** works for all those inputs, after aligning the arclength origins at the root.

At $s=0$ both radii have values $a_*,a_s=\sigma>0,a_{ss}=0$. The R395 curvature $K_+$ equals $6.7s+4s^2+90s^3$ near zero, before the first cutoff. For $K_e$ the derivative there is the strictly positive $2cH^2Z^6/D^{5/2}<6.68$ from R395. Its second arclength derivative is
$$
 K_e''(0)=\frac{4H^2 Z^8}{9D^3}
       \left(12x_*^2-\frac{45cV}{Z}\right)>0.                 \tag{1}
$$
Indeed $V_x=(3/2)x(c-x^3)Z=0$ at $x_*$, $(Z^4/D^2)_x/(Z^4/D^2)=-6V/Z$ there and $s_{xx}/s_x=3V/Z$. Differentiating $x(c-x^3)$ gives $-3c$ and $-12x_*^2$ at the root. Inserting these into $(K_{xx}-K_x s_{xx}/s_x)/s_x^2$ gives (1). To see the strict sign without a floating derivative, the elementary oscillator bounds from [R402](R402-genuine-symmetric-three-cycle-on-the-guarded-negative-family.md) give $V\le .45c^{5/3}<.230$ and $Z\ge1-3cx_*^3/8>.833$. Thus $V/Z<.277$, and $12(.87)^2>45(2/3)(.277)$ while $x_*>.87$.

Let $D_3=a_e'''-a_+'''$ on a short common interval. The identity $a'''=-K'a-Ka'$ gives $D_3(0)=a_*(6.7-K'_e(0))>0$. Choose $l<.014$ so small that both $a_e,a_+$ are positive with positive first derivative, $D_3>0$, $K'_e,K'_+,K''_e,K''_+>0$ on $[0,l]$, and both curvatures are $<.2$ there. Such $l$ exists by (1), the positive slopes and $K_+''(0)=8$.

## A local radius change with one favorable large derivative

Fix smooth $0\le\eta,\chi\le1$. Take $\eta$ nonincreasing on $[0,\infty)$, identically one on $[0,1/3]$ and zero on $[2/3,\infty)$. Let $\chi=1$ on $[0,l/2]$, zero on $[3l/4,\infty)$. For $0<e<l/4$ define
$$
 f_e(s)=\frac12\int_0^s(s-t)^2D_3(t)\eta(t/e)\,dt,\qquad
 \widetilde a(s)=a_+(s)+\chi(s)f_e(s).
$$
Only $t<e$ enters the integral, so $D_3$ may be smoothly extended beyond $l$ arbitrarily. On $[0,e/3]$ the first three initial jets for $f_e$ of orders $0,1,2$ vanish and its third derivative equals $D_3$. Hence $\widetilde a=a_e$ there. On $[3l/4,L]$ one has $\widetilde a=a_+$ exactly. In particular the original spherical energy and pole length are already exactly those of R395; there is no new shooting equation.

On $[0,l]$ the integral gives $\|f_e\|_{C^2}=O(e)$, with constants independent of $e$. One has $0\le f_e'''=D_3\eta(s/e)\le\sup D_3$. On $s\ge 2e/3$ all its derivatives starting at order three are zero. In particular on the fixed cutoff window, derivatives of $\chi f_e$ through order four are $O(e)$. This proves $\widetilde a\to a_+$ uniformly through order two. Its positive curvature and cofactor estimate require care because fourth derivatives do not converge uniformly.

Write $\widetilde K=-\widetilde a''/\widetilde a$ and first take $0\le s\le2e/3$. Here $\chi=1$, and with $v=\eta(s/e)$ the third derivative of $\widetilde a$ is $(1-v)a_+'''+v a_e'''$. Its fourth derivative is $(1-v)a_+''''+v a_e''''+D_3(s)\eta'(s/e)/e$. For a positive radius $a$,
$$
 K'=-a'''/a+a''a'/a^2,\qquad
 K''=-a''''/a+2a'''a'/a^2+(a'')^2/a^2-2a''(a')^2/a^3 .
$$
The formulas are affine in the third and fourth derivatives when the first three radius entries $a,a',a''$ are fixed. On the shrinking interval those first three entries for all three radii differ by $O(e)$ and share a positive denominator bound. The third and fourth derivatives of $a_+,a_e$ are bounded. Subtract the unmatched fourth-derivative term **before** making this comparison. Uniformly on this interval,
$$
 \begin{aligned}
 \widetilde K'&=(1-v)K'_++vK'_e+O(e),\\
 \widetilde K''&=(1-v)K_+''+vK_e''
          -\frac{D_3(s)\eta'(s/e)}{e\,\widetilde a(s)}+O(e).
 \end{aligned}
$$
The explicitly retained term is nonnegative. On $[2e/3,l]$ the third and fourth derivatives differ from those of $a_+$ by $O(e)$, including on the cutoff window. Thus for all sufficiently small $e$ one has $\widetilde a'>0$, $\widetilde K'>0$ and $\widetilde K''>0$ on $[0,l]$. Starting at $\widetilde K(0)=0$, this gives $\widetilde K>0$ in the open interval and $\Delta\widetilde K=\widetilde K''+(\widetilde a'/\widetilde a)\widetilde K'>0$. Uniform second-jet convergence of the radius gives $\widetilde K<.25$ there. Consequently $4\widetilde K-\Delta\widetilde K/\widetilde K<1$ in that interval. R395's original bound applies at every other positive point. The positive metric remains smooth through the pole and is analytic across the common turning circle.

## The full-data positive cut graphs

In R399 equations (6)–(10) the clocks, gains and rotational comparison primitive on the fixed collar are integrals of continuous functions of $a,a',K$, and the upper barrier signs use the same three functions. The denominators $a,P,\sqrt{1-a'^2}$ are bounded away from zero there. The Hamilton–Jacobi clock denominators have strict slack in the certified bounds. In particular (7) gives differential margin $>.1208$ and the two barrier integral differences exceed $.2555$ and $.4089$ for the first box with allowed oscillation $.24$. For its second box keep the already constructed R399 barrier function $P$ fixed. Its differential margin in the original metric from (9) is at least $.02$, and the two integral differences in (10) exceed the allowed oscillation $.230$ strictly. The lower-barrier sign uses $a>1$, $a'>0$ on that collar; it also applies to the asymmetric $-2\le Q''\le1.15$ version. All these strict inequalities persist uniformly for sufficiently small $e$ since $(\widetilde a,\widetilde a',\widetilde K)\to (a_+,a_+',K_+)$ uniformly. The same shortened-cut clocks and comparisons therefore give the original bounds on $aC$ at the rim with the same barrier functions. The strict near-root cut inequalities for $a_\epsilon,K(\epsilon)$, R399's positive disk continuation and its interior cofactor estimate apply. This proves the all-mode physical $B$ graphs and the bound $7.33$ on this new cap. The same primitive compactness gives its own unique weak limiting circular trace. No previously computed value of a cap's circular output is identified across two different metrics.

## Marking a matched surface when all curvature jets agree

Suppose the complete interface for one R404 negative solution and the new positive metric has been solved in the sense of R393/R396 or by obtaining its common spatial rim and complete second form. The [R373 positive boundary regularity](R373-actual-cap-position-compactness-yields-a-complete-C2-parabolic-join.md) uses the positive simple curvature zero, the genuine spatial rim and positive angular curvature there. These hypotheses are preserved in the matched construction; the positive simple zero now has slope $K'_e(0)>0$. The R401 embedding, diameter, reach and displacement estimates use the same negative belt, unchanged positive meridian length and pole, and the just proved full positive curvature bound. Its sphere-distance test has strict numerical slack greater than $.003298$; wherever a proof uses continuous radial quantities in the modified collar their perturbations tend uniformly to zero. They give the unmarked family with $D\le4.445$, reach at least $.135$, grip diameter at least $.900$ and held displacement greater than $.22358$. These estimates are conditional on the actual match.

The root circle now has matching curvature derivatives of all orders. To distinguish markers without using a root regularity classification, take the four affinely independent stationary centers in the [R385 common cylinder patch](R385-straight-cylinder-insertion-preserves-reach-and-reduces-the-finite-amplitude-target.md). In smooth normal-graph coordinates $(z_1,z_2)$ centered at each point, with a cutoff equal to one near it, use a sufficiently small nonzero smooth quadratic $\lambda(z_1^2+z_2^2)$ together with a smaller nonzero multiple of $|(z_1,z_2)|^{3+\gamma_i}$ for four distinct $0<\gamma_i<1$. At the center the displacement and its first derivative vanish. In orthonormal tangent coordinates its graph-normal second form is the cylinder second form plus $2\lambda$ times the identity, up to the common sign of the chosen unit normal. The fractional term has zero second derivative there. Since the cylinder has one nonzero principal curvature and one zero, any sufficiently small nonzero $\lambda$ gives nonzero Gaussian curvature at its center. The smooth quadratic changes none of the exact four local differentiability exponents. Each center is locally $C^{3,\gamma_i}$ and fails $C^{3,\gamma'}$ for every $\gamma_i<\gamma'<1$. These properties are invariant under rigid changes of normal-graph coordinates, including ambient reflections.

Every other point with nonzero Gaussian curvature is locally $C^4$: the positive interior is smooth, the strictly negative immersion is at least $C^4$ by R404, the bump cutoffs are smooth, and the common cylinder away from the centers is at least $C^4$ for the R404 waist. All the unclassified turning or cylinder seams have $K=0$, by continuity of the second forms at the proposed actual match or by their flat-cylinder boundary value. Thus the four exponents, restricted to points with $K\ne0$, identify the four marked centers on every member. Any congruence of the endpoint images must fix all four centers, and hence must be the identity. The positive held displacement then rules out congruence. Compactness of $O(3)$ and bounded translations for a convergent Hausdorff comparison give $\delta_E>0$.

The supported changes are identical on the common stationary patch, so the modified family still has one fixed metric and remains continuous in $C^2$. They can be taken small enough to preserve reach $>.1345$. Indeed for a compact $C^2$ embedded surface the absolute signed-normal chord quotient $|N_x\cdot(F(y)-F(x))|/|F(y)-F(x)|^2$ extends to diagonal directions by Taylor's formula, with limiting value $|II_x(\xi,\xi)|/(2|dF_x\xi|^2)$. In local coordinates this convergence is uniform for $C^2$-small changes. Off the diagonal compact embeddedness bounds the inverse chord norm on separated parameter pairs. The suprema in the two-sided normal-ball criterion therefore vary continuously in $C^2$, uniformly over a compact continuous family. The strictly smaller reach bound follows from the original $.135$. The four sufficiently small bumps also preserve $D<4.446$ and held displacement $>.22350$ by the uniform $C^0$ bound and continuity of Hausdorff distance. Two points realizing the $.900$ cylinder height can be chosen off the four supports and stay fixed. These numbers satisfy $.1345>.03(4.446)$, $.22350>.05(4.446)$ and $.900>.2(4.446)$. The marked-family conclusion still depends on the full positive-negative angular curvature match.