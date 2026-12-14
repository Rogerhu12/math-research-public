# Explicit closed caps and their position derivatives on a full large motion

**Proved geometry and a numerical evaluation program.** The construction below has a family of closed embedded spheres continuous in the $C^2$ topology, satisfying
$$
           D_0<2.723,\quad {\rm reach}\ge .303>.1112D_0,\quad
           \delta_{\rm mat}>.916>.336D_0,\quad\delta_{\rm E}>0
$$
with the two inequalities for displacements holding at the same time. The spheres have flat polar disks and a short cylinder at the waist. This gives an explicit alternative to the smoothing stage of [the true negative belt construction](./R940-a-closed-thick-motion-preserving-the-actual-repaired-metric-on-a-whole-negative-waist.md). The bare caps are convex. They are starting positions for a solve allowing changes of shape. They do **not** preserve a common metric. The exact negative-belt replacement described at the end is separate.

## Evaluator

Use [the NumPy program](https://github.com/Rogerhu12/math-research-public/blob/ce941609414a20dd1f1211161bc2ec8952ca8f05/topics/visible-flex-new-mechanism/scripts/r940_explicit_closed_caps_with_both_flat_poles_and_fractional_parallel_arclength.py) and [workflow](https://github.com/Rogerhu12/math-research-public/blob/ce941609414a20dd1f1211161bc2ec8952ca8f05/.github/workflows/angular-projection-at-seventeen-spheres.yml) at ce941609414a20dd1f1211161bc2ec8952ca8f05. It needs no archive.

```python
from r940_explicit_closed_caps_with_both_flat_poles_and_fractional_parallel_arclength import ClosedCap
cap = ClosedCap(t)
X, Xv, Xa, Xvv, Xva, Xaa = cap.evaluate(v, phi)
x, y, angle, curvature = cap.waist(s)
```

Clock $0\le t\le1$ is scalar. Use $0\le v\le1$ from the waist to the north pole, $0\le\phi\le\pi/2$ from the positive first to the positive second axis, and $s$ for actual waist arclength. The evaluation stacks the position and its ordinary derivatives in the indicated order, in shape $(6,3)$ followed by the broadcast shape of $v,\phi$. At the pole the polar angle column vanishes. On $v\ge .90$ use the chart $((1-v)\cos\phi,(1-v)\sin\phi)$, where the map is affine with horizontal derivative $.165 I$. Reflect the quadrant across its three planes. At the cylinder the horizontal derivatives have even parity through the waist, and the height is odd. At an angular end the free coordinate and the height are even and the coordinate vanishing on that plane is odd. These give $C^2$ joins by the formulas below.

The [test run 49403748568, job 152060248410](https://github.com/Rogerhu12/math-research-public/actions/runs/49403748568/job/152060248410) used six clocks $0,.14,.32,.5,.75,1$ with $1024\times241$ points per clock excluding the pole. It compared both derivatives of the first three rows with centered differences at ten further points per clock. The largest absolute difference was below $4.72\cdot10^{-9}$, and the largest sampled absolute principal curvature was below $3.300330034$. Initial half-chords were approximately $1.34422553323$ and $.42747408516$. The numerical evaluation uses twelve-point Gauss quadrature on the short nonconstant-rate transitions. The proof uses the exact integrals defining the motion.

## Turns and half-chords

Write $H=\pi/2$. The default $L=1.5343981$ can be replaced by any $1.53439<L<1.53441$. Use $A=1/.320$, $b=.190$, $w=.020$ and $c=(H-bL)/(A-b)$. The starting waist rate is $A$ up to $c-w$, then decreases linearly to $b$ by $c+w$ and stays there. Its integral is $H$. For $t\le1/2$ use the convex combination with weights $\cos^2(\pi t),\sin^2(\pi t)$ of this starting rate and the constant $H/L$. For $t>1/2$ reverse the arclength order of the rate at $1-t$. Use
$$
 \theta(s)=\int_0^s k,\qquad
 T=(-\sin\theta,\cos\theta),\quad N=(-\cos\theta,-\sin\theta),\qquad
 \gamma(s)=\left(\int_s^L\sin\theta,\int_0^s\cos\theta\right).
$$
All quadrants give a closed strictly convex $C^{2,1}$ curve with radius of curvature at least $.320$. Let $P$ denote the enclosed planar body.

For the starting rate with an abrupt change at $c$, the axis half-chords are
$$
 X=\frac{1-\cos(Ac)}A+\frac{\cos(Ac)}b,\qquad
 Y=\frac{\sin(Ac)}A+\frac{1-\sin(Ac)}b .
$$
One has $X>1.34423$, $.42726<Y<.42731$ throughout the stated $L$ interval. For instance $1.36207<Ac<1.36208$ can be sharpened by substituting the two endpoints of $L$ into the expression for $c$, and evaluating sine and cosine by the alternating series through degrees 15 and 16 with the next terms bounding the errors. The area between the two turn graphs before and after the linear rate transition is $(A-b)w^2/6=.000195666\ldots$. Therefore each axis half-chord changes by less than $.000196$, and the starting difference exceeds $.9165$. Throughout the motion both half-chords exceed $.427$ by concavity of sine and cosine on this interval. The final axes are exchanged.

## Meridian and complete material chart

Set
$$
 \rho=.303,\quad h=.001,\quad \tau=.01,\quad
 S=\rho H/(1-\tau),\quad u_*=h+S,\quad v_*=.60,\quad d=.01 .
$$
The meridian parameter $u$ is physical arclength from the waist. Up to $u=h$ use offset $\beta=0$ and height $z=u$. On $h\le u\le u_*$ use the angle $\eta$ starting at zero with derivative
$$
 \eta'=\rho^{-1}\min\left(1,\frac{u-h}{S\tau},\frac{u_*-u}{S\tau}\right),
 \qquad \beta'=\sin\eta,\quad z'=\cos\eta.
$$
The angle ends at $H$ and its derivative vanishes at the two ends. By symmetry $\beta_*=\beta(u_*)=z(u_*)-h$. Moreover
$$
 \beta_*\le\rho+S\tau
$$
by integrating $\sin\eta=\rho\,\eta'\sin\eta+(1-\rho\eta')\sin\eta$. Continue with $\beta'=1,z'=0$ beyond $u_*$. With $y=\min(v,v_*)$, choose
$$
 u=dv+(u_*/v_*-d)\left[y+\frac{v_*}{\pi}\sin(\pi y/v_*)\right].
$$
This is $C^2$, strictly increasing, gives $u(v_*)=u_*$ and ensures $\beta<.312$ on the whole parameter range.

At each such offset use the fraction $\ell=\phi/H$ of the arclength on the parallel. Solve the strictly monotone scalar equation
$$
     s-\beta\theta(s)=(L-H\beta)\ell,\qquad
     F=\gamma(s)+\beta N(s).
$$
Its derivative in $s$ is at least $1-.312/.320>0$. Put $D=(L-H\beta)/H$, $q=\theta-\phi$, $C=k/(1-\beta k)$. Direct differentiation gives
$$
 F_\beta=N+qT,\qquad F_\phi=DT,\qquad
 F_{\beta\beta}=q^2 C N,\quad F_{\beta\phi}=-T+Dq C N,\quad F_{\phi\phi}=D^2 C N .
$$
In particular these second derivatives are continuous through the changes of rate slope. None uses a derivative of curvature.

Up to $v_*$ take the horizontal position $F$. On and above $v_*$ set $e=(\cos\phi,\sin\phi)$, $a=.165(1-v)$ and
$$
   W=(1-w_0)F+w_0 a e,\quad
   w_0=10x^3-15x^4+6x^5,\quad x=\min(1,(v-v_*)/.30).
$$
The height is the same $z(u(v))$. This is a $C^2$ join of the curved side to a flat disk. To see that the disk chart fills exactly once, the convex domain bounded by each $F$ contains the diamond on the two axes with positive half-chords greater than $.427-.312=.115$. Hence $(-N)\cdot F>.115/\sqrt2$. Also $e\cdot F>.115/\sqrt2$ since $F_x\ge.115(1-\ell)$ and $F_y\ge.115\ell$ by monotonicity of the sines and cosines along the parallel. Here $(1-\ell)\cos\phi+\ell\sin\phi\ge1/\sqrt2$ follows because the left side $f(\ell)$ is symmetric and $f''=2H(\sin\phi+\cos\phi)-H^2 f\ge(2H-H^2)f>0$.

Both $-N$ and $e$ have nonpositive product with $F_\beta$, and both have strictly negative product with $ae-F$, since $a\le.066$. In fact $e\cdot F_\beta=-\cos q-q\sin q<0$, and $(-N)\cdot e=\cos q\ge0$. Thus $W_v$ has strictly negative product with the outward normal $\,(1-w_0)D(-N)+w_0 a e\,$ obtained by rotating $W_\phi$ by $-\pi/2$, for $v_* \le v<1$. Each section itself has increasing polar angle by positivity of $W$ against that same normal. Consequently each ray traverses the region between the two sections exactly once, in the inward direction. The inner disk uses ordinary polar radius $a$. This proves the chart assertion.

## The global tube

At a curved side point the outer normal is $(\cos\eta\,M,\sin\eta)$ with $M=-N$. The supporting plane with this normal touches at the indicated point. Indeed for fixed $M$ the horizontal support of the section at $u$ is $h_P(M)-\beta(u)$ and
$$
 \frac{d}{du}\big[(h_P(M)-\beta(u))\cos\eta_0+z(u)\sin\eta_0\big]
                      =\sin(\eta_0-\eta(u)).
$$
The plane section formula holds by the positive radius of the parallel. This proves convexity also at the joins and horizontal faces by continuity and reflection.

For the centers of the proposed inner tangent balls subtract $\rho$ times the outer normal. They use
$$
  \bar\beta=\beta+\rho\cos\eta,\qquad \bar z=z-\rho\sin\eta.
$$
Their meridian velocity is $(1-\rho\eta')(\sin\eta,\cos\eta)$ with nonnegative multiplier. In particular $\rho\le\bar\beta\le\beta_*$. The same support argument shows that the convex hull of these centers including the corresponding faces has support function equal to that of the solid minus $\rho$. Thus adding the closed ball of radius $\rho$ recovers the solid. The two-sided tangent-ball inequalities imply the stated reach for the boundary.

The centers lie horizontally in $P\ominus\overline B^{\,2}_\rho$, whose quadrant length is $L-H\rho$ and whose maximum norm is at most that length by monotonicity of the quadrant coordinates. Their heights have modulus at most $h+S\tau$. This gives
$$
          D_0\le 2\left(\rho+\sqrt{(L-H\rho)^2+(h+S\tau)^2}\right)<2.723.
$$
As in the [belt construction](./R940-a-closed-thick-motion-preserving-the-actual-repaired-metric-on-a-whole-negative-waist.md), choose a time with $y$ half-chord increase greater than $.916$ at which the squared half-chord avoids the initial critical values of squared distance from the center. The axis exchange, central symmetry and Sard's theorem give both displacement claims.

## Interface for the actual repaired belt

Taking the exact $L$ of $H_1$ from the [integrated profile](./R940-a-closed-thick-motion-preserving-the-actual-repaired-metric-on-a-whole-negative-waist.md#turning-with-the-actual-arclength-and-curvature-measure) and identifying the waist by its exact arclength gives
$$
  .190\le k_t\le1/.320,\qquad |K_*|/k_t<.619965/.190<1/.303.
$$
The negative-band Cauchy problem there therefore applies to these data, with a different middle realization of $H_1$. The cylinder is exact up to $u=.001$. As in that proof use actual reference height as the transverse cylinder coordinate near the waist and interpolate by a logarithmic cutoff. This gives an exact $H_1$ belt of positive width while retaining reach at least $.302$ and $D_0<2.724$ by the strict margins. This operation is an existence argument and is not part of the numerical evaluator. The two full caps still require a metric solution.

## The explicit negative waist at amplitude .15 has full reach .287

**Proved on the entire perturbed motion.** The [actual position formula](https://github.com/Rogerhu12/math-research-public/blob/e5b440ea925c1a1e3444c7f5ad2a03e2d092b94f/topics/visible-flex-new-mechanism/scripts/r940_fit_a_new_nonconvex_closed_cap_to_a_free_rotational_metric_with_full_curvature_cones.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/e5b440ea925c1a1e3444c7f5ad2a03e2d092b94f/topics/visible-flex-new-mechanism/computations/20261214-new-nonconvex-explicit-cap-and-free-rotational-metric.json) at e5b440ea925c1a1e3444c7f5ad2a03e2d092b94f start from the first sphere of the following family. For all the clocks above take
$$
 Y=X+w(v)(G(\phi),0),\qquad G(\phi)=\gamma(L\phi/H),
 \qquad w=\alpha v^2(1-(v/.06)^2)_+^4,\qquad\alpha=.15 .
$$
Here $X$ is the full unperturbed sphere and $G$ is its own current horizontal waist. This formula gives a $C^2$ motion with strictly negative Gaussian curvature on a uniform neighborhood of the waist, $D_0<2.724$, reach at least $.287$, and simultaneous $\delta_{\rm mat}>.916>.336D_0$, $\delta_{\rm E}>0$. It also gives, with $\nu$ the outward unit normal and $\mathcal L=\operatorname{diag}(1,1,.0491648)$,
$$
       \nu\cdot\mathcal L(Y-.287\nu)>.00078,\qquad
              |\kappa_i|<3.484 .
$$
These claims concern the explicitly specified family before any extra optimization fields. There is no assertion here of a common metric on the caps or on the perturbed waist neighborhood.

At $v=0$ the outward normal is $(M,0)$ as above. The circumferential normal acceleration is negative. The transverse one is $2\alpha M\cdot G>0$ and the mixed one vanishes. By compactness this gives a whole negative belt. The axis points do not move relative to the unperturbed family, so the same marked and image argument applies. The old choice $\alpha=.20$ would fail the curvature test at radius $.285$. At the first clock and $\phi=0$, let $v=.06/\sqrt5$. Here $w'=0$ and $w''=-2.048\alpha$ in the $v$ variable, and $\eta'=1/.303$ in the $u$ variable. The axial meridian curvature is
$$
     1/.303+2.048\alpha\,G_x(0)\cos\eta/(du/dv)^2 .
$$
It exceeds $1/.285$ at $\alpha=.20$ using $G_x(0)>1.344$, $du/dv<1.589$ and $\eta<.131$ from the formulas above.

### Curvature of the changed positions

Use the meridian and parallel coordinates $(u,\phi)$ before the flat face. On $0\le v\le .06$ the preceding formulas give
$$
 u<.095,\quad u_v>1.557,\quad |u_{vv}|<1.283,\quad
 0\le\eta<.311,\quad \sin\eta<.306,\quad
 0\le\beta<.015,\quad .96<D<.978 .
$$
Indeed $\eta\le (u-h)_+/\rho$ and $\beta\le (u-h)_+^2/(2\rho)$. For $x=(v/.06)^2$ the factors in $w_v/(\alpha\cdot .06)$ and $w_{vv}/\alpha$ are $2\sqrt x(1-x)^3(1-5x)$ and $2(1-x)^2(1-22x+45x^2)$, of absolute values below $.288$ and at most $2.048$ by checking their stationary points and ends. This yields
$$
  |w|<.000045,\qquad |w_u|<.00167,\qquad |w_{uu}|<.1277.
$$
Also $|G|<1.362$, $|G_\phi|<.978$ and $|G_{\phi\phi}|<2.99$ by the radius bound above and $k\le 1/.320$. In particular $|Y-X|<.000062$, proving the diameter estimate.

Calculate quadratic second derivatives at each point in the two directions
$$
 U=\partial_u-b\partial_\phi,\quad V=D^{-1}\partial_\phi,
 \qquad b=q\sin\eta/D,\quad |q|\le H,\quad |b|<.51 .
$$
For the second derivatives freeze the direction coefficients at the point. Write $n=(\cos\eta M,\sin\eta)$, $E=(-\sin\eta M,\cos\eta)$ and regard $T$ as horizontal. The original derivatives are $X_U=E,\ X_V=T$. The changes satisfy
$$
           |Y_U-E|<.00230,\qquad |Y_V-T|<.000046
$$
by $|w_u|\,|G|+|b||w|\,|G_\phi|$ and $|w|\,|G_\phi|/D$. They are horizontal. Thus the first form $I_Y$ in this basis satisfies
$$
 (I_Y)_{11}>.99858,\qquad (I_Y)_{22}>.999908,
 \qquad |(I_Y)_{12}|<.00235.
$$
For the first inequality use the horizontal norm $\sin\eta$ of $E$. In particular $Y$ is regular. The continued unit normal satisfies $|\nu\cdot E|<.00230$ and $|\nu\cdot T|<.000046$, so $|\nu-n|<.00231$.

The original second derivatives in this basis are
$$
   X_{UU}=-\eta'n+q(\eta'\cos\eta+2\sin^2\eta/D)T,\qquad
   X_{UV}=-(\sin\eta/D)T,\qquad X_{VV}=-C M .
$$
These follow by inserting $U,V$ into the parallel derivatives, which cancels all angular curvature terms except in $X_{VV}$. For the changes of these three vectors use respectively
$$
 \begin{aligned}
 &|w_{uu}|\,|G|+2|b||w_u|\,|G_\phi|+b^2|w|\,|G_{\phi\phi}|,\\
 &(|w_u|\,|G_\phi|+|b||w|\,|G_{\phi\phi}|)/D,\\
 &|w|\,|G_{\phi\phi}|/D^2 .
 \end{aligned}
$$
Taking products with $\nu$, using the small bound for $\nu\cdot T$, $\eta'\le1/.303$ and $C\le3.125/(1-.015\cdot3.125)$ gives
$$
       |(II_Y)_{11}|<3.4763,\qquad |(II_Y)_{12}|<.0018,
                         \qquad |(II_Y)_{22}|<3.279 .
$$
Both $3.484 I_Y\pm II_Y$ are positive definite. Their diagonal entries exceed $.00275,.2046$ and the off-diagonal entry has modulus below $.0100$. On the rest of the closed surface the unperturbed curvature bound already applies.

### Global support and reach

For the original surfaces,
$$
          n\cdot\mathcal L(X-\rho n)\ge0 .
$$
In fact on the upper side the horizontal product before multiplication by $\cos\eta$ is $h_P(M)-\bar\beta\ge0$, and the vertical product is nonnegative by $\bar z\ge0$. The same inequality holds on the lower side and the flat faces. For radius $.287$ this gives a margin at least $.016\cdot .0491648>.00078$ everywhere, and at least $.016(1-.306^2)$ on the changed region. There the change in the left side for radius $.287$ is bounded by
$$
            .000062+.00231(1.362+2\cdot .287)<.00454 .
$$
This proves the support inequality. The [anisotropic transversality criterion](./R940-an-anisotropic-linear-flow-gives-a-larger-position-and-normal-window-on-all-142-links.md#a-transversality-criterion) applied with this same matrix and radius proves embeddedness and the full tube.

## The exact positive pole disks preserve the full tube

**Proved for the specified family including the transition annuli.** The [position and derivative program](https://github.com/Rogerhu12/math-research-public/blob/e7f6a9c6f98708afc82c4d01b4736cbe1f99a538/topics/visible-flex-new-mechanism/scripts/r940_a_true_rotational_positive_polar_disk_with_unequal_principal_curvatures.py) at e7f6a9c6f98708afc82c4d01b4736cbe1f99a538 uses the following exact formulas in `whole_input`. In the motion with amplitude $.15$ put
$$
 a=.05,\quad b=.025,\quad k=\sqrt{ab},\quad A=1/a,\quad m=b/a,\quad
 r=.165(1-v),\quad p=(r\cos\phi,r\sin\phi).
$$
Near the north pole write the current plane as $(p,z_*)$, with $z_*=h+\beta_*\ge .304$. For $0\le r\le .0165$ define
$$
 \begin{aligned}
 \xi&=\arcsin(\sin(kr)\sin\phi),\qquad
 \lambda=\arctan(\tan(kr)\cos\phi),\qquad \theta=\lambda/(Ak),\\
 B(p)&=(A\cos\xi\sin\theta,\ E(\xi\mid m)/k,\ A\cos\xi\cos\theta-A),\\
 E(\xi\mid m)&=\int_0^\xi\sqrt{1-m\sin^2 t}\,dt .
 \end{aligned}
$$
Put $d=.00825$, let $q$ be $(2d-r)/d$ clipped to $[0,1]$, and $w=10q^3-15q^4+6q^5$. Replace the position by
$$
                 \widetilde Y=(p,z_*)+w(B(p)-(p,0)).
$$
Use the reflected replacement at the lower pole. These formulas commute with the two vertical plane reflections, since the first and second components respectively have the parity of $p_1,p_2$, and the third is even in both. The two horizontal coordinates have distinct roles here. No symmetry that interchanges them is assumed.

The resulting motion still has $D_0<2.724$, reach at least $.287$, the same simultaneous displacement bounds and the negative waist. It keeps $|\kappa_i|<3.484$ and $\nu\cdot\mathcal L(\widetilde Y-.287\nu)>.00078$ for the same matrix. In the exact polar region $v\ge.95$ the metric is
$$
                   dr^2+\left(\frac{\sin(kr)}k\right)^2d\phi^2
$$
with Gaussian curvature $ab$. At each pole the two principal curvature magnitudes are $a,b$, along the indicated coordinate axes. These results apply to the stated positions before any additional optimization fields.

### Exact pole metric and bounds in nonsingular coordinates

The sine and tangent quotients $\sin(kr)/r$ and $\tan(kr)/r$ are analytic in $r^2$ near zero. Thus $B$ is analytic in $p$, with $B(0)=0,\ dB(0)u=(u,0)$. In $(\xi,\lambda)$ the derivatives are orthogonal and have lengths $1/k,\cos\xi/k$ by $A^2k^2=m$. Also
$$
    (\cos\xi\cos\lambda,\cos\xi\sin\lambda,\sin\xi)
        =(\cos(kr),\sin(kr)\cos\phi,\sin(kr)\sin\phi),
$$
proving the stated polar metric. The parallel curvature magnitude of this surface of revolution is
$$
               \frac{\sqrt{1-m\sin^2\xi}}{A\cos\xi}.
$$
Indeed the unit meridian tangent has axial component $\sqrt{1-m\sin^2\xi}$. The second curvature has magnitude $k^2$ divided by this one, by the metric just proved. Since $|\xi|\le k\cdot .0165$, both are below $.050001$. At the center $\lambda$ is the direction of the first axis and $\xi$ that of the second.

For a direct estimate of ordinary second derivatives write the metric as
$$
    g=I+(f-1)(I-e\otimes e),\qquad e=p/r,\qquad f=(\sin(kr)/(kr))^2 .
$$
The identity $\sin x/x=\int_0^1\cos(tx)\,dt$ gives $0\le1-f\le k^2r^2/3$ and $|f'|\le 2k^2r/3$. Differentiating the unit-direction projector in a unit direction has norm at most $1/r$, so $\|Dg\|\le k^2r$. Thus the Christoffel bilinear map in these coordinates has norm at most $3\|g^{-1}\|k^2r/2<.0001$ by the three terms of the connection formula. As $\|dB\|\le1$, the tangential and normal decomposition gives $\|D^2B\|<.0502$ on the entire disk, including its center. Put $W=B-(p,0)$. Integration from the center yields
$$
      |W|\le .0251 r^2,\qquad \|dW\|\le .0502r .
$$

### Transition and global geometry

On $d\le r\le2d$ we have $|\nabla w|\le 1.875/d$ and $\|D^2w\|\le 6/d^2$. The radial second derivative follows from the quintic, and the other eigenvalue is $w_r/r$. At both ends the first two derivatives of $w$ vanish, giving genuine $C^2$ joins. The product rule now gives on both changed disks
$$
 |wW|<.00000684,\qquad \|D(wW)\|<.00239,\qquad
 \|D^2(wW)\|\le .0502(1+4\cdot1.875+12)<1.03 .
$$
Therefore the principal curvature magnitudes here are below $1.03/(1-.00239)^2<1.04$. The continued normal on top satisfies $|\nu_{\rm hor}|<.0024$ by orthogonality to both columns of the differential, and $\nu_z>.99999$. The horizontal location has norm below $.01651$. Thus
$$
 \nu\cdot\mathcal L(\widetilde Y-.287\nu)
 >.0491648\cdot.99999(.304-.00000684-.287)
          -.0024\cdot.01651-.287\cdot.0024^2>.00079 .
$$
Reflection gives the same lower bound below. Outside the changed disks the previous estimates apply, since the negative waist is disjoint. Apply the same global transversality criterion. The diameter estimate follows from $2.723+2(.000062+.00000684)<2.724$. Central symmetry and the axial marks persist, giving the asserted displacement bounds by the preceding argument.

### Relative smoothing before choosing a comparison metric

If a smooth position family is desired, keep any strictly smaller closed pair of exact pole disks, for example $v\ge.975$. Use the smooth structure given by the $p$ charts and the cylinder coordinates away from the poles, with signed $v$ through the waist. The family is continuous in the uniform spatial $C^2$ norm. Approximate it in that norm by smooth families using a finite chart partition and convolution, extending the clock constantly past each end before convolution. Average over the three plane reflections with their prescribed actions on domain and range. A fixed smooth reflection-invariant cutoff supported within the two exact analytic disks and equal to one on the smaller disks restores the original maps there, with error still tending to zero in $C^2$. Inside those disks the maps are independent of the clock, so the restoration preserves smoothness in time as well.

The strict support, curvature, diameter and negative-waist inequalities persist under sufficiently small such approximations by compactness in regular charts. The axial displacement and Sard argument also persists since the increase has a strict margin above $.916$. This supplies a smooth choice of **initial data** with the same exact smaller pole disks. Subsequent metric or position fitting still needs its own checks.
