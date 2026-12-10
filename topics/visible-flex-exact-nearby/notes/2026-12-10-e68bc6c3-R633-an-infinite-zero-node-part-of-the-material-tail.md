# An analytic inverse on an infinite part of the true material tail

Use the complete 360-cosine Gauss response at R607 and the full untested
load estimated above it. For every physical index $j\ge K=20001$ let
$n=3j,\ \nu=(1+n^2)^{1/2}$ and $\delta=3/4096$. On each of the
4119 original material cells of length $h_i$ split this particular
radial coefficient into $\lceil h_i\nu/\delta\rceil$ equal pieces.
Let $Z$ consist of the entire high-frequency material $H^1$ fields
whose coefficient of each frequency vanishes at all its own nodes.
The closed subspace includes infinitely many angular modes and all
zero-end radial shapes on their pieces. Its exact equation is
$$
             B_A(z,v)=r(v)\qquad(v\in Z),
$$
where $r$ is the actual untested Gauss defect of the 360-cosine
response and $B_A$ is the original typed weak material form. Its
unique solution satisfies $\|z\|_{H^1}<3.413\,10^{-57}$.
It removes the defect on *every* test in $Z$. The remaining high
load factors through the fine nodal traces and has true weak norm
below $4.10\,10^{-55}$. These nodes carry a radial reaction; the
regular second derivatives and those reactions are priced separately.

## Ellipticity on the specified physical strips

Write the positive-radial principal matrix as
$\left(\begin{smallmatrix}a&b\\b&c\end{smallmatrix}\right)$, with
$a=-CW^{-3/2}$, and write $V$ for the zeroth-order coefficient.
On the physical .005 contour the absolute bounds are
$25.61,3.09,21.26,66.22$ for $a,b,c,V$ by the original real
and complex R608 geometry. On the real annulus $a>.05$. Reality on
the real axis and Cauchy's inequality on the .005 disk give
$$
 \Re a(\theta+iy)\ \ge\ .05-
 25.61\,\frac{(|y|/.005)^2}{1-(|y|/.005)^2}>.0167
 \qquad(|y|\le .00018).
$$
This uses the even Taylor terms; the odd terms contribute only to the
imaginary part. Use the .00018 strip on the whole material annulus.

On cells wholly inside the R608 region where $-\Re C>.242$, including
the negative band, there is a wider estimate. Both $f=W$ and $f=-C$
map the full physical .005 strip into the right half-plane and are
positive on the real axis there. With $f_0=f(\theta)$, Schwarz–Pick
applied to $(f-f_0)/(f+f_0)$, using the strip-to-disk map
$\tanh(\pi(\zeta-\theta)/(.020))$, gives
$$
 \left|\frac{f(\theta+iy)-f_0}{f(\theta+iy)+f_0}\right|
 \le R=\tan\{\pi |y|/.020\}.
$$
In the resulting half-plane disk the modulus ratio lies between
$(1-R)/(1+R)$ and its reciprocal and the argument magnitude is at
most $2\arctan R$. For $a=-CW^{-3/2}$ this yields the lower bound
$$
 \Re a(\theta+iy)\ \ge\
 a(\theta)\left(\frac{1-R}{1+R}\right)^{5/2}
 \cos(5\pi|y|/.020) > .0125 \qquad(|y|\le.00114).
$$
The rational reader bounds $\pi$ by $355/113$ and uses explicit
alternating series for the trigonometric functions. The restriction
on $C$ in this argument is essential. Each material cell has zero
trace for every field in $Z$ at both ends. Its equation is thus a
direct summand of the $Z$ problem; different proven strip widths on
different cells require no differentiation of a variable strip width.

Put $Q=1/4096$. Dirichlet Poincaré on the *frequency's own pieces*
gives $\|v\|^2+\|v_\theta\|^2\le Q^2\|v_\tau\|^2$.
On either valid translated contour, the real part of the original
sesquilinear energy, evaluated with the same contour for all its
coefficients, is at least
$$
 [ .0125-2(3.09)Q-66.22Q^2]\,\|v_\tau\|^2>.01098\|v_\tau\|^2.
