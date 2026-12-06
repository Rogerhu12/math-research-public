# Correcting material pairing in two preliminary hard-normal arrays

**Status: implementation correction; the affected numerical sphere and diameter values are withdrawn.** No disk integration or established directed normal-strip proof is changed.

## What was wrong

In the first tilted-mirror driver, the retained frame has axes (radial label, angular label, world component, frame column). The expression

`frame[radial_indices][:, angular_indices, ..., 2]`

mixes an advanced angular index with the last scalar index separated by an ellipsis. NumPy places the advanced-index dimension before the remaining radial dimension. Flattening it then pairs normals with positions in a different material order. Norms of the individual normals do not detect this mistake.

Extract the native normal column first:

`frame[radial_indices][..., 2][:, angular_indices]`.

This has the same radial-then-angular order as the positions. The corrected driver additionally compares each normal to its own true radial tangent and recovers the already proved horizontal full-field geometry at radius .410 before evaluating nonhorizontal planes.

The same faulty expression was present in the function `hard_disk` of the earlier two-piece side-annulus exploratory driver. Its `load_upper` function and the free annuli's positions, analytic derivatives, normals and curvature do not use that expression.

## Precisely which values are withdrawn

- Tilted-mirror runs 47662711556 and 47663475065: all mixed hard-normal signed-ball gaps, inside-ball hull diameters and combined optimization scores are invalid. Their optimizer choices are not evidence against tilted reflection. The retained underlying positions and the original raw disk archive are still valid. The eight-label covariance formula remains valid for the represented positions, but those finite plane choices are not admissible candidates on that account.
- Side-annulus run 47657984304: the ordinary/opposite sphere values and compulsory inside-ball diameters that included its mispaired sampled hard normals are invalid. The independent free-annulus curvature maxima 1191.026, 1795.053, 1417.541 and 29205.225 are computed from its actual two-jets alone and still rule out those four returned parameter choices.
- The later mathematical exclusion of all six fixed side receivers uses the true hard points, the true static-lid curvature and the inward-parallel support argument. It does not depend on the withdrawn exploratory hard-normal array or its optimizer and is unchanged.
- The original seven-disk development, the widened-aperture driver, the directed full normal-strip certificates and the directed horizontal reflected-double theorem extract the normal column before this angular operation. This correction does not change those computations.

The bad search is not counted as a mathematical result. Corrected source commit 9cb643a21300fb2e5901b1b920003fa67bb47553, blob 8f9ef3cfe65bf0255bab578c3439a62d6cdf3b63, and configuration 944177a417133e46e078859b71031ba9d28b5850, blob 6c8931943660c2cf7a9c22a72cfd1416eb15598f, read the original retained fields. Trigger 828ef1ba243f43d11e562419eb3f394828d27d12 evaluates their genuine nonhorizontal mirrors. It does not repeat the original radial integration.

The old returned artifacts are retained to explain the defect. In particular artifact 15993279197 from 47663475065, 30,051,347 bytes, SHA-256 `07397fd450fcd57ca46fe34679a778586beb1d05829f70fd36548955047bc1d020`, must not be cited as a valid hard-normal or reach calculation.
