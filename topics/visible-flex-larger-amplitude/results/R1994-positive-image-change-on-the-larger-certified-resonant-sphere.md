# R1994. Positive image displacement on the larger certified resonant sphere, with its material bounds and tube

**Proved for one fixed numerical metric and a strong spatial $C^2$ movie.** There is one connected closed embedded moving sphere with all-time, all-point relative spectral Gram error below $10^{-6}$,
$$
 2.61873969<D_0<2.725,\qquad
 \inf_t\operatorname{reach}F_t(S^2)\ge .2735,\qquad
 .13209929<\delta_{\rm mat}/D_0<.155239,\qquad \delta_E>0.
$$
This uses the actual [R1365](R1365-a-larger-material-phase-on-a-certified-closed-resonant-sphere.md) sphere, with new polar geometry. It improves the image conclusion on that input. Its upper bound rules out the required one fifth on this particular family. The construction does not prove exact isometry or fixed-metric convergence to the original solver tolerance.

## Geometry retained from the archive

Use the finite Cartesian surface $X$ and metric $g$ in R1365, world SHA256 115788fdcf0aaf48925814286f96e0c2f1e4e20eda595ffee266c99f52f537f3, checked in run 47702363828, job 146249063078. No new numerical integration is used. Write positions as (axial, transverse pair) and $e$ for the first unit vector. The polar coordinate is $w=\xi(\cos q,\sin q)$ about the northern pole. On that chart
$$
 X(w)=p+H(w)+z(w)e,\qquad H\perp e,\qquad H(0)=0,\quad z(0)=0,\quad dz(0)=0 .
$$
Indeed [the producer](../computations/199e704e_normal_closed_world.py) sets all transverse even and all axial odd frequencies to zero in the disk jets, retains only frequency one in the first pole derivative and translates only the axial constant term. The pole $p$ lies on the axis and $DH(0)$ is nonsingular into the transverse plane by regularity. In a fixed small material disk $H$ is injective. There is no need for $DH(0)$ to be a similarity.

The chart is $C^{2,1}$ there. The degree two Taylor polynomial is Cartesian by the polar constraints. In the remaining finite sum $\xi^j e^{ikq}$, $j\ge3$, the third Cartesian derivatives are bounded off zero. The continuous second derivatives are Lipschitz by integrating on lines and splitting at zero if needed. All other seams also have Lipschitz second derivatives by finite piecewise smoothness and matching through order two. These facts allow recognition of the two new material sites directly in the image.

## A flat open disk with unchanged transverse coordinates

Fix a smooth increasing cutoff from zero to one on $[0,1]$ with constant extensions, denoted by $S$. For $L>1$ large and $R>0$ small put
$$
 r=R e^{-L},\qquad
 \chi(w)=S(\log(|w|/r)/L),\qquad Y=p+H+\chi z e
$$
inside $|w|<R$, with $\chi(0)=0$, retaining $X$ everywhere else. This acts on the **height only**. The new map is $C^{2,1}$, and stays on the original side of the waist in this chart. Uniformly in $L$, its $C^0$ and $C^1$ changes are $O(R^2)$ and $O(R)$. The metric change is $d(\chi z)^2-dz^2=O(R^2)$ in the regular chart, using $|z|=O(|w|^2)$, $|dz|=O(|w|)$ and
$$
 |w||D\chi|+|w|^2|D^2\chi|\le C/L.
$$
The compact old disk has strict slack in the R1365 Gram comparison. Its metric is positive in the regular chart. So this new unmarked map still has the strict original ppm bound for sufficiently small $R$.

The second derivative need not be close to the old one. Instead $D^2(\chi z)=\chi D^2z+O(1/L)$. Take graph coordinates $H(w)$ in a smaller fixed neighborhood. The inverse has bounded first and second derivatives, and $|H(w)|$ is comparable to $|w|$. Hence the same product estimate holds there. The old height Hessian in those coordinates has operator norm at zero strictly below $3.64$ since the tangent plane is horizontal. On a small closed neighborhood it stays strictly below $3.64$ with uniform slack. Choose $L$ large enough that the error fits the slack. For a graph, the absolute principal curvatures are bounded above by the Euclidean operator norm of the height Hessian. Thus both new curvatures stay strictly below $3.64$ in absolute value. The R1365 strict support inequality for $Q=\operatorname{diag}(1/16,1,1)$ with radius $.2735$ and the strict ball of radius $1.3625$ persist by the uniform first-derivative and position estimates, decreasing $R$ after choosing $L$.

