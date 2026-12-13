# A mixed material and spatial descent test that allows jumps in both stretches

**Proved.** In the [fixed polynomial search](./R940-one-polynomial-middle-sphere-and-a-stress-alternative-for-global-best-errors.md), consider a near-minimizing sequence with uniform strict geometric margins. Suppose $e_*=\inf e_n>0$ and set $l=\sqrt{1-e_*}$, $u=\sqrt{1+e_*}$. Take the first jet limit graphs of near-maximizing poses as in the [two-pass lemma](./R940-two-passes-in-time-for-local-descent-rules-without-common-frames.md). Each graph projects to a single continuous position $X$, and we write its points as $(p,X(p),A)$. Then there exists such a graph with one of the following defects.

1. $X$ is not $C^1$.
2. At some point of the graph and some unit material vector $v$ with $|Av|=u$, the polar decomposition $dX=RS$ satisfies
$$
                Av\ne dXv,\qquad \langle Rv,Av\rangle\le g(v,Sv).       \tag{1}
$$

The vector is normalized for the **fixed** $g$. Thus, for example, if every uniform limit of high poses is $C^1$ and the orthogonal polar factors agree with that of the limit just on the **upper extremal directions** of each jet graph, then the limiting error is zero. Neither convergence of the stretches nor any restriction on rotations on the lower extremal directions is required. Even $C^1$ compactness of the set of limit positions is unnecessary. This criterion permits collisions of signed spatial lines ruled out by the hypotheses of the [purely spatial test](./R940-only-collisions-of-peak-directions-matter-in-the-compact-spatial-limit.md). It does not construct the required sequence.

## Limit positions and the comparison of the two differential maps

Every sequence realizing such a graph converges uniformly to a single map $X$ by equicontinuity and Hausdorff graph convergence. The common positive reach bound and metric lower bound imply a uniform local inverse estimate. In fact two image points at Euclidean distance $d<R$ can be connected on the surface by the nearest-point projection of their chord, of length at most $d/(1-d/(2R))$ for a common lower reach $R$. The chord has distance at most $d/2$ from the surface; the Lipschitz bound of projection follows by the two normal ball inequalities as in the [projection proof](./R940-smooth-rotating-end-caps-with-connected-flat-entrances-and-full-reach.md). Pull this path back by the embedding and use the lower singular value bound. Passing to the limit gives injectivity and
$$
 d_g(p,q)\le \frac{|X(p)-X(q)|}{l(1-|X(p)-X(q)|/(2R))}
$$
when the numerator is below $R$. The upper Lipschitz bound is $u$. Thus any $C^1$ projected limit is an embedding with $lI\le S\le uI$ and $R$ in its polar decomposition is a fiberwise isometry. In the rest of the proof the letter $R$ denotes that isometry.

Fix one graph with neither defect. At a peak test set $\sigma=+1$ for $|Av|=u$ and $\sigma=-1$ for $|Av|=l$. Define
$$
             b(p,A,v,\sigma)=\sigma\langle Rv,(A-dX)v\rangle .
$$
It is nonnegative on the peak tests, by the failure of (1) for the upper ones. For the lower ones $\langle Rv,Av\rangle\le l\le g(v,Sv)$. At equality in the latter two inequalities $Sv=lv$ and $Av=lRv$. Consequently for **either** sign,
$$
                b=0\quad\Longrightarrow\quad Av=dXv .
$$
For the stated polar-factor corollary, at an upper extremal direction $Av=uRv$ and equality requires $Sv=uv$. In general (1) says that the angular loss $u(1-\langle Rv,Av/u\rangle)$ must be at least the stretch deficit $u-g(v,Sv)$ with a noninherited differential.

## A material perturbation without differentiating the actual jets

Let $P(p):\mathbb R^3\to T_pM$ be a smooth approximation to $R^*$ in uniform norm, where the adjoint uses $g$. Then choose a smooth $X_0$ sufficiently close to $X$ in $C^1$. Average both under the spatial and material mirrors. For an incoming pose $Y$ set
$$
                    V_Y(p)=P(p)(Y(p)-X_0(p)).
$$
Its symmetric derivative in direction $v$, evaluated on the graph by substituting $Y(p)=X(p)$ and $dY_p=A$, satisfies
$$
  g(v,\nabla_v V_Y)
  =g(v,P(A-dX_0)v)+g(v,(\nabla_vP)(X-X_0)).
$$
This approximates $\langle Rv,(A-dX)v\rangle$ arbitrarily well **uniformly on the graph**, choosing $X_0$ after the finite derivative bound on $P$. Nearby graphs inherit the same tolerance with arbitrarily small enlargement. The fields on actual poses have a uniform first derivative bound; there is no uniform bound required on their second derivative.

For a positive constant $M$ to be chosen, parameter $h>0$ and continuous weight $0\le a\le1$, use
$$
                \psi(p)=\exp^g_p(h^2aM V_Y(p)).
$$
This is a $C^2$ diffeomorphism for small $h$, by uniform $C^1$ closeness to the identity, local invertibility and degree one. Precompose the spatially modified $Y$ with $\psi^{-1}$. The new squared stretch evaluated on the transported test is the spatially modified squared length of $Av$ divided by $|d\psi(v)|_g^2$, where here $A=dY_p$. The denominator is
$$
             1+2h^2aM g(v,\nabla_v V_Y)+O(h^4)
