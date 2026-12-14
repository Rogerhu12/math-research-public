# The positive transverse stress pays only the mean circular price in the small-radius limit

**Proved.** Use the hypotheses of the [small-radius pressure theorem](./R940-less-than-327-millionths-of-the-stress-budget-for-small-tube-pressure.md), with $r_j\to0$. Write $P_j$ for the integral of the sum of positive eigenvalues of the symmetric part of the tangent stress measure $T_j$, using any dominating measure to form the density. Set
$$
 x=.025516,\qquad W=\sec x-1<.000325622,\qquad
                 A=\frac{\tan x}{x}-1<.000217079 .
$$
Then
$$
 F_j(1)\le A P_j+W r_j\|\lambda_j\|
                   +o(1)(\|T_j\|_*+r_j\|\lambda_j\|).                          \tag{1}
$$
In particular for **arbitrary signs of stress** and $\lambda_j=0$ we have
$$
     F_j(1)\le\left(\frac{\tan x-x}{\tan x+x}+o(1)\right)\|T_j\|_*,
                 \qquad\frac{\tan x-x}{\tan x+x}<.000108528 .                  \tag{2}
$$
Indeed dilation in the pressure identity gives $\int\operatorname{tr}dT_j=-F_j(1)$ when there is no load. Thus $2P_j\le\|T_j\|_*-F_j(1)$, since taking the symmetric part does not increase the nuclear norm. The same (2) holds if $r_j\|\lambda_j\|+|\int X\cdot d\lambda_j|=o(\|T_j\|_*)$, where $X$ is the ambient position.

For comparison, on the chosen middle with the arc-countability property below, at **every radius** allowed in [the polynomial tube bound](./R940-the-pressure-price-at-every-polynomial-tube-radius-and-two-integrated-bounds.md) one has
$$
   F_j(1)\le c(r_j)\big(P_j+r_j\|\lambda_j\|\big)
                            +o(1)(\|T_j\|_*+r_j\|\lambda_j\|),                    \tag{3}
$$
and at zero load the coefficient of $\|T_j\|_*$ is at most
$$
                \frac{c(r_j)}{2+c(r_j)}+o(1)=\tan^2(x(r_j)/2)+o(1).
$$
Here $x(r_j)$ is the exact root there. This stays below one even at the upper end. For (3) at a positive limiting radius, use the exact limiting arc price, whose weight is nonnegative. As in the [vector stress calculation](./R940-a-pointwise-nonstretching-tube-release-at-arbitrarily-small-integrated-price.md), the restriction of $T$ to any open arc has rows in the tangent direction of that arc, with arclength densities. The longitudinal entry determines $H-N\cdot\lambda$ there, also for nonsymmetric tangent stress since differentiation of $N$ along the arc has only the longitudinal component. The [chosen middle](./R940-uniformly-finitely-many-long-contact-arcs-across-all-exact-poses-and-radii.md) gives countably many arcs, so the positive eigenvalue integral bounds their total positive longitudinal mass. The same proof works for any middle with this countability property. Weak passage follows by lower semicontinuity of $P$, which is the supremum of pairings against continuous symmetric fields between zero and the identity. For $r_j\to0$ use the proof below with $x$ arbitrarily close to $x(0)$ from above. At smaller radii in (1)–(2) no countability property of the middle is used.

## The row balance on a limiting cylinder

Use the limiting cylinder and notation from the small-radius theorem. It has position $se+\gamma(t)$, $v=\gamma'$, $v'=kN$ and $N'=-kv$ a.e. in these unit coordinates. Work in a large open disk of the $(s,t)$ plane with the locally limiting pressure identity. Write $F$ also for the position measure, and $H$ for the normal scalar measure there with $|H|\le|T|_*+|\lambda|$. Recall from (5) in that proof that after disintegrating with respect to $s$ the signed position pressure has density $p(t)$ with locally BV derivative,
$$
                   F_s=|p|\,dt,\qquad p''+p=H_s .
$$
The sign of $p$ agrees with $k$ almost everywhere on $p\ne0$, with $k=\pm1$ there. In particular on any open interval of strict sign, the transverse curve is exactly circular. The pressure has only transverse directions.

We will use the ambient vector identity
$$
          \int DV:dT+\int V\cdot d\lambda=\int (N\cdot V)\,dH .                    \tag{4}
$$
To verify it take $f=N\cdot V$ along a fixed transverse slice. It is Lipschitz, and smooth on intervals of strict sign. In such an interval of sign $\sigma$, the pressure functional is $-\sigma(f''+f)$ by the [circular formula](./R940-every-actual-double-contact-can-be-spread-as-positive-focal-pressure-on-its-entire-short-arc.md). Integration of its negative against the pressure gives $\int(p f-p'f')dt$ by parts on the intervals. The endpoint terms vanish by continuity of $p$ and the support of the test. The sum is legitimate since $p'$ is locally bounded on each such slice and vanishes a.e. on the remaining zero set. This integral equals $\int f\,dH_s$ by one distributional integration by parts, valid for Lipschitz tests by smoothing. Both sides of the resulting slice identity are integrable in the disintegration by the pressure and load measures. This proves (4).

