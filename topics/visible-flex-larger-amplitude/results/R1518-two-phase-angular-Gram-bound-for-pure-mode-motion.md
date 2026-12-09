# R1518 — Two actual phase values of the angular Gram row bound the entire pure-mode motion

**Exact quantitative obstruction to the specified physical phase orbit.** This is not an obstruction to a different nonlinear immersion or to an arbitrary fixed-metric path connecting two polarized endpoints.

## 1. The physical input and the only accuracy hypothesis needed

On a complete material polar disk, write

$$
S(r,q)=r e_r(q)+f(r)e_z,\qquad
Y(r,q)=-kB(r)\cos(kq)e_r(q)+B(r)\sin(kq)e_\theta(q)+u(r)\cos(kq)e_z,
\quad k\geq2.
$$

Let $\beta$ be real and let the physical motion be

$$
F_h(r,q)=Q\,R_{-h}(S+\beta Y)(r,q+h)+o,
$$

where $Q,o$ are a fixed rigid placement and $R_h$ is rotation about the reference vertical axis. Reversing the sign of $h$ gives the same argument. Suppose the prescribed interval contains $0$ and $\pi/(2k)$. Let $D_0$ be the diameter of the entire actual initial image, including its closed extension when present.

Assume one fixed positive material metric $g$ bounds the angular diagonal at these two times:

$$
(1-\epsilon)g_{qq}(r,q)\leq
|\partial_qF_h(r,q)|^2\leq
(1+\epsilon)g_{qq}(r,q),\qquad 0\leq\epsilon<1.
$$

A relative quadratic-form bound implies this hypothesis. A tolerance stated directly on this same angular diagonal also suffices, regardless of the off-diagonal entry. We do not replace an uncontrolled skew-coordinate convention by an operator norm.

Set $e=2\epsilon/(1-\epsilon)$. No Jacobi differential equation, monotonicity of $f$, sign of curvature, positive support, or estimate for meridian length is needed for the following angular argument.

## 2. The angular derivative has one exact factor

Differentiate the ordinary world vectors $e_r'=e_\theta$ and $e_\theta'=-e_r$. The two angular-tangent terms cancel, leaving

$$
Y_q(r,q)=\sin(kq)\big((k^2-1)B(r)e_r(q)-ku(r)e_z\big).
$$

This vector is perpendicular to $S_q=r e_\theta$. Hence at the same material label $q=0$, the angular Gram entries at the two specified phases are exactly

$$
G_{\rm lo}=r^2,\qquad
G_{\rm hi}=r^2+\beta^2\big((k^2-1)^2B^2+k^2u^2\big).
$$

They are physical derivatives of the displayed motion. No discrete differentiation, averaging, or change of material labels enters this comparison. A single fixed $g_{qq}$ implies
$G_{\rm hi}/G_{\rm lo}\leq(1+\epsilon)/(1-\epsilon)=1+e$, so at every $r>0$,

$$
\boxed{\beta^2\big((k^2-1)^2B(r)^2+k^2u(r)^2\big)\leq e r^2.}
$$

The limiting pole statement follows by continuity. In particular, an exact common metric for this phase orbit forces the entire physical mode to vanish when $\beta\ne0$. This fact is restricted to this pure-mode orbit; a true nonlinear response need not have these formulas.

## 3. Convert that same pointwise estimate into the full material quotient

At a fixed $r$, every phase has

$$
|\beta Y|^2
\leq \beta^2(k^2B^2+u^2)
\leq \frac{k^2}{(k^2-1)^2}
\beta^2\big((k^2-1)^2B^2+k^2u^2\big).
$$

The reference surface $S$ is unchanged by the compensated phase action. Thus, for every $h$ and every point on this disk,

$$
|F_h-F_0|
\leq \frac{2k}{k^2-1}\sqrt e\,r.
$$

The actual initial diameter satisfies $D_0\geq2r$ at every material radius. For odd $k$, the horizontal perturbations of the two antipodal labels are equal as world vectors, so their horizontal separation is exactly $2r$. For even $k$, choose $q=0$ or $\pi/k$ so that the horizontal perturbation points outwards. The antipodal pair then has horizontal separation $2(r+k|\beta B|)\geq2r$. Rigid placement preserves these chord bounds.

If the complement is fixed, or if the only moving pieces are disks of this stated type with fixed individual placements, the same estimate applies to every material point of the entire closed body. The identity Euclidean registration is allowed in the material quotient. Therefore

$$
\boxed{\frac{\delta_{\rm mat}}{D_0}
\leq\frac{k}{k^2-1}\sqrt{\frac{2\epsilon}{1-\epsilon}}.}
$$

For different mode numbers on different disks take the largest factor; among integers $k\geq2$ it occurs at $k=2$. At $\epsilon=10^{-6}$,

$$
\frac{\delta_{\rm mat}}{D_0}
\leq\frac23\sqrt{\frac{2\cdot10^{-6}}{1-10^{-6}}}
<.000943.
$$

This bound is far below the required $.2D_0$. It uses only the two true angular Gram values. It does not assume $B,u$ vanish at either radial endpoint; any additional endpoint and collar requirements only restrict the class further.

## 4. The earlier radial-row proof remains intact

The complete earlier 3,146-byte proof, Git blob 752e232215c06560b75b24c613eda3d71307ffa5, is preserved without modification in notes/R1518-phase-radial-Gram-original.txt. Its independent radial calculation assumes $kB'=f'u'$ and gives

$$
\beta^2\big((k^2-1-e)B'^2+u'^2\big)\leq e(1+f'^2).
$$

When $B=u=0$ at the center and outer circle, integration gives

$$
\delta_{\rm mat}\leq
k\sqrt{\frac{e}{k^2-1-e}}\,L_{\rm ref},
\qquad
L_{\rm ref}=\int_0^R\sqrt{1+f'^2}\,dr.
$$

For monotone $f$, the actual initial circle and pole pay
$2R\leq D_0$ and $R^2+|f(R)-f(0)|^2\leq D_0^2$. Consequently
$L_{\rm ref}/D_0\leq(1+\sqrt3)/2$ and the original $k=2$ ppm estimate is below $.002231D_0$. These extra assumptions belong to that radial argument. The angular proof above removes them and gives the stronger bound.

R1517 instead uses signs of the actual second forms of two exact polarized endpoints. It does not control an arbitrary approximately isometric family. The present theorem is a metric-row estimate for this particular physical orbit and requires no endpoint signed-curvature compatibility.

## 5. What remains outside this result

An exact compact nonlinear disk, such as the small branch used by R1511, can contain higher-order spatial responses and is not constrained merely by having this first-order Jacobi mode. A time-dependent material clock changes the displayed physical motion and requires a fresh argument. A different common-metric path between the same two endpoints can leave the orbit and can have a larger intermediate displacement. Moving pieces not covered by the hypothesis require their own bounds.

No numerical budget was run or rerun for this proof. The full original radial argument and its scope are retained. The complete README goal remains open; actual nonlinear closed-surface constructions continue separately.
