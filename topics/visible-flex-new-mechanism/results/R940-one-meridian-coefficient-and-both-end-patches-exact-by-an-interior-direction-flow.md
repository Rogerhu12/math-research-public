# Closing every meridian exactly at prescribed speed while keeping both end patches

**Proved.** There is a global correction of the direction of the meridian, supported away from both ends. It fixes its displacement to any target in the open ball specified below. It preserves a prescribed speed identically and acts as the identity on already closed inputs. For the actual large waist we can retain the whole .36 belt, a positive region beyond the sign change and a round pole patch, at the same time as enforcing one coefficient of a single full metric on the entire sphere for the entire clock. The construction gives $C^2$ maps on the closed sphere. Angular regularity of the differential as an immersion and the other geometric tests in the joining region still have to be obtained.

## A global direction correction

Let $b>0$ be the prescribed speed on an interval $I$ and $Q_0:I\to S^2$ an initial direction. Both may depend on longitude and time. Take a smooth cutoff $0\le\eta\le1$, zero near the ends, identically one on a closed interval $J$ in the interior. Use
$$
 B=\int_I b\,dr,\quad B_c=\int_J b\,dr,\quad d_0=\int_I bQ_0\,dr .
$$
Assume that the distribution of $Q_0$ on $J$ under $b\,dr$ has no atoms, and that
$$
                  \max(|d_0|,|d|)<2B_c-B.                         \tag{1}
$$
For instance when $|d|<B$ and the direction distribution on $I$ has no atoms we can take almost the whole interval as $J$. For a compact parameter family the choice can be uniform by continuity and the strict inequalities.

With auxiliary parameter $0\le u\le1$, solve
$$
 M=\int_I b\eta(1-QQ^t)\,dr,\qquad
 \lambda=M^{-1}(d-d_0),\qquad
 \partial_u Q=\eta(1-QQ^t)\lambda,\quad Q(0)=Q_0.                \tag{2}
$$
Here the identity in the integrand is the three dimensional identity. Unit norm is preserved. The moment has derivative $d-d_0$, so at $u=1$ it equals $d$. The action commutes with orthogonal maps, including the two vertical mirrors.

We give the global argument, since a small displacement implicit function theorem need not allow this target. Equation (2) is locally Lipschitz on continuous curves when the matrix is invertible. On $J$ the action is a single Lorentz transformation of directions. In detail, evolve a four by four matrix $G$ from the identity by
$$
 G'=\begin{pmatrix}0&\lambda^t\\\lambda&0_{3\times3}\end{pmatrix}G.
$$
The matrix preserves $x_0^2-|x|^2$ and the future cone. Apply it to $(1,Q_0)$ and divide by the first component. Differentiation gives exactly (2) on $J$. In particular the action there is a diffeomorphism of the sphere, so the core still has no atoms and $M$ is positive definite.

If $G$ were unbounded along a sequence, write it as a boost followed or preceded by spatial rotations. For clarity, $G(1,0)$ has form $(\cosh v,\sinh v\,e)$ with $|e|=1$. Rotate the spatial axis to $e$ and apply the inverse standard boost. The remaining factor fixes $(1,0)$ and is orthogonal on space. Hence after passage to a subsequence both rotation factors converge and $v\to+\infty$. For the boost in direction one, a direction $q$ is sent to
$$
 \left(\frac{\sinh v+q_1\cosh v}{\cosh v+q_1\sinh v},
       \frac{q_\perp}{\cosh v+q_1\sinh v}\right).
$$
All directions except the one limiting repelling point converge to the same direction. Dominated convergence gives a core moment with norm tending to $B_c$. The rest can cancel at most $B-B_c$, contradicting (1) for the whole straight moment segment. Thus $G$ stays in a compact set. The core alone gives a uniform positive lower bound for $M$ by continuity on this compact set. The field and its derivative in $u$ are bounded, so the solution has a continuous limit at a putative finite maximal time and extends.

The correction is smooth in smooth data, by the ordinary smooth dependence for this bounded integral vector field with nonsingular matrix. More explicitly one may differentiate the integral, use $(M^{-1})'=-M^{-1}M'M^{-1}$, and solve the resulting linear variational equation on the same finite interval. Repetition gives each finite order. Radial derivatives follow by differentiating (2) at fixed $\lambda(u)$. Local dependence along each completed trajectory and compactness also give the assertion for continuous time dependence in the corresponding spatial norms. At a closed input, to first order the output variation is
$$
 \delta Q_1=\delta Q_0+
 \eta(1-Q_0Q_0^t)M_0^{-1}
 \left[\delta d-\int_I(\delta b\,Q_0+b\,\delta Q_0)\,dr\right].   \tag{3}
