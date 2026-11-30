# A projected latitude too long for every positive angular registration

The preserved horizontal image of the first-bridge latitude $x=611/640$ already exceeds its allowed circumference. The input is the actual 31-coefficient horizontal field retained by the first polar shell. A closed polygon through 128 points in positive material order gives the strict directed lower bound
$$
\frac{L_{xy}}{2\pi D(x)}
\ge \frac{80380397967657637082989}{75557863725914323419136}
> \frac{53}{50}.
$$
The numerator bounds the polygon from below after division by the true target circumference. The same run enclosed the polygon ratio above by $40190199374174216249831/37778931862957161709568$. It evaluated the actual horizontal coordinates with outward enclosures of the polar inverse.

Every positive angular registration preserves the length of this planar image. Every choice of spatial height gives a space curve of length at least $L_{xy}$. The requested pointwise upper Gram inequality along the latitude would give a circumference at most $2\pi D(x)\sqrt{1+10^{-6}}$. This proves failure for the entire family with this one horizontal latitude fixed, including independent angular registration and arbitrary height. Physical displacements of the latitude, including the two projected-shoulder controls and the independent Cartesian directions, change the input to the bound. [Angular arclength inequality](R921-circumferential-arclength-and-global-mixed-metric-correction.md) · [Earlier fixed-registration bound](R938-an-outward-height-independent-strain-on-the-retained-first-bridge.md)

The public run completed at 08:58:29 UTC on 30 November 2026. Its 12,641-byte artifact is `15360279319`, SHA-256 `dc4e44146b3610ed292f83b2eabd6473f680ccc57080078ea9387c4f77122e5c`. The work measured this latitude and made zero shell updates. [Public run 46386195179, job 141737022318](https://github.com/Rogerhu12/math-research-public/actions/runs/46386195179/job/141737022318)

The combined dependency installation, original-archive read and interval step occupied 08:58:08–08:58:26 UTC. No per-operator exclusive-time or evaluation-count ledger was recorded for this new circle calculation. These bounds are its own new result, distinct from the earlier fixed-angle rank-one witness.