## Two intrinsic labels with exact cancellation in the Gram discrepancy

Let $w_1=0$, $w_2=(r/2,0)$, and take smooth nonnegative cutoffs $\eta_i$ equal to one near $w_i$, supported in $|w-w_i|<r/8$. With $\beta_1=2/3$ and $\beta_2=3/4$, use
$$
 b(w)=\varepsilon\sum_{i=1}^2 \eta_i(w)|w-w_i|^{2+\beta_i}.
$$
Extend by zero. Denote the original material rotation through angle $t\pi/2$ by $\Phi_t$. For a single fixed sufficiently small $\varepsilon>0$ set
$$
 F_t=Y\circ\Phi_t+b e,\qquad g_\star=g+db\otimes db,\qquad 0\le t\le1 .
$$
The added tensor is $C^2$ even at the sites, since it has order $2+2\beta_i$ with smooth angular factors there. All rotating images of both supports lie inside the **same** planar part of $Y$. Thus
$$
 F_t^*e_{\rm Eucl}-g_\star=\Phi_t^*(Y^*e_{\rm Eucl}-g).
$$
In particular the operator comparison with $g_\star$ costs no additional error, since $g_\star\ge g$ and $\Phi_t^*g=g$. The planar parametrization is allowed to distort with phase. Its horizontal first derivatives are exactly perpendicular to the added vertical derivatives. The family is continuous in the spatial $C^2$ norm on the compact sphere.

For fixed $L,R$ the perturbation is uniformly small in $C^2$ with $\varepsilon$. All the strict curvature, support and radius inequalities persist over the entire movie. The signed-offset argument of R1365 now applies on each full marked sphere. Namely the normal offsets at $|h|\le .2735$ are immersions, and weighted radial projection along $\exp(sQ)$ is regular by strict support. By covering the sphere it is one-to-one on each offset, and the orbit parameter strictly increases with $h$ at fixed projected direction, by positivity of $Q(F_t+h\nu)\cdot\nu$. This proves embedding and the asserted reach. Both original pole positions are unchanged at time zero because $b(0)=0$. The old pole chord and ball give the two diameter bounds.

## Full Euclidean quotient

The four cardinal waist labels are untouched. The same opposite chord comparison as in R1365 gives the stated lower bound. For the axial registration in that result every discrepancy has unchanged transverse components and unchanged or decreased absolute axial component, since $\chi$ is radial and the common $b e$ cancels. The original uniform upper bound and pole chord therefore give the claimed strict material upper bound.

The two sites can be distinguished under any Euclidean congruence. In local orthogonal graph coordinates the supremum of the exponents $\alpha\le1$ for which a neighborhood is $C^{2,\alpha}$ is $\beta_i$ at $F_t(w_i)$ and one elsewhere. To see exactness at each site, compose the flat transverse coordinates with the rotated diffeomorphism $H$, whose map and inverse are $C^{2,1}$. The model $|w-w_i|^{2+\beta_i}$ is $C^{2,\beta_i}$ by homogeneity of its Hessian and a split according to whether point separation exceeds half the larger radius. Along a ray its second derivative changes by a nonzero multiple of distance to the power $\beta_i$, excluding every larger exponent. The graph regularity test is invariant under changing regular graph coordinates by the inverse function theorem. The site at the pole is fixed at $p$ with its fixed oriented outward normal parallel to $e$. This orientation is determined by the bounded component, including under a reflection. So a congruence fixes $p$ and acts by an orthogonal map of the transverse coordinates about the original axis.

The axial zero section is exactly the old waist. For $X$ this follows from its material reflection and injectivity, and the polar edits are strictly away from that plane. The transverse stabilizer of the waist is finite. Otherwise its rotation subgroup would be infinite and closed, so the waist would be a centered circle, contrary to its unequal opposite cardinal chords. But the second site has transverse position $H(\Phi_t w_2)$, injective in $t$ by construction. Only finitely many times can carry this site to the finite orbit of its initial position. Thus all but finitely many times have image noncongruent to the initial one. For a noncongruent pair the infimal Hausdorff discrepancy is positive by compactness of the orthogonal group and boundedness of translations in any minimizing sequence.

The two radii, the logarithmic width and the marking amplitude are chosen once. The unmarked height transition has a small genuine metric cost. Shrinking that transition between refinement levels would change the geometry and is not a refinement argument.
