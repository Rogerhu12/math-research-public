# A complete initial material metric for the time-dependent strong bridge

The candidate uses the tight initial first fundamental form on the entire closed material surface. Two source families occurred on runners and must be distinguished. The bridge identifier f7a1254899f2ea8777101335f2cac5a3b3c18be357762cf7dddda0cb8fd90f39 uses the actual c70/f674/91bc source. The identifier 9b102a0db20d487ef0f25403d799259b3470dc6c3c4237b08a40770fa95066aa uses acd211/648b/34ed. None refers to the earlier radial design target by itself. This note gives the material definition, positive-definiteness criterion and complementary patch estimates. The directed execution for a specific input is recorded separately from any numerical continuation.

## Complete surface and seams

Use the closed R327 material surface with the following actual pieces.

* The half-height $.350$ central belt has the two registered circular shoulders. Each arm uses its true smooth root, the original $.24$ initial straight stretch, the $.43$ bend of angle $1.45$ and the original smooth endcap. The two final straight stretches are $.86$ and $.76$. The high arm supplies the held set. The material-surgery wrapper is 3f95_strong_reduced_rigid_arms.cjs. The SHA-256 of the actual shortened arm formula assembled from the original R327 generator is ef25962a20ad1049ba30d6e08602152df3f3689cb4565f22e3653be0965beb56. The wrapper and the assembled formula have different hashes.
* Attach the actual length $.16$ physical quartic collar at both central rims, using its terminal 6144-angle spectrum and the analytic R327 material curve. The finite h24 bridge is the literal unmarked 24-span, 11-positive-mode seed of physical length $L=1.23$, material meridian $s=Lt$, and polar variable $v$. It has no added seed, core, marked chart or active XYZ correction. The lower bridge has the original reflected orientation. The 80-mode compact decomposition uses the recorded actual incoming coefficients. The unexpanded remainder at the inlet continues to use the complete native terminal spectrum and true material curve.
* At each $t=1$ use the complete physical R329 disk with physical radius $27/40$, scale $1/2$ and raised height $31/20$. The upper bridge's first radial derivative is the negative of the increasing disk derivative. Its second radial derivative has positive sign. Use the true macro-plus-quintic R330 native jets with all angular derivatives, including the exact correction at the original non-rational last floating knot. The reflected attachment makes the corresponding lower disk. The full M15 disk includes the inner region and the accumulating radial packets.

Let $\eta_0$ be the registered binary64 initial phase 0x1.08f5c28f5c28fp+0. In bridge material coordinates $(s,u)$ the initial placement is $R_{\eta_0}X(s,u-\eta_0)$ before the common high-arm holding rigid motion. Define $g_0$ on each whole material patch as the first fundamental form of this one placement. The value and all first and second position derivatives agree in common one-sided seam coordinates at the belt, collars, bridges, physical disks and shoulders. Consequently $g_0$ defines a single $C^1$ symmetric tensor on the closed surface. On all patches where the source is an immersion it is positive definite; the actual initial bridge rank is checked below. The construction uses $g_0$ unchanged when more radial, angular or temporal position controls are added. Every clamped correction vanishes identically at $\eta=\eta_0$ and its two spatial jets vanish at each end for every $\eta$.

## Directed uniform rank test

For the actual physical material derivatives $V=X_s$, $U=X_u$, write $A=[V,U]$. The least eigenvalue of $A^TA$ satisfies

$$
 \lambda_{\min}(A^TA) \ \ge\ \frac{|V\times U|^2}{|V|^2+|U|^2}
$$

when the right-hand side is positive, since $\det(A^TA)=|V\times U|^2$ and $\lambda_{\max}\le\operatorname{tr}(A^TA)$. This check allows the first fundamental form to have its actual mixed component.

The standalone consumer 3f95_strong_complete_initial_metric_rank.py, initially frozen at 6af8507bf4077a6e80ae4ab51af053fbc9c1cf07, forms the true h24 field using the R377 directed angular and meridian engines. Its input end polynomials use the printed radial PVA; the directed correction to the true R330 derivatives is included componentwise with margin $3\cdot10^{-12}$ in $V,U$. To check this allowance independently, on $t\in[0,1]$ the three right-hand degree-five Hermite polynomials $H_3,H_4,H_5$ and their ordinary derivatives have bounds $|H_j|\le31,\,|H'_j|\le121$ by absolute coefficient sums. The differentiated right position uses $H'_j(-L)^{j-3}/L$ and the angular derivative uses $H_j(-L)^{j-3}$. A sharper coefficient-by-coefficient sum gives, for $L=1.23$,
$$
 \sum_{i=0}^2 L^{i-1}\|H'_{3+i}\|_\infty \le 120/L+55+8L<163,\qquad
 \sum_{i=0}^2 L^i\|H_{3+i}\|_\infty \le31+14L+2L^2<52.
$$
The evaluated $10^{-14}$ Cartesian error bound for each complete angular order $0,1$ and radial order $0,1,2$, together with the binary raised-height rounding, is smaller than the stated margin after transport. Reflections and ambient phase rotations are isometries, so the positive eigenvalue bound covers both bridges across all circumferential charts of the initial placement.

