# R1222. A flat round cuff on a $C^2$ surface cannot be followed immediately by a complete collar of strictly negative Gaussian curvature

Suppose a circular planar cuff on a regular $C^2$ surface is flat on its disk side. On the other side, **every full neighborhood of the cuff contains points with Gaussian curvature at least zero**. In particular no entire open one-sided collar can have strictly negative curvature everywhere. There is no rotational-invariance assumption on the unknown immersion, no lower bound on $|K|$ in this collar and no hypothesis on the order at which it vanishes at the cuff. We first prove a graph statement using the full circular boundary.

## The graph and its actual covering

Let $h$ be $C^2$ on the planar disk $|x|<R+d$, with $h=0$ for $|x|\le R$, $R>0$. Suppose for contradiction that $\det D^2h<0$ for every $R<|x|<R+d$. On that open annulus $P(x)=\nabla h(x)$ is a local $C^1$ diffeomorphism reversing orientation. No nondegeneracy is asserted at $|x|=R$.

First choose an outer circle of radius $R_1\in(R,R+d)$ on which $P$ has no zero. This is possible because all zeros in the open annulus are isolated and its exhaustion by compact annuli makes them countable. Put $\eta_1=\min_{|x|=R_1}|P(x)|>0$. The Brouwer degree of $P$ on $|x|<R_1$ is constant on $|p|<\eta_1$. At any nonzero such $p$ every preimage is in the open collar, nonsingular and orientation reversing. The preimage is a compact discrete set, hence finite, so this degree is the negative of its cardinality. Some nonzero values arbitrarily close to 0 occur: take points approaching the flat cuff, perturbing in any little collar neighborhood when necessary by the inverse function theorem. Consequently this cardinality is a fixed positive integer $k_1$ throughout $0<|p|<\eta_1$.

There are at most $k_1$ zeros in $R<|x|<R_1$. For any finite collection of distinct zeros, their disjoint local inverse neighborhoods all cover a common disk around zero, forcing that many preimages for a nonzero $p$ there. Shrink $R_1$ so that the open physical collar up to and including its outer circle contains no zero at all. Repeat the degree count on the smaller disk, denoting the new positive integer by $k$. Choose $0<\eta<\min_{|x|=R_1}|P|$ and put
$$
 {\cal A}=\{R<|x|<R_1:\ 0<|P(x)|<\eta\}.
$$
Then $P:{\cal A}\to\{0<|p|<\eta\}$ is a proper local diffeomorphism. Indeed preimages of compact subsets cannot approach either the physical outer circle or the inner zero set, by continuity. Each component is a covering onto the punctured disk: properness and the local inverse theorem give evenly covered neighborhoods with finitely many sheets, and its image is both open and closed. The domain is in fact connected. Uniform smallness of $|P|$ at the flat circle and the absence of exterior zeros place an entire sufficiently narrow physical collar in one component. Each component has preimages of a sequence of values tending to zero. Since the physical outer circle and every compact strip away from $R$ have $|P|$ bounded below, those points approach $|x|=R$, thus enter that same component.

It follows that the inverse can be written as a single $C^1$ function $x(p)$ on the connected $k$-fold cover
$$
 0<r<\eta,\qquad \theta\in{\mathbb R}/(2\pi k\mathbb Z),
 \qquad p=r(\cos\theta,\sin\theta).
 \tag{1}
$$
Metric lengths on this cover use $dr^2+r^2d\theta^2$, so local charts are Euclidean, including their world components. The inverse takes the puncture end to the inner physical end, uniformly:
$$
 \sup_{\theta}\big|\,|x(r,\theta)|-R\,\big|\ \longrightarrow 0.
 \tag{2}
$$
Indeed any sequence with $r\to0$ has physical accumulation points only on $|x|=R$. For each sufficiently small fixed $r$, as $\theta$ increases through $2\pi k$, the plane vector $x(r,\theta)$ winds **minus one** time about the physical disk center. The inverse of the level is a single simple closed curve by (1), enclosing the entire smaller physical collar and separating it from the outer end. The positive boundary orientation of an increasing-$r$ disk around the lifted apex corresponds to negative physical boundary orientation, because $P$ reverses orientation and preserves the puncture end. Equivalently, orient the physical outer level as the boundary of the component that includes the flat core. Its image under the proper degree-$-k$ map goes around the positive $p$ circle $-k$ times. Inverting one complete lifted turn gives the physical loop once in its negative direction. An orientation argument without this end identification would not fix the sign.