$$
This follows since the original $\lambda$ vanishes. No nonlinear fit of an endpoint penalty is needed.

## Application at the scale of the large moving waist

Take the [proved belt](./R940-a-fixed-wide-hyperbolic-belt-with-reach-including-the-edges-and-an-initial-rolling-ball-budget.md) with $w=.36$, $C=1.0477$, $\lambda=.064$. Write $X_t$ for its position and $O_t$ for its planar waist. For all times
$$
 |O_t(s)|\le {\pi C\over2}-{\pi-2\over 2\cdot3.285}<1.472 .
$$
Indeed the half arc from the antipodal point has length $\pi C$ and chord $2|O_t(s)|$ by central symmetry. The tangent angle runs through an interval of length $\pi$ with speed at most $3.285$. The loss on projecting the arc onto the chord is at least $1/3.285$ times the integral of $1-\cos v$ on that angle interval relative to the chord, at least $(\pi-2)/3.285$.

Choose the upper pole at $P=1.35e_3$ and total meridian length $H=2.24$. For $I=[w,H]$, $b=1$, $J=[w+.02,H-.02]$, formula (3) of the belt gives
$$
 |d|=|P-X_t(w,s)|\le\sqrt{1.472^2+.99^2}+.027w^2<1.779
        <1.80=2B_c-B .
$$
On $J$ take $Q_0=\cos\theta\, e_3-\sin\theta\, e_\rho$ with $e_\rho=(\cos(s/C),\sin(s/C),0)$ and $\theta$ increasing affinely from zero to $\pi/2$. Its core moment norm is $2\sqrt{2}\, B_c/\pi$. Even with $.04$ added the norm is below $1.697$. The core distribution has no atoms.

In the first .02 use on a smaller collar the true continuation of the belt through the [sign change](./R940-the-entire-moving-hyperbolic-belt-enters-a-nonconstant-positive-curvature-region-and-can-turn-inwards.md), choosing the positive strip sufficiently short. Its meridian tangent is close to $e_3$ by the belt estimate $|Q_r|\le .054$ and continuity. Extend the affine formula from $J$ into this gap. Interpolate the two unit vectors by a normalized smooth convex combination within the positive strip, reserving a smaller positive interval untouched. At the other end use the unit sphere with pole $P$, $Z=P+(\cos(H-r)-1)e_3+\sin(H-r)e_\rho$. Its $Z_r$ is close to $-e_\rho$ and the same interpolation is regular. Choose $\eta$ to leave these prescribed collars fixed. The longitudinal derivatives used here exist to all orders, with at least one continuous radial derivative of the direction across the joins.

Integrate $Q_1$ from $X_t(w,s)$. Its endpoint is exactly $P$ for every longitude. On the terminal collar the positions agree with the prescribed cap, by integrating back from that endpoint. On the first collar they are the exact continued belt. The reflection symmetries hold throughout by (2). Reflect in the waist and use the unchanged pole charts. This proves spatial $C^2$ and continuity in this norm on the whole clock.

## Remaining full metric tests

Fix $g=dr^2+a^2ds^2$, taking the exact $a$ in the two retained regions and any smooth positive interpolation between these coefficients off the pole, independent of time and respecting the two vertical mirrors. This also describes a family of choices for a joint solve. The radial coefficient is exact everywhere. In the join put
$$
 Z_s=(X_t)_s(w,s)+\int_w^r (Q_1)_s\,dv,\qquad
 A=|Z_s|^2/a^2-1,\quad B_1=Z_s\cdot Q_1/a .
$$
For any $\epsilon>0$ the entire relative metric test at a point is precisely
$$
                   |A|+B_1^2/\epsilon\le\epsilon .
$$
This is positive semidefiniteness of $\epsilon I$ plus and minus the relative difference with entries $(A,B_1,0)$. The actual second derivatives are given by $(Q_1)_r,(Q_1)_s$ and one more longitude differentiation of the integral. In particular (3) lets a solve vary positions while retaining the hard constraints. For any trial already having the right displacement the change is identically zero, including when its radial direction is far from the quarter-circle trial. Thus this parametrization is not restricted to motions close to that trial.

There is no bound here on the other two entries, on focal values of the connector or on nonlocal contacts. The result supplies actual closed maps with a fixed radial coefficient and actual large moving band, without assuming convergence of a Gauss residual.