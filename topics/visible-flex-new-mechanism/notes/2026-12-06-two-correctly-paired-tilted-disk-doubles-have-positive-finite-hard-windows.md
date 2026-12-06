# Two genuine tilted reflection doubles after correcting the normal-to-material pairing

**Status: numerical evidence for two new hard-component geometries.** The original disks' complete self-normal-strip theorem already covers the smaller radii below. The new tilted intercomponent inequalities and hard diameter in this note are returned finite numerical values; they have not yet been extended to every material point. No connecting annulus or completed common-metric surface is claimed.

The prior tilted runs 47662711556 and 47663475065 are withdrawn as geometric screens because their sampled normals were flattened in the wrong material order. See [the precise correction](2026-12-06-correct-the-material-order-of-normals-in-two-preliminary-geometric-searches.md). The corrected run uses the same original retained disk, extracting the native frame normal before the angular advanced index.

## Actual changed components

Use $G=\operatorname{diag}(1,1,-1)$, $X=G F_{\rm native}$, and outward normal $N=-G N_{\rm native}$. A plane is specified by unit vector $e$ and equation $e\cdot X=h$. The complete second hard piece is the actual reflection
$X'=X-2(e\cdot X-h)e$ with reflected normal $N'=N-2(e\cdot N)e$.
In native coordinates the normal of the same plane is $G e$; $h$ does not change.

| Cut s | radius | normal in G coordinates | plane h | hard inside-ball D | minimum cross excess | eight-mark RMS lower | marked / D |
|---|---:|---|---:|---:|---:|---:|---:|
| 1.2402592404322312 | 0.39289131060275706 | (5.677697922051514e-7, 0.12318363146857099, -0.9923838939331356) | -0.7370741643558456 | 3.90196493732597 | 0.013350079173468643 | 1.3158779450505993 | 0.33723469231181125 |
| 1.25 | 0.39314266648993945 | (0.000022765285614145395, 0.12392874544002852, -0.992291119347242) | -0.7377029141721151 | 3.912628345976266 | 0.005235737977279498 | 1.3332962863394466 | 0.3407674249742131 |

The complete retained cuts contain respectively **73,920** and **74,496** material samples before reflection. Both candidates passed all finite ordinary and opposite self-ball checks, with only roundoff-sized signed residuals of order $10^{-14}$. Their curvature-radius products are .9294997280 and .9495795904. The unscaled ordinary/opposite radius .399 theorem for the original complete disks, proved earlier using directed volume and edge comparisons, covers these smaller radii without any new original-disk integration.

The three reported independent cross orders represent all six by reflection symmetry. The inside-ball diameter is the maximum finite distance between convex-hull vertices of all actual inward centers, plus $2r$. The eight-mark lower bound uses the actual initial and terminal centered covariance and its full nuclear norm, so it includes every orthogonal rigid motion and every translation; it is not an SO(3) search. The endpoint plane co-rotates with the true quarter-phase hard disk.

Because the hard components and their reflection plane co-rotate, their complete geometric conditions are phase invariant. Extending finite spatial bounds to the full continuous components remains necessary. The smaller first-cut signed margin is about .01335, and the full-cut margin is only about .00524, so the previous horizontal directed error budget cannot be copied without a new comparison.

## The corrected source's regression point

Before searching the new planes, the same corrected material extraction evaluated the known horizontal full cut at $r=.410$, $h=-.8214752$. It returned hard finite diameter 4.07154911546, eight-mark RMS 1.33320099170, and ordinary/opposite self residuals no worse than $-1.1\times10^{-14}$. This agrees with the already proved enclosing horizontal bounds; it is not a second proof of them.

The tilted search did **5,756** and **5,722** new physical objective evaluations. It did not integrate the radial Gauss–Codazzi disk again. Both whole reflected fields, actual normals, marked configurations, plane parameters and optimizer histories are saved, including the complete finite checks.

## Reproduction

- [Corrected source](../scripts/r940_test_true_tilted_reflection_doubles_of_the_new_positive_exit_disks_with_all_signed_balls_and_the_eight_label_rigid_quotient.py), commit 9cb643a21300fb2e5901b1b920003fa67bb47553, blob 8f9ef3cfe65bf0255bab578c3439a62d6cdf3b63; SHA-256 `2b55e06bc1fae80d133a7bee7cfbd80c75eb33e7236a4d541fb01d0d96399f1a`.
- [Exact input parameters](../computations/20261206-new-tilted-reflection-doubles-of-the-two-positive-exit-disks.json), commit 944177a417133e46e078859b71031ba9d28b5850, blob 6c8931943660c2cf7a9c22a72cfd1416eb15598f.
- Trigger 828ef1ba243f43d11e562419eb3f394828d27d12; run **47664324653**, job **146128731519**; elapsed scientific time **396.576734808 seconds**.
- Artifact **15994023404**, **22,561,785 bytes**, SHA-256 `01ee3d995d80c94ce1a5681ee78fd0b09dbae8f83032281173189fb1fbec93aa`.

The current construction also pursues the already directed horizontal double with the actual longer offset cylinder. These tilted fields are an available changed hard input, not an excuse to postpone construction of a whole surface.
