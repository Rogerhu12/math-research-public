# Half-turn integration on the actual material disks

**Proved after correction.** The original order-12 starting-point enclosures by themselves do not justify the bounds. The interval argument below replaces them. It proves the stated geometric and metric bounds in the linked constructions, with corrected tight intervals for the marked witnesses. In particular on the **same** 2848 ppm path,
$$
 D_0<2.98624,\quad \inf_t {\rm reach}(F_t)\ge .29866,\quad
 \delta_{\rm mat}(0,431/432)>.8960395135,\quad
 \delta_{\rm E}(0,431/432)>.0004764096.
$$
Here the metric stays equal to the induced center metric as a reference, with tolerance $.002848$ on the full tensor. The result at $.81$ ppm for a different sphere concerns both complete ends and all intermediate **area forms** only.

## The endpoint remainder

Write a coordinate of the primitive increment from one panel center in a normalized variable $-1\le z\le1$ as
$$
 U(z)=\sum_{k=1}^{d-1}a_kz^k+r(z)z^d,\qquad r(z)\in I.
$$
The tangent Taylor expansion through its interval term of order $d-1$, integrated from zero, gives this enclosure. In particular both signs give a weighted average in the same interval after factoring out $z^d$. Central antisymmetry gives the starting position as minus the sum of the panel half increments. The last term of $(U(1)-U(-1))/2$ is
$$
 \tfrac12(r(1)-(-1)^d r(-1)).
$$
For odd $d$ it lies in $I$. For even $d$ it needs $(I-I)/2$ unless more is proved. The old odd-power sum at $d=12$ deleted this contribution. For example $U(z)=z^{13}$ already gives a nonzero half increment with zero coefficients below degree 12.

## Retaining exactly the valid bounds

