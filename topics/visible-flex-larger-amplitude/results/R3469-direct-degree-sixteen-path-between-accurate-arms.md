# R3469. A direct degree-sixteen path between the two accurate arms

Fix R3473 with the R2698 metric. Use its main version with the original right arm before R3437. On the closed interval from $l=.6296171888430071$ to $r=.6597413646832804$ in binary64 use the following two polynomials instead of both attaching chords and the entire surviving middle piece. The new spectral price on the interval is below $.605575$ ppb. Thus the true maximum now occurs on piece 9 by R3433, R3509 and R3481 and lies in $(.84530155045914,.875010)$ ppb. In particular the actual full-motion price has decreased by more than $.00215866$ ppb from R3473, by its central witness. Without the independent R3433 field the same bridge on R3389 gives a true maximum in $(.87928050386469,.910908)$ and a decrease above $.05104103$ ppb by R3421.

**Endpoints and data.** At $l$ take the R3301 first added sextic at its full extension, and at $r$ the R3293 right arm at its exact end, before adding the next sextic. Denote these by $L,R$. In the six power rows use exact sums on the stored dyadic inputs for both the scalar clocks and the spline columns. Let $P$ be R2151. For $0\le j\le64$ let $t_j=l+(r-l)j/64$. On each half use the nine indices
$$
 j=32k+a,\quad k=0,1,\qquad a\in\{0,1,5,10,16,22,27,31,32\}.