$$
Its $H^1$-to-dual inverse costs at most 92. On the real axis use
$a>.05$ instead and the price is 21. For a precise complexification,
first use both Fourier signs in finite symmetric cutoffs. Each translation
commutes with the Fourier cutoff and preserves all frequency-dependent
zero nodal conditions. The translated weak equation follows by
testing against the opposite translated trigonometric polynomials.
The coercivity estimates are uniform in the cutoff. Weak compactness,
density of Fourier truncations in $Z$, and uniqueness give the
infinite-mode result and the two analytic boundary norms. Reflection
symmetry recovers the physical cosine solution for the even real data.
The Bochner $L^2$ norms used here include the original
$d\tau\,d\theta/(2\pi)$ normalization.

## The actual source and its one-sided strong reads

For a valid contour $\sigma$ use $N=60003$, the smallest physical
frequency of the present high tail. The single-output weak comparison
in the preceding whole-tail proof gives
$$
 \Gamma_\sigma=7e^{\sigma N}
 \left[4e^{-.015 K}+1.8\,10^{-9}
 (10000e^{-.015(K-354)}+20000e^{-.015K})+
       500\sum_l H_l\sum_{j\in l}e^{-.015(K-j)}\right].
$$
The factor seven bounds the square-summed shifted geometric tail
since $49[1-e^{-2(.015-3\sigma)}]>1$. The four group norms $H_l$
are their established actual values rounded up in the preceding reader.
The cut terms vanish on $Z$. The same computation can be restricted
to a union of full original cells by zero extension of its tests.
The analytic $H^1$ price $E=92\Gamma_\sigma$ is below
$2.107\,10^{-50}$ at .00018 throughout the annulus and
$2.189\,10^{-25}$ at .00114 in the indicated negative cells.
For the body write $F_s$ for the coefficientwise absolute strong
source tail price on width $s$ from the preceding result. Its
formula bounds the sum of *individual uniform-in-time* Fourier
coefficients times their angular exponential weights.

Let $q=P(a z_\tau+b z_\theta)$, $g=P(b z_\tau+c z_\theta)$, where
$P$ keeps all $|j|\ge K$. On an open interval between the nodes
of its own frequency, $q_j'$ is the sum, with the original signs,
of the forcing $f_j$, the coefficient of $Vz$, and
$i(3j)g_j$. No jump at another frequency's node is inserted into
this equation. If the interval has length $t$, its two one-sided
trace bounds follow from the integral fundamental theorem:
$$
 |z_j|\le\tfrac12\sqrt t\,\|z_j'\|_2,\qquad
 |q_j|\le t^{-1/2}\|q_j\|_2+\sqrt t\,
       \bigl(|3j|\|g_j\|_2+\|(Vz)_j\|_2\bigr)+t\sup|f_j|.
$$
Here $\delta/(\nu+\delta/h_i)\le t\le\delta/\nu$ and
$h_i>.00037$, so $1/t\le(|3j|+4)/\delta$.
This estimate uses the volume density of the actual force on the
individual interval. A bound just in the dual norm would not support
the last term or the ensuing second derivative.

Use successive strips $(s_0,s_1,s_2,s_3)$ equal to
$(.00018,.00014,.00010,.000021)$ on the full annulus and
$(.00114,.00108,.00102,.0009)$ on the negative band. Let
$l_{ab}=1.415\,e^{-(s_a-s_b)N}$. For norms on one translated
circle the factor $1.415>\sqrt2$ permits summing the positive and
negative frequencies from the two original boundary norms. The relevant
multipliers $n^p e^{-(s_a-s_b)n}$, $p\le3/2$, decrease for
$n\ge N$ at all strip losses used below. At $s_1$ the flux
point-in-time $L^2_\theta$ price is
$$
 L_q=l_{01}\!\left[
 \sqrt{(N+4)/\delta}(25.61+3.09Q)E+
 \sqrt{\delta N}(3.09+21.26Q)E+
 \sqrt{\delta/N}\,66.22QE\right]+(\delta/N)F_{s_1}.
$$
The same trace estimate gives
$U_1=l_{01}\sqrt{\delta/(4N)}E$ for the value and $NU_1$
for its angular derivative. At each time the actual compressed
multiplier $PaP$ on the complex translated circle has real part
above .0125. Solving that *complete* angular equation gives
$$
 P_1=(L_q+3.09N U_1)/.0125
