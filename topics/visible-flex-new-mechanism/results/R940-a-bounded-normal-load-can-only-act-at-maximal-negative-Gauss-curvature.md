# A bounded normal load can only act at maximal negative Gauss curvature

**Proved.** Use the [$C^{1,1}$ pressure identity](./R940-rolling-centers-localize-pure-pressure-even-at-C11-regularity.md) with no tangential stress and value measure $hN\,dA$, with $h$ bounded. On any open patch on which the two signs both dominate a fixed positive fraction of the position pressure $\mu$ we have
$$
                         h(1+r^2K)=0\quad dA\text{-a.e.}              \tag{1}
$$
Here $r$ is the reach lower bound in the identity. This locates the **external force** even if its measure is mutually singular with the pressures and they have dense support. A positive area on which $K=-1/r^2$ is not excluded by this statement.

Scale to $r=1$. Write $W=1+K$ and $\omega=W\,dA$. In the scalar identity (2) of the [localized estimate](./R940-a-local-quadratic-bound-for-the-saddle-deficit-around-mutually-dominating-pressures.md), $|m|\le C\mu+|h|\,dA$. Indeed all the smoothed normal terms there are bounded in the pressure integrals, while the value-load pairing tends to integration against $h$ itself up to sign. The [variable-radius estimate](./R940-variable-radius-smoothing-charges-the-saddle-deficit-only-in-the-active-pressure-region.md) therefore gives on small balls contained with a fixed enlargement in the patch
$$
       \mu(B_t(y))\,\omega(B_t(y))
                \le Ct^4\big(\mu(B_{Ct}(y))+t^2\big).                 \tag{2}
$$
Use the estimate at scale $2t$ on the original ball, since each site of that ball sees the entire ball. The constants are uniform on each compact subpatch. The measure $\mu$ is singular to area by the [opposed-pressure result](./R940-opposite-focal-pressures-have-no-common-area-part-on-a-C11-limit-surface.md) and comparability.

Take an area-typical point $x$ at which $W$ has positive Lebesgue value $w$, $\mu(B_t(x))=o(t^2)$ and $h$ has a Lebesgue value. Fix $0<\delta<1/4$. Cover $B_t(x)\cap S$ by at most $C\delta^{-2}$ balls of radius $\delta t$ centered there using a slope-bounded graph. For sufficiently small $t$, **each** such ball has $\omega$ mass at least $c w(\delta t)^2$ since the total integral of $|W-w|$ over $B_{2t}(x)$ is $o(t^2)$ for this fixed $\delta$. Each enlarged ball in (2) likewise has $\mu$ mass below $(\delta t)^2$. Consequently each original covering ball has $\mu$ mass at most $C_w(\delta t)^4$ with $C_w$ independent of $\delta$. Summing, taking an upper limit after division by $t^4$, and sending $\delta$ to zero gives
$$
                             \mu(B_t(x))=o(t^4).
$$
In the original vector identity take $V=N(x)\chi((\,\cdot-x)/t)$ with a fixed radial nonnegative smooth bump supported on the unit ball and positive near zero. The pressure term is at most $C t^{-2}\mu(B_t(x))=o(t^2)$. The load term divided by $t^2$ tends to $h(x)$ times the strictly positive plane integral of $\chi$ by tangent-graph convergence and differentiation. This proves (1).

## A measure estimate without the area term of order two

In the same notation there is the following stronger estimate on every compact subpatch:
$$
       \mu(B_t(y))\,\omega(B_t(y))
            \le Ct^4\big(\mu(B_{Ct}(y))+\omega(B_{Ct}(y))+t^4\big).     \tag{3}
$$
To see this, retain the variable-radius argument with $\eta$ equal to $4t$ on $B_t(y)$ and supported in $B_{Ct}(y)$ with the same derivative controls. The zeroth-order scalar terms integrated against $\mu$ still cost $O(t^2)\mu(B_{Ct}(y))$. For the bounded density part integrate the value estimate (1) of the localized saddle proof at the actual $\eta(z)$:
$$
  |d_{\eta(z)}(z)|\le C\left(t^4+
       \sum_{j\ge0}2^j\,\omega(B_{8\cdot 2^{-j}t}(z))\right).
$$
Indeed the factors $\eta^2$ cancel the denominator in the mean deficit and an enlargement of the ball uses positivity. On integration in surface area over $B_{Ct}(y)$, the right side is at most $C(t^6+t^2\omega(B_{C't}(y)))$ by reversing the order and summing $\sum 2^{-j}$. The same holds when passing to zero auxiliary regularization at the cutoff boundary, by uniform domination of the original values. The pressure-side lower estimate is $c t^{-2}\omega(B_t(y))\mu(B_t(y))$ up to the absorbed terms of the variable-radius proof. This gives (3).

In particular, at any Lebesgue point of nonzero load the pressure has $\mu(B_t(x))\ge c_x t^4$ by the same vector bump test. The Gauss deficit has this lower order on every small ball by the universal fourth-order bound. Formula (3) constrains the simultaneous growth of the two measures at these points.
