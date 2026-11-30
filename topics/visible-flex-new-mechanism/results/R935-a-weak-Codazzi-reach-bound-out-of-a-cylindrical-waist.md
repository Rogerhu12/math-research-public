# Negative curvature reached from a hard cylindrical waist with bounded principal curvatures

Write the target as $ds^2+R(s)^2d\phi^2$ with true increasing meridional arclength $s$, and put $U=R_s$. Choose the unit normal so the initial curvature $N=II(e_\phi,e_\phi)$ is positive. Write $L=II(e_s,e_s)$ and $M=II(e_s,e_\phi)$ in the orthonormal frame. On the initial full circle assume the actual open cylindrical world supplies $M=0$ and $0<r_-\le1/N\le r_+$. All these data are unchanged by a rigid motion. Assume on the short adjacent band that $U\ge0$, $K=-c^2$, and $c(0)=0$, $c>0$ increasing with $c'$ integrable. Assume $\int_0^s U/R=o(c(s))$. The functions below are smooth for $s>0$ in the application. Suppose that for some positive number $B_0>r_+$,
$$
 r_+ + B_0(1+c(S)^2B_0^2)\int_0^S U/R\,ds < B_0 .
$$
Then every $C^2$ isometric immersion with these full data has, on every circle $0<s\le S$, a point with $M=0$ and $|L|\ge c(s)^2r_-$. In particular reach at least $\tau$ requires $\tau c(S)^2r_-\le1$.

## 1. Two characteristics with a continuously differentiable spatial speed

Only continuity of $L,M,N$ is available. Use the weak mass-coordinate argument of [R875, sections 1 and 2](R875-Cauchy-uniqueness-on-a-full-negative-curvature-band-for-a-C2-immersion.md). For clarity its input here is $\rho=RN$, $p=-M$, $Q_0=(p^2+K)/\rho=L/R$. The continuous-frame Maurer–Cartan identity, obtained by $C^1$ frame mollification, gives pointwise Gauss and distributional Codazzi. Consequently
$$
\rho_s+p_\phi=RUQ_0,\qquad p_s+(Q_0)_\phi=-2Up/R.
$$
Initially $N>0$ on the full circle. On any strip where it stays positive put $z=\int_0^\phi\rho(s,v)dv$, $a=1/\rho$, $b=p/\rho$. Integration of the first balance across rectangles gives $z_s=G-p$ with $G_z=RU(b^2-c^2a^2)$. The angular coordinate and its inverse are $C^1$. Testing the second balance in that coordinate and using equality of mixed distribution derivatives of the inverse gives
$$
 a_s+(Ga-b)_z=0,\qquad b_s+(Gb-c^2a)_z=-2Ub/R .
$$
Here $G_z$ is continuous. On compact full strips it is bounded and periodic in the moving mass period. On the angular cover the two speeds $G\pm c$ have global flows on each such strip, and their spatial Jacobians obey $J_s=G_zJ$. For a continuous solution of a scalar balance with one of these speeds, integration between nearby flow curves and then contraction of the interval gives its integral equation on each characteristic. This argument only uses the continuously differentiable spatial speed and the continuous density; an integrable-in-time source is allowed by dominated convergence.

Set $P=R(ca-b)$, $Q=R(ca+b)$. These are time-dependent **linear** combinations of the two continuous conserved fields. On $s>0$ the respective characteristic equations, with speeds $G+c$ and $G-c$, are
$$
 \mathcal D P=c'/N+(U/R)Q(1+P^2),\qquad
 \mathcal D Q=c'/N+(U/R)P(1+Q^2).
$$
Indeed $G_z=-(U/R)PQ$ and $1/N=Ra$. No nonlinear composition of a distributional derivative is used. To see the transport from $s=0$, integrate each characteristic from a positive cutoff and let the cutoff decrease. The $c'$ source is integrable, $N$ has a positive lower bound on an initial compact strip, and $P,Q$ vanish at the initial circle. The contribution of the second term is $o(c(s))$ by the assumed integral bound. The first term divided by $c(s)$ is a positive weighted average of $1/N$ on a characteristic intersecting the initial circle. Its difference from the value at that initial point tends uniformly to zero, by continuity on a full period and uniform continuity of the flow on the initial strip. Thus the limiting lower and upper bounds for both $P/c$ and $Q/c$ are $r_-$ and $r_+$.

## 2. Comparison and a principal direction on each circle

