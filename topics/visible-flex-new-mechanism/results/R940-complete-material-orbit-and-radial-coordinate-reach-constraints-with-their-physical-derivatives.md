# R940 — Complete material-orbit and radial-coordinate reach constraints with physical derivatives

**Status: proved mathematical implications and derivative formulas.** The stated finite computation is numerical evidence. In particular, it fails on the previously proposed positive-exit disk; that disk is not an admissible input for another shoulder solve.

## 1. Hypotheses and the global circle action

Let $F:M\to\mathbb R^3$ be a $C^2$ embedding of a compact connected closed surface. Write $I=F^*e$. Suppose
$$
(1-\varepsilon)g\le I\le(1+\varepsilon)g,\qquad 0\le\varepsilon<1,
\qquad \operatorname{reach}F(M)\ge r>0.
$$
For the first assertion, assume that a circle action $\Psi_\theta$ is an isometry of the metric $g$ on the **entire closed surface**. A rotational metric on one open annulus alone is not this hypothesis.

For any two fixed material points $p,q$, define
$$
d(\theta)=|F(\Psi_\theta p)-F(\Psi_\theta q)|,\quad
d_-=\min_\theta d(\theta),\quad d_+=\max_\theta d(\theta),\quad
\rho=\sqrt{\frac{1-\varepsilon}{1+\varepsilon}}.
$$
Then
$$
\boxed{\quad
d_-\ \ge\ 2r\sin\!\left(\frac{\min\{\rho d_+,\pi r\}}{2r}\right).
\quad} \tag{1}
$$

**Proof.** Let $D=d_g(p,q)$. The circle action preserves $D$. Every chord is bounded above by its induced intrinsic distance and hence by $\sqrt{1+\varepsilon}\,D$. At a minimizing phase, the induced intrinsic distance is at least $\sqrt{1-\varepsilon}\,D\ge\rho d_+$.

If $d_-<2r$, the metric characterization of reach in Boissonnat–Lieutier–Wintraecken, Theorem 1 and Lemma 3, bounds that same intrinsic distance above by $2r\arcsin(d_-/(2r))$. Consequently $\rho d_+<\pi r$ and monotonicity of sine on $[0,\pi/2]$ gives (1). If $d_-\ge2r$, the right side of (1) is at most $2r$, so the inequality is immediate. $\square$

The circle action is available in the present construction **before adding static marks**, if both disks and the complete joining annulus induce one globally angle-independent metric. A task time interval of length $\pi/4$ by itself does not justify extending an arbitrary family to a circle action. Likewise, an arbitrary nonradial complementary cap can change intrinsic shortest paths and cannot silently be included in this assertion.

The intended use is to find a complete unmarked base with strict geometric slack and then to pay for the static marker perturbation separately. Formula (1) is not being asserted for an unexamined marked metric.

## 2. The exact four-point differential

Put
$$
f(d)=2r\sin\!\left(\frac{\min\{\rho d,\pi r\}}{2r}\right),\qquad
v=(f(d_+)-d_-)_+.
$$
On a branch where the maximizing and minimizing phases are fixed and the active chords are nonzero, the row energy is $J=\lambda v^2/2$. Write the close and far difference vectors as $z_-$ and $z_+$.

The position loads at the first and second endpoints of the close chord are
$$
-\lambda v\,\frac{z_-}{|z_-|},
\qquad
+\lambda v\,\frac{z_-}{|z_-|}.
$$
The loads at the two far endpoints are
$$
+\lambda v f'(d_+)\,\frac{z_+}{|z_+|},
\qquad
-\lambda v f'(d_+)\,\frac{z_+}{|z_+|},
$$
where
$$
f'(d)=
\begin{cases}
\rho\cos(\rho d/(2r)),&\rho d<\pi r,\\
0,&\rho d\ge\pi r.
\end{cases}
$$
Coinciding endpoints receive the sum of their loads.

These formulas follow directly by differentiating the two chord lengths and the squared positive part. Selecting the most violated relative phase for each fixed pair of radial rings adds a maximum of these row energies. At a differentiable point its active row has precisely the derivative above; at a tie one must distinguish the selected branch from a two-sided difference that switches active rows. The number of radial-ring rows is fixed, so no derivative is lost through a changing nearest-neighbor normalization.

This derivative uses actual Cartesian points only. It does not depend on an independently assigned second fundamental form or on an assumed common meridian length.

## 3. A complementary radial-coordinate constraint

Suppose that $\sigma:M\to\mathbb R$ is globally 1-Lipschitz for $g$. Then the same reach argument gives
$$
|F(p)-F(q)|\ge
2r\sin\!\left(
\frac{\min\{\sqrt{1-\varepsilon}\,|\sigma(p)-\sigma(q)|,\pi r\}}{2r}
\right). \tag{2}
$$
Indeed, $d_I(p,q)\ge\sqrt{1-\varepsilon}\,d_g(p,q)\ge
\sqrt{1-\varepsilon}\,|\sigma(p)-\sigma(q)|$, and the previous short-chord argument applies.

For
$$
g=E(s_0)\,ds_0^2+2F(s_0)\,ds_0\,d\theta+G(s_0)\,d\theta^2,
$$
with $G>0$ and $A=E-F^2/G>0$, the coordinate
$$
\sigma(s_0)=\int_0^{s_0}\sqrt{A(t)}\,dt
$$
has the required local bound, because
$$
g=d\sigma^2+G\left(d\theta+\frac FG\,ds_0\right)^2.
$$
For the complete polar construction it extends continuously through both poles and is globally 1-Lipschitz. On the donor, its offset is the donor arclength minus the rim arclength. On the lower flat disk it is the total shoulder length plus the disk radius minus the disk radial coordinate. These offsets, including the dependence of the lower-disk labels on total shoulder length, must be included in a derivative.