$$
[Original fields](https://github.com/Rogerhu12/math-research-public/actions/runs/49196144270), artifact 16720834178. Let $X_k$ be the degree-eight position polynomial interpolating
$$
 P(t_j)+(1-j/64)(L-P(l))+(j/64)(R-P(r))+A_{553}Z_j
$$
on these labels. Use R3337's $[1229,768,92]$ convention for $A_{553}$. The first and last $Z_j$ vanish and $Z_{32}$ is shared.

[Intermediate corrections](https://github.com/Rogerhu12/math-research-public/actions/runs/49239855411), artifact 16739546009. Use local time $y=2(t-l)/(r-l)-k$. To $X_k$ add the degree-sixteen position polynomial taking value zero at all nine nodes $a/32$ and value $A_{553}U_{512k+i}$ at $i/512$ for
$$
 i=5,43,114,206,306,398,469,507 .
$$
The fields were fitted to the deviation of the original squared lengths from the interpolation of their nine nodal values. On the two held grids the old prices above 11 and 21 ppb on the respective halves fell below $.42623$ on both. The checks below use the exact assembled positions throughout the closed interval.

**Full Gram verification.** [Run 49267778022](https://github.com/Rogerhu12/math-research-public/actions/runs/49267778022). Convert the two interpolants and the linear endpoint terms to degree-sixteen Bernstein controls by replacing $y^j$ with $\binom{i}{j}/\binom{16}{j}$ at control $i$. Apply R3337's radial packing at scale $2^{84}$ on each of the 1278 shoulder and 834 disk cells per half. Tangent truncation and rounding errors on the controls are preserved by Bernstein averaging. Taking the time stride $(2d+1)367$ for retained radial degree $d$, form all degree-32 Gram controls by exact integer convolution, including the factors $\binom{16}i$ before multiplication. The sum of products at index $j$ is scaled by $\binom{32}j$. Subtract the initial Gram multiplied by that same binomial before any conversion.

After multiplying this difference by $2\cdot10^9$, let $C$ bound the largest absolute coefficient sum over radius and angle per scalar entry and time control, after division by the binomial. Use time nodes $(1-\cos(i\pi/80))/2$, $0\le i\le80$. At each node evaluate the 33 control combination with Bernstein weights exported with error at most $2^{-52}$ times their size plus $2^{-200}$. The arithmetic charge is $10^{-14}C+10^{-7}$ in the signed test. For the two-dimensional operator use the dot-product bound $\gamma_{33}=33u/(1-33u)$ with $u=2^{-53}$ since each term crosses at most one multiplication and 32 additions, followed by optional multiplication by $.8$ and addition of the reference. This gives less than $5\cdot10^{-15}C+5\cdot10^{-8}$ per entry including reference export, sufficient by the row-sum bound. The reported $C$ uses an added relative $10^{-10}$ and absolute $10^{-12}$.

Use R3337's signed check after deducting this additional charge. At a failing cell test again with the difference multiplied by $.8$. The signed test on the left half at multiplier $2\cdot10^9$ succeeds throughout with no relaxation. Its margins after both charges exceed $2.17446\cdot10^{-7}$ and $.618019$ in the two charts, with $C<16.106,4.392$. On the right half again every cell passes with no relaxation. The two margins exceed $1.01378\cdot10^{-7},.617839$ and $C<18.311,1.732$, respectively. The exact directional price polynomial has degree at most 32. The 81 time nodes give a reflected grid of 160 points, exactly five times that degree bound. Hence R3493 gives a time factor below $1.21115$ over each full half and all directions, even in the polar limit. The resulting price is below $.605575$ ppb.

**Geometry.** Use the R3321 three-variable proof for the complete positions with multiplier $3.02378$. Compare all 17 controls after subdivision into 32 equal panels of each half to $P$ at each panel midpoint in binary64. On the left half the stretch and signed margins exceed $.214372,.000100909$ on the shoulder and $.707399,.342799$ on the disk. The respective position and regular differential differences are below $.000288029,.001264244$ and $.000113247,.002679342$. On the right half the corresponding lower bounds are $.214289,.0000176128$ on the shoulder and $.707399,.321128$ on the disk and the upper bounds $.000297770,.001518067$ and $.000113953,.002674459$. As in R3157, compare to $P$ with the R2159 lower stretches $.22777,.86250$. With errors below $.0004,.0017,.0031$ in position and the two differential norms respectively, the normal distance stays below $.008$ along each spatial comparison. The R2694 support surplus at radius $.3308$ exceeds
$$
 .11476-.0004-(1.987947+2\cdot.3308)(.008)>.093 .
$$
This proves embedding and, with the signed curvature check, reach greater than $.3307$. The marked half-distance decreases from $.9467210120770000\ldots$ through $.9366081123932263\ldots$ to $.9265272994452218\ldots$, with the 16 forward differences multiplied by 16 in $(-.01012809,-.01009729)$ and $(-.01009730,-.01006386)$ on the two halves respectively. Continuity into spatial $C^2$, amplitude, all prescribed positions and their positive-time neighborhoods persist.

**Tighter continuous estimate.** On both halves each true scalar entry of $2\cdot10^9(G-g)$ has Bernstein controls bounded by $18.312$. Indeed each tangent component differs from its packed value by less than $5\cdot10^{-20}+50\cdot92\cdot2^{-84}<6\cdot10^{-20}$. Packed components have modulus below 10. The degree-32 controls of products are convex combinations of products of degree-16 controls. Thus even after scaling, restoring all tangent errors costs less than $10^{-6}$ per Gram entry, covered by the increase from $18.311$.

At any one certified time node, the whole-material signed inequalities give $g_t\le(1+.5\cdot10^{-9})g_0$. Combining this with the verified lower stretch gives initial stretch above $.214$ in the shoulder coordinates. On noncentral disk cells the geometry test multiplies the radial derivative by radius over midpoint, a factor below 2, so its stretch above $.707399$ still gives more than $.35$ in the Gram coordinates; the central cell already uses regular derivatives. Thus the same $.214$ lower bound holds on both charts. For one reference-unit direction the ppb controls consequently have modulus below $18.312/.214^2<400$. In R3517 the additive numerator bound scales linearly with $B$. This improves the full bridge estimate in ppb to
$$
 (.5+.00398\cdot400/352)/.908<.5557.
$$

**Scope.** This bridge uses the right endpoint before R3337 and R3441 and does not preserve their extra accurate portion inside the replacement interval. Retain the accurate arms of R3341 and R3293 with the later R3297 and R3345 octics for a combined drop above $.10108524$. R3373 and R3417 are disjoint and may also be inserted with their own connection bounds.

ZIP, report and array for each fit, then two chart reports per half, SHA-256

    ea7aa7c0fc5414ea0850c052ff1c3dc35837f56f3fbe1bf9193b8489dc36115b
    d82c8e6671ed7c24d573591d39becde67776a37f7630a71b76310efda695bce8
    f787c3360fec19b4dae10992f4688b4b5feb892c1ed20b1965fa92ac1c8b80b3
    05fda033d2e6c57434849f724a7be1b216597ee7fab8903106a7107a4f9f14b6
    655107f23736d6cf20daf3c4e3fdcb9e72f1a3fada249587c989c392c905cac1
    d001704ac53e55c9ddca5ca615f9bac26a9f354c0cb435547f045f133854f52e
    ab986b549e2c7c8ba8da7e119c05f89f77b1b41ac9f7a170bd1e97135fee9b06
    d5354f1c2924bfddd4b3607ef3fa166c29ed13d11ece28742ba416bc65b86cc5
    4fd8ad90055e0b46a996bdbb514ee6616ff99645c023f0bfeac3dacffdb78c45
    40a0fdf3c7830567bfb0f78f150e3192e701be494014d34b2626c20aa21fec42
