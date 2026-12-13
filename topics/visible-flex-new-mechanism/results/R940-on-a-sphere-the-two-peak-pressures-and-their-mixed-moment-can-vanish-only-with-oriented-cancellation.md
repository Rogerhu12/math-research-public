# A sphere can release coincident spatial peak directions by using both material and spatial equilibrium

**Proved.** Use the [fixed polynomial middle problem](./R940-one-polynomial-middle-sphere-and-a-stress-alternative-for-global-best-errors.md) and a sequence approaching the infimum with uniform strict geometric margins. Use the full individual jet limit graphs of the [two-pass lemma](./R940-two-passes-in-time-for-local-descent-rules-without-common-frames.md) at near-peak times. Suppose the infimum $e_*$ is positive, $l=\sqrt{1-e_*}$ and $u=\sqrt{1+e_*}$. In particular $0<l<u$. We give a necessary condition on **one** of these graphs. Its position projection $X$ may be merely Lipschitz.

At a material point $p$, collect all upper peak lines $\mathcal L_+(p)$, meaning the spatial lines spanned by $Av$ for a graph jet $(p,X(p),A)$, $|v|_g=1$ and $|Av|=u$. Define $\mathcal L_-$ with $l$ in place of $u$. Let $D$ consist of the points where both signs occur. For a unit representative $w$ of a line define
$$
 V_+(p,w)=\{v: |v|_g=1,\ Av=u w\text{ for some jet at }p\},
 \qquad V_-(p,w)=\{v: |v|_g=1,\ Av=l w\text{ for some jet at }p\}.
$$
In these two sets the vectors are **oriented**. Replacing $w$ by $-w$ reverses both sets.

Then on some one graph at least one of the following holds.

1. A point of $D$ is a limit, within this graph, of feet with at least **three distinct** spatial lines in the union of the two signs.
2. At a point of $D$ on a mirror the two signs do not give exactly one line each with these lines distinct.
3. Some common spatial line at some point has
$$
              u\,\mathrm{conv}\, V_+(p,w)
                  \ \cap\ l\,\mathrm{conv}\, V_-(p,w)\ne\varnothing .       \tag{1}
$$

The second alternative is omitted in the version without imposed spatial mirrors, with the same centering and the same compactness and strict-margin hypotheses. Neither a modulus for orientations nor a $C^1$ hypothesis on any $X$ is used. For example a single upper material preimage of each oriented common line excludes (1), irrespective of lower preimages. More generally (1) is impossible if all upper preimages make angles strictly less than $\arccos(l/u)$ with one material unit vector. This allows spatial sign collisions and even splitting into two spatial lines near a collision. The test concerns limiting directions at fixed geometry margins. It does not assert that such a sequence with good directions exists.

## A material equilibrium fact

Let $g$ be the fixed metric, real analytic and positive on the two-sphere since it comes from the prescribed polynomial embedding. Any symmetric contravariant two-tensor **measure** $U$ with
$$
         \mathrm{tr}_g U=0,\qquad
         \int (\nabla_i V_j)\,dU^{ij}=0
                  \quad\text{for all smooth vector fields }V                  \tag{2}
$$
vanishes. We include details for the measure formulation.

Locally there are oriented conformal coordinates. Indeed in oriented analytic coordinates with coefficients $E,F,G$, solve
$$
   z_y=\frac{F+i\sqrt{EG-F^2}}{E}\ z_x,\qquad z(x,0)=x
$$
near the origin. Extend the coefficient holomorphically near the real origin. For the negative of this coefficient as velocity, solve the scalar characteristic ODE in $y$ with initial value $\xi$ in the $x$ coordinate. Local holomorphic existence follows by Picard iteration on small disks where the velocity and its first derivative are bounded, and the initial-coordinate derivative is one at $y=0$. Inverting the flow in $\xi$ gives $z$. Its real and imaginary parts have positive Jacobian near the origin and the equation gives the conformal form.

In such a chart, $g=e^{2\lambda}(dx^2+dy^2)$, set $P=e^{2\lambda} U^{11}$ and $Q=e^{2\lambda} U^{12}$ with coordinate measures. Testing (2) by the Lie derivative of $g$ divided by two eliminates the derivative of the conformal factor by the trace condition. The equations are
$$
            P_x+Q_y=0,\qquad Q_x-P_y=0