Write $u=P/c$, $v=Q/c$. Dividing by this time-only function gives, on their respective characteristics,
$$
 \mathcal D u=\frac{c'}{2c}(v-u)+(U/R)v(1+c^2u^2),\qquad
 \mathcal D v=\frac{c'}{2c}(u-v)+(U/R)u(1+c^2v^2),
 \qquad \frac1N=\frac{u+v}{2}.
$$
The off-diagonal coefficients have the cooperative sign on the nonnegative rectangle. The constant pair $(r_- -\epsilon,r_- -\epsilon)$ is a subsolution when $0<\epsilon<r_-$. Until a component reaches $B_0$, a supersolution for both is
$$
r_++\epsilon+B_0(1+c(S)^2B_0^2)\int_0^s U/R.
$$
For example, to compare on any positive-cutoff strip, integrate the deficit of either component on its own flow. At equality with the common lower or upper barrier the off-diagonal term points into the allowed interval. Local Lipschitz bounds in the two dependent variables on a bounded rectangle give a Gronwall bound for the maximum positive deficit over both components and one moving period. This proof needs no spatial derivatives of the components. Take the cutoff small using the uniform initial limits. The strict upper budget prevents a first exit through $B_0$. Let $\epsilon$ decrease to zero. Since $N=2/(u+v)\ge1/B_0$, the mass coordinate cannot lose positivity at a first terminal slice. Compactness and continuity extend the argument across the entire specified strip. In particular $N\le1/r_-$.

Integrating the second original conservation law around the full circle gives $\partial_s(R^2\int M\,d\phi)=0$. Its value at the cylinder is zero. The continuous function $M$ therefore vanishes somewhere on each full circle. At such a point the coordinate directions are principal, and Gauss gives $L=-c^2/N$. This proves the claim.

## 3. The first central cell of the long-shoulder input

For the fixed target with identity beginning `65f8d585`, set $t=(z-Z_0)/h$, where $h$ is the stored positive central height difference, $d$ is the terminal central radius minus $R_0$, and $C$ is the stored central coefficient $6/5$. The first positive clock cell gives $t$ as a smooth increasing coordinate. With $f=10t^3-15t^4+6t^5$ this **same tensor** has
$$
R=R_0+df,\qquad ds=\sqrt{h^2+C^2f'^2}\,dt,\qquad
c^2=\frac{d h^2 f''}{(R_0+df)(h^2+C^2f'^2)^2}.
$$
At the initial circle $c$ is comparable to $\sqrt{s}$ and $\int U/R=O(s^3)$. In the physical waist's support angle $\theta$ its radius of curvature is
$$
R_0+e[-(3/2)\cos2\theta-2(\cos3\theta+\sin3\theta)].
$$
Hence $r_\pm=R_0\pm11e/2$ are valid bounds irrespective of the material angular lift or rigid waist pose.

Use $T=1/32$. For $0<t\le T$, $f'\le A_1=30T^2$, $0<f''\le A_2=60T$ and $f'''\ge A_3=60(1-6T)$. A strict sufficient inequality for $(c^2)'>0$ is
$$
 A_3 > (d/R_0)A_1A_2 + 4 C^2 A_1 A_2^2/h^2 .
$$
This follows by differentiating the displayed $c^2$, dividing out its positive factors and bounding the two denominator derivatives. Also $\int U/R=\log(R(S)/R_0)\le d f(T)/R_0$. The companion public verifier uses the real binary constants and first Bernstein cell of the **existing** 96-panel material. It checks the increasing first clock reaches $T$, the derivative inequality, the upper barrier with $B_0=2$, and $ (37/125)c(T)^2r_->1$ by rational arithmetic. Conditional on these explicit checks, the target has no exact $C^2$ realization with the prescribed open waist and the required reach. Here $37/125$ is the universal lower radius from the two inward balls at the original opposite outer flat points. Both these points and the original cylindrical Cauchy data must be retained. The result supplies no numerical positive lower bound for approximate Gram error, and does not apply to a changed waist Cauchy datum or to a different radial metric.

## 4. Actual exact application on 2026-11-30

Public [run 46404751566](https://github.com/Rogerhu12/math-research-public/actions/runs/46404751566), job 141800064716, scientific head `4474b5de5320158de5ab948997a125359a04aae1`, completed successfully at 10:57:38 UTC. All ten explicit checks were true: target identity, positive height and initial radius, original clock start, increasing first clock, inclusion of $t=1/32$, the hard-point diameter lower bound, positive radial change, increasing $c$, the strict upper comparison budget, and the strict curvature contradiction. The rounded and unrounded radius-subtraction conventions coincide for these stored constants, so their deduplicated exact check has one row.

The strictly positive excess in $ (37/125)c(1/32)^2r_- -1$ was
$$
\frac{2468241157059642915399075021185849845057892514353052833609978718142337515007788507087435896988781098058081}{8211225718024724615347572874776649641081787577754072480985887538128279412827470632790769306743128033050271}.
$$
Thus the conditional application in section 3 is now an actual exclusion of exact realizations in the stated original open-waist class. The H2 broad fields, its retained rings and chains all vanish with their two-jets at that open waist; H3 and the prepared H4 allow only its common rigid translation. No claim is made about all embeddings of this metric with changed waist data, or a quantified $10^{-6}$ approximate error gap.

The new exclusive scientific duration was **6,315,200 ns**. Output SHA-256: `353f453b1c45479c00d7d4675847ba13997a93d71a0712e0a6c72a3c2b4e6de0`. Official artifact **15371068511**, **1035 bytes**, SHA-256 `66d4c70f5dd6befb539ea85b3b69df08f264a433505395a49ad8569e5c6ad32c`. The complete fractions and flags remain in that native output; the repository retains the executable exact kernel and this conclusion.
