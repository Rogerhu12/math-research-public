# Six physical corrections to rolling-ball contacts on the middle spindle

For the moving sphere with the corrected initial metric and $D_0>3.55801837$, the rolling radius required by the diameter condition exceeds 0.355801837. A final numerical contact in frame 2 gives a radius of 0.3552773508. In frame 3 the corresponding radius is 0.3560058100. The latter lies between the necessary radius and the sufficient working radius of 0.356055. These values use stored floating-point coordinates and normals. Directed point and normal enclosures would be needed to turn the frame 2 observation into a rigorous exclusion.

| Frame | Maximum signed ball intrusion before the three changes | After the three changes | Largest sampled absolute principal curvature after the changes | Largest fourth-registration Gram error across its two layouts |
| --- | ---: | ---: | ---: | ---: |
| 2 | 0.0000160384 | 0.00000978163 | 2.8585463 | 0.189793 |
| 3 | 0.0000166884 | 0.00000107740 | 2.8391674 | 0.262214 |

The reported intrusions are the maxima over six registered point clouds, two unions of clouds, and both signs of the source normal. Contacts use chords at least 0.055 long. Local curvature is tested independently. Every accepted amplitude was also checked against all six Gram and curvature arrays, three area estimates per layout, and the closed surface spectral diagnostics. The reference surface stays fixed.

## Two endpoint pairs after the changes

For each pair put $D=Y-X$. The two ordered supporting balls at source $X$ require $r\le |D|^2/(2|N_X\cdot D|)$ when the denominator is positive. Computing this quotient after the last accepted stage distinguishes the following two cases.

| Quantity | Frame 2 | Frame 3 |
| --- | --- | --- |
| Source $X$ | (−0.67373049, −0.99939574, 1.08000398) | (−0.20642839, −0.46350708, 0.12119754) |
| Target $Y$ | (−0.66950759, −0.98009801, 1.13284363) | (−0.20201868, −0.48558454, 0.19223156) |
| Source unit normal | (−0.40368876, −0.87504421, 0.26708240) | (−0.01842454, −0.98084485, −0.19391729) |
| Target unit normal | (−0.38588549, −0.82329128, 0.41627378) | (−0.01640114, −0.91937281, −0.39304533) |
| Source ball sign | − | + |
| Chord length | 0.0564115500 | 0.0745163778 |

The frame 2 source and target lie above the waist. Reflecting both across the waist gives the same quotient. The full arrays retain the normal orientation, endpoints, indices, directions and exact floating-point values for every selected pair.

## Finite updates and recovery

A translation on a compact ball with a flat core fixed the source normals selected in the first two updates at each time to within $2\times10^{-16}$. The third update at frame 3 used the finite moving-normal remainder and took the whole proposed amplitude. The third at frame 2 used a quarter of a combined translation and curvature correction. The strongest reported old contact at frame 3 originally had radius 0.3552946042 on its 0.0745161 chord. At frame 2 the initial minimum radius among the examined contact pairs was 0.3547815366.

Run 47593184337, job 145904061529, accepted six physical steps in 380.438954664 seconds. The 747349463-byte artifact 15963982359 has SHA-256 `19a731cee8b3463ce5d8af6878c42d5004572f2dfc33e9a25dd8cfc31654a3e5`. Files named `ball-core-true-world-{j}-2-{k}.npz` retain the complete surface two-jet and reference Gram for $j=2,3$ and $0\le k\le5$. Matching mesh files retain the updated closed surface and spectral data.

The whole-time physical family now composes 23 recent ambient corrections with its earlier parent. Its source blob is `b80ffae6a16670a2ed6c6478ca018d63157e6129` and the complete configuration blob is `464220e839a48eb06e6da103071a90c3735ec40f`. Run 47594433544, job 145907999921, reproduced all six new updates at 389 retained material points across all twelve layouts with identical floating-point six-jets, unit normals and curvature. The checks used previously saved parent jets. The updated witness artifact 15964725305, 110546 bytes, has SHA-256 `513b0dd7a7142fe7bc513c99e803aa76385981ecd6e5dc3181dc2e0107f95af8`.

[Corrected initial diameter and terminal frames](20261206-a-directed-diameter-lower-bound-for-the-actual-shared-initial-spindle-and-the-continuous-four-field-terminal-return.md)