$$
in distributions. Thus $P-iQ$ is a holomorphic density with respect to $dx\,dy$. Indeed convolve on smaller disks. The smooth holomorphic approximations have locally bounded integrals of their absolute values by the measure bound, hence locally bounded values and derivatives by the mean value and Cauchy formulas. Subsequence limits represent the original distribution. Lowering both indices of $U$ and dividing by the area form therefore gives a smooth trace-free tensor locally of the form $\Re(f\,dz^2)$ with $f$ holomorphic, precisely the density just obtained.

For completeness a nonzero such tensor is impossible by winding. Its zeros are isolated by the local representation and unique continuation, hence finite. Choose two oriented stereographic charts $z,\zeta=1/z$ with no zero on the common equator. In each choose a smooth oriented orthonormal coframe for $g$ by the positive matrix square root in that chart, writing the first covector plus $i$ times the second as $\alpha$. Write the tensor as $\Re(h\alpha^2)$. Each zero of $h$ has positive winding in a small positive circle since the local coefficient differs from a holomorphic one by a smooth nonzero factor. Along $|z|=1$, $\alpha_\zeta=a\alpha_z$ with $|a|=1$, and $a$ has degree $-2$ in the increasing $z$ angle. Indeed deform $g$ through positive metrics to the round one and use $d\zeta=-z^{-2}dz$. Since $h_z=h_\zeta a^2$, the sum of the zero counts with multiplicity in the two disks would be $-4$, a contradiction. This proves (2).

## Two equilibrium measures and a mixed equation

Suppose a graph has none of the three defects. Its position projection $X$ is a homeomorphism onto its image by the uniform inverse estimate in the [mixed descent proof](./R940-material-and-spatial-descent-despite-jumps-of-both-principal-stretches.md), which precedes that proof's use of any derivative of $X$. The image is a $C^{1,1}$ surface and the peak lines are tangent by the [spatial graph compactness argument](./R940-a-positive-limiting-error-forces-spatial-oscillation-of-the-stretch-tensor.md). Choose an open neighborhood of $D$ with at most two distinct lines in total at each point, shrinking it invariantly. This choice uses only this graph. All amplitude supports below meet the image only in this neighborhood and away from the mirrors, with the disjoint transported copies used in the [spatial release lemma](./R940-spatial-rank-one-release-for-a-merely-C1-limiting-parametrization.md).

On the compact set of signed unit peak tests write $r=|Av|$, $w=Av/r$, $\sigma=+1$ at $r=u$ and $-1$ at $r=l$. Consider the functions
$$
 \sigma\left(2 w\cdot DW(X)w + Q_X(w,w)
     -2g(v,\nabla^{p}_v V(p,X)+D_z V(p,X)Av)\right).                    \tag{3}
$$
Here $W$ is a smooth spatial displacement, $Q=\sum b_i^2 d\phi_i^2$ a sum of spatial squares as just specified, and $V(p,z)\in T_p M$ a smooth field in the independent variables $p,z$, with covariant differentiation in $p$ at fixed $z$. All spatial tests may be cut off outside a fixed large ball. We claim that there is a finite choice making (3) strictly negative on every test. Impose the finite symmetries by averaging. In the separation argument this means we can use an invariant probability measure, so that the linear tests in its equations are arbitrary and the transported orbit of a squared bump tests each of its copies.

Indeed if strict negativity fails, separation of the convex cone from the open negative cone in continuous functions gives a positive probability measure $\tau$ annihilating the linear terms and nonnegative on all the squares. Define the signed tensor measures, on the image and on the material sphere respectively, by projecting
$$
               T=\int \sigma\,w\otimes w\,d\tau,\qquad
               U=\int \sigma\,v\otimes v\,d\tau .
$$
Here and below the integral notation keeps the base point. Then $T$ is in spatial equilibrium against all ambient derivatives and $U$ satisfies the divergence equation of (2) by taking $V$ independent of $z$.

### The spatial measure vanishes

On the chosen neighborhood off the mirrors, $T$ is positive semidefinite by localization with the squared tests and arbitrary spatial linear phases. Thus away from the mirrors near $D$ there is a single sign for the matrix measure, even if the representing scalar slots have both signs. Outside $D$ one of the two signs of slots is locally absent by compactness. We explain the treatment at $D$ on a mirror since it is important to obtain vanishing on the entire sphere.

