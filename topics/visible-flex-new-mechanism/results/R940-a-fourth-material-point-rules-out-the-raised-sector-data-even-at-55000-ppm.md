# A fourth material point rules out the raised sector data even at 55,000 ppm

**Proved.** The [four-disk sphere with both raised sectors](R940-two-terminal-sectors-through-both-shoulders-and-exact-projection-bounds-on-smooth-spheres.md) passes the full two-end projection tests on a genuine smooth family. Nevertheless the initial metric and just **three prescribed terminal positions** there force relative squared metric error greater than $.055$ with respect to a single metric. This applies to the ideal data and to sufficiently close smoothings. Even retaining the two terminal sector positions only at world height $.65$ instead of $1.9817$ still forces error greater than $.00035$.

The extra point used here lies on the unprescribed material. Its terminal position is entirely free, but it must belong to two balls and stay out of a third. At one ppm we also quantify the required changes of initial distances and exclude the entire right clock interval $[1.26,1.59]$ for the high labels. The projection tests remain valid. They compare routes between marked endpoints and do not require the three routes here to use the same unknown endpoint under a lower chord bound.

## 1. Inequality for an unmarked point

Let $A,M,K,V$ denote material points. In this section the same letters in vector expressions are their terminal positions. Suppose
$$
          d_0(A,V)\le l,\quad d_0(M,V)\le s,\quad d_0(K,V)\ge q ,
$$
where $d_0$ is initial intrinsic distance. Write $\gamma=\sqrt{(1+\epsilon)/(1-\epsilon)}$ for the length comparison factor from relative squared metric errors at most $\epsilon$ at both poses with one common metric. Let terminal reach be at least $r_0$. For any $0<w<1$ set
$$
 \begin{split}
 C&=|(1-w)A+wM-K|,\qquad Y=w(1-w)|A-M|^2,\\
 H_*&=2r_0\sin\left(\min(\pi/2,q/(2r_0\gamma))\right),\\
 B_*^2&=\gamma^2\big((1-w)l^2+ws^2\big)-Y .
 \end{split}
$$
Necessarily $B_*^2\ge0$ and
$$
                         H_*\le C+B_* .                              \tag{1}
$$
Indeed $|V-A|\le\gamma l$ and $|V-M|\le\gamma s$. Weighting these squared inequalities gives $|V-((1-w)A+wM)|^2\le B_*^2$.

For the lower bound fix $K$ and consider $d=|X-K|$ on the terminal surface. If $0<d<2r_0$, the two rolling balls at $X$ give $|N_X\cdot(X-K)|\le d^2/(2r_0)$. Thus $|\nabla d|\ge\sqrt{1-d^2/(4r_0^2)}$. Unit-speed steepest descent reaches $K$ in length at most $2r_0\arcsin(d/(2r_0))$. This follows by integration and compactness, since the field is regular for positive $d<2r_0$ and the curve has a limit at its finite endpoint. Hence the intrinsic distance lower bound $q/\gamma$ implies $|V-K|\ge H_*$, including the case of a chord at least $2r_0$. The triangle inequality gives (1). No tangent data or regularity of the map from the first pose to the second beyond the length comparison enter this argument.

## 2. Actual labels and the three initial routes

Use the coordinates and dimensions of the linked result. The planar center and cap at right clock $t$ are
$$
 \begin{split}
 E(t)&=(P+D\sin(t)/t+L\cos t,\ D(1-\cos t)/t+L\sin t),\\
 X(u,z,t)&=\big(E(t)+b(\sin(F+u/b),-\cos(F+u/b)),z\big),
 \end{split}
$$
where the height has been reduced by $h=.05$. Take
$$
 \begin{gathered}
 B=2.005,\ b=1.002,\ F=2.01,\ G=1.26,\ L=2.946,\ P=1.444,\
 H=1.9817,\ H_0=H-h,\ D=BF,\\
 A=X(1.13,z,t),\qquad K=X(2.39,z,t),\\
 d=3.075,\quad \theta=(d-H_0)/b,\quad
 M=(.24,-b\cos\theta,H_0+b\sin\theta).
 \end{gathered}
