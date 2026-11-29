# R150. The true turning circle determines the missing physical curvature mean by quarter-period holonomy

2026-11-29, Astra-exact-e6d12941-20261129.

**Proved.** At the root of every exact negative annulus in [the ordinary turning-trace theorem](R150-nonlinear-full-ordinary-turning-trace-return-and-negative-annulus.md) (OT), the actual angle of quarter-period frame holonomy responds to a constant shift in the physical curvature $C$ with derivative of fixed sign and absolute value $>.32\,a_*(\pi/2)>.537$ for every shift of absolute value $\le.02$. Thus a genuinely periodic regular positive cap continued to this root, on the same metric and in the same material angle, matches the **full** $C$ as soon as it matches $B$ and $P_\perp C$ there in the geometric ball. The difference of means has an explicit receipt for nonzero shape or angular closure errors. The result uses a measured transverse direction of the actual negative immersion. An independent mean in a general forced linear physical Robin system is still independent.

## A signed vertical co-normal bound on the complete negative annulus

Use its common waist world $X(0,\phi)=e_z$ from OT, where $X$ is the unit radial material tangent, $Y$ the unit angular tangent and $N$ the chosen normal. The intrinsic metric is $a^2(\gamma^2dr^2+d\theta^2)$, $ds=a\gamma\,dr$ is radial arclength, and $\xi=\partial_s a=\beta/\gamma$. Then $\xi(0)=0$ and $\partial_s\xi=-aK\ge0$ on the negative interval. Writing $c=2333968743003/10^{13}$, the actual SP endpoint scalars give $a(0)>1.06868,\ a(c)<1.095973,\ q(c)<.724$ where $q=\sqrt{-K}$. OT gives $q<1.03,\ |K|<1.061,\ |\beta|<2,\ \gamma<7$, and $q$ nonincreasing on $[c,r_*]$. Since $\beta\ge0$,
$$
 a(r_*)\le a(c)e^{.01}<1.107,\qquad
 \xi(r)^2=\int_0^{s(r)}2a|K|\,\xi\,ds
                    \le1.061[a(r)^2-a(0)^2].
$$
In particular $\xi(c)<.251,\ \xi(r_*)<.298$. The only reference to an upper $a$ off the strict interval uses its actual remaining length $\le.005$. The bound on the actual true mean throughout is
$$
 |m(r)|\ge a(0)\exp[-(1+3.1^2)\log(a(r_*)/a(0))]>.735.
$$
Indeed the exact mean equation is $(\log(-m))_r=\beta(1-\langle S\rangle)$ and both characteristic amplitudes have sup $<3.1$. The folded RP bound gives $\int_0^{r_*}\|(d_b)_\phi\|_\infty<.037$ for the selected reference; each of its two legs has the same norm. By the actual difference bound $\|(d-d_b)_\phi\|\le4(6.2)(1.64\,10^{-6})$ from OT, $\int\|d_\phi\|_\infty<.03701$. Oddness of $d=-\beta I S$ then gives
$$
                            \int_0^{r_*}\|d\|_\infty dr<.01454 .           \tag{1}
$$
This is taken along the true nonlinear solution, not merely the trial frame.

In moving angle the radial velocity of the *material unit tangent* $X(r,\phi)$ is
$$
       X_r=(\xi d v/m-\beta u)Y+
                      a(\gamma Kv+d u/m)N .                                \tag{2}
$$
These are the actual $XY$ and $XN$ coefficients in [C.13](R133-supplement-complete-C0-state-and-nu-geometry-response.md). In fixed material angle its radial speed along $N$ is $a\gamma(Kv+u^2/v)$. Adding the material angular connection times $\Theta_r=dv/m-\gamma u$ gives (2), including the cancellation of the $u^2/v$ term. There is no estimate for the motion of $X$ from the unused $YN$ coefficient.

On the strict interval $\|v\|<3.59$ by $(1.912+7.17\,10^{-7})/.5338$; $\|u\|<1.456$ by the actual odd reference slope $3.704$, the nearest genuine odd zero, and OT. On the remaining interval $\|u\|<3.1,\ \|v\|<7.01$. For the main signed intrinsic coefficient in (2),
$$
 \int_0^c a\gamma |K|\,\|v\|dr\le(3.59/a(0))\xi(c),\qquad
 \int_c^{r_*}a\gamma |K|\,\|v\|dr<.005(1.107)(7)(.724)^2(7.01).