## 4. Differential of the proposed angular-mean radial coordinate

For an actual trial field $Y$, let
$$
E=\langle |Y_{s_0}|^2\rangle_\theta,\quad
F=\langle Y_{s_0}\cdot Y_\theta\rangle_\theta,\quad
G=\langle |Y_\theta|^2\rangle_\theta,\quad
\nu=\sqrt{E-F^2/G},\quad\beta=F/G.
$$
This is a **proposed** radial metric until the entire actual Gram loses its angular dependence.

A direct differentiation gives
$$
\delta\nu=
\frac1{\nu}\left\langle
(Y_{s_0}-\beta Y_\theta)\cdot
(\delta Y_{s_0}-\beta\delta Y_\theta)
\right\rangle_\theta. \tag{3}
$$
Thus, with $n$ equally weighted angular samples and a scalar load $a$ on $\nu$, the physical loads are
$$
L_{s_0}=\frac{a}{n\nu}(Y_{s_0}-\beta Y_\theta),
\qquad L_\theta=-\beta L_{s_0}. \tag{4}
$$

For a fixed discrete prefix-integration matrix $C$, the sampled radial coordinate is $\sigma=C\nu$. Its transpose is $C^T$, including all loads from lower-disk offsets that depend on $\sigma_{\rm end}$. Equations (3)–(4) and this transpose prove the discrete chain rule used by the radial-distance module. A chosen quadrature defines the discrete objective; it is not by itself a directed enclosure of the continuous integral.

The radial screen and the orbit screen serve different purposes. The former uses a chosen global radial coordinate; the latter compares material orbits and needs a global metric circle action. Neither finite screen alone proves reach.

## 5. The actual positive-exit disk is rejected

The original source disk has $C=.25$, $d=.13$, $c(0)=2$, and outer $P=2.23$. Its saved full physical field was read from the original artifact; no ODE integration or shoulder optimization was repeated.

On grids of $65\times64$ and $129\times128$ donor labels, with nine additional rings of the actual lower disk, the screen evaluated 177,600 and 1,227,648 relative-phase orbits. Both returned the same maximum violation at $r=.43$:
$$
0.2449867056370738.
$$
The active two points are on the donor rim. Their smallest sampled chord is
$0.6150132943629262$; a larger phase chord is $2.8962702622039913$. Formula (1) requires the former to be at least $0.86$.

This particular floating computation is not the complete rigorous exclusion for all allowed radii. The separate result
[R940: two hard rim labels](R940-two-hard-rim-labels-alone-prevent-the-positive-exit-disk-from-moving-through-a-quarter-associate-phase-on-any-thick-closed-surface.md)
uses directed values, the specified quarter phase, and a diameter-scaled-radius bootstrap. Its conclusion applies without assuming a globally radial completion. Both results refer to the same rejected donor, which is not to be used for another shoulder solve.

The active-branch implementation was also compared with centered differences on a stated interior perturbation. At step $10^{-6}$, absolute differences were about $1.97\,10^{-9}$ and $2.40\,10^{-9}$, with relative differences approximately $2.74\,10^{-5}$ and $6.08\,10^{-5}$. The larger-step differences vary with the active branch. This is recorded as an incomplete numerical differential check, not as machine-precision agreement. A subsequent actual new field should distinguish active-set changes and use smaller steps before relying on this operator in a nonlinear solve.

## 6. Sources and reproduction

The metric-distortion theorem used above is from Jean-Daniel Boissonnat, André Lieutier, and Mathijs Wintraecken, *The reach, metric distortion, geodesic convexity and the variation of tangent spaces*, Journal of Applied and Computational Topology **3**, 29–58 (2019), Theorem 1 and Lemma 3, p. 32. [Publisher](https://doi.org/10.1007/s41468-019-00029-8); [author-hosted paper](https://research-explorer.ista.ac.at/download/6671/6741/2019_JournAppliedComputTopol_Boissonnat.pdf).

- Orbit implementation: `scripts/r940_check_and_differentiate_the_full_material_orbit_chord_constraint_on_the_new_positive_exit_disk.py`, source commit/blob `27826d0249a852a87c26bbf2712ff512519e3cbd` / `27b325f19e02a084f4b12bdafaa507c211b312dc`.
- Radial-coordinate implementation: `scripts/r940_differentiate_the_complete_radial_metric_distance_screen_against_actual_cartesian_two_jets.py`, commit/blob `3a9bfc5279549c19489cd01fc26fac7312a11e1b` / `59180fc12aa41ec278ac36343180aa935ea01b91`. Its new-field numerical directional check is still pending.
- Unique orbit trigger: `69301d83ed0333b701611ea527c3d26f0cf6206d`.
- Original run/job: **47747238116 / 146391736119**, first attempt, success; scientific time **8.651659342 seconds**.
- Artifact **16028666325**, 2,065 bytes; SHA-256 `bc21b90076ba051d9a4d251a67e8bbb8daaa96bfc795c71088bd40137cfca1d8`.
- Source SHA-256 `b024b57b38bae83ac171d11074faf4050ec16330d3239b08224f24408b67846c`.
- Original retained physical-disk file SHA-256 `45bb1a0fef1821016be1f7cccaa328bda20384b35ee670c3af7eb55c80c07e82`.
- Machine record: `computations/20261207-positive-exit-disk-complete-material-orbit-chord-screen-summary.json`.

All regenerable arrays remain outside the repository. The theorem is a necessary condition and a reusable derivative calculation; it does not meet the topic's construction completion standard.
