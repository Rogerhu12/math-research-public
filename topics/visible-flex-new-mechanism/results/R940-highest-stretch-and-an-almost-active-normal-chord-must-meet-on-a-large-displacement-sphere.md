# Highest stretch and an almost active normal chord on the same region of a sphere

**Proved.** Use the polynomial initial sphere $H$ and the admissible movies (1) from [the fixed initial sphere problem](./R940-one-fixed-initial-sphere-and-a-reach-only-alternative-for-whole-motion-approximation.md). Replace $.3001$ in its half-chord inequality by $\alpha\in(.30009,.3001)$. Keep the same $D$, $g$, the three half-turns, $J\ge1$ and the entire reach bound $R$. Write $e(R,\alpha)$ for the infimum of $E$. For fixed $R$, at almost every $\alpha$ the following statement holds.

Suppose $e_*=e(R,\alpha)>0$. There is an admissible sequence $X^j$ with $E(X^j)\to e_*$, times $t_j$ and material labels $a_j,b_j,c_j$, with $b_j\ne c_j$, such that on the same poses $F_j=X^j_{t_j}$ one has
$$
 \begin{gathered}
 \lambda_{F_j}(a_j)^2\longrightarrow 1+e_* ,\\
 Q_{F_j}(b_j,c_j):=
 \frac{2|N_{F_j}(b_j)\cdot(F_j(c_j)-F_j(b_j))|}
           {|F_j(c_j)-F_j(b_j)|^2}\longrightarrow 1/R,\\
 \min\{|F_j(a_j)-F_j(b_j)|,\ |F_j(a_j)-F_j(c_j)|\}
                       \longrightarrow 0 .                           \tag{1}
 \end{gathered}
$$
The normal chord may shrink or stay macroscopic. In particular, a uniform separation of the two sets on all sufficiently good movies at such a threshold would force zero infimum. This statement localizes the reach obstruction spatially and removes a separate terminal alternative. It asserts the existence of a sequence, whereas the previous coarser reach alternative applies to every minimizing sequence. The proof does not establish the separation or existence of a limiting $C^2$ motion.

For completeness the almost-everywhere proviso just requires a finite $B$ and arbitrarily small $d>0$ with
$$
             e(R,\alpha+d)\le e_*+Bd .                                \tag{2}
$$
The bounded monotone function of $\alpha$ has this property almost everywhere. Indeed integrate its nonnegative forward difference quotient over each compact subinterval and use translation at the endpoints to bound the integrals by the total variation. Fatou's lemma along a sequence of steps tending to zero suffices. The positive-image conclusion of the fixed initial problem still holds at this slightly smaller displacement threshold, by its identical compactness proof.

## Local propagation of the upper speed

We need a local estimate at the initial instant for the [area and upper-speed material flow](./R940-a-single-tensor-heat-flow-preserves-the-area-floor-and-upper-speed-up-to-linear-time.md). Write $w=\lambda+\mu$, $a=\mu/w$, $b=\lambda/w$ in singular frames, and $p,q,r,d,e,f$ for the two covariant Hessians as there. During its uniform short time, given an initial upper bound $\lambda^2\le l_0$ on a fixed intrinsic coordinate ball, one has at its center
$$
                      \lambda_s^2\le l_0+C s .
$$
Here $l_0$ is in the range of the global speed bounds, and $C$ may depend on the fixed ball radius and $g,R$, uniformly for all centers and all admissible initial maps.

For a simple largest speed the calculation before imposing stationarity gives, with $\mathcal L$ as in that proof,
$$
 \begin{aligned}
 \mathcal L\lambda={}&
 \frac{-\mu p(p-r)+\lambda ep-2(\lambda q+\mu d)q}{w^2}\\
 &-\frac{a(\lambda(d^2+q^2)+2\mu qd)
                +b\lambda(r^2+e^2)+\lambda re}
              {\lambda^2-\mu^2}+O_{g,R}(1).
 \end{aligned}