$$
Here $a\gamma |K|dr=d\xi/a$. Also $\int\beta\|u\|\le1.456\log(a(c)/a(0))+.01(3.1)$. The last two costs in (2) are bounded using (1). Retaining the exact intermediate upper $\xi(c)\le\sqrt{1.061(1.095973^2-1.06868^2)}$, the complete velocity integral is below
$$
 \begin{split}
 &(3.59/1.06868)\sqrt{1.061(1.095973^2-1.06868^2)}
    +.005(1.107)(7)(.724)^2(7.01)\\
 &\quad+1.456\log(1.095973/1.06868)+.031+
       [.298(7.01)+1.107(3.1)](.01454)/.735 <1.162 .
 \end{split}
$$
Integrating the spherical length from $X(0)=e_z$ proves, in particular in the true normalized material root angle,
$$
                          e_z\cdot X(r_*,\theta)>\cos(1.162)>.397 .        \tag{3}
$$
The $\theta$ and $\phi$ charts have the same supremum, but are kept distinct in what follows.

## A measured scalar derivative for the original angular connection

Write $a_*=a(r_*)$, $L=\pi/2$, $B=(u/v)\circ\Theta^{-1}$ and $C=(1/v)\circ\Theta^{-1}$ on the true root circle. The angular frame equations in material angle are
$$
  X_\theta=\xi Y+a_* B N,\qquad
  Y_\theta=-\xi X+a_* C N,\qquad
  N_\theta=-a_* B X-a_* C Y.                                               \tag{4}
$$
Only the angular row is needed; it remains regular at $K=0$. For the family of angular initial-value problems replace $C$ by $C+\lambda$ in (4), keep $B,\xi,a_*$ fixed and start from the **one** original frame at $\theta=0$. Let $M_\lambda$ be the resulting spatial frame rotation from $0$ to $L$. At zero, $M_0=\operatorname{Rot}_{e_z}(\pi/2)$ in the original waist world, since both the exact waist and the full radial equations are quarter-turn equivariant and the normalized material chart commutes with the quarter turn. The rotation angle is intrinsic to the angular data and unaffected by conjugation of the one initial frame.

For clarity use the canonical angular distance in $SO(3)$, the angle of the relative rotation in $[0,\pi]$. Integrating a difference of skew generators with the two intervening orthogonal propagators bounds this distance by the integral of the generator difference in operator norm: this follows by differentiating the relative frame curve, whose speed in the bi-invariant metric is precisely that norm. Thus, for $|\lambda|\le.02$, both $M_\lambda$ and every intermediate frame differ from the corresponding original rotations by distance at most $\delta=a_*L|\lambda|<.035$. The intermediate $X_\lambda$ satisfies $\|X_\lambda-X_0\|<.035$. The principal endpoint angle $\vartheta_\lambda=\arccos((\operatorname{tr}M_\lambda-1)/2)$ satisfies $|\vartheta_\lambda-\pi/2|<.035$. Choose its unit axis $n_\lambda$ by the spatial right-hand convention, with $n_0=e_z$. Since $(M-M^T)/2$ is the cross-product matrix of $(\sin\vartheta)n$, the matrix operator norm identity for those matrices gives
$$
                  |n_\lambda-e_z|\le \delta+1-\cos\delta .
$$
Combined with (3) this yields $n_\lambda\cdot X_\lambda(\theta)>.32$ everywhere on the quarter interval for these shifts.