$$
uniformly on actual poses by smoothness of the exponential and the first derivative bound. This rearrangement changes no image or reach. It avoids differentiating $dY$ in the metric expansion.

## Only inherited slots need the spatial construction

The remaining choices are made separately for this one graph. On the closed subset of its peak tests where $b=0$ use $X$ itself, since $Av=dXv$ there. If the subset is nonempty then $E(X)=e_*$. By the [spatial release lemma](./R940-spatial-rank-one-release-for-a-merely-C1-limiting-parametrization.md) for $X$ choose finite spatial data $W,Q=\sum b_i^2d\phi_i^2$ giving
$$
     \sigma\big(2w\cdot DW\,w+Q(w,w)\big)\le -4d,\qquad w=Av,
                                                                    \tag{2}
$$
for some $d>0$ on this subset. Use compact amplitude supports in regions of simple stretches of $X$, away from the mirrors. Their spatial evaluations are at $X(p)$. If the subset is empty take zero spatial data and $d=1$. Choose a fixed $\rho>0$ small enough for the reach loss in the two-pass lemma using the spatial Hessian bound of the [normal construction](./R940-normal-perturbations-with-short-line-control-and-a-bounded-spatial-Hessian.md). The fields have weights $a$ for $W$ and $\sqrt a$ on the amplitudes.

Use the [short primitive construction](./R940-pointwise-metric-control-from-short-primitives-near-a-C1-compact-set.md) only in a neighborhood of the zero-$b$ peak tests. Here is why its hypotheses on **directions** suffice in this use. On the active compact supports the two spatial lines for $X$ are continuous and orthogonal, and $X$ is injective. Where $b=0$ at a peak, $Av/|Av|$ is one of these lines. After fixing the short-line tolerance and length ratio, choose finitely many small spatial balls with frozen orthogonal pairs about this compact incidence set, and a smooth spatial partition with sum one in a neighborhood of it and sum at most one everywhere. On each closed support use direction tolerance as in the short primitive proof. This works for actual tests close to the incidence set in the full jet and unit vector space. Away from the amplitude supports the fluctuation of the normal construction vanishes. Where the sum is partial one can use the zero primitive for the missing weight when the fluctuation vanishes. The derivatives of the partition cost $O(h)$ after dividing the metric change by $h^2$, as in the [spatial graph proof](./R940-a-positive-limiting-error-forces-spatial-oscillation-of-the-stretch-tensor.md). Average with the mirrors, shrinking the incidence neighborhoods if necessary. There is no requirement on the other directions of a matrix $AA^t$ on this set.

More precisely, on a fixed neighborhood $U$ of the zero-$b$ peak tests (2) holds with $3d$ in place of $4d$. For the actual spatial modification the signed squared-length change divided by $h^2$ on these tests is bounded above by
$$
                  -3\rho d a+\rho d/32+o(1).                         \tag{3}
$$
Choose the fluctuation tolerance on unit spatial lines small enough for the factors $|Av|^2$ here. On **all** tests the same quantity has absolute value bounded by a fixed $C_0$ independent of $a,h$ for small $h$, since the spatial expansion holds on the entire tangent plane with bounded remainder. The short-line selection applies on any input interval to its actual surfaces. No line estimates outside $U$ are needed.

On peak tests off $U$ we have $b\ge\beta>0$ by compactness, unless that part is empty. Choose the fixed $M$ in the material change large enough that $2M l^2\beta>C_0+5\rho d$ when that part is nonempty. Off $U$ the spatial cost can be $C_0$ even at small weights in the available estimate. For the hat value $\alpha$ requested by the two-pass lemma choose the material weight $a$ and the weight $\tilde a$ replacing $a$ in the spatial construction (3) by
$$
      a=\min(1,32\alpha),\qquad
      \tilde a=\max(0,(32\alpha-1)/31).
$$
Then $\tilde a\ge\alpha-1/32$, and whenever $\tilde a>0$ the material weight is one. Use these two weights in the material and spatial constructions respectively. Approximate the material field with the accuracy chosen **after** $M$. On the graph the upper bound on the signed change divided by $h^2$ is now
$$
                    -2\rho d\alpha+\rho d/5+o(1).
$$
Indeed on $U$ the material contribution is nonpositive up to approximation, and (3) loses at most $3\rho d/32$ from the weight substitution besides its $\rho d/32$ tolerance. Off $U$ the material term dominates whenever the spatial change is active, and otherwise $2\alpha\le1/16$. Take the material approximation cost less than $\rho d/64$. By compactness these estimates hold with additive allowance $\rho d/4$ for all sufficiently high tests of all poses in an open graph neighborhood and all sufficiently small $h$. This last assertion uses the fixed directional neighborhoods and strict margins, not any continuity of the selected random labels. Lower tests change by at most $O(h^2)$ uniformly. The denominator expansion gives the same estimate for the transported tests.

Set $s=2\rho d h^2$. We have (1) of the two-pass lemma. The graph and position displacements are $O(h)$ or smaller. Indeed compare the new jet at $\psi(p)$ with the old jet at $p$, using $\psi-\mathrm{id}=O(h^2)$ in $C^1$ and the spatial derivative change $O(h)$. Continuity in time holds in spatial $C^2$ for each input interval. The modification vanishes at zero weight. All choices were local to the individual graph and required no common modulus for $dX$ over the set of projected limits. If no graph had either defect, the two-pass lemma would give a contradiction.
