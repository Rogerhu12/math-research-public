# Intrinsic curvature and five direction reconstructions on the two archived inverse-radius fits

**Status.** Both original inverse-radius controls have been inspected without refitting. Their sampled intrinsic curvature alone gives a much smaller upper reach bound than the fixed rigid marks allow, independently of the choice of a subsequent isometric realization. These are floating-point witnesses on the two actual stored metrics. The numerical certification gap includes directed rounding of the witnesses.

The [initial sphere calculation](R1927-ordered-rolling-balls-in-the-inverse-radius-of-the-long-crossing-sphere.md) fixed the actual long-crossing four-turn belt and two yawed saddle ports, then allowed deformations of the initial shoulder. A large principal curvature on a particular embedding does not by itself bound another embedding carrying the same metric. Intrinsic curvature gives such a bound. For an isometric $C^2$ embedding of a closed surface with reach $r$, both principal curvatures have magnitude at most $1/r$. The two tangent rolling balls or the second-order limit of the ordered chord inequality give this estimate. Since the intrinsic Gaussian curvature $K=\kappa_1\kappa_2$ is invariant under isometry, any point of nonzero $K$ imposes $r\le |K|^{-1/2}$ on every such realization. For completeness choose an oriented orthonormal frame by Gram--Schmidt on one material coordinate patch. Its connection one-form depends only on the metric and its first derivatives. Smooth approximations to a $C^2$ immersion converge in $C^2$ on a smaller patch, so their connection forms converge uniformly to this intrinsic one-form. In the smooth Gauss equation its distributional exterior derivative, up to the fixed orientation sign, equals $K$ times the area form. The products of the two principal curvatures and the area forms of the approximations converge uniformly. Two $C^2$ isometric embeddings therefore have identical continuous products at every point.

For each stored control the original independently refined material grid and its full hard angle transitions were reconstructed. The two archived control arrays were required to match the original byte counts and SHA-256. The two word-specific original spline spaces were used. Each sampled inverse radius and its two spatial derivatives came from the immutable controls. The intrinsic curvature was evaluated from the two signed principal curvatures of that actual position. Both witnesses occur on smooth material neighborhoods away from radial spline breaks, hard rims and turn cutoffs.

| Original word | Material $u,q$ of witness | Principal curvatures | Product | Upper reach from that point |
|---|---|---|---:|---:|
| coarse | $.003, .6108652381980153$ | $.67099619328$, $2418.45298844$ | $1622.77275$ | $.024824$ |
| fine | $.003, 5.432337296832351$ | $.67097417320$, $3277.17259909$ | $2198.89818$ | $.021326$ |

The two fixed polar marks are separated by $2(4.795)=9.59$, so an admissible initial sphere retaining these marks would require $r\ge .959$. The computed discrepancies persist as obstacles to changing the embedding while retaining each of these two numerical metrics and the original hard marks.

## All three entries for the original prescribed directions

The five world direction maps are the normalized actual long-crossing positions at $t=0,1/4,1/2,3/4,1$. The target matrix in each word here is the entire Gram matrix $M(u,q)$ of the corresponding optimized initial physical position, including its angular dependence. For $S=(dw)^Tdw$ take the larger generalized eigenvalue $\lambda$ of $(S,M)$. On simple roots the only positive candidate radius is $\lambda^{-1/2}$. With $v^TMv=1$, the derivative is $\lambda_i=v^T(S_i-\lambda M_i)v$. Both derivatives of $M$ and $S$ were evaluated from actual position jets. Reconstruction of the actual candidate Gram gives
$$
 G_{\rm ray}=S/\lambda+(d\lambda\otimes d\lambda)/(4\lambda^3).
$$
At all 7728 coarse-word nodes and 9384 fine-word nodes the relative spectral gap was above the $10^{-7}$ reporting threshold in all five phases. At $t=0$ the recovered $\lambda$ equals the stored squared inverse radius to $7.22\cdot10^{-16}$ and $4.45\cdot10^{-16}$, respectively. The initial reconstructed first whitened metric entry differs from 1 by less than $1.45\cdot10^{-9}$ in the coarse word and $1.12\cdot10^{-9}$ in the fine word. Independently whitening the actual initial Gram gives errors below $4.45\cdot10^{-14}$.

| $t$ | Coarse maximum first whitened error | Fine maximum first whitened error |
|---:|---:|---:|
| .25 | $1.0573\cdot10^9$ | $1.2618\cdot10^9$ |
| .50 | $4.2454\cdot10^9$ | $4.1588\cdot10^9$ |
| .75 | $6.8405\cdot10^9$ | $6.8405\cdot10^9$ |
| 1 | $1.3145\cdot10^{10}$ | $1.2668\cdot10^{10}$ |

The sampled terminal mixed and transverse errors were also large, above $6.15\cdot10^8$ and $4.85\cdot10^7$ in each word. The prescribed direction maps therefore fail the complete radius-only reconstruction on these particular metrics. Freely changing the spherical directions or the initial metric changes this test. The two curvature and five-phase tables were produced in run 48765711837. Its [restoration ledger](../notes/r1939-intrinsic-ray-restoration.json) records the original control SHA-256 checks and both complete outputs.