Use [script](https://github.com/Rogerhu12/math-research-public/blob/152d217e7864c80232ad98540942701a5b0925d6/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/152d217e7864c80232ad98540942701a5b0925d6/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48914036537 with 154-bit Arb and the original exact disk inputs from the individual rows of the parameter file. Use the same panels, offsets, angular recurrences and coefficient interpretation as in each original run. On each pose form a second, independent primitive of order **19**. Its starting position is valid by the odd case. From the left edge of each panel compute the center by subtracting its increment to $-1$ and then compute the next edge by adding its increment to $1$. Both operations are interval operations, so variations in dependence do not weaken the conclusion. All marked comparisons use only this new starting position, including a new integration starting at $\pi/2$ when needed.

For the other tests the only affected inputs to the local angular models are the two constant coefficients of the planar primitive. In particular the tangent, reciprocal turn, harmonics and nonconstant increment coefficients use no starting point. Rebuild the original balls in the same precision and order. For each selected panel test containment of each new constant ball by the corresponding old constant ball using Arb, separately in both coordinates and at every pose used there. Containment certifies the old constant as a valid enclosure, regardless of how it was obtained. A failed inclusion replaces that entry by the new ball and triggers recomputation for the **union** of offending panels. Thus no smaller interval is inferred from an old downstream test. Either its actual inputs were valid, or the test is carried out again.

The retest runs over every radial span. For the linked motions it also runs over all 18 first-half chords against the fixed middle disk, including the initial size test. For the two-pose bridges it covers their entire interpolation. Reflection and the unchanged polar and waist identities extend these covers as in the original proofs. The area sum in case 12 is recomputed in full. The original aggregate leaf counts remain descriptions of those runs only.

|case|certificate|angular panels used|retained|recomputed|new accepted leaves|
|---:|---|---:|---:|---:|---:|
|6|[7.5 ppm ends](./R940-two-higher-frequency-material-spheres-have-a-common-complete-gram-tensor-within-seven-and-a-half-ppm.md)|2048|2040|8|1501|
|7|[7.5 ppm bridge](./R940-the-seven-and-a-half-ppm-end-spheres-are-connected-by-a-full-tube-with-the-waist-and-both-polar-metrics-fixed.md)|2048|2042|6|4168|
|8|[3.25 ppm ends](./R940-a-third-pair-of-thick-marked-spheres-has-a-complete-common-tensor-within-three-and-a-quarter-ppm.md)|2560|2550|10|2053|
|10|[0.81 ppm ends](./R940-enlarged-cartesian-fields-give-a-whole-sphere-0-81-ppm-tensor-window-on-the-two-marked-ends.md)|4096|4079|17|3643|
|11|[6270 ppm motion](./R940-a-single-fixed-full-tensor-on-an-entire-thick-motion-by-physical-chords.md)|480|477|3|11537|
|12|[0.81 ppm area](./R940-a-thick-motion-retains-the-0-81-ppm-end-tensors-and-the-same-area-tolerance-at-every-material-point.md)|1280|0|1280|1126400|
|13|[4540 ppm motion](./R940-the-repaired-shoulder-gives-an-all-time-thick-sphere-at-4540-ppm.md)|480|477|3|13890|
|14|[2848 ppm motion](./R940-the-new-central-disk-gives-a-thick-full-time-sphere-at-2848-ppm.md)|480|477|3|27405|
|15|[0.81 ppm tube I](./R940-a-thick-motion-retains-the-0-81-ppm-end-tensors-and-the-same-area-tolerance-at-every-material-point.md)|3952|3941|11|9055|
|16|[0.81 ppm tube II](./R940-a-thick-motion-retains-the-0-81-ppm-end-tensors-and-the-same-area-tolerance-at-every-material-point.md)|144|144|0|0|
|17|[3.25 ppm tube I](./R940-one-initial-area-form-through-a-complete-thick-motion-of-the-third-pair-of-mirrored-spheres.md)|3584|3573|11|7106|
|18|[3.25 ppm tube II](./R940-one-initial-area-form-through-a-complete-thick-motion-of-the-third-pair-of-mirrored-spheres.md)|1024|1024|0|0|

In every row with $r$ recomputed panels their indices are exactly $[0,r)$ in the original numbering, with no outstanding leaf on them. Cases 15 and 16 partition 4096 panels by removing and then taking the 144 panels in the second test, using radii $.30329$ and $.30276$ respectively. Cases 17 and 18 remove $[256,512)\cup[3584,3840)$ from 4096 and take $[512,1024)\cup[7168,7680)$ of 8192 instead, using $.3045$ and $.30436$. The original order-13 area integral for that pair already used the odd case.

For case 12, five time slabs and the full spatial integration give outward bounds
$$
 .54308<F<.86394,\quad B>13.96290,\quad V<26.051,\quad A_0<25.429,
 \quad |\Delta|<.023803,\quad 1\le k<1.000071.
$$
Here $V$ denotes the raw area in that calculation. Use these numbers directly with the narrower scales $.993$ and $1.0156$ in the area proof and the established radius $.30276$. No reliance on the preliminary larger radius in the script's scale check is necessary.

## Half-chord differences

|case|new enclosure|
|---:|---|
|6|`[0.901894879048782003420417493709322458801033 +/- 1.95e-43]`|
|8|`[0.899921112753600705888908035017805867957717 +/- 6.65e-43]`|
|10|`[0.899812944925384775122497485277634344482842 +/- 6.33e-43]`|
|11|`[0.8988140595752464666240218257275166659513488 +/- 7.88e-44]`|
|13|`[0.897893182402063144742599335773091569829191 +/- 4.18e-43]`|
|14|`[0.898165011367937161992613694572992126549315 +/- 2.15e-43]`|

These intervals replace even the last digits of any earlier marked estimates. In case 14 the reach and embedding hypotheses of the [signed-volume and mesh calculation](./R940-a-specified-common-witness-time-and-three-material-meshes-on-the-linked-disk-path.md) now follow on the entire path. There the odd-order integrations give the material lower bound and a signed volume increase $>.0117691382$ at the specified late time. The outer tube volume estimate in that calculation gives the displayed unmarked lower bound at this same time and $>.03914378$ at the midpoint.

## Reproduction

Use archive 16592117849 SHA-256 e6a3aff9593a319d5213e977b35a6707fe03005359a026162b42018c78466fb9. The parameter file supplies the full original version, input filename, archive and input digests per case. Each numbered output directory contains the selection and a main report, named line.json for the paths, area-1280.json for the area integral and corrected.json otherwise.

|case|original version|main report SHA-256|
|---:|---|---|
|6|4eef8cb8acaa|eeba122a03cc9b192b6ea4256eae89552597b8a786a9763576d205cf03d70a3a|
|7|3b36953035f6|e439af9c69ffad9b04a2b7ec9418b4900983327e9dc8d18e8fcc2def886f5d2e|
|8|83a6153245e6|4ce2e29702a917e9aca6f4e0211d385c4e4a45d9e55a1932cbc664b1b80c7b78|
|10|2c6907242479|5ecb1612babc78c344a30ff3b473265584b9ebb47a19552a18f64c6cdc573472|
|11|99a2793fae26|baf39395fc390a6ecbaa151560ace086a2b6f2e1a7b30db3711118c3b2521efa|
|12|92afc1ffb912|9e889df5e1a907f6ea1f59f0d177fd65faa36695140ebbe98d764102ba33cbd7|
|13|0a7bc7f899f6|bdfddfdcd196c45b485245655f616be6c6c2dcd7fabe37c40b044213737816e5|
|14|0ff6477a24b8|cbb453c3a4ded363f2e0603bcdbbb58026554938c6085802e5c0351280922aa9|
|15|b6a4bdade250|d5d5ecb54d8c0e714b008efb8dc662627be9bbf7cd7c4f3233cbb6314b0d689c|
|16|34a5c5c8aaa2|b62ed61511fec18a2924c1d9d7cff18182d29f6b7ded6fbdb1da01b991a54209|
|17|b0dd8a4488fb|06bbe4de704ad99861911e3bac297930a44c4927dd9a838d7d48a90127b69d37|
|18|c7f158a9a9f7|d7c9a582a3136981c810303816de93932efdc798aa9fabad349fef0700469f2f|
