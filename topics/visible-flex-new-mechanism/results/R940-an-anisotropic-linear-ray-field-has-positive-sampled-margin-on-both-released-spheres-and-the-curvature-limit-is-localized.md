# The two released physical annuli admit a positive sampled anisotropic support; the focal constraint is tightest on the side

The preceding [ambient completion](R940-a-single-ambient-direction-reduces-both-whole-Green-costs-after-releasing-the-incompatible-lower-layer-and-every-soft-polar-transition.md) gave a continuously controlled small step and a larger step of size .012 on two independently registered physical meshes. Both preserve the flat circular seat and the two true polar disks. The scalar [anisotropic offset criterion](R940-one-positive-linear-ray-field-and-the-focal-bound-can-certify-all-nonlocal-offsets-of-a-closed-sphere.md) requires a single symmetric positive definite linear map, its strict transverse support on the original material sphere at the inner offset, and both principal curvature bounds everywhere. This calculation evaluates these quantities at the saved material sites with their original six physical jets. It makes no new Green solve.

Run 48014667943, job 147300698453, artifact 16147036341, 51615127 bytes, SHA-256 `00abccfdc4d02ab1137ef24095e8f7b21b7a599edf10a5f8ed82f014c543e4a7`. The source is `scripts/r940_test_a_single_physical_anisotropic_ray_field_on_every_offset_of_the_two_released_complete_spheres.py`, blob `0ce0e05f6890c1444d2591bed937577dd1946675`. The input is artifact 16146731458, SHA-256 `e5bde637c5d43c63874ea2c001ecd19492f49f332c341d6fde4c0dd247b66d60`. The archived output contains all oriented physical points, normals, both principal curvatures, selected diagonal field, offset supports and limiting radii. The blocks use the flat collar, the full outer side and the cap chart in the original array ordering. Their orientations are taken from the true inherited end circles.

| Physical sample | Radius tested | Least transverse support | Largest absolute curvature | Limiting radius among all sites |
| --- | ---: | ---: | ---: | ---: |
| Fine, continuously controlled small step | .93153865646 | .3300368045 | 1.0636714718 | .9401399083 |
| Coarse, .012 | .9339360609 | .3210311836 | 1.0703636934 | .9342618833 |
| Fine, .012 | .9339360609 | .3205343291 | 1.0703648646 | .9342608610 |

For the fine .012 state the diagonal entries of the maximizing field in the search box are `diag(1,.11646016233171892,4)`. The fixed field `diag(1,1/32,1)` also gives support above .08656801 there. Reflection mates give a sampled point diameter 9.25302133692. The least radius comes from a principal curvature near `(2.480732,1.141284,-1.012263)` on the side. The coarse and fine annulus registrations respectively have 127872 and 455424 sampled jets. The two meshes contain the same physical map.

A continuum certificate for the .012 state still requires bounding the curvature and the scalar support on the open cells including their seams. The small-step reach result remains the one proved with the global ambient bounds. Both complete time-independent potential prices are positive. The seat-to-pole metric construction still requires a single exact intrinsic circle action.

For a new guarded physical update use $r=.934$, $d=9.34$, and the one fixed field `diag(1,.116,4)`. The finite proposal differentiates the true raw fundamental forms in the selected charts. At a simple principal direction $v^Tg v=1$ with world unit tangent $e=dF(v)$, a single ambient component perturbation $e_c\phi$ gives
\[
\dot k=N_c\,\mathrm{Hess}_g\phi(v,v)-2k e_c^{\rm coord}d\phi(v).
\]
Here $e_c^{\rm coord}$ is the component of the unit tangent along the varied coordinate axis. The support derivative is $N\cdot A\delta F+\delta N\cdot A(F-2rN)$. Linearized selected-station rows propose the step. Full exact two-by-two spectra at all saved raw sites, full physical supports and the reflected point-diameter price test the actual new map before reevaluation of the registered endpoint and interior Green prices. These finite checks alone give no continuous tube or exact common metric.