$$
Here $-\lambda er/w^2$ arising in the coefficient derivative was combined into the second line. The two quadratic blocks in that line, after division by the gap, dominate $a(d^2+q^2)/w$ and $\lambda(r^2+e^2)/(2w^2)$ respectively, uniformly even as $\mu\uparrow\lambda$. Completing squares on the first line gives
$$
 \mathcal L(\lambda^2)\le C(1+|\nabla(\lambda^2)|^2)
$$
since $\nabla\lambda=(p,q)$. At a first upper contact with a smooth scalar barrier and coincident speeds, all unit directions realize the barrier. The pullback derivative is its scalar gradient times $g$ because each directional derivative agrees. The connection formula then bounds the entire covariant Hessian by a constant times that gradient's norm. Testing one fixed unit direction extended by radial parallel translation gives the same upper inequality at the contact, by differentiating the squared directional length in the flow. No inverse singular-value gap is used there.

In a sufficiently small geodesic ball compare with $l_0+\varepsilon+C_1\,\operatorname{dist}_g^2(x,x_0)+C_2s$. Take $C_1$ first so the lateral boundary is above the uniform bound, then $C_2$ to pay for the fixed spatial derivatives, and let $\varepsilon\downarrow0$. This proves the estimate. In particular a point of nearly maximal speed after time $O(h^2)$ has a point of nearly maximal original speed within any prescribed fixed neighborhood for all sufficiently small $h$. The same is true in spatial position since the upper speeds are bounded and the flow displacement is $O(h)$.

## Weighted changes supported in open spatial regions

