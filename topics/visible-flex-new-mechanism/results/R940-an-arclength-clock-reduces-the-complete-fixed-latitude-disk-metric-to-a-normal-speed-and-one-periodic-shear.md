# The complete metric in the arclength angle of a disk foliation

On a regular annulus let the physical Gram be $a\,dv^2+2b\,dv\,d\theta+c\,d\theta^2$. The material level sets $v=\mathrm{const}$ are held fixed. Set
$$
q=a-b^2/c,\quad w=-b/c,\quad C(v)=(2\pi)^{-1}\int\sqrt c\,d\theta,\quad
\alpha=\sqrt c/C,\quad \eta(v,\theta)=\int_0^\theta\alpha(v,t)\,dt.
$$
The clock $s=\eta+\beta(v)$ has derivative $\alpha>0$ and degree one. Among angular coordinates giving the measured constant circumference density $C$ it is the full orientation-preserving freedom. Direct substitution gives the complete physical tensor
$$
q\,dv^2+C^2(ds-k\,dv)^2,\qquad
k=\eta_v+\alpha w+\beta'(v).
$$
All scalars on the right are evaluated at the inverse angle. The arbitrary phase shifts its argument and adjusts the single number $\beta'(v)$ at that level.

There is an exactly diagonal warped metric with the prescribed physical circles if and only if $q$ is constant on every circle and $\partial_v\alpha+\partial_\theta(\alpha w)=0$. Indeed the latter is exactly $\partial_\theta k=0$, so one quadrature cancels $k$ on the entire connected annulus. These statements fix only an orientation and one boundary phase. An independently fixed phase at the other end imposes the integrated phase return modulo $2\pi$. For a disk one must extend the angular clock regularly at the pole. An exact isotropic chart in a pole neighborhood with constant phase provides such an extension. For arbitrary data the new clock can instead be blended with the identity on a smaller disk, where the full Gram must be measured again.

Even if one allows completely arbitrary positive angular coordinates and a free diagonal comparison metric at a *single* level, the minimum possible absolute log-spectrum peak there is $\tfrac12\log(\max q/\min q)$. The two Loewner inequalities imply that $q$ is squeezed between the same multiples of $A^2$ by taking the Schur complement, or equivalently the reciprocal of the radial inverse entry. To attain this price on that level, choose the angular arclength coordinate, prescribe its radial derivative to cancel the mixed term, and select $A^2=\sqrt{\max q\min q}$. A smooth orientation-preserving annular extension of these value and derivative data exists locally by positivity of the angular derivative. This single-level price does not impose compatibility between different levels.

There is also an exact finite-error elimination when $C$ is fixed to the measured circumference and only the arclength phase is varied. Write $k_0=\eta_v+\alpha w$. Let $l=e^{-\tau}<1<h=e^\tau$. Then $l\,\mathrm{diag}(A^2,C^2)\preceq G\preceq h\,\mathrm{diag}(A^2,C^2)$ on this whole latitude if and only if $a_*=A^2>0$ and $d=\beta'$ satisfy, for every angle,
$$
l a_*+\frac{l C^2}{1-l}(k_0+d)^2\le q,
\qquad
q+\frac{h C^2}{h-1}(k_0+d)^2\le h a_*.
$$
These inequalities are jointly convex in $(a_*,d)$. For a trial $a_*$ each produces a closed interval for $d$ centered at $-k_0$. The maximum lower endpoint must not exceed the minimum upper endpoint. They give exact angle constraints without estimating or differentiating an eigenvector. A uniform strict solution on a compact radial interval can be smoothly selected: average finitely many local constant feasible pairs with a partition of unity and use convexity. Integrating the chosen $d$ determines the phase. Any required phase return, pole regularity, comparison curvature and prescribed end jets remain additional conditions.

The fourth actual cap is being measured under genuine circle diffeomorphisms and released radial targets. Its earlier four world steps and the separate complete polar-frame calculation are recorded in the [actual returns](R940-a-single-parallel-world-direction-tests-the-complete-corrected-disk-even-across-vertical-tangencies.md).

## Actual fourth-cap transport

The measured velocity $-b/c$ generated trial circle flows, with signed multipliers $-0.35,0,0.35,0.7,1,1.25$, a positive identity blend at the pole, and the true boundary fixed. The radial length profile was also allowed to vary by a positive smooth factor. For each of the 33 candidates the circumferential profile was solved against its measured tensor with fixed endpoint jets and full-span curvature rows. The best working price, 0.14149864 in maximum absolute log spectrum, selected the identity angular flow and the original radial length profile. Automatically integrating the measured orthogonal drift therefore supplied no better candidate under this family. At the independently inverted material stations the *same* frozen radial metric gave 0.14547706. A separate fit on that finer set gave 0.14345138. Only the former is a held price for the selected comparison metric. The physical world is exactly the preceding fourth world under this selected identity clock. Run 48399548609, job 148645142649, artifact 16330763667, 1,509,616 bytes, SHA-256 cf4acbb065ce82699b5f776c71e63df7814990ca2740c8bd92e3c1731b547086. The pre-transport source Gram is preserved, and the finite frozen metric and the refit both appear separately in the artifact. [Source](../scripts/r940_follow_the_true_angular_orthogonal_flow_on_the_fourth_world_cap_and_price_a_jointly_released_radial_length_and_circumference.py)
