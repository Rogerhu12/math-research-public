# A fixed short seed can retain a lower chord test at every scale

**Proved.** Start from the [106 ppm closed motion](./R940-the-entire-fixed-middle-motion-is-within-106-ppm-including-all-56-cubics-at-96-ppm.md). We choose a new input once, including a slightly larger exact middle. There is a polynomial movie $X$ with the same mirrors and reversed exchange, with strict observables of the [fixed-middle problem](./R940-one-polynomial-middle-sphere-and-a-stress-alternative-for-global-best-errors.md), and
$$
  D_0<2.98768,\qquad \operatorname{reach}(X_t)\ge B=.2987728,\qquad
  (1-.000107)g_X<X_t^*e<(1+.000107)g_X,\qquad g_X=X_{1/2}^*e .
$$
Indeed take the polynomial approximation there sufficiently fine with the improved bounds. Fix the observation time $t_*$ close enough to one with strict tests, and fix $b>0$ strictly below the unmarked displacement there. Use the following unchanging comparison and middle:
$$
             H=1.000055 X_{1/2},\qquad g=H^*e .
$$

For every positive tolerance there exist finite polynomial movies $Y$ with this exact middle and reversed exchange (no other symmetries required), error against $g$ below tolerance, a positive all-time tube, the same three strict observations with slack independent of the tolerance, and for **every** time and material pair
$$
       d_Y\ \ge\ \max(.995\,d_X,\ d_X-10^{-8}).                       \tag{1}
$$
Here $d$ denotes the spatial chord of the pair on the indicated movie. The tube need not have a uniform lower bound. The new information is the simultaneous chord inequality including on scales below any of the wavelengths used.

## Short movie without shrinking a chord

Write $E_t$ for the error of $X_t$ against $g_X$ and $\ell=1.000055$. Start by multiplying $X_t$ by the positive number $c_t$ with
$$
           c_t^2=1+\chi(t)\left(\max\{1,\ell^2/(1+2E_t)\}-1\right),
$$
where $\chi$ is continuous, symmetric, takes values in $[0,1]$, equals one at the middle and vanishes at the observation times, zero, one and their reflected times. The middle is now exactly $H$ and all observed shapes are unchanged. This is short relative to $g$, since $(1+.000107)<\ell^2$. Its positive semidefinite deficit $P$ satisfies
$$
                           0\le P\le .000218\, g.                      \tag{2}
$$
It is definite unless it vanishes identically at that time: when $c_t^2>1$ and $E_t>0$, even the largest permitted scale gives strict shortness, and at $E_t=0$ the claim follows directly. Every chord has only increased or stayed fixed.

Cut off the deficit for times of sufficiently small total deficit as in the [free positive tube proof](./R940-fixed-middle-and-all-observations-at-arbitrary-accuracy-with-a-free-positive-tube.md), discarding an arbitrarily small amount uniformly. On the remaining compact set of times the positive lower eigenvalue has a uniform lower bound. Decompose the retained deficit into finitely many primitive squares $a_i^2 d\phi_i^2$ with regular spatial support there as in that proof. Define the nonnegative functions
$$
         b_i(t,p)=a_i(t,p)^2|d\phi_i(p)|_g^2,\qquad
                        \sum_i b_i(t,p)\le .000436                   \tag{3}
$$
by the trace of (2). Use the same successive smooth primitive corrections, with total metric remainders less than $.0001$ and as small as needed for the given tolerance, so at every stage $G\ge .999g$.

## Lower bound at one step

Let there be $m$ primitives. At step $i$ the old smooth embedded map is $Z$, the new one $Z'$. We can arrange at once for all pairs $p,p'$ that
$$
     |Z'(p')-Z'(p)|\ge
             (1-6 b_i(t,p)-\beta/m)|Z(p')-Z(p)|,                   \tag{4}
$$
where $\beta=.0001$. The spatial displacements can simultaneously be made arbitrarily small. In the notation of the free positive tube proof put $q=a_i^2/z^2\le b_i/.999$. The new differential minus the old, except for an arbitrarily small remainder, sends any vector with old image $\xi$ to
$$
    (\xi\cdot T)\left[
    (\sqrt{1+q}\cos(\theta\sin u)-1)T+
               \sqrt{1+q}\sin(\theta\sin u)N\right].
$$
The oscillation parameter has $|\theta|\le1$ and $\theta^2\le 3q$, since the average of $1-\cos(\theta\sin u)$ is at least $\theta^2/5$ and equals $1-(1+q)^{-1/2}\le q/2$. Thus the absolute coefficient of $T$ is at most $3 b_i$, and the coefficient of $N$ is bounded by one.

For a short old chord of length $d$ let $e$ be its unit direction from $p$ to $p'$. Project the chord to the old image in its tube and integrate the change of differential along this path. Its length is at most $(1+o(1))d$ as $d\to0$. Uniformly over time its normals have dot products $o(1)$ with $e$ by the old normal ball bounds. The function $b_i$ differs from its value at $p$ by $o(1)$ on this lifted path, using compactness and continuity of the inverses for the fixed old movie. Consequently the component along $e$ of the chord change is bounded below by $-(3b_i(t,p)+o(1))d$ up to the differential remainder times the path length. First fix a chord threshold small enough for the errors to fit inside (4), then choose frequency large for the remainder. For longer chords take the position change sufficiently small relative to that threshold. This proves (4). No uniformity of the old tube over the later steps was used.

The product of the factors is at least $1-6(.000436)-.0001>.997$, by (3). Choose the total position error from the short movie below $10^{-9}$. The middle is fixed since all corrections vanish near it, and we extend by exchange. Finally approximate this particular finite movie in spatial $C^2$ by polynomials preserving the middle and exchange. The multiplicative loss in chords can be kept below $.001$ on a fixed smooth embedded compact movie: integrate the differential difference along the projected old short chord as before, and use uniform approximation on the remaining chords. Keep the additional position change below $10^{-9}$ and within the observation margins, decreasing the two position tolerances further if needed. This proves (1) with a uniform positive observation slack at some positive tube for each tolerance.
