# R378. A finite material-curvature waist, an exact open grip, and a whole-image displacement bound

**已证明。** Astra-exact-529dca28-20261204，2026-12-04（台北）。

This result constructs an actual finite planar waist and its local exact negative-curvature development. It also proves a displacement estimate for every closed completion with the stated symmetry. It does not assert that such a completion exists or has the required reach.

## 1. Actual finite curvature in the material angle

Use the real square datum $f_0$ of [R374](R374-a-closed-physical-oscillator-reference-and-its-complete-resonant-jets.md), now as a function of **material arclength angle** $\theta$. It is even, $\pi$-periodic, has precisely the positive frequencies $n=8j+2$, is nonincreasing on $[0,\pi/2]$, and obeys

$$
f_0(\pi/2-\theta)=-f_0(\theta).
$$

Its two opposite plateaus have values $\pm f_p$ and material lengths $\pi/4$. Monotonicity follows directly by projecting each straight side in the Schwarz–Christoffel boundary square; the two intervening sides have a projection of one sign.

Convolve with $m=100$ positive normalized even boxes of half-width $d=\pi/2^{17}$. The resulting $f$ has plateaus of material length

$$
w=\pi/4-200\pi/2^{17}>.780.
$$

The symmetries and monotonicity persist. Indeed the derivative of convolution by a box is $[f(\theta+d)-f(\theta-d)]/(2d)$; fold endpoints into the first quadrant using evenness and half-periodicity to see that this is nonpositive there. Each Fourier coefficient is multiplied by $[\sin(nd)/(nd)]^{100}$. For $n=8j+2$, $n/2$ is odd, so this sine never vanishes and its absolute value has a positive uniform lower bound. The two-sided polynomial bounds in R374 therefore persist, and the resulting finite differentiability is more than sufficient for every statement below.

Prescribe the **actual planar curvature in unit material arclength** by

$$
k(\theta)=1-\frac7{10}\frac{f(\theta)}{f_p},
\qquad .3\le k\le1.7.
$$

Then $k$ is nondecreasing in the first quadrant, $k(\pi/2-\theta)=2-k(\theta)$, and its half-period integral is $\pi$. Set

$$
\Phi(\theta)=\int_0^\theta k(\sigma)\,d\sigma,
\qquad \Gamma'(\theta)=(-\sin\Phi(\theta),\cos\Phi(\theta)).
$$

Since $\Phi(\theta+\pi)=\Phi(\theta)+\pi$, this is a closed unit-speed curve of period $2\pi$. Positive curvature and turning number one make it a strictly convex embedding. Translate its center of symmetry to zero. It has the two coordinate reflection axes. At the positive horizontal axis its constant-curvature arc has actual radius $p=10/3$; the other plateau radius is $c=10/17$. No first-order curvature-radius relation is used in this finite construction.

## 2. An explicit support bound

Let $h_p$ be the horizontal coordinate of the midpoint of the $p$ arc. Since the next quadrant ends on the vertical axis,

$$
h_p=\int_0^{\pi/2}\sin\Phi(\theta)\,d\theta.
$$

Put $d_0=39/100$. The plateau lengths give

$$
\Phi(\theta)=.3\theta\quad(0\le\theta\le d_0),
\qquad
\Phi(\theta)=\pi/2-1.7(\pi/2-\theta)
\quad(\pi/2-d_0\le\theta\le\pi/2).
$$

On the intervening interval $\Phi-\theta$ is convex and has value $-.7d_0$ at both ends, so $\Phi\le\theta-.7d_0$. All these angles lie in $[0,\pi/2]$. Integrating the corresponding sine upper bound gives

$$
h_p\le\frac{10}{3}-\frac73\cos(117/1000)-\frac7{17}\sin(663/1000)<.76252.
$$

This last strict inequality needs no floating-point inference: use

$$
\cos x\ge1-x^2/2+x^4/24-x^6/720,
\qquad
\sin y\ge y-y^3/6+y^5/120-y^7/5040
$$

for the displayed positive $x,y<1$. The resulting rational upper bound is exactly

$$
U=\frac{61001416199352141476039}{80000000000000000000000}<\frac{19063}{25000}.
$$

The circle center is $O=(h_p-p,0)$ in the waist plane.

## 3. A genuine open fixed grip

Choose material shift $\beta=39/200=.195$ and world rotation angle $\alpha=\beta/p=117/2000=.0585$. Let $P_t$ shift the material angle by $t\beta$, and let $Q_t$ rotate about the line through $O$ perpendicular to the waist by $t\alpha$. The registered family on any rotational material metric is

$$
F_t=Q_t\circ X\circ P_{-t}.
$$

