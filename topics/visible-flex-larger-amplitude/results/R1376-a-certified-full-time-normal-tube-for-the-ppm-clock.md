# R1376 — The same ppm clock has a full all-time normal tube

The input is the exact binary64 Fourier word `ce3b6533276a2601590165c8936d788bc2cbf6db76ce34642921eee289612f2a`. This check concerns the images at every phase. A simultaneous ambient rotation and a shift of the angular parameter in the parametrization preserve reach. The projection certificate [R1374](R1374-an-embedded-ppm-clock-with-positive-image-change.md) for this word gives an embedded compact analytic torus at each phase.

Write its position in the moving cylindrical frame as $(R,T,Z)$, its true distance to the rotation axis as $r=(R^2+T^2)^{1/2}$, and its true physical azimuth as $\alpha=\theta+\arctan(T/R)$. The geometric cell check uses the same 112-bit dyadic radial Fourier transform as the metric certificate. It encloses the value and the first two derivatives of each radial coefficient on a full radial interval by the smaller of a first-derivative Lipschitz bound and the Taylor bound using its point derivative and the global second derivative. Each nonconstant time phase is enclosed for its entire circle. For time-independent angular factors a directed first-order Taylor enclosure on each angular interval improves on the uniform unit bound. Conversion to binary64 intervals and each arithmetic operation use outward endpoint rounding. These data enclose the actual Cartesian derivatives $P_s,P_\theta,P_{ss},P_{s\theta},P_{\theta\theta}$ after applying the derivatives of the moving frame.

With $N=-P_s\times P_\theta$ and $g_{ij}=P_i\cdot P_j$, test both matrices $C|N|g_{ij}\pm N\cdot P_{ij}$ for positive leading diagonal and positive determinant. This proves $|\kappa|<C=181/50$ for every principal curvature. The same cells enclose $D_{\rm ball}=2\sup|P|$, $r$, $T/R$, and the true angular component $\nu_\alpha=(R N_\theta-TN_r)/(r|N|)$ of the unit normal. The gates are $D_{\rm ball}<11/4$, $r>7/25$, $|T/R|<.006$, and $|\nu_\alpha|<.018$.

For an embedded compact $C^2$ hypersurface with $|\kappa|\,d<1$, failure of signed normal-map injectivity at distance at most $d$ implies a nontrivial doubly normal chord of length at most $2d$. Indeed, compactness, embeddings of short tubes, and focal regularity give a collision of two disjoint local inverse branches minimizing the maximum of their absolute normal parameters. If only one branch attains that maximum, moving the center slightly toward its foot lowers the maximum. If both attain it, their unit distance gradients must be negatives of each other, since otherwise a small motion opposite their sum lowers both. The feet are then separated by twice that distance along their common normal. Apply this observation with $d=11/40$.

Any candidate doubly normal chord of length $\le11/20$ satisfies
$$
|\sin(\alpha_2-\alpha_1)|\le(11/20)(.018)/(.28)<.036-.036^3/6\le\sin(.036).
$$
A true azimuth difference within $.036$ of $\pi$ gives horizontal distance at least $2(.28)\cos(.018)>.55$. Hence $|\theta_2-\theta_1|<.048$ modulo $2\pi$. At fixed phase the torus respects the half turn $\theta\mapsto\theta+\pi$. Simultaneous reversal $(\theta,u)\mapsto(-\theta,-u)$ reflects the surface in a common plane. For an all-phase exclusion these two symmetries permit putting the first angle in $[0,\pi/2]$. The first point may be chosen to have smaller meridian coordinate with origin at the left endpoint of cell zero. The two points have the same $u$. The cell bounds cover the larger set in which their coefficient phases vary independently.

The Python generator writes outward binary32 endpoint pairs for position, meridional tangent, angular tangent, physical radius, and the two tangent speeds. Each radial gridpoint indexes its interval of radius $\pi/N$ and each angular gridpoint its interval of radius $\pi/M$. The second checker forms dyadic hulls of neighboring radial cells. It examines all ordered angular cell pairs consistent with the small angle bound, and all meridional pairs in index order. It first bounds a connecting path length $l$ using the shorter meridional integral of the full-cell upper speed bound and the angular distance times the uniform angular speed bound. If $Cl<\pi$, a doubly normal chord is impossible: a unit-speed length-minimizing intrinsic geodesic between the feet has ambient curvature bounded by $C$. Closing it by this straight chord adds two corners of exactly $\pi/2$, contrary to Fenchel's $2\pi$ total-curvature inequality for closed piecewise smooth space curves.

For remaining pairs, $(r_2-r_1)^2+(Z_2-Z_1)^2>(11/20)^2$ rules out a short chord. Otherwise the checker rotates the second position into the first frame, subtracts the first position, and bounds its scalar products with both tangents at the first foot. It tests the analogous two scalar products at the second foot. Any interval excluding zero rules out simultaneous normality. Every surviving pair is subdivided in the larger radial index interval until it is excluded or recorded unresolved. Only a completed zero-unresolved run proves the global tube. A separate run of the local curvature and diameter checker gives neither global injectivity of normals nor reach by itself.

