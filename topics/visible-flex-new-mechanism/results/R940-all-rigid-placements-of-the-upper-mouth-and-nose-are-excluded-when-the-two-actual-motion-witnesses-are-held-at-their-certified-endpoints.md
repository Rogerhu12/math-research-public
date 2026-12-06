# Rigid terminal placements that retain the two nose witnesses

Keep the two material points and their specified terminal locations from [the two-point whole-handle calculation](R940-the-complete-curved-nose-can-release-its-rigid-pose-and-retain-the-two-certified-motion-witnesses-while-fitting-one-closed-reference-metric.md). On any of the three enclosed eccentric shells, the full upper mouth, its terminal straight sleeve and the complete curved nose **cannot jointly be congruent to their initial placement**, even if their common rigid pose is free and the rest of the surface deforms. This finite-tolerance obstruction holds for every common metric within \(10^{-6}\) of both induced metrics. The angular enclosures below also describe the residual possibilities for a shorter rigid nose.

Let \(O,P\) denote the terminal witness locations and \(e=(P-O)/|P-O|\). Apply the originally specified terminal placement once. Relative to that placement every other orientation-preserving rigid placement which sends the same two distinct material points to \(O,P\) fixes the entire axis \(O+\mathbb R e\). It is some rotation through \(\beta\) about that axis. Every orientation-reversing possibility is obtained by composing that rotation with the reflection in the plane spanned by \(e\) and the vertical through \(O\). The axis has nonzero horizontal component, as verified by normalizing its cross product with the vertical. Thus both orderings exhaust their respective components.

For a chosen initial path from a material point with fixed world location \(S\) to an upper label of original terminal position \(Z\), set
\[
 W=O-S+e\,e\cdot(Z-O),\quad C=(I-ee^T)(Z-O),\quad T=e\times C.
\]
On the reflected branch, first reflect \(C\) across the specified plane and use this reflected \(C\) in \(T\). The terminal chord squared minus its allowed path bound is
\[
 F(\beta)=|W|^2+|C|^2-k^2U^2
       +2(W\cdot C)\cos\beta+2(W\cdot T)\sin\beta,\qquad
 k^2=\frac{1+10^{-6}}{1-10^{-6}}.
\]
A strictly positive lower bound on one \(F\) excludes the whole angular interval on which it holds.

Each of the [six earlier physical paths](R940-diagonal-material-paths-exclude-three-rigid-stations-of-the-contracted-handle-while-its-two-motion-witnesses-remain-available.md) gives the replacements \(u(s)\mapsto \pm u(s)+2\pi j/24\), for a total of 288 labelled paths. This reflection or shift leaves the length contributions on the collar, flare, straight cylinders and nose unchanged because their metrics are rotational about their respective axes. The initial elbow has angular coefficient \(1-a\kappa(s)\cos u\) in its meridian speed. Its changed lengths were integrated with 384 new directed subdivisions. At zero shift either sign has the original directed upper bound. For the other shifts the saved upper bounds of all non-elbow pieces and the enclosing entrance meridian cost are added directly. The endpoints on the turn generators use their 2496-cell directed enclosure, the original yaw, no material phase and the original translation. The analytic full angular period was divided into 2048 closed intervals. Each row of the artifact retains a specific witness index for each interval.

| Rigid portion | Orientation | Excluded intervals | Residual angle in units \(2\pi/2048\) |
|---|---:|---:|---|
| From the final elbow mouth through the pole | + | 2048 | Empty |
| From the final elbow mouth through the pole | − | 2048 | Empty |
| Whole curved nose from its start through the pole | + | 1953 | \([38,133]\) |
| Whole curved nose from its start through the pole | − | 2017 | \([1507,1538]\) |
| Halfway point of the nose through its pole | + | 1875 | \([38,211]\) |
| Halfway point of the nose through its pole | − | 1954 | \([1444,1538]\) |

For the upper mouth and nose together, the minimum over the full circle of the largest certified lower bound for \(F\) exceeds .63169797 on the proper branch and .63233542 on the improper branch. The shorter intervals in the last four rows give necessary ranges only. Their endpoints use the outward closure of every interval not excluded. Keeping both witnesses does not prescribe the position of a third noncollinear point. The conclusion for the whole rigid assembly therefore does not apply to the [spatially deformable nose](R940-the-complete-curved-nose-can-release-its-rigid-pose-and-retain-the-two-certified-motion-witnesses-while-fitting-one-closed-reference-metric.md).

Run 47609920070, job 145957004473. Artifact 15970773884, 16634 bytes, SHA-256 `43693ed8ddcbdf3cc22df0c42dda2219c8501762e4cf6540969d95d06a55f46e`. Source `c7491b939d353596f815e09ade172387a8d490a9`. All bounds are on the same actual material handle and require no terminal thickness hypothesis.