## A dual potential on the entire limiting flat cone

Define the single-valued potential on (1) by
$$
  U(p)=p\cdot x(p)-h(x(p)).
$$
In each Euclidean developed chart its differential is $dU=x(p)\cdot dp$, since $P(x(p))=p$. Its gradient in those world components is the very vector of winding $-1$. Both terms of $U$ tend uniformly to zero at the apex, so extend $U(0)=0$. From (2), on successively smaller disks $|\nabla U|$ tends uniformly to $R$, although its direction need not have a limit.

Choose any sequence $\epsilon_i\downarrow0$ and rescale $U_i(p)=U(\epsilon_i p)/\epsilon_i$. On every compact disk in the completed flat $2\pi k$ cone, their local Lipschitz constants approach at most $R$ and they vanish at its apex. This follows by integrating the gradient bound along cone paths, including paths through the apex by continuity. Paths between points of bounded radius need not exit that radius: radial truncation is length nonincreasing. For large $i$ each such entire disk is available. A diagonal subsequence converges locally uniformly to a function $V$ on the **whole** completed cone, $R$-Lipschitz for its length metric. On every compact subset away from zero,
$$
 \sup\left||\nabla U_i|-R\right|\ \longrightarrow0.
 \tag{3}
$$
We need a stronger consequence than the weak norm inequality $|\nabla V|\le R$.

Fix a point $p\ne0$ and a developed Euclidean ball of radius $3a$ around it with closure avoiding the cone tip and the chart cut. Follow the normalized vector field $\nabla U_i/|\nabla U_i|$ forwards and backwards for length $a$. Its coefficients are $C^1$, and its unit speed keeps the paths in the ball. This holds also starting at $p_i\to p$ in the chart. The two endpoint limits along a subsequence, $p_+,p_-$, obey
$$
 2aR\le V(p_+)-V(p_-)\le R|p_+-p_-|\le 2aR .
$$
The lower estimate integrates (3) along the two paths. The middle estimate uses the straight segment in the developed ball. Thus $p_\pm=p\pm a e$ for some unit vector $e$, and $V$ has slope exactly $R$ on the full segment oriented by $e$. This orientation is unique: if the positive endpoint in direction $e_1$ and the negative endpoint from a second such segment in direction $e_2$ are used, their value difference $2aR$ forces $e_1=e_2$. The local world vector $e$ is independent of the admissible length. Moreover $V$ is differentiable there with $\nabla V=R e$. The two endpoint Lipschitz inequalities at $p+\xi$ bound $V(p+\xi)-V(p)-R e\cdot\xi$ in absolute value by $C R|\xi|^2/a$ for $|\xi|<a/2$, by the Taylor bound for distance to each endpoint. This also shows continuity of the direction: any endpoint limit for nearby starting points has the unique calibrated direction at the limiting point. In particular this argument proves a two-sided straight calibrated segment through *every* nonapex point, not just an almost-everywhere eikonal equation.

## The winding passes by finite flow, even when the original gradient directions oscillate

Use the compact circle $\Gamma$ of cone radius one and a common small $a$ (for example $1/8$) on which every flow segment is in one local developed disk. Write $\pi$ for projection to the world $p$ plane. At fixed $i$, let $\Phi^i_t$ be the normalized flow above. For all $p\in\Gamma$ and $0<t\le a$ its displacement
$$
 D^i_t(p)=\pi(\Phi^i_t(p))-\pi(p)
$$
is nonzero. The local projection on this path is one-to-one and $U_i$ strictly increases. For each $i$, $D^i_t/t$ extends continuously at $t=0$ by $\nabla U_i/|\nabla U_i|$, uniformly on the fixed compact circle. Therefore $D^i_a$ has exactly the winding of the original gradient, namely $-1$. This homotopy uses ordinary flows only of the $C^1$ fields at finite $i$.

At the **fixed** time $a$, $D^i_a(p)\to a e(p)$ uniformly on $\Gamma$ along the subsequence. Otherwise choose violating points $p_i\to p$, pass to convergent endpoints of both forward and backward paths in one common chart, and use the unique orientation in the preceding proof, along with continuity of $e$. Compactness and nonvanishing now give
$$
 \deg\big(e|_\Gamma\big)=-1. \tag{4}