$$
for $z_\tau$ at $s_1$, including the one-sided values. At $s_2$
bound $z_\tau,z_{\tau\theta}$ by $P_2=l_{12}P_1,NP_2$, and
$z,z_\theta,z_{\theta\theta}$ by $U_2,NU_2,N^2U_2$ with
$U_2=l_{02}\sqrt{\delta/(4N)}E$. For the absolutely continuous
density of the pure second radial derivative use the full true
nondivergence formula with its two Codazzi coefficients and the
angular derivative of the type correction:
$$
 P_{22}=\frac{F_{s_2}+2(3.09)NP_2+21.26N^2U_2+730P_2+
       (326+4.06/(.005-s_2))NU_2+66.22U_2}{.0125}.
$$
In taking these densities, each Fourier flux has its original atom at
each of its own nodes. Their total variations on a strictly smaller
strip are finite: the number of intervals per mode grows at most
linearly with $\nu$ and each modal jump costs at most twice its
proved flux trace supremum. The extra polynomial factor is summable
after any positive angular loss. Within each original cell the known
radial multiplier is Lipschitz in time. Its bounded angular inverse
therefore transfers the absolutely continuous flux derivative and
its atomic part separately. The formulas bound the one-sided regular
reads, or their essential envelopes on the open original cells, while
retaining every atom in the weak equation.

Finally the conversion from either $s_2$ edge to point supremum
at $s_3$ costs $2e^{-(s_2-s_3)N}/\sqrt{1-e^{-6(s_2-s_3)}}$.
With $1/w<103$, $|u|<1.003$, apply the original conformal
gradient and Hessian formulas to these six material partials.

| Physical read | Whole annulus, width .000021 | Negative cells, width .0009 |
|---|---:|---:|
| Height | $1.088\,10^{-56}$ | $7.104\,10^{-34}$ |
| Radial gradient | $5.718\,10^{-43}$ | $3.818\,10^{-20}$ |
| Angular gradient | $6.721\,10^{-50}$ | $4.391\,10^{-27}$ |
| Regular radial Hessian | $1.984\,10^{-33}$ | $1.369\,10^{-10}$ |
| Mixed Hessian | $3.534\,10^{-36}$ | $2.360\,10^{-13}$ |
| Angular Hessian | $5.948\,10^{-41}$ | $3.971\,10^{-18}$ |
| Extra radial gradient | $5.889\,10^{-41}$ | $3.932\,10^{-18}$ |
| Extra angular gradient | $6.923\,10^{-48}$ | $4.523\,10^{-25}$ |

## Trace equations left by the elimination

The real full tail source restricted to $Z$ has norm below
$1.625\,10^{-58}$, because its two cap terms vanish. Coercivity gives
the claimed $3.413\,10^{-57}$ for the full real $H^1$ correction.
The remaining high load is $Q_{\ge K}(r-B_Az)$. It vanishes on
$Z$, so it is precisely a load on the quotient by the prescribed
nodal zero space, with dual norm at most
$1.625\,10^{-58}+2.394\,10^{-64}+120(3.413\,10^{-57})
 <4.10\,10^{-55}$.
This includes the two true outer conormal reactions. Into material
angles below $K$ the change has norm at most $120\|z\|_{H^1}$.
The actual restrictions of $z$ to the two cuts and the original
amplitude anchor vanish; both affine gauges are unchanged. The
two-leg phase covector has norm below $10^9$ on any such real full
material field, by the integral Cauchy–Schwarz estimate in the original
expansion theorem. Its new read is below $3.413\,10^{-48}$. Exact
elimination of the remaining nodal quotient, its coupling to lower
angles, and this phase read is required for an unrestricted solution.


[Preceding estimate](2026-12-10-e68bc6c3-R633-all-untested-high-material-rows.md).

Sources: [r633_analytic_zero_node_tail.py](r508_physical_material_integral/r633_analytic_zero_node_tail.py). Run the linked Python calculation with no arguments. Regenerated numerical output SHA-256 56ff53a7585afbbb0405aee1a49a5165280d1ff75c32a2931a29925f290b4d18.