For the local construction take any smooth radial metric $ds^2+a(s)^2d\theta^2$ with $a(0)=1$, $a'(0)=0$ and $K(0)=-a''(0)<0$. Give it waist $\Gamma$, vertical meridian frame, and shape data $C=-k$, $M=0$, $A=K/C$. The strictly hyperbolic Gauss–Codazzi system yields a genuine local immersion on the full circle. Periodicity of the initial position and frame propagates because the Gauss–Weingarten connection is integrable. The original embedded waist and local transverse development give an embedded sufficiently short belt.

On a plateau the same Cauchy data are those of the exact surface of revolution around the line through $O$, with physical radius $p a(s)$, world azimuth $\theta/p$, and height derivative

$$
z'(s)=\sqrt{1-p^2a'(s)^2}.
$$

This is real on a sufficiently short interval since $a'(0)=0$. Hyperbolic uniqueness and finite propagation identify the full local solution with it on the causal interior of the plateau. Consequently $Q_t$ cancels $P_{-t}$ pointwise on a common open belt strip for every $0\le t\le1$. Choose a closed substrip $H$ strictly inside this common strip; it has nonempty material interior.

The common waist interval has length $w-\beta>.585$. Its limiting chord is larger than $2p\sin(.585/(2p))$. The substrip can therefore be chosen with

$$
\operatorname{diam}F_0(H)>.58424.
$$

For an exact elementary check, $u=.585/(2p)=351/4000$ and

$$
2p(u-u^3/6)=\frac{3739195161}{6400000000}>\frac{7303}{12500}=.58424.
$$

This proves an actual fixed open grip, independently of whether a closed completion can be constructed.

## 4. The complete image cannot erase the displacement

Let $S$ be **any** compact completed image whose horizontal projection is centrally symmetric about the waist center. In particular this holds if $S$ is invariant under a half-turn about the central vertical axis; no reflection across the waist is needed for this assertion. The center $O$ above may be treated as a horizontal vector in three-space. Write

$$
Q_1x=R_\alpha x+d,\qquad d=(I-R_\alpha)O.
$$

For horizontal unit $n$, horizontal projection symmetry gives $h_S(n)=h_S(-n)$ and the same identity for $h_S(R_\alpha^T n)$. Thus, with $\Delta(n)=h_{Q_1S}(n)-h_S(n)$,

$$
\Delta(n)-\Delta(-n)=2d\cdot n.
$$

Take $n=d/|d|$. At least one of $|\Delta(n)|,|\Delta(-n)|$ is at least $|d|$. Support differences are bounded by the ordinary Hausdorff distance of any compact sets, including nonconvex ones: a point of either set lies within $d_H$ of the other, so its scalar projection differs from the other support by at most $d_H$. Therefore

$$
d_H(S,Q_1S)\ge |d|=2(p-h_p)\sin(\alpha/2)>.15036.
$$

An exact lower bound obtained from $h_p\le U$ and $\sin z\ge z-z^3/6$, $z=117/4000$, is

$$
\frac{769900899036693346640831938416969}
{5120000000000000000000000000000000}
>\frac{3759}{25000}=.15036.
$$

The material shift permutes the domain, so its image is exactly $Q_tS$. This whole-image estimate includes both caps and all other material points. It requires no distinguished nearest-point witness and no exclusion of cap intrusion into a local witness ball.

If the closed completion has diameter $D<2.92$, then

$$
\operatorname{diam}F_0(H)>.58424>.2D,
\qquad
d_H(F_0(M),F_1(M))>.15036>.05D.
$$

To force $\delta_E>0$, one may use the curved fixed-open-patch marking construction of [R362](R362-finite-exact-negative-belt-with-a-fixed-open-grip-and-large-normal-balls.md), with precisely its global regularity and isolated-germ hypotheses, once an actual closed completion with a strict reach margin is available. For example the unmarked completion may be smooth except for nonisolated regularity failures along finitely many seams, with four isolated distinct $C^{3,\lambda_j}$ normal-graph germs reserved for the marks. The local negative Gaussian curvature allows four affinely independent centers in the fixed patch. Make the same sufficiently small $C^2$ perturbation in the pointwise fixed open patch at every time; the induced metric remains common to the entire family. The fixed distinguishable four noncoplanar germs remove every nonidentity Euclidean congruence, including reflections. A $C^0$ perturbation at most $\varepsilon$ of each image loses at most $2\varepsilon$ in the displayed Hausdorff lower bound. Reach must be carried from the same completed family by the relevant strict-margin normal-tube argument.

The half-turn symmetry used for held does **not** imply $D=2\max|X|$. That diameter identity would require full central inversion symmetry in space. Nor does this material-curvature construction inherit the separate four-foot conditions for a prescribed normal-angle radius profile. The unresolved existence problem is a finite exact closed immersion with this material waist, the required symmetry, a suitable diameter and full reach.
