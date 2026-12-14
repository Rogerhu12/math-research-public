# Sharp simultaneous position and strain profiles for a unit tube increase

**Proved.** Use any exact $C^{1,1}$ pose of the [fixed polynomial metric](./R940-one-rational-polynomial-middle-excludes-the-contact-oscillator-at-every-allowed-radius.md) and radius $0<r\le .2987721$ within its reach, without antipodal contacts. Write $E(V)=\operatorname{sym}D_{\rm tan}V$. On the open arc of a radius-$r$ center of sign $\sigma$ use unit tangent $v$, angular length $\ell$ and angle $t$ from either end. Define
$$
 \begin{aligned}
       w&=\cos(t-\ell/2)/\cos(\ell/2)-1,\\
       V_*&=\sigma w N,\qquad A_*=(w/r)v\otimes v .
 \end{aligned}                                                     \tag{1}
$$
Off the open arcs, including the endpoints, put all these functions equal to zero. Write $w_+$ for $w$ on positive arcs, zero elsewhere, and likewise $w_-$. These prescriptions are single-valued by the [positive-radius arc theorem](./R940-an-exact-price-on-genuine-contact-arcs-at-positive-radius.md).

Take **any** continuous strictly positive scalar majorants $b_\pm>w_\pm$ and continuous positive definite symmetric tangent tensor $B>A_*$ in strict form order. For every $\eta>0$ one smooth compactly supported ambient field satisfies
$$
 \begin{aligned}
      L(V)&>1/r &&\text{on all signed focal and actual tight records},\\
           -B&<E(V)<0,\qquad
      -b_-<V\cdot N<b_+,\qquad |V_{\rm tan}|<\eta &&\text{everywhere}.
 \end{aligned}                                                     \tag{2}
$$
Thus there are genuine strict short steps $\mathrm{id}+hV$ giving reach at least $r+h$ for all sufficiently small $h>0$. The strain price in (2) measures length variation, so the first Gram variation is $2E(V)$.

There is a sequence of these fields with $V$ converging **pointwise** to $V_*$, uniformly on each fixed closed arc. Everywhere off the open arcs $E(V)\to0$. On each fixed arc the longitudinal strain converges in $L^1(ds)$ to $-w/r$, and the transverse and mixed entries converge uniformly to zero. On the whole surface both position and strain converge to zero in every finite $L^p(dA)$. In particular if $W=\max w$, simultaneously
$$
               \lim\|V\|_\infty=W,\qquad
               \lim\|E(V)\|_{\mathrm{op},\infty}=W/r .               \tag{3}
$$
These two constants are optimal for fields satisfying the first line of (2), with tangential velocities tending uniformly to zero and with normal velocities tending to zero at arc endpoints. This qualification on endpoint motion matters.

## Separation with three independent bounds

The [tangential stress calculation](./R940-a-pointwise-nonstretching-tube-release-at-arbitrarily-small-integrated-price.md) gives, for the general pressure identity with symmetric $T$ and arbitrary vector load $\lambda$,
$$
               F(1)/r=\int A_*:dT-\int V_*\cdot d\lambda .            \tag{4}
$$
Indeed true arcs are countable by [uniform finiteness](./R940-uniformly-finitely-many-long-contact-arcs-across-all-exact-poses-and-radii.md). On each open arc substitute the full formula (3) of the stress calculation, keeping $N\cdot\lambda$, into the signed arc price (8). The weights are bounded for this pose since the lengths have a maximum strictly below $\pi$ if there are any arcs.

Separate the image of smooth fields $(L(V),E(V),V)$ in the three continuous-function spaces from the open convex requirements (2) if these are infeasible. A nonzero separating functional annihilates the image and is strictly positive on the open set. Its first component is a nonnegative pressure by the upward constraint. The other two components are $T,\lambda$. But $(1/r,-A_*,V_*)$ has pairing zero by (4). Although the last two entries can be discontinuous, they lie strictly inside their allowed pointwise sets except for the nonpositive upper strain constraint, where equality is permitted in this limiting comparison.

