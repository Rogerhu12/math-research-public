# The entire sixty-four-piece path at 154 ppm by a degree-nine time test

**Proved.** For the material sphere, the very same central metric $g$ and the complete $C^2$-continuous path of [the 161 ppm construction](./R940-one-complete-motion-at-161-ppm-after-joint-in-time-focal-repair-on-the-short-cubics.md), one has, for every material point and every $t\in[0,1]$,
$$
    (1-.000154)g<F_t^*e_{\rm Eucl}<(1+.000154)g,
    \qquad \operatorname{reach}(F_t)\ge .298655.
$$
All the maps are embeddings. The initial diameter satisfies $D_0<2.986448$. At $t=1-.032887/72$ simultaneously the marked and unmarked displacements exceed $.30000102474D_0$ and $.0000369372585D_0$, respectively. At $t=1/2$ the unmarked displacement exceeds $.0149872958D_0$.

## Keeping the common time in the curvature tests

Use the input recipe of the linked result including file zero after the joint repair. In the same regularized tangent basis let $W$ be the central Gram matrix, $G$ the moving one, $U,V$ the moving tangents, $N=V\times U$, and $H_{ab}$ the vector second partials with the same regularizations as in the preceding verification, so that the second form up to common sign has entries $N\cdot H_{ab}/\sqrt{\det G}$. On nonterminal spans the stored mixed vector is multiplied by the remaining radial parameter. In forming this scalar product divide once by that positive parameter there. The terminal span uses the pole cancellation in the stored vector itself.

First verify both signed Gram inequalities by degree-six Bernstein controls. Put $\epsilon=.000154$. The inequalities imply
$$
           \sqrt{\det G}\,G \ \succeq\
           (1-\epsilon)^2\sqrt{\det W}\,W=:J
$$
by comparison of the two eigenvalues relative to $W$. The moving factors of each triple product have degree three in the same local time. If their Bernstein controls are $V_i,U_j,H_{ab,l}$, form
$$
        S_{ab,k}=\sum_{i+j+l=k}
           {3\choose i}{3\choose j}{3\choose l}
             (V_i\times U_j)\cdot H_{ab,l}
         \quad(0\le k\le9).
$$
The degree-nine controls are $S_k/{9\choose k}$ by multiplication of the Bernstein bases. Thus a sufficient focal test is positivity of both matrices
$$
                 {9\choose k}J\ \pm\ R S_k
$$
for every $k$, with $R=.298655$ in physical units. This permits taking the product before losing the common time of its three factors. The positive cone is convex. The calculation uses the actual global scale to convert $R$ to the units of the fields.

In the verifier this alternative is only used on boxes passing all the previous tests except possibly the focal pair. In particular nondegeneracy, the height and horizontal support inequalities are still checked on each such box. Rejection of the sufficient test just sends the box back to the original enclosure with subdivision. The ordinary direct focal test also suffices on its own. As before, the [cylindrical radial criterion](./R940-a-cylindrical-radial-test-for-the-full-normal-tube-without-horizontal-convexity-or-a-bound-on-K-over-c.md) gives the global conclusion. Endpoint and midpoint shortcuts in the recursion can only request more spatial subdivision.

## Reproduction

Use [the full verifier](https://github.com/Rogerhu12/math-research-public/blob/efca72d4935b43f0839e65c601c77d9f94c49fcd/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/efca72d4935b43f0839e65c601c77d9f94c49fcd/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49066353232 and archive 16669564816 SHA-256 ee9bb0adf46be25000557d1af4b4c4a5a7edf324c3454ab706a06681005b0312. The result disks.json has SHA-256 fd19f0ac1a4eb34eede158b85e6662b5e8e127dcae464c4015cc443870f3974a. The input filenames and hashes are in the parameters. The file order is $[0,2],[2,4],[11,14],[9,11],[4,6],[16,18],[14,16],[6,9]$ in units of $36t$, each split into four. All eight are included in this one run. The exchanged half uses the same isometry of the reference metric.

The run completed **1,059,657,436** positive leaves without unresolved cells on the 240 angular panels, 70 radial spans and 32 independent short cubics. The angular Taylor order is 17. Maximum additional depths were 8 in angle, 13 radially and 10 in time. The separate initial radius test at $1.493224$ covered 16,800 cells. The same interval conversion is used, with the two binary endpoints compared directly to the Arb input and outward enlargement of each basic binary operation as in the preceding certificate. Zero-initialized interval sums in the new test are accumulated before testing principal minors.

No position or cubic control changed. The displacement estimates and all seven PLY outputs with their regeneration instructions therefore carry over verbatim from the [displacement and mesh computation](./R940-the-first-short-cubic-has-a-positive-volume-slope-and-seven-synchronized-meshes.md). This result tightens the enclosure on a fixed path. It still leaves the one ppm condition and fixed-input convergence open.
