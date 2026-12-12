# R2862. Ten validated material meshes for the two initial surfaces

The two smooth motions below use identical material labels, with distinct initial metrics. Each link contains five binary PLY files at $t=i/4$ for $i=0,\ldots,4$ together with a material ring table and validation record. Each PLY has 915,479 bytes. Unpack the inner ZIP as well.

* [Original B motion](https://github.com/Rogerhu12/math-research-public/actions/runs/48984405195/artifacts/16622690283) uses $Y_R$ of R2742. These meshes also apply to the other R2742 time rules.
* [Changed B motion](https://github.com/Rogerhu12/math-research-public/actions/runs/48984405195/artifacts/16622351235) uses R2818. Only the first and last meshes change, since its three piecewise linear hats vanish at all three internal quarter times.

The labels and triangles are exactly those of R2163. In each ring add $j$ to its first index for longitude $2\pi j/128$, $0\le j<128$. The poles have indices 0 and 18305. All ten polyhedra have 18,306 vertices, 54,912 edges and 36,608 triangles. Applying the R2163 topology and CGAL checks afresh to every output verifies closedness, outward orientation and absence of self-intersection.

**Correspondence.** All five times are first-grid knots, so the interiors vanish. Add to the R2163 positions the actual three cardinal layers and the chosen first-grid increment at positive times. At zero use only the initial fields. For R2818 also add the R2698 row 1 at zero and replace the terminal increment by the sum in R2786. Rebuild the exact seam, pole and waist constraints and use the quintic basis recursion at the rational ring coordinates with 640-bit balls. Take the interval hull at any ambiguous knot and the same dyadic rounding and symmetry rules as R2163. Add the resulting position words as integers. Thus every distributed vertex is within
$$
 10^{-13}+\sqrt3(1/2+2^{-30})2^{-44}<1.51\cdot10^{-13}
$$
of its corresponding smooth point. This estimate concerns the vertices. The reach and metric of a smooth path require their own arguments.

[Offline inputs, exporter and checker](https://github.com/Rogerhu12/math-research-public/actions/runs/48984405195/artifacts/16622316413) · [Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/9ea85249ca5e05874ccce3323c8706418009b537/.github/workflows/larger-6b811939-two-complete-five-frame-mesh-sets-on-the-registered-material-sphere-with-checked-offline-inputs.yml) · [Public run 48984405195](https://github.com/Rogerhu12/math-research-public/actions/runs/48984405195). GitHub Actions archives have a 90-day retention setting. With the workflow dependencies installed, unpack the offline archive, keep the inputs directory in place and run

```sh
sha256sum -c SHA256SUMS
g++ -std=c++17 -O1 -g0 -frounding-math check_ply.cpp -o check_ply -lgmp -lmpfr
python -u coupled.py
```

SHA-256 of the two downloads, their respective inner ZIPs and the offline archive in that order, with individual mesh digests in each validation file

```
bd73702dd92427664a53253713ea6a50fb6d2fcc9b5256ebcb0e952636b6d0d0
17ea3a43d859fed5203a1daf563e772079b02802d39d847f67272363b4b915bf
e2d29cc5990be1997c7f4d372632a9b4c30fa8e9b3dace12c739ffeeca60b086
613a4738ed844b65223c4b8db2dc6a568c6a793f4deed418bb0a6a3b3fa6033d
a4311f32c7827ccfc43c94da64c41414ba84cfcd7f2fae141a846bc897db42dc
```