At such a point both lines are individually fixed by reflection and distinct. On the image mirror curve one is tangent and the other transverse. In a small neighborhood, whenever both signs occur each is single and they are distinct, by the two-line bound and closedness of the sign relations. Thus off the mirrors there is no negative mass there. In fact a negative line alone, or one accompanied only by a distinct positive line, is excluded by positive semidefiniteness. On each mirror itself, test spatial equilibrium by a cutoff times the normal coordinate to the mirror plane, localized in a shrinking strip. Only the normal column of the measure on the plane survives, and it must vanish. This follows by bounded convergence, since the cutoff derivative times the coordinate is bounded and zero on the plane. At points on this plane near our center, any slots of a given sign lie close to its fixed central line. When both signs occur, each is reflection invariant and the transverse slot has zero mass. With only one sign, positivity or negativity forces every contributing slot to be tangent. At an intersection of mirrors neither transverse component can contribute. Consequently the negative mass, if present locally, is confined to one mirror and tangent to it. At an intersection the two central lines are the two mirror directions so at most one mirror can have the negative tangent. If there is no such negative tangent then $T$ is locally positive semidefinite.

In the remaining case write $T=T_+-T_-$ locally with the positive and negative slot projections, $T_-$ tangent to this plane. All positive directions near the center are uniformly transverse to that plane. Write $n$ for its normal, $y$ for its normal coordinate. The normal component of the equilibrium equation gives $\mathrm{div}(T_+ n)=0$ locally. Thus on each smaller ball
$$
          \mathrm{tr}\, T_+(\{|y|<s\})=O(s).
$$
Indeed project the measure $n^tT_+n$ times a nonnegative spatial cutoff, one on this ball, onto $y$. Its distributional derivative is a finite measure from differentiating the cutoff. Its density is locally bounded, as is seen by taking a primitive of the derivative measure, and $n^tT_+n$ dominates a positive multiple of the trace.

For the tangential projection of $\mathrm{div}\, T_+$, cut a test vector field off to zero on $|y|\le s$ and leave it unchanged on $|y|\ge 2s$. Off the plane the divergence vanishes. Passing to the limit, there is no plane mass of $T_+$ and the cutoff derivative contributes a vector measure of locally bounded mass by the strip estimate. This measure represents the projected divergence up to sign. Its support is contained in $\mathrm{supp}\,T_-$ by equilibrium. But at each point of that support the negative line is present, so every positive direction there, if present, is normal to the plane. By compactness, on a neighborhood of each compact portion of this support the tangential components of positive unit directions are bounded by any prescribed $\epsilon>0$, after shrinking the neighborhood. The total variation of the derivative contribution on that neighborhood is then at most $C\epsilon$ on a fixed smaller ball, with the same strip constant, by testing with fields of sup norm at most one. The limiting measure must vanish. Thus $T_+$ and $T_-$ are separately in equilibrium locally. The argument permits splitting of positive directions near the plane where the negative sign is absent.

It follows that the positive and negative spectral parts of $T$ are separately in equilibrium everywhere. More precisely, take densities against the projected unsigned measure and take matrix positive and negative parts. Locally these give the one nonzero part in the regions with a single matrix sign. In the last mirror argument the slot measures $T_+$ and $T_-$ are mutually singular since $T_+$ gives zero mass to the plane, so they equal those spectral parts. Equilibrium is local by partitions of unity. Each positive semidefinite part now has zero trace integral by testing its equilibrium with the identity position vector cut off on a large ball. This proves $T=0$.

### The mixed equation disallows cancellation on one or two lines

As $\mathrm{tr}\,T$ is the pushforward of $\mathrm{tr}_g U$ under the homeomorphism $X$, (2) gives $U=0$. The term involving $\nabla^p V$ in the equation from (3) therefore vanishes for every test, since it is a continuous coefficient applied to $U$. Using vector fields times arbitrary linear spatial coordinates now gives the measure identity
$$
                         \int \sigma\, Av\otimes v\,d\tau=0
$$
over the material sphere, with the material index raised by $g$. The proof has taken no derivative of $X$.

