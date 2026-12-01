# Matching the complete R453 area form while fixing its six material witnesses

Let $X_\tau$ be R453's complete six-chart physical family, with coefficient digest `6c751f8eb9be239372b9fbcdb15af6c74a0fac2b4f0509f8b5ca5459ded57a8b`, physical identity `56068180b6287e7441fd8de105dd050d167ec7a41bfb9a2abecaff470f28428e`, and complete initial metric `03bc2d7ef056acbce66da6d86b30b187797835bc23e1ea6def54d9b08f6e43b8`. Write $A_\tau$ for its total physical area and $\omega_*$ for the area form of that initial metric. Use the positively dilated family
$
Y_\tau=[1+\tau(\sqrt{A_0/A_1}-1)]X_\tau,\qquad B_\tau=\operatorname{area}(Y_\tau).
$
The integral defining the dilation is the actual continuum integral. The certified endpoint inequalities, true witnesses, and the full normal tube for these images come from [the endpoint calculation](2026-12-01-3f95-r456-physical-endpoint-area-balance.md), [R453](../results/R453-three-step-corrected-complete-normal-tube.md), and [R456](../results/R456-area-obstruction-for-all-registrations-of-the-R453-images.md).

There is a continuous family of spatial $C^2$ material diffeomorphisms $\psi_\tau$ with $\psi_0=\mathrm{id}$ which fixes the six R453 outer-equator material witnesses individually. It may also fix all four distinguished material labels. The closed maps $Z_\tau=Y_\tau\circ\psi_\tau$ have, point by point on the whole material torus,
$
dA_{Z_\tau}=(B_\tau/A_0)\,\omega_* .
$
In particular every measurable material subset has exactly its initial area at **both endpoints**, including each of the six original material charts. All subdomains have the same relative area at each intermediate phase. The initial metric is exactly $g_*$. The images have the same reach lower bound .367 and initial diameter upper bound 3.6685086914405443 as $Y_\tau$. The six fixed witnesses give $\delta_{\rm mat}>.18677816$, which is more than .050913 times the initial diameter. The endpoint images have $\delta_E>0$ by their same distinguished chords. The registration can carry chart interiors across the old seams.

## A periodic construction with the required regularity

Identify the smooth material torus once with the unit flat torus and write its normalized coordinate area as $dx$. Write $f_\tau dx=dA_{Y_\tau}/B_\tau$. On each chart this is the norm of the actual cross product times the coordinate Jacobian, divided by $B_\tau$. It is strictly positive by immersion. The finite patches and seams are spatially $C^2$ with Hölder second derivatives, using any exponent below the least marked exponent $1/6$; the periodic quintic correction is smoother. Thus the positive densities are $C^{1,\alpha}$ and continuous in a smaller Hölder exponent over the compact time interval.

For every $\tau$ take the canonical zero-mean periodic $u_\tau$ solving
$
\det(1+D^2u_\tau)=f_\tau,\qquad 1+D^2u_\tau>0 .
$
The periodic existence and uniqueness theorem and its finite Hölder regularity extension give $u_\tau\in C^{3,\alpha}$. The normalized solution depends continuously on $f_\tau$: its linearization is the uniformly elliptic coefficient $\operatorname{cof}(1+D^2u_\tau)$ contracted with $D^2 v$. Its rows are divergence-free, its kernel on the torus consists of constants, and it maps onto the zero-mean right-hand sides by periodic elliptic solvability. The implicit function theorem and uniqueness patch the local solution maps. The map $T_\tau(x)=x+\nabla u_\tau(x)$ is a local orientation-preserving diffeomorphism of degree one, hence a global $C^{2,\alpha}$ diffeomorphism, with $T_\tau^*dx=f_\tau dx$. The regularity statement used here is Caffarelli and Li, *A Liouville theorem for solutions of the Monge–Ampère equation with periodic data*, Ann. IHP AN 21 (2004), Theorem 0.2 and Remark 0.6, p. 99. [Original paper](https://www.numdam.org/item/AIHPC_2004__21_1_97_0/).

Choose the ten distinct labels $p_i$ above. The paths $z_i(\tau)=T_\tau(p_i)$ on the flat torus are continuous with uniformly positive pairwise separation. There is a continuous family $S_\tau$ of smooth area-preserving diffeomorphisms with $S_0=\mathrm{id}$ and $S_\tau z_i(0)=z_i(\tau)$. For a direct construction, partition time sufficiently finely that on each subinterval each $z_i$ remains within one eighth of the minimum separation from its initial location. Choose disjoint coordinate disks of radius below one third of the separation and the injectivity radius. Shrink the time intervals further if necessary. For each intermediate time, the displacement to $z_i(\tau)$ has a unique small lift. In its disk multiply a linear Hamiltonian generating this constant translation by a smooth radial cutoff equal to one along the whole translation segment. The time-one map of the sum sends every old point exactly to its new point, preserves $dx$, and depends continuously on the displacements. Compose successive subinterval maps. This does not require differentiating the traced label paths.

Set $\psi_\tau=T_\tau^{-1} S_\tau T_0$. Then $\psi_\tau(p_i)=p_i$, $\psi_0=\mathrm{id}$, and $\psi_\tau^*(f_\tau dx)=f_0dx$. Multiplying back by $B_\tau$ gives the asserted pointwise identity. Composition does not change the smooth surface images or their normal tubes. The endpoint material estimate uses only the six fixed labels, so it survives this nonrigid material change. The endpoint chord test for the images survives too.

## Remaining metric conditions

At the endpoints the two positive relative eigenvalues multiply to one. Writing them as $e^\ell,e^{-\ell}$, the spectral error is $e^{|\ell|}-1$. No bound on $\ell$ follows from prescribing the determinant. In particular the former .00484875 upper bound was for the registration before applying $\psi_\tau$; the new labels need their own Gram calculation.

The normalized densities $f_\tau$ are unchanged if $Y_\tau$ is replaced by $\widehat Y_\tau=\sqrt{A_0/A_\tau}X_\tau$. Hence the **same** $\psi_\tau$ makes $dA_{\widehat Y_\tau\circ\psi_\tau}=\omega_*$ everywhere and at every time, with the same endpoint material and chord witnesses. This second choice scales each phase's reach by its own factor. To certify the 10% reach ratio for it one still needs a sufficiently tight all-phase area or direct normal-tube bound.