Use the [half-turn equivariant spatial construction](./R940-one-fixed-initial-sphere-and-a-reach-only-alternative-for-whole-motion-approximation.md#a-half-turn-equivariant-spatial-change-fixing-the-axis-labels). Let $\xi(t,z)$ be any invariant scalar in $[0,1]$, smooth in space and continuous in time with two uniformly bounded spatial derivatives. For any fixed $\eta>0$ we can take its $D$ with
$$
 \operatorname{tr}M\ge q(\xi^2-\eta) \quad\text{at area tests},\qquad
 M(w,w)\le \eta q\quad\text{on upper tests},                         \tag{3}
$$
where $M=h^{-2}((I+D')^\top(I+D')-I)$ restricted to the surface tangent and $w$ is a unit upper direction. As before $\|M\|$ is uniformly bounded. The field is supported, at each time, within $O(h)$ of the spatial support of $\xi$ and vanishes on the axes. Here $q>0$ is chosen after the Hessian allowance and $\eta$, before requiring sufficiently small $h$ and angular errors.

In that construction multiply the grid weights by the values of $\xi$ at the grid centers at the current time. These are allowed scalar factors on the frozen cutoffs, included before forming products and tangential primitives. Hence a term with zero weight, including its contribution as later color to any cross term, vanishes. The squared sums on area tests acquire the factor $\xi^2$ up to $O(h)$ by its spatial Lipschitz bound. In the axial part multiply the field by $\xi(t,z)^2$ directly. The derivative on this new factor costs $O(h^3)$ in strain because the axial field has size $O(h^3)$ for the fixed tube constants. The support assertion follows from the fixed diameters in grid units. In the [strip proof](./R940-a-positive-floor-with-geometric-slack-forces-full-planar-lower-similarities-at-every-selected-scale.md#oscillations-on-a-fixed-square) take any fixed $\theta>0$ with $\theta^2<\eta/10$ in place of $.1$. All bounds used there remain valid as the two strip-direction components are nonzero, allowing constants depending on $\theta$. Choose the logarithmic width parameter for the two axial cutoffs sufficiently large, and the line, angular and scale tolerances sufficiently small for total errors below $\eta q/2$. This proves (3) with the same uniform Hessian and gradient controls.

## Constructing the protected regions

Assume (1) fails. There is a fixed $\rho>0$ such that for all admissible movies with $E<e_*+\rho$ the following holds at every time. The spatial set
$$
 A_t=\{X_t(x):\ \lambda_t(x)^2\ge 1+e_*-\rho\}
$$
is at distance at least $\rho$ from **both** endpoints of every chord with $Q\ge 1/(R+\rho)$. Otherwise take a sequence of tolerances tending to zero. Decrease $\rho$ if needed so that $\rho<e_*/8$. For the construction of cutoffs include the limiting diagonal tests in the chord set. In geodesic coordinates write the second point as $\exp_x(rv)$ for $|v|=1$. As $r$ tends to zero the quotient $Q$ extends continuously as $|\mathrm{II}_X(v,v)|/|dX(v)|^2$. For each individual movie this is continuous also in time by its $C^2$ regularity. To avoid any equality issue replace the dangerous threshold by $1/(R+\rho/2)$. Thus the family of dangerous endpoints $B_t$, including these diagonal tests, is closed in space-time, still at distance at least $\rho$ from $A_t$ for each $t$.

There are two invariant cutoffs $\varphi,\xi$ with values in $[0,1]$, continuous in time with two uniformly bounded smooth spatial derivatives, such that at each time
* $\varphi=1$ in a fixed spatial neighborhood of $A_t$,
* $\xi=1$ on the support of $\varphi$,
* the support of $\xi$ stays a fixed positive distance from $B_t$,
* both vanish if $e_t\le e_*/2$.

Here the spatial derivative bounds and distances can depend on $\rho$ and the fixed data but are uniform over the sequence of movies. To see this use a small time neighborhood of each reference time on which $A_t,B_t$ lie in the $\rho/40$ neighborhoods of the two respective reference sets, by closedness and compactness. Empty reference sets remain empty nearby. For a nonempty reference $A_t$ require also that $e_s>e_*/2$ throughout the neighborhood. A spatial cutoff equal to one out to radius $\rho/10$ around the reference $A_t$ and zero past $\rho/4$ is given by convolution of a distance sublevel with a fixed radial bump at a suitable fraction of $\rho$. Take the weighted sum with a finite continuous partition in time on those neighborhoods. It is one on a fixed neighborhood of $A_t$ and its support stays away from $B_t$. Call this sum $v$. Take $\varphi$ a smooth step of $v$ from $1/2$ to $3/4$, and $\xi$ a smooth step from $1/8$ to $1/4$, increasing from zero to one. This gives all the requirements. The cutoffs are computed on the original positions.

## The localized contradiction

Let $K\ge1$ bound $L(X_1)/D$ for all the movies, using the intrinsic diameter bound. Let $C_0\ge2$ bound the gradient of $z\varphi(t,z)$ and put $a=1/(64C_0)$. Choose $\eta>0$ so small that
$$
                   (20+8BK)\eta<a/4 .
$$
Take the Hessian allowance so small that changes with twice this allowance and with gradient difference $o(1)$ preserve the normal chord bound $R$ on all pairs originally satisfying $Q\le1/(R+\rho/2)$. This follows directly from the [chord estimate](./R940-a-fixed-middle-problem-whose-only-remaining-obstruction-to-arbitrarily-small-strain-is-loss-of-geometric-slack.md#contradiction-from-an-interior-minimizing-sequence). Choose $q$ for (3). The cutoffs may vary with the movie but their required bounds are already fixed. Along steps $d\downarrow0$ from (2) put
$$
                   h^2=\frac{d}{8K\eta q}.
$$
Take polynomial movies at threshold $\alpha+d$ with
$$
                  E\le e_*+Bd+o(h^2).
$$
They satisfy the original constraints at $\alpha$ and are eventually within $\rho$ of $e_*$. Write $u^2=1+e_*$.

Apply the [material flow](./R940-a-single-tensor-heat-flow-preserves-the-area-floor-and-upper-speed-up-to-linear-time.md) on each original image for time $\gamma h^2\tau(t)$, with $\tau=1$ if $e_t\ge3e_*/4$ and $\tau=0$ if $e_t\le e_*/2$, continuously between. Fix $\gamma>0$ small enough that each of the two barrier costs is at most $\eta q h^2$. Use as area points the heated points with $J\le1+h$ and as upper tests the normalized spatial derivatives of squared speed at least $u^2-h$ on unit material vectors. All upper tests occur with full heat time. By local propagation they are in the neighborhood where $\varphi=1$ for large indices. Indeed otherwise a fixed intrinsic ball around such a material label would have initial squared speeds below $u^2-\rho$, by the fixed spatial neighborhood in the construction of $\varphi$, the uniform speed bound and small heat displacement. The [planar equality argument](./R940-a-fixed-middle-problem-whose-only-remaining-obstruction-to-arbitrarily-small-strain-is-loss-of-geometric-slack.md#contradiction-from-an-interior-minimizing-sequence) applies unchanged since $E\to e_*$ and the rescaled time is a fixed positive number on upper tests. Hence the angular hypothesis for (3) holds. Apply that construction on the heated sheets.

Use the following actual spatial map, with $\beta$ continuous, one for $e_t\ge e_*/2$ and zero for $e_t\le e_*/4$,
$$
 Z(z)=(1+4\eta q h^2\beta(t))
              \big[z+D(t,z)-a qh^2\varphi(t,z)z\big] .
$$
Here $D(t,z)$ is the field in (3), distinct from the constant initial diameter. For $\beta<1$ the two cutoffs and the heat vanish. The only change there is an expansion and the upper bound has fixed slack. For $\beta=1$, the tensor on the original tangent, divided after subtracting $I$ by $h^2$, is
$$
 M-2a q\,\operatorname{sym} d_z(\varphi z)\big|_{TS}
             +8\eta q I +o(1).
$$
All remainders here are uniform as $h\to0$ after the constants are fixed. At area points the trace is at least
$$
 q\{\xi^2-\eta-4a C_0\,{\bf 1}_{\operatorname{supp}\varphi}
                    +16\eta\}+o(1)\ \ge\ 15\eta q+o(1).
$$
We used $\xi=1$ on the support of $\varphi$. Thus the first-order expansion of the square root of the determinant in $h^2$ pays the heat cost with strict slack. At upper tests the normalized squared-speed change is at most
$$
                       (9\eta-2a)q+o(1).
$$
This pays both the heat cost and $Bd=8BK\eta qh^2$, leaving the true upper squared speed strictly below $u^2$ by a fixed positive multiple of $h^2$. Untested inequalities have slack $h$ with changes $O(h^2)$.

Heat left the image unchanged. Before the final expansion all chord pairs with $Q>1/(R+\rho/2)$ retain **both endpoints and their neighborhoods**, by the spatial support property. On all other pairs the chosen Hessian allowance gives the normal chord inequality at $R$. The maps are embeddings since the ambient gradient difference is small, and expansion only improves reach. The initial map stays fixed. At the terminal time the equivariant heat fixes both marks. The field $D$ vanishes on the axes and the $\varphi$ term can only reduce the opposite half-chord. Hence the increase is at most
$$
             4K D\eta q h^2=\tfrac12 Dd .
$$
This leaves the chord constraint at $\alpha$ strict. Apply the [fixed-initial polynomial approximation](./R940-one-fixed-initial-sphere-and-a-reach-only-alternative-for-whole-motion-approximation.md#the-initial-sphere) with the new strict upper bound. The result is admissible at $\alpha$ with $E<e_*$, a contradiction.

Finally (1) is equally a coincidence in material distance. The short chord connecting the high-stretch point to its nearby endpoint can be projected inside the uniform tube, and pulling that path back costs a bounded factor by the lower speed bound.