~~~sh
mkdir -p runtime
python computations/generate_larger_clock_state.py computations/contact_cubic_torus_seed.py --kind symmetric --out runtime/physical-jet-initial.npz
python computations/clock_torus_cells.py runtime/physical-jet-initial.npz --radial 8192 --angles 128 --times 1 --pair-cache cells.bin
c++ -O3 -std=c++17 -ffp-contract=off -fno-fast-math computations/clock_short_normal_chords.cpp -o verify-chords
./verify-chords cells.bin 8192 128
~~~

At $8192\times128$ meridian and angular cells, with a single enclosure of the entire time circle, the local checker returned zero curvature failures. The computed leading-diagonal lower bound exceeded $.00095748210$ and the determinant lower bound exceeded $.00004487832$. The enclosing diameter was below $2.749993738579$, the radius exceeded $.2800391497188$, $|T/R|<.004082842028$, and $|\nu_\alpha|<.017814445876$. The short-chord checker examined 208842 nodes. Its terminal screens excluded 54648 pairs by short-arc length, 148406 by distance, and 4327 by tangent orthogonality, with zero unresolved pairs. Both processes returned zero. It follows that the reach is at least $11/40=.275>D_0/10$ throughout this literal movie. The earlier all-phase material upper bound for the same word is unchanged. Its small physical displacement still prevents it from attaining the large-amplitude target.

The SHA-256 identities of the Python geometry and C++ pair checkers are `8dd7593dbafe78eff5d09617becfe84345bae8f5d3e7b25fb94341e8106d1be8` and `eabc559c59fc18733b77551ee7484c43fa80854a2b12639417aab5df1466fb73`. The intermediate cell cache is regenerated by the first command and need not be distributed.


## Independent root replay and scope

The root read the complete point-to-cell Taylor construction, all outward arithmetic, the normal-chord reduction and the entire pair partition. It then regenerated the 8192×128 full-time cell file and independently compiled and ran the C++ pair checker. Both processes returned actual exit0 on the same ce3 word. Their complete stdout SHA-256 values are e2e0aa95a786ee3416bf6bdddb527536ca15cf3ca38b65e3ba2726bea63e5f47 and 5433a8bf5f2d534e1cbd3f77b52811fc4004616ba6741cc608dc8834e8ad110a; the displayed accepted counts and all bounds agree with the first run.

The full cache is only runtime output; both complete generators are published. The source code is [clock_torus_cells.py](../computations/clock_torus_cells.py) and [clock_short_normal_chords.cpp](../computations/clock_short_normal_chords.cpp), with the previously published directed integer roots and Fourier transform as their only geometry-certificate dependency.

Combining R1373, R1374 and this result is legitimate for the original ce3 world and its original e75 metric: they are the same literal objects. They give a closed analytic full-time embedded family, true continuous metric error below one ppm, positive image displacement and reach at least one tenth of the initial diameter. The same world's proved all-time material upper bound is nevertheless below 0.01015 times that diameter, so it fails the macroscopic condition. The 8ce4 fixed-metric correction is a different world; this tube certificate has not been transferred to it. Fixed-metric convergence to the original solver tolerance also remains open.

## Completed public whole-word geometry

Public run [47740782134](https://github.com/Rogerhu12/math-research-public/actions/runs/47740782134), job 146371233397, completed successfully. Its entire scientific log has been read. After starting from 2ae230383d91c1b9c94bd78b558eb2e955c26323 it actually pulled main commit 65c43773a6d31a55316a99ac7e273f3ea43ab977; the immediate comparisons of all three README rules with the recorded base were empty.

The new cold literal world has SHA-256 126a7b79ccc4156ee436dad41a298d484222566c1573c69135177b178baa0157 and its full canonical metric has SHA-256 f7af6f8964cfca6669b8d5f1b12f6484ea0ea3d7934db944ecd2d3ec56e3c4be. They differ from the native ce3/e75 pair. All the following certificates were run on this actual public pair: full continuous relative Gram below 8.32110e-7, all-time embedding with all 8,192 degree cells accepted, exact nonzero enclosed-volume change, and the strict all-time material upper bound 203/20000.

For this same public world the 8,192 by 128 local boxes give diameter below 2.749993738579, curvature below 3.62, radius above .28003914971882 and azimuthal normal component below .017814445876. The complete pair process again returned 208,842 nodes, with 54,648 short-arc exclusions, 148,406 distance exclusions, 4,327 tangent exclusions and zero unresolved pairs. Its full-time reach is therefore at least .275 by the proof above.

The exact signed flux difference, divided by $4\pi^2$, is
$
-\frac{3980769653114461973085950920661065466294387588635626161409796123753424625098589571}
{260740604970814219042361048116400404614587954389239840081425977517360806369707098391474864128}.
$
Both endpoint fluxes are strictly negative, so their absolute values differ. This public certificate still excludes the requested macroscopic displacement for this word.

The root downloaded artifact 16025728148, verified complete ZIP SHA-256 2ae7f7c99b55d7b37e11f8bfae8bc05f0d076be002800dbfc67b8a89cd0b1864, and independently verified both NPZ identities. All generated arrays and logs remain runtime outputs.
