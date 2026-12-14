# All radii at once with no antipodes, signed offset loads and actual contact pressure

**Proved.** Use the original fixed middle problem and notation of [the two parallel domains](./R940-charging-the-two-parallel-domains-removes-the-extreme-saddle-load-in-the-fixed-metric-problem.md). If $e_*>0$, a strengthened auxiliary problem has the following property for all sufficiently small fixed prices. On **every** minimizing sequence, after **any** extraction with radii converging to $r$, there is a limiting pair of single poses $(A,S)$ of the reference and comparison with these properties.

* No radius-$r$ ball supporting $S$ has two feet at central angle $\ge3.136$. Every fiber of each center map $C_\sigma(x)=x+\sigma rN(x)$ lies in an open hemisphere on its ball and contains the shorter great arcs between its points.
* For a nonzero nonnegative pressure $F$ on actual ordered tight pairs and focal records together, we have
$$
              \int L(V)\,dF+\int_S h N\cdot V\,dA=0                  \tag{1}
$$
for every smooth compactly supported ambient field. Here $L$ is the negative derivative of signed chord price, including its zero-chord limit, as in the [strict-part theorem](./R940-only-antipodal-contact-mass-can-load-the-strict-curvature-part-of-a-limit-image.md) after restoring the radius $r$.
* The load is **specified by the two poses**. With the weights and velocities of the parallel-domain penalty, define
$$
 \begin{aligned}
   w_\sigma(c)&=\sum_i2^{-i}w_A^\sigma(c-rv_i)\ge0,\\
   J_\sigma(x)&=(1+\sigma r k_1)(1+\sigma r k_2),\\
   h(x)&=w_+(C_+(x))J_+(x)-w_-(C_-(x))J_-(x).
 \end{aligned}                                                       \tag{2}
$$
Here $k_i$ are the eigenvalues of $D_SN$. This $h$ has nonzero $L^1$ norm and **vanishes** almost everywhere where both $|r k_i|<1$, as well as where $r^2 K=-1$. At almost every point where it is nonzero there is a unique saturated sign $\sigma$ (some $1+\sigma r k_i=0$), and $\sigma h<0$. In particular a positive area of such sites must occur on a single limiting pose. The conclusion permits two same-sign saturated eigenvalues.
* More precisely put
$$
       b=\sum_{\sigma,i}2^{-i}\int_S
          w_A^\sigma(C_\sigma-rv_i)(1-\sigma v_i\cdot N)J_\sigma\,dA .
$$
Then $b\ge0$ and one can take $F$ in (1) with $8 F(1)/r\ge b+\lambda/2$, where $\lambda$ is the price in (4) of the parallel-domain proof.

No regularity of pressure carriers or comparability of the two signs is assumed. In particular there is no collapse alternative and no separate exception just for the presence of a contact arc.

## A hard chord test only on the reference

Choose $R_0<R_1=.2987721$ below the reach of the enlarged middle. In the linked auxiliary problem require additionally $d_A\ge(1-10^{-8})d_X$ simultaneously on all marked pairs relative to the fixed original polynomial seed $X$. This is available with arbitrary metric accuracy and positive tube by the [sharp chord construction](./R940-exact-C1-motions-with-arbitrarily-little-chord-contraction-on-all-scales.md). Choose $a,\gamma$ there accordingly. Decrease the allowed Hausdorff tolerance $\delta$ after fixing $a$. Projection from $A$ to the smooth comparison at every time now gives a marking with
$$
          d_S\ge(1-10^{-7})d_X,\qquad
                  (1-.000220)g<S^*e<(1+.000220)g .                  \tag{3}
$$
For the metric use the spare error between $e_*/4$ and the cap and the projection bound. For chords use positions on long pairs. On short chords of $A$ of length $l$, project the segment to $A$. Its length is at most $2l$ for $l<a/2$. On the resulting path nearest projection to $S$ differs in differential from the identity on old tangents by $O_a(\sqrt{\delta})$ in ambient norm by normal comparison and the inverse parallel formula. Thus the difference of the chord vectors costs $O_a(\sqrt{\delta})l$. These bounds are independent of the movie. The upper exclusion $s<(R_0+R_1)/2$ still holds.