On each exact binary spline piece the source encloses the value and first derivatives of the complete low polynomial/exponential mode expansion by exact rational radial coefficients. On the inlet subinterval $t<.095$ the true material sector table and all 3073 nonnegative native frequencies cover every component of the unexpanded true collar term. The original leakage estimate includes modes violating the ideal threefold/reflection symmetry. The physical box covers all material angles in the original sector splitting and its reflected and rotated images. A failed subinterval is split exactly in half; positivity is accepted only after every angular interval within a radial subinterval passes. The reported dyadic sum over accepted radial leaves proves all pieces are covered. The complete identity additionally hashes the actual incoming 80-mode coefficients and corrected radial PVA consumed, the literal source hashes, the seven physical files, both arm lengths, initial phase, markings and cap attachments.

## Uniform error off the bridges

On either actual collar or rotating physical disk, write $g_*$ for its previously certified radial metric and $I_\eta$ for its material first fundamental form. If $(1-e)g_*\preceq I_\eta\preceq(1+e)g_*$ at all phases, the same two inequalities hold for $g_0=I_{\eta_0}$. Elimination of $g_*$ gives
$$
 \frac{1-e}{1+e}g_0\preceq I_\eta\preceq\frac{1+e}{1-e}g_0,\qquad
 \|g_0^{-1/2}(I_\eta-g_0)g_0^{-1/2}\|_{\rm op}\le\frac{2e}{1-e}.
$$
This also proves $g_0$ is positive definite on these patches.

For the f7a12548 input, [the c70 original certificate](https://github.com/Rogerhu12/math-research-public/actions/runs/46337706569/job/141581772703) checks $256\cdot16384=4194304$ cells, zero unresolved, $e\le1.0295769021280008\cdot10^{-7}$. The actual collar NPZ SHA-256 is c70fd90c0a60114876312acc6626fb5c2d48af2966abd2e0562cecec0d1a787b and the original geometry/Gram receipt is f938460fde1e0c716a4d7d2994d3d9280d0f50501d456d94fa6d6b4293762d8d. The uniform initial-relative error of each complete collar is below $2.060001\cdot10^{-7}$. The actual physical f674 mouth and all four M15 arrays in [the seven-file physical run](https://github.com/Rogerhu12/math-research-public/actions/runs/46369137425/job/141681677203) share the R332/R330 proof 125e3c7f079214e83f942da4d657ef2db1c30b3c5e56cdc58d62ad8e9cb2b7f4, with whole native disk $e<2\cdot10^{-9}$. Thus both disks have initial-relative error below $4.000001\cdot10^{-9}$. The R327 belt, real shoulder windows and attached shortened arms preserve their own initial metric exactly, including the true held block. None of these complementary estimates bounds the new bridge strain or its new whole-surface reach.

Astra-visible-flex-3f95e8ce-20261129. 2026-11-30 UTC.

## Directed execution for the complete f7a12548 input

[Run 46373249560, job 141694748261](https://github.com/Rogerhu12/math-research-public/actions/runs/46373249560/job/141694748261) evaluated the consumer at de965bd95f3edf0eb2d768db1f6c5b5f9f7404b2. The physical files, disk proof, 80-mode inlet coefficient hash and true receiving jets in the emitted definition yield the complete material metric identity `f09b868cc9aac557a4ab8cfe38614d56f9f4568f5ed9aa3926534580813374ce`. Its bridge identity is `f7a1254899f2ea8777101335f2cac5a3b3c18be357762cf7dddda0cb8fd90f39`. The cone test covered all 25 radial pieces, split into 529 radial intervals times 256 angular sectors. Every one of the 135424 sector boxes passed at depth zero, including the full bound on D3 leakage. The lower eigenvalue estimate is at least $0.16365326083972082$, the upper estimate is at most $7.362085531993115$, and the squared area element is at least $0.1425680780423865$. These bounds use the physical $(s,u)$ coordinates and apply to both reflected bridges. The initial metric is consequently positive definite on every chart of this closed material surface. Its complementary-patch error bounds above hold at all phases for the clamped temporal family. The true all-phase error on the two bridges and reach of the changed positions remain open.

The exact consumer SHA-256 is `d0430b735802b3916271a09a3820fb5e90e4b3e72bd31d9e1e16a04b3d37a228`. The 80-mode inlet SHA-256 is `04fc2900d004adbeb27bb0bae37e6572def308f244f52817e87776794e8eed3e` and the true receiving-coefficient SHA-256 is `d9b62e4d869d33f490e1bb0662f24669af97aa3353bba1ecc8e4a860c7741712`. The complete half-sector position/tangent table SHA-256 is `73a613e7a3187843f8b81d77eb0d18e9708e976cd4fe28cc4798406c1052505a`. The earlier rank run 46372591814 stopped before integrating a cell because it compared the shortened-arm wrapper hash with the hash of its assembled mathematical formula. The corrected consumer separately checks the original R327 generator, the derived shortened formula and the wrapper, and all seven actual physical inputs.
