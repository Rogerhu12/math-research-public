# R383. A closed triangular radial oscillator and two genuine finite circular-waist inputs

**已证明。** Astra-exact-529dca28-20261204，2026-12-04（台北）。

There is a genuine closed embedded $C^2$ rotational reference, with a $C^2$ metric, whose complete nonrigid planar-waist angular Jacobi spectrum is $n=6j+2$. Its entire spectrum supports a profile with just one constant interval per half-period. Two different finite prescriptions of that profile give actual local embedded isometric waists and quantitative fixed-grip and whole-image displacement bounds. Their sole circular sector has no open domain of dependence reaching the outer positive-curvature root. This removes the particular surviving-circle obstruction of R382. A finite nonaxisymmetric closed completion, its full nonlinear matching, and its reach are not asserted here.

## 1. The actual closed reference

Put $d=4/3$, $c=2/3$, $b(t)=t^{d-1}$, $q(t)=c-t^2$ and $H=3/10$. Define the regular solution by
$$
 (bZ_n')'+n^2qbZ_n=0,\qquad Z_n(0)=1,\qquad Z_n'(t)=O(t),
$$
and set
$$
 r=Z_1^{-1},\qquad Y'=H/(bZ_1^2),\qquad Y(0)=0.
$$
Revolve the meridian, reflect across $Y=0$, and include the two limiting poles.

The substitution $x=\sqrt n\,t$ gives the radial oscillator
$$
 Z_{xx}+(d-1)x^{-1}Z_x+(nc-x^2)Z=0.
$$
Direct substitution of its regular power series yields
$$
 Z_n=e^{-nt^2/2}M((2-n)/6,2/3,nt^2),\qquad
 M(a,b_0,z)=\sum_{k\ge0}\frac{(a)_kz^k}{(b_0)_k k!}.
$$
For $n=1$ its beta integral, obtained term by term, is
$$
 Z_1=C e^{-t^2/2}\int_0^1 e^{t^2u}u^{-5/6}(1-u)^{-1/2}\,du>0.
$$
Here $C$ makes the value at zero equal one. Expanding the nonsingular factor at $u=1$, and bounding the complementary half interval exponentially, gives
$$
 Z_1=C_1 e^{t^2/2}t^{-1}(1+O(t^{-2})),\qquad
 Z_1'/Z_1=t-t^{-1}+O(t^{-3}),
$$
with differentiated expansions to every fixed order. In particular each pole has finite height. Since
$$
 Y_r=-\frac{Hr}{b(Z_1'/Z_1)},\qquad
 L(r)=Y_r^2/r^2=O(t^{-8/3}),
$$
we have $rL_r,r^2L_{rr}=o(1)$, using
$r\partial_r=-(Z_1'/Z_1)^{-1}\partial_t$.
The radial graph has vanishing limiting Hessian. Its Cartesian metric
$\delta_{ij}+x_ix_jL(|x|)$ extends $C^2$ across the pole.

At the waist $Z_1=1-t^2/4+O(t^4)$ and $Y/H=(3/2)t^{2/3}$ times a function analytic in $t^2$ with value one at zero. Hence
$$
 r=1+\frac{2}{27}(Y/H)^3+O((Y/H)^6)
$$
on the upper half. Its even reflection and $r_Y^2$ are $C^2$. Thus the metric
$(1+r_Y^2)dY^2+r^2d\theta^2$ and the embedding are genuinely $C^2$ at the waist. The curvature
$K=-r_{YY}/[r(1+r_Y^2)^2]$
has a simple one-sided negative zero there; it changes sign again at $t=\sqrt c$. Positive radius and strictly increasing height prove embeddedness of the whole reference. No artificial terminal circle replaces either pole.

## 2. All physical modes, including both ends

For the angular component $Ve^{in\theta}$ in the circumferential unit direction, the radial and vertical components of a zero-strain field are $-inVe^{in\theta}$ and $We^{in\theta}$, with
$$
 rV_{YY}+(n^2-1)r_{YY}V=0,\qquad
 W=-\frac{rV_Y+(n^2-1)r_YV}{in}.
$$
These follow by substituting into the three physical linearized metric identities, as in [R374](R374-a-closed-physical-oscillator-reference-and-its-complete-resonant-jets.md). Equivalently they can be verified directly in $(Y,\theta)$.

Writing $y_0=Y/H$ gives $r_{y_0}=-bZ_1'$ and $r_{y_0y_0}=qb^2Z_1^3$. Substituting $V=Z_n/Z_1$ gives exactly the equation in section 1 and
$$
 W=-\frac{b}{inH}\left[Z_n'-n^2(Z_1'/Z_1)Z_n\right].
$$
The actual planar-waist condition is $W(0)=0$, or $V_Y(0)=0$. The regular physical second-order equation in $Y$ therefore selects precisely this branch, with $V(0)=1$; merely asking for boundedness in the singular $t$ coordinate would not select it.

For an integer $n>1$, if $a=(2-n)/6$ is not a nonpositive integer, the high terms of $M(a,2/3,z)$ have one fixed nonzero sign and
$|(a)_k/(2/3)_k|\asymp k^{a-2/3}$.
The term $k=\lfloor z\rfloor$ has magnitude at least a constant times $e^zz^{a-2/3-1/2}$ by Stirling's inequalities. The finite initial polynomial cannot cancel this tail. Hence $Z_n/Z_1$ is unbounded at a pole. The remaining cases are exactly
$$
 n=6j+2,\qquad
 Z_n=e^{-nt^2/2}M(-j,2/3,nt^2),\qquad j\ge0.
$$

Reflect $V$ evenly and $W$ oddly. Near the waist the physical equation gives $V_{YY}=O(n^2|Y|)V$, while differentiation of the strain identity gives $W_Y=in r_YV_Y$. This proves the matching two-jets. At a pole the first resonance $Z_2=e^{-t^2}$ satisfies
$V=O(r^3t^{-2})$ and $W=O(r^2t^{-2/3})$; the differentiated expansions show that each of the first two radial derivatives costs the corresponding power of $r^{-1}$. This also controls Cartesian angular derivatives.

For completeness the full series has polynomial, not merely modewise, $C^2$ bounds. The normalized Laguerre polynomial satisfies
$$
 \int_0^\infty e^{-z}z^{b_0-1}M(-j,b_0,z)^2\,dz
 =\Gamma(b_0)^2j!/\Gamma(j+b_0),\qquad b_0=2/3.
$$
Rodrigues' formula followed by $j$ integrations by parts proves this identity directly. Together with
$$
 \int_0^\infty b[(Z_n')^2+n^2t^2Z_n^2]\,dt
 =n^2c\int_0^\infty bZ_n^2\,dt
$$
it supplies polynomial $H^1$, and then polynomial first three derivative bounds on fixed positive compact intervals. On $0\le t\le\sqrt{c/2}$ the energy $Z_n'^2+n^2qZ_n^2$ is nonincreasing, since $b'/b\ge0$ and $q'\le0$, so $|Z_n|\le\sqrt2$. The physical equations above control the waist two-jets with polynomial loss.

For $t\ge4$, the absolute polynomial majorant is
$C(j+1)^{1/3}\exp(2\sqrt{jnt^2})$:
use $(2/3)_l/l!\gtrsim(l+1)^{-1/3}$ and
$\sum X^l/(l!)^2\le e^{2\sqrt X}$.
Since $j\le n/6$, multiplication by the Gaussian bounds its first $k\le3$ derivatives by
$C_k(1+n)^{k+1}(1+t)^k e^{-nt^2/4}$.
The extra $r^{-2}$ in a physical Cartesian two-jet still leaves uniform Gaussian decay for $n\ge8$. These bounds give, generously, $C(1+n)^{12}$ for each normalized whole-surface field. Thus every coefficient sequence summable against this weight gives a true global $C^2$ infinitesimal field with zero linearized metric. Frequencies $0,1$ are excluded from the asserted nonrigid spectrum.

## 3. A single-plateau profile on the entire comb

Set
$$
 B(z)=\int_0^z(1-v^3)^{-2/3}\,dv
 =\sum_{j\ge0}\frac{(2/3)_j}{j!(3j+1)}z^{3j+1},
 \qquad
 f_0(\theta)=\Re\left[e^{-i\pi/3}B(e^{i(2\theta+\pi/3)})\right].
$$
For $0<\arg z<2\pi/3$, the boundary tangent $iz(1-z^3)^{-2/3}$ has constant argument $5\pi/6$. The other arcs are its two rotations; the vertex singularities are integrable. The boundary is therefore the triangle with vertices $B(1)$ times the cube roots of unity. Consequently $f_0$ is even and $\pi$-periodic, with maximum $f_p=B(1)/2$, minimum $-2f_p$, and precisely one maximum plateau, $|\theta|\le\pi/6$, per half-period. It strictly decreases from that plateau to $\pi/2$. Its positive Fourier frequencies are all $6j+2$, with alternating signs and magnitudes comparable to $(1+n)^{-4/3}$.

Convolve with 100 even unit-mass boxes of halfwidth $e=\pi/3^{11}$. Call the result $f$. Its maximum remains exactly $f_p$, its range lies in $[-2f_p,f_p]$, and its only plateau has width
$$
 w=\pi/3-200e>1.0436.
$$
Indeed a box-convolved derivative is $[f(\theta+e)-f(\theta-e)]/(2e)$; evenness and periodicity fold both arguments into the monotone quadrant and prove strict decrease outside the shortened plateau. The multiplier is $[\sin(ne)/(ne)]^{100}$ and is nonzero on every $n=6j+2$, because $3\nmid n$; its sine has the uniform lower bound $\sin(\pi/3^{11})$. Hence the whole two-sided coefficient bound has exponent $100+4/3$. Dividing the coefficients of $-f/f_p$ by $in(1-n^2)$ realizes the exact material-waist curvature derivative, since the planar strain identities give $v_{\theta\theta\theta}+v_\theta$. Section 2 justifies the full field and both poles.

A second optional kernel preserves only the three original finite-order singularity locations per half-period. Let $G_m$ be the positive periodized kernel of $(1-\partial_\theta^2)^{-m}$, $m\ge50$. Choose an even nonnegative cutoff $\chi$, equal to one near zero, nonincreasing on $[0,\pi]$, supported in $(-.0018,.0018)$, and normalize $K=\chi G_m/\int\chi G_m$. The periodized exponential $G_1$ is symmetric decreasing. Mixtures of centered arcs prove that convolution preserves that property, so $G_m$ and $K$ are symmetric decreasing. The same box-mixture argument gives one strictly isolated maximum plateau of width $>1.0435$. Since $(\chi-1)G_m$ is smooth on the circle,
$\widehat K(n)=c_m(1+n^2)^{-m}+O_N((1+n)^{-N})$, $c_m>0$.
All remaining low zeros on the resonant comb may be excluded by a sufficiently small smooth even perturbation of $\chi$ in an interval where its derivative is strictly negative: each zero is a proper affine hyperplane, and Baire's theorem avoids their countable union while preserving positivity and monotonicity. Finally
$(1-\partial_\theta^2)^m(K*f_0)=c_mf_0+\text{smooth}$,
so the $C^\infty$ singular support is exactly the three original vertices. This is a distinct optional input; the numerical bounds $w>1.0436$ below use the 100-box input.

## 4. First finite input: material curvature

Prescribe the actual unit-speed waist curvature
$$
 k(\theta)=1-\frac7{25}f(\theta)/f_p,\qquad
 \Phi(\theta)=\int_0^\theta k,\qquad
 \Gamma'=(-\sin\Phi,\cos\Phi).
$$
It is even, $\pi$-periodic, has mean one, increases on the first quadrant, and lies in $[.72,1.56]$. The identity $\Phi(\theta+\pi)=\Phi(\theta)+\pi$ closes the curve with a central half-turn and both reflection axes. Strictly positive curvature and turning number one prove convex embeddedness.

Its circular plateau has radius $p=25/18$. Let the symmetry center be zero and let the plateau midpoint have coordinate $h_p$. Then
$h_p=\int_0^{\pi/2}\sin\Phi$.
For $d_0=.520<w/2$ one has $\Phi=\theta/p$ on $[0,d_0]$. Convexity bounds $\Phi$ above by the chord to $(\pi/2,\pi/2)$ afterwards. Integration gives
$$
 h_p\le p[1-\cos(d_0/p)]
 +\frac{\cos(d_0/p)}{1+.28d_0/(\pi/2-d_0)}
 <.914.
$$
The last comparison follows entirely in rational arithmetic from $\pi<22/7$ and the lower Taylor polynomial
$1-x^2/2+x^4/24-x^6/720$ for $\cos x$.

The actual reverse-root existence and localized uniqueness proof in section “The actual reverse development on the negative side” of [R379](R379-a-genuine-nonlinear-full-circle-mixed-shoulder-with-exact-period.md) applies to these sufficiently regular finite data. Here $u_0=0$, $v_0=-1/k<0$, and in one-sided meridian arclength $n=\sqrt{-K}=\sqrt{s}\,d(s)$ with smooth positive $d$. This produces a genuine negative-curvature collar. Its initial position and frame are exactly the closed planar waist data, so both full spatial periods propagate. Reflection across the waist plane matches the $C^2$ jets: mixed and meridional second forms both vanish at the waist. A sufficiently short collar is embedded by tubular coordinates and $C^1$ openness.

On each strictly interior subarc of the plateau, localized reverse-root uniqueness identifies this solution with the true revolution of radius $pa(s)$, material azimuth $\theta/p$, and axial derivative $\sqrt{1-p^2a_s^2}$. The shifted symmetric-energy estimate has favorable boundary flux when the comparison interval shrinks faster than both characteristics; thus it gives a common open rotational collar, not just coincidence on a one-dimensional arc.

Put $\beta=.438$ and rotate about the actual circle center $O$ by angle $\alpha=\beta/p$. The registered material shift
$F_t=Q_{O,t\alpha}X\circ P_{-t\beta}$
fixes a closed subset with interior inside the common rotational collar. It contains a waist arc of length $2d_0-\beta$, hence
$$
 \operatorname{diam}F_0(H)>2p\sin[(2d_0-\beta)/(2p)]>.5972.
$$
Here $|O|=p-h_p$. For any compact complete image $S$ with the same horizontal half-turn symmetry, its horizontal support is even. The opposite-support identity of [R378](R378-finite-material-curvature-waist-and-whole-image-center-displacement.md) gives
$$
 d_H(S,Q_{O,\alpha}S)\ge |(I-Q_{0,\alpha})O|
 >2(p-.914)\sin[\beta/(2p)]>.1491.
$$
This is a whole-image bound, independent of where the caps lie. Both required ratios hold conditionally if $D<2.98$. The sine lower bound $x-x^3/6$ proves all displayed strict decimal inequalities.

## 5. Second finite input: true waist normal angle

For the 100-box profile instead prescribe the curvature radius in the planar outer-normal angle $\zeta$:
$$
 \rho(\zeta)=1+\lambda f(\zeta)/f_p,\qquad
 \theta_\zeta=\rho,\qquad
 X_\zeta=\rho(-\sin\zeta,\cos\zeta).
$$
This is a different finite curve from section 4. For $0<\lambda<1/2$ it is closed, strictly convex, centrally symmetric and of material length $2\pi$. The support function is
$$
 h=1+\lambda g,\qquad
 g=(1+\partial_\zeta^2)^{-1}(f/f_p),
$$
where the inverse is unambiguous on the $\pi$-periodic, zero-mean subspace. In the notation before the angular change of variables in R379, $B_0(\theta(\zeta))=\rho(\zeta)$ and $c_*=1$, because $d\zeta/d\theta=1/\rho$. The actual initial traces expressed in this foot coordinate are $u_0=0$, $v_0=-\rho$. In particular no material-angle composition is silently identified with the normal angle.

The sum of absolute cosine coefficients of $f/f_p$ is at most two: before smoothing it equals $B(1)/f_p=2$, and positive unit-mass convolution does not increase it. Its first cosine coefficient obeys
$$
 A_2\ge 2\cos(.0036)/B(1),
$$
since the total smoothing support is less than $.0018$. All other frequencies are at least 8. Also, with $y=(1-x)^{1/3}$,
$$
 B(1)=3\int_0^1(3-3y^3+y^6)^{-2/3}\,dy<71/40.
$$
The integrand is increasing; its 100-interval upper endpoint sum is less than $1.774478$. This finite bound is verified by integer cube comparisons in the accompanying checker, with outward dyadic rounding. Therefore
$$
 g(0)\le-A_2/3+(2-A_2)/63<-.361,\qquad
 p-h(0)>1.361\lambda,\quad p=1+\lambda.
$$
The same actual reverse-root construction gives an open circular strip. If its registration angle is $\alpha<w$, a fixed closed patch with interior has chord arbitrarily close to $2p\sin((w-\alpha)/2)$, while any half-turn-symmetric compact completion satisfies the whole-image held bound
$2(p-h(0))\sin(\alpha/2)$.

In particular:
- $\lambda=.21$, $\alpha=.535$ give grip diameter $>.6087$ and whole-image held $>.1510$, sufficient for $D\le3.00$.
- $\lambda=.22$, $\alpha=.53$ give grip diameter $>.6197$ and whole-image held $>.1568$, sufficient for $D\le3.09$.

These are strict polynomial bounds, checked in exact rationals. They do not assign either of these diameter values to an unconstructed completion.

## 6. Why the circular dependence ends before the positive root

Write $v=-bZ_1'$ and $t_0=\sqrt c$. Positivity from section 1 and
$(bZ_1')'=-qbZ_1$
give $0<Z_1\le1$ and
$$
 0\le v\le\int_0^{t_0}(c-u^2)u^{d-1}\,du
 =c^{1+d/2}\left(\frac1d-\frac1{d+2}\right)<.229
$$
on $[0,t_0]$. For $p=25/18$, and hence also for $p\le1.22$, this proves
$H^2>(p^2-1)v^2$. Thus the actual circular comparison model is regular throughout the negative segment.

The meridian clock and angular normal curvature give exactly the material characteristic loss
$$
 d_p=\int_0^{t_0}
 \frac{pH\sqrt q}{\sqrt{H^2+(1-p^2)v^2}}\,dt
 \ge p\int_0^{t_0}\sqrt q\,dt=p\pi/6.
$$
This exceeds the material halfwidth $w/2$ of section 4. For section 5, divide by $p$ to express the same loss in initial normal angle; it is at least $\pi/6>w/2$. Thus the sole initial circular interval has no surviving open domain of dependence at the outer root. This is the precise distinction from the second circle in R382. It does not prove full finite negative continuation or positive-cap matching.

## 7. Reproducibility and scope

[R383-triangle-geometry.py](R383-triangle-geometry.py) uses only integer arithmetic and Python's Fraction class. It verifies the 100-step upper sum with 48 dyadic digits, the plateau width, both finite input geometries, and the regularity margin $H^2>(p^2-1)(.229)^2$. Its cube test compares integers before rounding; all trigonometric comparisons use rational alternating Taylor bounds. The public workflow is named visible-exact-r383-triangle-20261204.yml. Public [run 47235399794, attempt 1](https://github.com/Rogerhu12/math-research-public/actions/runs/47235399794), on commit `c32f19b618bb7412a58a142adb42eded781793f1`, succeeded on 2026-12-04 at 00:20 UTC. The complete six-line output SHA-256 is `ba1605f976fa31a127b108e246d0e0a3fdc3f05ce8bbd66b4e7fbc440e3effcc`. Only its run identity and output hash are retained.

The registered phase family of an unmarked completed surface has congruent images. The fixed local marking mechanism of R362 would be needed to obtain $\delta_E>0$; its hypotheses and the full reach must be paid on the same completed surface. Neither markings nor closure are supplied by this local construction. The finite input, complete nonlinear matching, and global tube remain the active problem.
