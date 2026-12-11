# Plane-support coordinates for the ellipse crown and an audit of the restored physical height

**Status.** The two original full-shoulder words completed and both fail the intrinsic metric and curvature tests. Their source placed the upper mouth $.90$ below its specified height. The source outputs and their score are retained below. A constant translation restores the entire upper chart without changing its local true metric or curvature; its support, bounding radius and relation to the lower hemisphere require evaluation on the restored geometry.

Use the waist ellipse from R1979, semiaxes $a=2.5$, $b=1.35$, and normal-angle coordinate $\theta$. Let $n=(\cos\theta,\sin\theta,0)$, $t=(-\sin\theta,\cos\theta,0)$, and $e_z$ vertical. The initial hard cylinder has
$$
h_0(\theta)=\sqrt{a^2\cos^2\theta+b^2\sin^2\theta},\qquad
X=h_0n+h_0't+z e_z .
$$
The corresponding true circumferential speed is $h_0+h_0''$. A general crown with strictly convex horizontal projections of its latitudes can be parametrized by
$$
F(s,\theta)=h n+h_\theta t+z e_z,\quad
F_s=h_s n+h_{s\theta}t+z_s e_z,\quad
F_\theta=(h+h_{\theta\theta})t+z_\theta e_z .
$$
The projected curves are allowed to change shape, and $z$ is an independent field, so the spatial latitudes need not be planar. The intended hard outer collar is the actual cylinder above $z=.12$; the inner collar is a horizontal round annulus around radius $.24$. The zero shape changes its meridian tangent from vertical to horizontal over arclength $1.03$ after a $.90$ vertical continuation; the rate uses two $.05$ endpoint transitions. On the planar part a smooth interpolation sends the remaining signed support to a circle. Both shape fields have splined radial coefficients vanishing to second order on the open hard collars and periodic angular harmonics. The mirror word uses cosine directions, the free word releases the sine phases. Both retain half-turn symmetry.

Let $v=|F_\theta|$, $r=\int v\,d\theta/(2\pi)$ and $Q=r^{-1}\int_0^\theta v\,d\theta$. Differentiating this arc register uses $v_s=F_\theta\cdot F_{s\theta}/v$. The true mixed velocity after registration is $m=F_s\cdot F_\theta/v-r Q_s$. Write $A=|F_s|^2-(F_s\cdot F_\theta/v)^2$, $M=\langle m\rangle_Q$ and $B=\langle A+(m-M)^2\rangle_Q$. Then $g_{QQ}=r^2$ exactly and the other two normalized errors are $(A+(m-M)^2)/B-1$ and $(m-M)/\sqrt B$. In the ideal rotational metric, the distance from a point of latitude $s$ to the pole is at most $.24+\int_s^{s_{\rm in}}\sqrt B\,ds$ by following the meridian with $Q'=-M/r$. Thus every half-turn physical horizontal radius must be at most this quantity. The program included its excess as a shape-fitting penalty; it is a necessary test under exact angular invariance, rather than a claim about the intrinsic distance of the returned noninvariant metric.

Both budgets used the actual Cartesian position, full two-jet, curvatures and an independent inverse arc register on a refined grid. The last differentiated-position errors are listed in meridian, mixed and angular order. The allowed maximum iterations were $75+75$ and $85+85$; each stage ran to its recorded optimizer termination.

| Word | Iterations taken | Refined three metric errors | Largest refined absolute curvature | Worst radius minus target distance to pole |
|---|---:|---|---:|---:|
| mirror | 57 + 53 | 1.42355, .87116, .04562 | 24.98603 | .48405 |
| free | 22 + 1 | 1.71085, .97030, .05569 | 5.31891 | .54770 |

The upper-chart height in the literal producer was $z=.12+\mathrm{up}(s-.90)$, where $\mathrm{up}(x)=x$ at $x\le0$. Thus its first rim is at $-.78$ and the corrected height is $z+.90$. All functions of $F_s,F_\theta,F_{ss},F_{s\theta},F_{\theta\theta}$ and the angular re-registration are exactly preserved by this translation. In particular both curvature failures and all three local metric failures also apply to the intended corrected placements of the same controls. The original support, radius and height terms in the fitting objective used the displaced geometry. Their numbers cannot be credited to the intended whole shell, and the minimizers remain those of the recorded objective. The corrected input reuses the exact returned coefficient arrays.

Run 48784240651 completed mirror job 149980321657 and free job 149980322170. At its recorded head, `.github/workflows/larger-6b811939-long-ellipse-complete-shoulder.yml` contains the entire `ELLIPSE_GENUINE` source, the version pins and the two parameter words.

| Word | Output | Bytes | SHA-256 |
|---|---|---:|---|
| mirror | ellipse-shoulder.json | 2923 | 25d6530340cc35f305aa65636581d605c51f137e7ee81a303f673a7046dec9e8 |
| mirror | ellipse-shoulder.npz | 1374 | d4fcd5ef304553d9ff244b0fbea535865d18ab52d35d7827f0333dff48b31494 |
| free | ellipse-shoulder.json | 2925 | 3120901cf8edee4c0410cbbbfddedbe602623ca42486124c8ec6ebe13e055493 |
| free | ellipse-shoulder.npz | 2676 | ecc78c3aebfb1950e834907b520c904efc480f1b2ef29b9e3980605934044d84 |