Let $\mathcal I$ consist of the disjoint maximal open intervals in the **whole** transverse line on which $k$ is one fixed sign of unit magnitude a.e. These are independent of $s$ and of the conditional pressures. Each interval has length $\ell<d=2x$, because the lower chord factor on this cylinder exceeds $.99989150$ and $\operatorname{sinc}(.025516)<.99989150$. All elementary numerical inequalities in (1)–(2) and this chord test follow from the alternating sine and cosine bounds through degrees 9 and 10, respectively, with the next terms as error bounds. Each strict sign interval belongs to an $I\in\mathcal I$. Conversely $p$ has at most that sign throughout $I$, by continuity, and vanishes at its two ends whenever the interval is fully inside the slice window. Otherwise the fixed sign interval of $k$ could be extended.

On each open circular strip $t\in I$ of sign $\sigma$, ordinary smooth tangent and normal tests in (4) give
$$
  dH=-\sigma\,dT_{tt}+N\cdot d\lambda,\qquad
   \int (\partial_t\varphi\,dT_{tt}+\partial_s\varphi\,dT_{ts})
                       =-\int\varphi\, v\cdot d\lambda .                         \tag{5}
$$
Here $T_{ts}=v\cdot T e$ and $T_{tt}=v\cdot T v$. The latter equality uses the test $\varphi v$ whose frame derivative is normal. Both formulas are valid on all compact subwindows of a strip, with no density assumption on $T$.

## Replace the peak by the mean

Let $\chi$ be a smooth function between zero and one in the disk, supported at distance more than $2d$ from its edge. Write $\delta_\chi=\|\nabla\chi\|_\infty$. On $I$ with midpoint $t_0$ and half-length $h$ put
$$
         w(t)=\frac{\cos(t-t_0)}{\cos h}-1,\qquad
            a_I=\frac{\tan h}{h}-1,\qquad
              \psi(t)=\int_{t_0-h}^t(w(u)-a_I)\,du .
$$
Here $0\le a_I\le A$ is the mean of $w$. Both $w$ and $\psi$ vanish at the ends. Set all these profiles to zero elsewhere. The Dirichlet kernel for $-\partial_t^2-1$ on $I$ is nonnegative and has integral $w$ in its first variable. Apply it to $-\sigma H_s$ to recover $|p|$ on $I$. In pairing against $\chi(s,t)$, moving this cutoff from the output point to the source costs at most $d\delta_\chi$ times the integral of the kernel against $|H_s|$. Summing and using (5) gives
$$
 \int\chi\,dF\le
          \int\chi w\,dT_{tt}-\int\chi \sigma w N\cdot d\lambda
                                    +d W\delta_\chi\|H\|.                       \tag{6}
$$
All profiles carrying a sign here and below refer only to the open intervals. The support margin ensures every interval involved is complete inside its slice.

Use $\varphi=\chi\psi$ in the second identity of (5) on each interval. The test is justified by tapering off just inside the ends, where $\psi$ vanishes linearly. The derivatives of the tapered tests are uniformly bounded and converge within each open interval. Summing is allowed by the bounds on the tests and total variations. The result is
$$
 \int\chi(w-a_I)\,dT_{tt}
      =-\int\chi\psi v\cdot d\lambda-\int\psi\, v\cdot dT\,\nabla_S\chi .
$$
Here $a_I$ is interpreted as the piecewise mean profile and $\nabla_S\chi=e\chi_s+v\chi_t$. The last term costs at most $dW\delta_\chi\|T\|_*$. The vector in the new load term of (6) is $\sigma wN+\psi v$, of norm at most $W$. Indeed by symmetry $\psi(t_0)=0$, so $|\psi|\le W|t-t_0|$. With $z=t-t_0$ we have $W-w\ge1-\cos z\ge z^2/3$. Hence $W^2-w^2\ge W z^2/3\ge\psi^2$. Thus
$$
 \int\chi\,dF\le A P+W\|\lambda\|+
                  2dW\delta_\chi(\|T\|_*+\|\lambda\|) .                          \tag{7}
$$
The use of the row balance is important. Normal balance alone would leave the larger peak coefficient on $P$.

## Local and global passage

For $L$ large take a radial cutoff equal to one on the disk of radius $L+1/4$, supported in the disk of radius $L+\sqrt L-1/4$, with derivative bounded by $4/\sqrt L$. Use (7) in the disk of radius $L+\sqrt L$. In the notation of the small-radius theorem let $G_j=|T_j|_*+r_j|\lambda_j|$ and also write $P_j$ for the positive eigenvalue measure. For each fixed $L$ and $\xi>0$, uniformly in the material center and eventually in $j$, the mass of $F_j$ on its $g$-ball of radius $Lr_j$ is bounded by
$$
           A P_j+W r_j|\lambda_j|+
     (8dW/\sqrt L)\,G_j+\xi(F_j+G_j)
$$
on the concentric ball of radius $(L+\sqrt L)r_j$. Otherwise normalize by the total $F_j+G_j$ on the latter ball and extract the local cylinder limits there. The inner closed disk controls the limiting upper pressure. The other terms use lower semicontinuity of variation and of $P$ on the larger open disk, contradicting the fixed excess by (7). As in the small-radius theorem, integrate over the material centers, using the uniform small-ball areas. The ratio of the two nominal areas is $(1+1/\sqrt L)^2$. Let $\xi$ tend to zero, then $L$ increase to infinity, proving (1).
