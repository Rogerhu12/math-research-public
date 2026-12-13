# An intrinsic short-distance test extends the material mark under only a one ppm bound

**Proved.** One can retain the large displacement forced by the [moving belt](./R940-a-moving-noncharacteristic-belt-forces-both-displacements-under-any-isometric-return.md) without asking for equality of metrics on the new return, even if the belt is extremely narrow. Suppose the movie is $C^2$ in space and continuous in that topology, closed, with reach $\ge\rho=.263$, and the ratio of any two squared intrinsic distances between the same labels in different poses lies in $[A^{-1},A]$, where
$$
                   A=(1+10^{-6})/(1-10^{-6}).
$$
This follows from the one ppm test on any single metric. Assume the material central circle and its oriented tangent planes from (2) of the belt are retained. The two opposite marked normal rays in the initial surface, continued as geodesics to length $\rho$, force displacement
$$
                \delta_{\rm mat}>.861 = .328\,(2.625)
$$
at the last time. For exact distances one gets $>.8625$. If the open belt itself is retained, the same bounds hold simultaneously with strict image change at times arbitrarily close to the last one. That last assertion uses the intrinsic curvature identification of the belt and does not require a common exterior metric.

## Recovering a direction from three short distances

We prove the estimate used here without any bound on the derivatives of the metric error. Rescale so reach is at least one. A material rim of unit speed in each pose has space curvature bounded by one in these units. For the belt the bound follows from $\rho\sqrt{1+\kappa^2}<1$ in its original units before rescaling, using the strict inequalities of the construction. Fix a rim point $p$, unit rim tangent $T$ and a continuously chosen tangent conormal $U$. Let $q$ be the label reached at length one along an initial geodesic in direction $U$.

Here are two comparison estimates on a single pose. On $[0,1]$ let $\gamma$ be a constant speed geodesic from $p$ to $q$ of speed $d\le1.000002$. Such a geodesic, once given, is the unique minimizing segment. Indeed take any constant speed competitor $\beta$ ending at $q$ with initial point displaced by $\Delta$, and put $w=\beta-\gamma$. Integration by parts gives
$$
 L(\beta)^2-d^2
 =-2\gamma'(0)\cdot\Delta+\int_0^1(|w'|^2-2\gamma''\cdot w)
 \ \ge\ -2\gamma'(0)\cdot\Delta+(1-d^2/2)\int_0^1|w'|^2 .             \tag{1}
$$
The acceleration is normal of norm at most $d^2$, so the reach chord inequality bounds $2\gamma''\cdot w\le d^2|w|^2$, and $w(1)=0$ gives $\int |w|^2\le\frac12\int|w'|^2$. In particular this applies to the initial segment even with a merely $C^2$ embedding. Local geodesics exist for the continuous Christoffel symbols and extend at bounded speed on a compact surface. In the other poses minimizing paths exist by compactness and are geodesics by the length first variation (in a chart the energy equation first gives continuous momentum, then classical regularity). Their speeds lie between $A^{-1/2}$ and $A^{1/2}$. Uniqueness and the uniform acceleration bound imply continuity of their initial velocities in time by subsequential $C^1$ compactness and continuity of the metrics.

Take the rim neighbors a signed distance $\sigma=\pm h$ away, $h=.001$. Their positions are $p+\sigma T+e$ with $|e|\le h^2/2$. Denote their intrinsic distances to $q$ by $d_\sigma$. In the initial pose (1) yields $d_{\sigma,0}^2\ge 1-h^2$. In every pose we have the complementary estimate
$$
      d_\sigma^2\le d^2-2\sigma\gamma'(0)\cdot T+5h^2 .                 \tag{2}
$$
To see it, parallel transport $T$ along $\gamma$ to $P(t)$. This field has normal derivative of norm at most $d$. Form the ambient path
$$
             Z(t)=\gamma(t)+(1-t)(\sigma P(t)+e).
$$
The tangent term has norm at most $h$ and is within $h^2/2$ of a genuine surface increment by following a unit geodesic. Thus $Z$ lies within $h^2$ of the surface and has both prescribed endpoints. Its nearest-point projection has speed at most $|Z'|/(1-h^2)$ by the normal-coordinate differential. The cross term with $\gamma'$ from the transported part of the variation is exactly $-2\sigma\gamma'(0)\cdot T$ after integration, since $\gamma'\cdot P$ is constant. The cross term from $e$ is bounded by $dh^2$. The squared norm of the derivative of the variation integrates to at most
$$
                  h^2(\sqrt{1+d^2/3}+h/2)^2 .
$$
Here $P\perp P'$ and we used the triangle inequality in $L^2$. Substitution and division by $(1-h^2)^2$ give (2).

Choose the side with $\sigma\gamma'(0)\cdot T\ge0$. Combining the estimates gives
$$
   |\gamma'(0)\cdot T|/d\le
       \frac{A-(1-h^2)/A+5h^2}{2h A^{-1/2}}<.0051 .
$$
By continuity its conormal component stays positive. Thus the unit initial direction in any pose differs in space norm from that pose's $U$ by less than $.0052$. In the equality case take $h\to0$ in the same proof. The direction then agrees exactly. No connection estimate on a comparison tensor has been used.

## A signed support estimate at the two opposing marks

Return to the unscaled units of the belt. At time zero take labels $P,3P$ and the two new endpoints just constructed. For the signed half difference of positions the initial axial projection at the rim is $x>.994$. The two geodesic velocities, the second taken with a minus sign, each start with axial projection $v>.992$ and transverse length less than $.111$. Integrating the turning bound at radius $\rho$ gives the initial endpoint half chord at least
$$
                .994+\rho(.992\sin 1-.111(1-\cos 1)).
$$

At the other time orient the new axis $e$ so the old half chord of the rim is $me$, $m\in(.350,.352)$. The two prescribed velocities with the second sign reversed now have average $-\lambda e$, $\lambda\in(.529,.533)$, and opposite transverse components of length $\sqrt{1-\lambda^2}<.849$. In the following calculation use these prescribed starts and length $\rho$. The actual starts and lengths add at most $(.0052+.000002)\rho$ to the upper bound on the half chord. Indeed rotate each velocity curve to start as prescribed by a rotation of operator distance below $.0052$ from identity, comparing only up to the shorter length. The unmatched lengths cost at most $.000002\rho$.

For any test direction $w$ of unit length, put $a=w\cdot e$. At normalized distance $u\in[0,1]$ a velocity initially having projection $z$ on $w$ can have projection at most
$$
        \Phi_u(z)=\cos\big(\max\{\arccos z-u,0\}\big).
$$
This is concave in $z$, since the nonconstant part is $z\cos u+\sqrt{1-z^2}\sin u$ with zero derivative at the join to the constant. The average projection is therefore at most $\Phi_u(-\lambda a)$. The upper bound
$$
                    ma+\rho\int_0^1\Phi_u(-\lambda a)\,du
$$
is increasing on $[-1,1]$. Its derivative is at least
$$
  .350-\rho\cdot.533\left(\sin 1+
          \frac{.533}{\sqrt{1-.533^2}}(1-\cos 1)\right)>0,
$$
using the maximum derivative of the concave function on the relevant interval. Taking $a=1$ bounds the norm in all directions. The resulting loss of half chord is strictly greater than
$$
              .642+\rho(1.521\sin 1-.960(1-\cos 1)-.005202)>.861 .
$$
With exact distances omit the last cost. A loss in half chord is a lower bound after every rigid alignment. This comparison uses only rim data for the two origins and their near neighbors, and the two geometric conditions on the continuation. In particular it does not presume any long geodesic is contained in the exact part of the belt.