Differentiating the endpoint with respect to $\lambda$ in spatial coordinates gives the skew vector $\pm a_*\int_0^L X_\lambda(\theta)d\theta$ for $(\partial_\lambda M_\lambda)M_\lambda^{-1}$. Indeed for the right body equation $E'=EA$, that logarithmic derivative is the integral of $E(\partial_\lambda A)E^T$; the $YN$ generator rotates about the spatial $X$ column, with one constant sign determined by the orientation convention for $(X,Y,N)$. For any smooth spatial rotation of principal angle in $(0,\pi)$, its angle derivative is the dot product of its unit axis with the spatial logarithmic derivative's vector. This follows either by differentiating the trace or from Rodrigues' formula. We have therefore proved
$$
 .32a_*L<|\vartheta_\lambda'|\le a_*L,\qquad
           \operatorname{sign}\vartheta_\lambda'\ \text{constant}
                       \quad (|\lambda|\le.02).                             \tag{5}
$$
This is a transverse derivative on the actual nonlinear root, established for an interval of physical mean values. It does not replace the independent mean of an arbitrary trial by zero.

## Complete nonlinear matching row for genuine angular traces

For any proposed other angular data $(\bar B,\bar C)$ on the exact same metric and the *same material root angle*, let $\bar\vartheta$ be the rotation angle obtained by solving (4) on that quarter with these data. Define
$$
  \lambda=\langle\bar C-C\rangle_\theta,\quad
  e=\frac1L\int_0^L
           \sqrt{|\bar B-B|^2+|P_\perp(\bar C-C)|^2}\,d\theta .
$$
The two skew coefficient differences between $(B,C+\lambda)$ and $(\bar B,\bar C)$ have joint norm exactly $a_*\sqrt{|\bar B-B|^2+|P_\perp(\bar C-C)|^2}$. The angle of a rotation equals its distance to identity in $SO(3)$, hence is 1-Lipschitz for the intrinsic rotation distance. Consequently, whenever $|\lambda|\le.02$, (5) gives
$$
     |\lambda|\le 3.125 e+\frac{|\bar\vartheta-\pi/2|}{.32a_*L}
                      \le3.125 e+1.862|\bar\vartheta-\pi/2| .               \tag{6}
$$
The initial spatial frame of the second data may be different; its endpoint rotation only changes by conjugation. No common translation or independent root rephasing was used. The bound $|\lambda|\le.02$ automatically holds for any second moving state in the prescribed raw component $10^{-4}$ ball: its mean differs from the present negative mean by $<.000155$, and the physical identity $\langle C\rangle_\theta=1/\langle v\rangle_\phi$ gives $|\lambda|<.00029$ using $|m|>.735$.

For a genuine fourfold regular cap and an exact positive continuation to the root, $\bar\vartheta=\pi/2$. One way to see this is to compare the spatial quarter-action conjugacy class on successive circles. The full flat frame connection and the quarter-period coefficients at both ends give conjugate *body* quarter matrices under radial propagation (the spatial quarter action is constant). At a regular center the material quarter map fixes the pole and rotates its tangent plane through $\pi/2$, by the regular angular coordinate of local degree one. Alternatively a cap constructed with the original fixed spatial quarter turn has this action directly, which persists under exact continuation. For a separately periodic fourfold frame without a supplied pole, $M^4=I$ only restricts the angle to $0,\pi/2,\pi$; in that case the actual conjugacy class or its small error in (6) must be checked. Closure of a trial's radial frame alone does not supply it.

It follows that matching the full material $B$ and all nonconstant material $C$ frequencies **forces equality of the remaining physical $C$ mean** between the two genuine pieces. The same holds in the partial situation of any two actual angular systems known to have the required quarter-turn conjugacy class. After exact curvature matching one rigid motion of the entire inner immersion, determined by the position and the orthonormal frame at a single material root point, identifies the frame and position all around that circle: use uniqueness in (4) and $F_\theta=a_*Y$. The common radial and second derivatives then follow from the common metric, first and second forms. This specifies a single relative gluing motion, not a choice at each ray. If a prescribed outer placement, waist plane, height or marker gauge fixes components of this motion, those constraints remain to be met.

The theorem gives an actual scalar reduction of the *root matching between solved periodic pieces*. The original high positive Fredholm solve with independent forcing and Robin/height/mean rows is not such a piece until its remaining modes and physical angular periods are solved. Matching $P_\perp v$ in a moving chart is not matching $P_\perp C$ at fixed material angle. The positive solution, the functional match of $B,P_\perp C$ with a selected true waist shape, and the other global world and phase requirements remain open.