Here are details ensuring a strict contradiction. If $T$ charges any direction in which the strain entry is on the upper boundary, there may be no strict saving on that entry alone. In general the infimum pairing over the open requirements is at most zero by approximation of the indicated triple by bounded continuous admissible triples in integral. Furthermore this infimum is **strictly negative** unless $\lambda=0$ and $T$ is negative semidefinite and $\int A_*:dT=0$:

* The position bounds are open around $V_*$ at every site, hence a nonzero $\lambda$ permits a strict integral saving by moving against its polar vector by a bounded measurable fraction of the local slack.
* Relative to the order interval $[-B,0]$, any positive eigenvalue of the polar matrix of $T$ permits a strict saving by subtracting a small multiple of its positive spectral projection from $-A_*$. This uses the strict lower slack. For nonpositive $T$ the minimum cost is zero at the zero tensor and the indicated cost is nonnegative, with equality precisely as stated.

In these arguments measurable bounded choices in the closed constraints can be replaced to arbitrary integral accuracy by continuous choices in the open constraints. For the strain conjugate by $B^{-1/2}$ to the constant eigenvalue interval $[-1,0]$, approximate by continuous symmetric sections in $L^1(|T|)$, clamp the eigenvalues and mix slightly toward $-I/2$. For positions approximate similarly against $|\lambda|$ and project the normal and tangent components into the closed interval and ball, then mix toward zero. Take the record constant just above $1/r$. This justifies both savings. In the exceptional case (4) forces $F=0$, and testing the annihilator on a cutoff dilation gives $\int\operatorname{tr}dT=0$, so $T=0$ too. This rules out every separator.

Strictness in (2) on the compact record space gives the actual tube gain by Taylor expansion of the signed chord tests: at a unit tight price the relative cost of replacing $r$ by $r+h$ is $h/r$. For near-tight chords use compactness and the focal limits, with the uniform quadratic remainder for a fixed smooth field. The negative upper strain bound gives strict shortening by the same compactness on the tangent bundle.

## Envelopes and matching lower bounds

For each small $\epsilon>0$ there are only finitely many arcs on which $w$ ever exceeds $\epsilon$. On these, truncate the profiles by replacing $w$ by $(w-\epsilon)_+$. The nonzero portions are supported in disjoint compact subarcs of the respective interiors. Extend these truncated data to small disjoint neighborhoods by continuous nearest-arc projection, tangent projection and cutoff, with operator bound $W/r$ and scalar bounds $W$. Add $2\epsilon/r$ times the tangent identity to the tensor and $2\epsilon$ to each scalar. These are valid majorants: on the neighborhood of a retained portion all other profiles of size above $\epsilon$ have been excluded, and any unretained part is bounded by $\epsilon$. One may use a closed subarc strictly larger than each truncated support for extension, with zero continued at its ends. Choose the thicknesses tending to zero with $\epsilon$. Then at every fixed site outside the open arcs the bounds tend to zero: profiles above any fixed positive threshold live on only finitely many compact subarcs away from that site. We assert uniform convergence along each fixed arc, without uniform convergence across accumulating arcs.

On a fixed arc let $y=\sigma N\cdot V$. Direct differentiation in its angle gives
$$
       L(V)=-(y''+y)/r,\qquad
            E(V)[v,v]=\frac{d}{ds}(v\cdot V)-y/r .
$$
Thus $-y''-y>1$. The Dirichlet comparison on an interval shorter than $\pi$ gives
$$
        y(t)\ge w(t)+
           \frac{y(0)\sin(\ell-t)+y(\ell)\sin t}{\sin\ell}.
$$
The majorants give $y\to w$ uniformly on this arc, since its two endpoints have vanishing bounds. The transverse strain tends uniformly to zero by the tensor envelope there, hence so do the mixed entries by semidefiniteness. Integration of the longitudinal identity and $|V_{\rm tan}|<\epsilon$ give convergence of its integral, and the lower envelope then gives $L^1$ convergence. Dominated convergence off the countable arcs gives the asserted finite integrability. The same comparison for any admissible sequence with the stated endpoint and tangential convergence gives the lower bound $W$ at a maximizing midpoint. Integrate the longitudinal identity over an arbitrarily short fixed interval around that midpoint, then let it shrink to prove the lower bound $W/r$. The majorants give both upper bounds in (3).