$$
The sectors are in the common cap angular interval throughout. We use $t=G$ first. The rolling threshold is $r_0=.9989$, strictly below the required tenth of the initial diameter. The ideal initial diameter exceeds $9.9899$ by the two actual opposite support points of Section 1 of [the terminal-geodesic calculation](R940-a-terminal-geodesic-excludes-the-joint-central-comparison-at-160-ppm-using-four-marks.md), which uses the same initial dimensions.

Use two separate choices. The free label $V$ is always on the outer half of the terminal meridian $V_o(j)$ at initial transverse arclength $j$ measured from the low rim. Thus changing $j$ changes the unmarked point. We need the following bounds.

| Test | $z$ | $j$ | $l$ | $s$ | $q$ |
|---|---:|---:|---:|---:|---:|
| High | $H_0$ | $2.40$ | $1.18042$ | $7.656$ | $2.28205$ |
| Low | $.60$ | $1.45$ | $\sqrt{1.13^2+.85^2}$ | $8.232$ | $\sqrt{2.39^2+.85^2}$ |

In the high test $V$ is on the hemisphere at latitude $\beta=(2.4-H_0)/b$. The initial intrinsic distances from $V$ to the two sector labels at $u=1.13,2.39$ are exactly
$$
                       b\arccos(\cos\beta\cos(u/b)).
$$
The shorter spherical arcs lie in the closed forward half hemisphere, by positive linear interpolation of the radial unit vectors and renormalization. Within the cap a cylindrical excursion pays its angular separation and can be collapsed onto the equator. A shorter path cannot go below the low rim, by the cost of descending in height and coming back. Nor can it leave the right arm across the middle cut, by the horizontal inner arclength projection on the side. Every intervening side excursion thus costs at least the length of the corresponding terminal meridian subarc by transverse variation. This proves the equalities for the full initial sphere. In the low test both endpoints are on the cylinder and unrolling gives the displayed distances. Here a trip below the band could a priori matter. Instead use the entire cylinder down to the lower hemisphere. Excursions to either hemisphere between cylindrical points cost at least their equatorial separations. A trip as far as the lower hemispherical join costs more than $2(H+h)$ by vertical variation. Any departure from the terminal cut along the side still pays the intervening meridian arc above that join. Equivalently one may reflect the whole path into the upper half in the height mirror, then clip to height $h$ in the vertical product. Both operations are length nonincreasing and fix the tested points. The same cap and side reductions now suffice. In particular the two short distances used in the low test are exact as well.

For the $M,V$ route use the side. From $x=.24$ to the initial bend travel by a straight segment in product coordinates to transverse value $3.91$. Along the turn interpolate the following transverse values linearly at eight equal angular steps from 0 to $F$,
$$
              3.91,\ 4.19,\ 4.35,\ 4.45,\ 4.49,\
                             4.49,\ 4.45,\ 4.35,\ 4.19 .
$$
On the final straight go to $V$ by the product segment ending at $j$. The costs of the straight legs are $\sqrt{(P-.24)^2+(3.91-d)^2}$ and $\sqrt{L^2+(4.19-j)^2}$. In a turn step with least transverse value $p$ and transverse difference of magnitude $\Delta$, the length is
$$
 \int_0^1\sqrt{\Delta^2+(F/8)^2
                  (B+b\cos((p+x\Delta-H_0)/b))^2}\,dx .
$$
The upper sums below give $s$ as claimed.

## 3. Exclusion and the price of changing the initial surface

The [verification program](../scripts/r940_exclude_the_terminal_sector_data_by_two_upper_chords_and_one_lower_chord.js) gives these bounds at $t=1.26$.

| Test | $\epsilon$ | $w$ | $C$ below | $H_*$ above | $C+B_*$ below |
|---|---:|---:|---:|---:|---:|
| High | $.055$ | $.114$ | $.38535$ | $1.76299$ | $1.75508$ |
| Low | $.00035$ | $.109$ | $.46394$ | $1.90766$ | $1.90352$ |
| High | $.000001$ | $.120$ | $.36445$ | $1.81715$ | $1.35502$ |