Disintegrate $\tau$ over its material marginal. At almost every foot the conditional probability satisfies both this last identity and the zero spatial tensor identity. It must have both signs by the trace. There are at most two lines at that foot. Their unit squares are linearly independent if there are two, so on each line the positive and negative masses agree. The unit representatives themselves are also linearly independent. After reversing $v$ when needed to use the same representative $w$ of a given line, the mixed identity says that $u$ times the upper mean of those oriented preimages equals $l$ times the lower mean on each line of positive mass. This is (1), contrary to hypothesis. Separation proves the claim about (3).

## From the separation to actual motions

We supply the implementation detail at a collapsing pair of lines. For this graph let (3) be at most $-4d$ for $d>0$. Normalize changes of squared length by the original squared length. On an incoming surface $Y$ in a small graph neighborhood use the [normal construction](./R940-normal-perturbations-with-short-line-control-and-a-bounded-spatial-Hessian.md) with weights $\sqrt{\alpha}$ on the amplitudes, and $\alpha$ on $W$ in the [short primitive correction](./R940-pointwise-metric-control-from-short-primitives-near-a-C1-compact-set.md), for $0\le\alpha\le1$. Fix the small constant $\rho>0$ for the tube budget first. The Hessian bound of the normal term is independent of the subsequent line accuracy. We need the normalized metric fluctuation left after the correction to be below a chosen fraction of $\rho d$, on the high tests only.

Choose a short-line tolerance small compared with $\rho d$. The bounds on the primitive and its gradient in that proof may depend on this tolerance. On the compact incidence set of peak tests over the amplitude supports, work one spatial foot at a time. If there are two distinct lines there, use the two representatives and their dual pair in their span as in the [oblique primitive proof](./R940-only-collisions-of-peak-directions-matter-in-the-compact-spatial-limit.md). The estimate on the two lines themselves uses the identities of the dual pair and costs no inverse angle in the residual. The gradient bound can depend on this particular angle. If there is just one line, complete it by any perpendicular line. The mollification of the short-line fluctuation is taken at sufficiently small radius relative to $h$ to achieve the same value tolerance before the primitive. On each selected line the remaining diagonal evaluation is bounded by the short average and this mollification error. Now choose an angular tolerance at this foot using the finite gradient bound there. All nearby peak lines are in the union of these cones by closedness. In particular near a foot with just one line there is no need to form a dual pair from two nearby lines with vanishing angle. Use a finite subcover of these spatial neighborhoods and a smooth partition summing to one near the compact incidence set and at most one elsewhere. Injectivity of $X$ is used here. On each support every sufficiently high test of every sufficiently nearby graph is still in the prescribed line cones, by compactness. Missing weight may use the zero correction off the active supports. Derivatives of the partition cost $O(h)$ in the order-$h^2$ coefficient. Average with the mirrors. These choices prove the required fluctuation estimate uniformly for all small $h$ as in the linked constructions.

In addition apply the inverse material change associated to
$$
             \psi(p)=\exp^g_p\big(h^2\rho\alpha V(p,Y(p))\big)
$$
to the spatially modified pose. The uniform differential bound gives a diffeomorphism for small $h$, by the same local and degree argument as in the mixed descent proof. Its first derivative uses precisely the two derivatives of $V$ in (3). On the transported slot the changed squared length is divided by $|d\psi(v)|_g^2$. Thus its signed change divided by $h^2 |dY(v)|^2$ is bounded above on high tests by
$$
                     -2\rho d\alpha+\rho d/8+o(1),
$$
after shrinking the neighborhood, taking the fluctuation tolerance below $\rho d/16$ and using the slack in (3). Other tests change by $O(h^2)$ in squared length. To put this in the additive form of the two-pass lemma, one can take the last tolerance still smaller so the constant loss in that display is at most $\rho d l^2/(32u^2)$, then use $l^2/2<|dY(v)|^2<2u^2$ and $s=h^2\rho d l^2$. The modifications vanish at zero weight, are continuous in spatial $C^2$ and move graphs by $O(h)$ comparing the new point at $\psi(p)$ with the old one at $p$. The second derivatives of the incoming parametrizations need no common bound. The two-pass lemma now contradicts positive infimum if every graph avoids the three alternatives. This proves the stated test.