For limiting images use the [intrinsic length comparison for two feet](./R940-excluding-antipodal-normal-contacts-at-every-radius-in-the-price-problem.md) with $\beta=.99976$ and $B=.2987728$. For half angles $x\ge1.568$ we obtain the same lower bound $B\sin(\beta r x/B)/(r\sin x)$ for the limiting lower ratio of seed to actual chord. It is at least its value at $x=1.568$, $r=.2987721$, which exceeds $1.0000011$ by the alternating sine bounds to degrees 15 and 17. This contradicts (3) even for arbitrarily small positive $r$ without separating radii. The arc and open-hemisphere statements follow as in that proof. In particular the offset collapse in the parallel-domain argument is impossible: at a center with a set of directions in an open hemisphere the distance to the domain can be increased locally. Thus the hard Hausdorff constraint has uniform slack on the tail of every minimizing sequence for all sufficiently small fixed prices.

## The signed derivative on limiting pairs

Take the compact collection of joint limiting pairs on the chosen subsequence, using all times in the first half. On each pair (2) defines a bounded density and $b$ is finite. The exact derivative of (2) in the parallel-domain proof on a smooth pair, with the reference held fixed and speed one in radius, is
$$
                           -b-\int hN\cdot V\,dA .                  \tag{4}
$$
These two terms are continuous under convergence of the radii, signed distances and ambient fields with a common positive reach bound. Indeed in the graph proof there use also weak convergence of the first elementary symmetric function of curvature, linear in the Hessian with continuous first-jet coefficients. Each $J_\sigma$ is a combination of this function, Gauss curvature and one. The weights converge uniformly since they are continuous functions of the signed reference distance and the ball cutoff, and the series tails are uniformly bounded.

Include **all** tight ordered pairs in the tests. The test space consists of the two signed unit tangent bundles together with every pair $p\ne q$ satisfying $C_\sigma(p)=C_\sigma(q)$, recording the starting site, sign, unit chord direction and length. Identify a tangent record with length zero. The space is compact as a shrinking chord has tangent limiting direction. $L(V)$ is continuous there by the chord expansion in the strict-part theorem.

Suppose at every limit pair a smooth compactly supported field can be found such that
$$
                L(V)>8/r\quad\text{on all records},\qquad
                    b+\int h N\cdot V\,dA>-\lambda/2 .               \tag{5}
$$
Then raise the radius in the auxiliary optimization by the finite-cover and convex-mixture argument of the parallel-domain proof. To justify the tube step with distinct feet included, any subsequence of signed chord prices tending to one has, after extraction, either a shrinking chord with limiting tangent direction or a separated tight pair on the limiting image. In both cases the negative derivative approaches the corresponding $L(V)$. The second-order remainder remains uniform by subtracting the affine part of the field in the chord formula. The same strict margin thus gives reach at least $s_j+2u$ for the variation of size $u>0$ small. For the cost step use continuity of (4) on joint pairs to give derivative below $3\lambda/4$ all along the short step. Cutting to the zero field at the exact middle in the smooth time neighborhood of each approximant is permitted since $b\ge0$. As before, the positive increase in $s$ beats the penalty cost on the entire movie, contradicting minimality.

At a failing pair of (5), separate the linear image of
$$
                     V\longmapsto (L(V),\int h N\cdot V\,dA)
$$
from the open convex region specified by (5). Orient the separating functional to be nonnegative on that region. Both its measure component and its scalar component are nonnegative by upward closure. The scalar component cannot vanish: testing the cut-off dilation $V=x$ gives $L(V)=1$ for every record. Normalize the scalar component to one. The identity on the linear image and the infimum over the open region now give (1) and $8F(1)/r\ge b+\lambda/2$. Dilation also gives $\int hN\cdot x\,dA=-F(1)<0$.

Finally the strict-part theorem gives zero density on the strict part since there are no antipodal contacts. On the extreme saddle both $J_\sigma$ vanish. Everywhere else with saturation the vanishing factor belongs to exactly one sign, so (2) has the sign asserted above. This proves the result for the same fixed input and time interval. One may replace the discrete average over $v_i$ by any fixed full-support probability on the closed unit ball: the positivity argument uses open sets of velocities, and the derivative proof uses bounded convergence.