$$
In particular (4) is not an assumption of pointwise or uniform convergence of $\nabla U_i$ itself. It is the finite-time displacement, which sees macroscopic straight calibration, that transfers the integer.

## Complete straight lines on the punctured cone force nonnegative winding

Along the interior of any calibrated line segment with direction $e$, differentiability and the extremal slope imply that the normalized gradient is identically $e$. The local two-sided extension at each of its endpoints consequently continues along the same straight line, in the developed metric, until the cone tip or infinity. This continuation uses no global inverse across the cone tip. If $e(p)$ is not parallel to the radial direction at $p$, the projected line has strictly positive distance to the origin. It therefore extends as a complete lifted straight line in both directions. There can be no other finite endpoint: at one the compact lifted segment lies away from the tip and the local extension argument applies again.

On the open set of nonradial directions the field $e$ is locally constant in world components. To see this, take two nearby initial points and their nearby directions, on the same chosen angular lift. Their nonradial complete lines each sweep an open interval of lifted polar angles of length $\pi$. The limiting angles of that interval are the angles of the two directions at infinity. The intervals for nearby lines have nearby endpoints on this lift, because near the initial point the sign of the cross product of its radial vector and its direction is fixed and nonzero. Their union therefore has length less than $2\pi$. If the projected straight lines have different slopes, they intersect at a nonzero world point. Its angles on the two lines agree modulo $2\pi$; within that union they must be equal. The two lines meet on the same cone sheet, where the two different gradient directions are impossible. Hence nearby directions are parallel and, by continuity, equal as oriented vectors.

Traverse $\Gamma$ in increasing lifted polar angle $\theta$. The continuous argument $\varphi(\theta)$ of $e$ is constant on each component of the nonradial set. At a radial point $\varphi-\theta\in\pi\mathbb Z$. On a sufficiently short interval, continuity makes that multiple of $\pi$ identical for all radial points in the interval. If two arguments on this interval are compared and radial points lie between them, take the first and last intervening radial points; the complementary edge pieces have constant $\varphi$, and on those two radial points $\varphi$ increases exactly as $\theta$ does. If no radial points intervene, $\varphi$ is constant. Thus $\varphi$ is locally nondecreasing along the entire circle, and its total winding is nonnegative. This contradicts (4) and proves the graph theorem.

## Application to the actual ellipse-sphere inputs and scope

At the radius-$.45$ round protected disk in R1216 and R1220 the material surface has a planar open annular collar on the disk side and a periodic unknown exterior. A compact $C^2$ embedded matching surface projects diffeomorphically onto a genuine full Euclidean neighborhood of the planar edge after shrinking its material collar. Local projections are invertible along the circle by the tangent plane and actual transverse derivative; compactness and the degree-one embedded boundary give a one-sheeted collar (otherwise two projected preimages accumulating at the circle would violate its local inverse). Its exterior is on the exterior side of the circle by the fixed plane overlap. Any compact marker strictly deeper in the disk can be filled by an unmarked plane for this local argument. If the fixed target is smooth on the open outer collar, then an exact $C^2$ immersion has its intrinsic Gaussian curvature equal to that of the graph there. At this regularity the Gauss equation follows also in the weak moving-frame form: approximate a $C^1$ orthonormal frame by smooth orthonormal frames in $C^1$ on relatively compact coordinate disks, pass to the exterior derivative of the continuous connection form and the product of its continuous coefficients, and identify its tangent connection with that of the given metric. Both resulting curvatures are continuous. The graph has $K=\det D^2h/(1+|\nabla h|^2)^2$. Thus any everywhere strictly negative target on a full collar immediately adjoining that actual plane disk is incompatible with an exact solution in the full $C^2$ class.

In the angularly invariant coordinates $d\sigma^2+f(\sigma)^2d\widetilde q^2$, this excludes $f''>0$ on every point of such an open outside collar, independent of how flat $f''$ is at its initial circle. For a finite piece-analytic return right up to the seam, an exact solution must leave the plane with a permitted sign or a genuine flat interval, subject to all further continuation conditions. Negative regions beyond an intervening positive or flat region have not been excluded by this argument. It does not supply a numerical $10^{-6}$ floor, a finite-iteration result, or a compactness theorem for limits with only $C^0$ Gram estimates. The original free three-metric co-design permits several signs and remains independent of this exact restriction.
