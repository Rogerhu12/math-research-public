# The first long-shoulder run under the one-tenth reach requirement

The 18/25 shoulder and two shallow marked disks define one fixed target identified by SHA-256 `65f8d5855a2c9e46e74911412c1c4fc540ebf95dcc1837c794c5b57a099ae75d`. Public run [46396335946](https://github.com/Rogerhu12/math-research-public/actions/runs/46396335946), job `141771174811`, ran at `53157ab561811ec097ec60a77dac29d213c717e1` and concluded with a Python error at 10:04:23 UTC on 2026-11-30. Before the error it compared the original shell and the 0.20 displacement from G43, selected the former, and evaluated its independent grid. It paid 13,149 new evaluations with exclusive time 34,764,987,334 ns. The official artifact `15367046063` has 19,656 bytes and SHA-256 `fc441bfeba5e68113e867afc0b8bbc9041a45ca47de8c1ec8749bc531a957a7e`.

| Original shell | First selection grid | Second selection grid | Independent grid |
|---|---:|---:|---:|
| Maximum relative Gram error | .96632629 | .96637735 | .96636994 |
| Initial shell diameter | 3.241635 | 3.235278 | 3.242799 |
| Peak principal curvature times 0.1D | 5.27443 | 5.48106 | 5.55831 |
| Worst signed rolling-ball margin | −.0805663 | −.0792893 | −.0814634 |
| Sampled antipodal displacement lower bound | .705538 | .754046 | .771281 |
| Required displacement at the sampled diameter | .97249 | .97058 | .97284 |

The original shell had the better selection scores. The G43 displacement gave Gram errors .98011584 and .98056150 and curvature ratios above 16 on the two selection grids. The first search for an eligible entire latitude then hit a local-variable error in its empty-choice branch. There were zero complete new gain trials and zero accepted corrections. The shell counts and the run's failure have separate meanings.

## Diameter budget from two inward balls and the intrinsic curvature

At the opposite held points $(0,4/5,47/40)$ and $(0,-4/5,-47/40)$ the physical tangent planes are horizontal and the inward normals are $-e_z$ and $e_z$. The fold and the shallow marks leave these specific tangents unchanged. For a closed embedded shell bounding a compact body, reach at least $r$ puts the open inward normal balls of radius $r$ in the body. This follows first for smaller radii from the nearest-point tube, then by passage to the limit. A line through the two distinct centers extends to points in the closures of the two balls at distance equal to their center separation plus $2r$. The diameter of the body equals the diameter of its boundary, since an interior endpoint of a positive extreme chord can be moved farther along that chord. Thus at the initial time, with $r=D/10$,
$$
D\ge 2r+\sqrt{(8/5)^2+(47/20-2r)^2},\qquad
\tfrac35D^2+\tfrac{47}{50}D\ge\tfrac{3233}{400}.
$$
This holds without convexity. If an exact isometric embedding has that reach, both principal curvatures have magnitude at most $10/D$, so each intrinsic curvature witness gives $D\le 10/\sqrt{|K|}$. The directed part of the same public run evaluated the fixed central target at the rational argument $35/512$ and bounded this upper diameter by
$$
D\le \frac{125085755293979372487299}{37778931862957161709568}.
$$
The measured diameters in the table fit between these two necessary bounds. The measured shell nevertheless has large Gram, curvature and rolling-ball defects. The directed estimate applies to an exact realization of the fixed metric. A finite Gram tolerance alone does not bound its curvature error.