Here “above” and “below” refer to the true quantity relative to the displayed bound. Each row contradicts (1). Since the inequalities are strict, the same contradictions hold on open neighborhoods of the data. For example, uniformly small relative changes of the initial length element and uniformly small changes of the three terminal positions suffice. The convergence in first jets of the initial charts in the sector construction gives this property, and the later area registration fixes the three marked points. The fourth point can be selected after this registration by its initial position.

For the last row one can read (1) as a condition on any replacement initial surface with the specified terminal positions and $r_0$. If $l$ and $q$ retain their bounds then
$$
 d_0(M,V)\ \ge\
 \sqrt{\frac{((H_*-C)^2+Y)/\gamma^2-(1-w)l^2}{w}}
                  >8.2476 .
$$
If $s$ and $q$ retain their bounds then $d_0(A,V)>1.6359$ by exchanging the roles in that algebra. Finally, if $l$ and $s$ retain their bounds one needs $d_0(K,V)<1.49$, since substituting $q=1.49$ already violates (1). These are separate conditional statements. In particular the first one requires a change of over $.59$ in the upper side route, even allowing arbitrary placement of the unknown terminal point.

At one ppm with the high labels, the obstruction holds for **every** right clock $1.26\le t\le1.59$ independently of the other arm. Use $w=.105$. The script checks $H_*-C$ and
$$
 f=(H_*-C)^2+Y-\gamma^2((1-w)l^2+ws^2)
$$
on 1024 equal intervals. The nodal minima exceed $1.2388$ and $.02454$. Both cap positions translate by $E$, with $|E'|\le D/2+L<4.962$. Thus $C$ is Lipschitz with constant at most $4.962w$ and $|M-A|<14.4$ from the coordinate ranges. The Lipschitz constant of $f$ is less than 17 since $C$ stays below 1 by the first check and $H_*\le2$. Rounding to the nearest node costs below $.0028$ on $f$. This proves strict positivity on the whole interval and rules out (1) throughout.

## 4. Reproduction

Run the linked JavaScript without arguments. The V8 output is

~~~text
{"arms":[76547178,82307897,-100,93],"high":[3853412,17630028,17550721,79308],"low":[4639287,19076726,19035025,41702],"ppm":[3644435,18171657,13550033,4621624],"needed":[82476821,16360204,6520],"angle":[12388827,245448]}
~~~

The SHA-256 including one LF is `bcadacf803c1ef568136481349e89a620535392858f9d6402e7f6ba72acac724`. The scale throughout is $10^7$. The first row lists upper side lengths by 512 left rectangles per step, then an upper and a lower bound for the two signed differences $\cos(l/b)-\cos\beta\cos(1.13/b)$ and $\cos(q/b)-\cos\beta\cos(2.39/b)$ in the high test. Their signs certify the rounded arc lengths by monotonicity. The three price rows round $C$ up, $H_*$ down, $C+B_*$ up and their separation down. The next row gives the two required initial lengths rounded down and the gap for the trial $q=1.49$ rounded down. The last two entries are the nodal minima rounded down.

The degree 36 and 37 trigonometric series on $[0,5.17]$ and the checked square-root residuals use the same estimates as in Section 5 of the middle-cylinder calculation linked from the sector result. The sine and cosine errors are below $10^{-10}$ including argument formation. The length sums have step norm before division by 512 at least $(F/8)(B-b)>.25$, so $10^{-7}$ suffices on their totals including positive summation. The signed cosine differences have errors below $10^{-8}$. The remaining coordinate and squared-length expressions have component errors below $10^{-7}$, with the displayed fixed coefficients and clock divisors above 1. The radii $B_*$ in these tests exceed $.9$ and the center norms exceed $.35$ here. An allowance of $.000005$ on the displayed gap, threshold and interval tests suffices. The contradiction concerns the specified initial and terminal data. A different shoulder, a changed initial metric with new distances, or release of the sector placements remains possible.
