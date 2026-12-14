# Moving the derivative center is necessary even with a free metric on two original physical poses

**Proved by interval arithmetic.** Use the unscaled [142-piece sphere motion](./R940-the-entire-fixed-middle-motion-is-within-106-ppm-including-all-56-cubics-at-96-ppm.md) in its original material labels. In link units take
$$
 X_0=F(0),\qquad X_1=F(37.5),\qquad g=F(71)^*e .
$$
Thus $X_1$ is halfway along zero-based affine piece 37. Suppose $Y_i$ are arbitrary $C^1$ maps of this material sphere to space and
$$
 \max_{i=0,1}\sup \|dY_i-dX_i\|_{g\to e}\ \le Q\cdot10^{-6}.
$$
If $(1-\epsilon)h\le Y_i^*e\le(1+\epsilon)h$ for both maps and **any one** positive metric $h$, then

| $Q$ | Necessary lower bound for $10^6\epsilon$ |
|---:|---:|
| 360 | $>7.12350$ |
| 500 | $>5.08938$ |
| 700 | $>2.15152$ |
| 777.7 | $>1.00001$ |
| 800 | $>.66848$ |
| 821 | $>.35585$ |

Thus one ppm requires a derivative change above $.0007777$ in at least one input. Even the freedom to select $h$ cannot keep the [static correction test](./R940-independent-static-corrections-give-a-whole-motion-by-averaging-signed-distances-in-material-labels.md) at its old derivative centers. Below we show how to move the centers, including to fields that need not be exact differentials.

There is no restriction on positions, symmetry, curvature, embedding or the regularity of a connecting path. The result only concerns derivative changes of the indicated size at these two physical inputs. It cannot exclude a motion at larger derivative changes.

## Stress calculation for a moving target

Work in the original closed material octant $0\le v\le1$, $0\le\phi\le\pi/2$ up to the polar collapse. Write $\langle\cdot,\cdot\rangle$ for the Frobenius pairing. Each rectangle below uses one constant coordinate matrix
$$
 D=\mathrm{diag}(1/L,1/(C\rho)),\qquad
 \rho=1-(v_{\rm left}+v_{\rm right})/2 ,
$$
where $L$ and $C$ are the original length and perimeter factors. Let $A_i=[X_{i,v},X_{i,\phi}]D$, $G_i=A_i^\top A_i$ and let $G$ denote $g$ evaluated in this frame. Then
$$
 .999894\,G\le G_i\le 1.000106\,G .
$$
All integrals use $dv\,d\phi$. Rectangular means are denoted by brackets $[\ ]$.

To allow arbitrary corrections, average over the eight original mirror actions. If $S$ is a spatial sign change and $s$ the corresponding material action, set $H_{i,s}=S^{-1}Y_i\circ s-X_i$ and $Z_{i,s}=[H_{i,s,v},H_{i,s,\phi}]D$. The seed obeys $S^{-1}X_i\circ s=X_i$ and $g$ is invariant. Thus $Z_{i,s}^\top Z_{i,s}\le q^2 G$ where $q=Q\cdot10^{-6}$. Write bars for group averages. The averaged corrected tensors are
$$
 B_i=G_i+A_i^\top\overline Z_i+\overline Z_i^\top A_i+N_i,\qquad
 0\le N_i=\overline{Z_{i,s}^\top Z_{i,s}}\le q^2G .
$$
They are within relative $\epsilon$ of the same averaged pullback of $h$. They are also at most $(\sqrt{1.000106}+q)^2 G$ by the triangle inequality. Consequently
$$
 -\beta G\le B_0-B_1\le\beta G,\qquad
 \beta=\frac{2\epsilon}{1-\epsilon}(\sqrt{1.000106}+q)^2 .
$$

Use symmetric stresses affine in the two centered variables on each of the 240-panel rectangles $T$ and two independent continuous bilinear potentials $w_i$ on the original radial spans and 120 angular cells. Use both positive signs in
$$
 P_i=[w_{i,\phi},-w_{i,v}]D^{-T},\qquad R_i=2A_iT-P_i .
$$
The horizontal components of $w_i$ vanish on $v=0$, its first and third components on $\phi=0$ and its second and third components on $\phi=\pi/2$. This gives
$$
 \int\langle P_i,\overline Z_i\rangle=0
$$
by the rectangle argument of [the stress test](./R940-a-static-stress-test-for-the-whole-motion-with-the-focal-constraint-in-the-dual.md). In fact $\overline H_i$ is equivariant. Its nonzero components on each mirror edge pair only with tangential derivatives of potential components that vanish there. At the pole the vertical displacement is constant and the two vertical potential endpoint values agree. The matrix $D$ cancels before integration by parts, so its jumps are harmless.

For each rectangle of area $b$ use the weight $w=\mathrm{tr}\,G_0/.999894$ and $m=[w]$ and define three global numbers by summation over rectangles:
$$
 \begin{aligned}
 W&=10^6\sum b\,[\langle T,G_0-G_1\rangle],\\
 C_*&=\sum b\sum_{i=0,1}\sqrt{m[\|R_i\|_F^2]},\\
 M&=\sum b\,\sqrt{2m[w\|T\|_F^2]} .
 \end{aligned}
$$
Indeed $[\mathrm{tr}\,G]\le m$. The contribution of the two linear terms against $T$ after the potential cancellations is bounded by $q C_*$ by Cauchy-Schwarz on every rectangle. Since $-q^2G\le N_0-N_1\le q^2G$, its contribution is bounded by $q^2 M$, using $\|T\|_*\le\sqrt2\|T\|_F$, $\mathrm{tr}\,G\le w$ and weighted Cauchy-Schwarz. The same estimate with $\beta$ holds for the difference of the corrected tensors. Hence
$$
 W\le Q C_*+10^{-6}Q^2 M+10^6\beta M .
$$
For $z=(W-QC_*)/M-10^{-6}Q^2>0$ this forces
$$
 10^6\epsilon\ \ge\
     \frac{z}{2(\sqrt{1.000106}+q)^2+10^{-6}z}.                        \tag{1}
$$
Any verified upper bounds on $C_*,M$ and lower bound on $W$ in the positive range also suffice.

## Integrating the actual fields

Use [the integration script](https://github.com/Rogerhu12/math-research-public/blob/9424aafd78fdeda82096814ace436a752395694f/topics/visible-flex-new-mechanism/scripts/r940_enclosed_paired_derivative_cost_for_all_common_metrics_at_zero_and_thirty_seven_and_a_half.py) with [this workflow and the pinned inputs](https://github.com/Rogerhu12/math-research-public/blob/9424aafd78fdeda82096814ace436a752395694f/.github/workflows/angular-projection-at-seventeen-spheres.yml) in [run 49225778870](https://github.com/Rogerhu12/math-research-public/actions/runs/49225778870), job 151437722918. The two-potential binary-rational input has ordered binary64 SHA-256 d00a9337e1d49668dc1f4fbe2eba4c3a65bbb6ab7c2885d8825f19b1192fc06d. The integral summary SHA-256 is 70d688051279529b39a2027b3322232e667dadadc0d37effcd919b19c02ba77a. The run gives
$
 W>450.67327765017,\qquad
 C_*<.517908383085,\qquad M<18.36373539897 .
$
Substitution of these three outward constants in (1) with $\sqrt{1.000106}<1.000053$ gives the table, including the two intermediate tolerances. The earlier run 49224995938 with a constant stress per cell gave $C_*>1.58$, insufficient for $Q=360$. The following affine test reduces the residual cost.

The geometry source and parameters are the [certified first 43 pieces](./R940-the-repaired-first-and-last-43-pieces-are-within-106-ppm-of-the-frozen-middle.md). The workflow pins the geometry at c2e4c4d4e0121ecda5107a8783a4bd980c9c97e7 and verifies the same input hashes. First select the two potentials by a floating least-squares solve at $\mu=5000$ from the [paired numerical trial](../notes/R940-material-derivative-cost-of-the-physical-static-corrections.md). Thereafter each nodal value is taken as its exact binary rational and the boundary equalities are checked. Neither a conditioning estimate nor correctness of the least-squares solve is required for this choice.

The interval part uses 184-bit Arb arithmetic. On the 102 common radial spans and 240 angular panels, retain the contributions from the original control vertices 0, 37 and 38. The separate compact corrections act only at 32 and 41. Use the actual first vertex and the average of the next selected pair in physical space, with the original scale restored. On the final radial span multiply back the factor $1-v$ divided out by the source, then use the same constant cell factor $1/\rho$ on every span.

For each physical derivative and its Gram entries use the original angular Taylor enclosures and radial Bernstein coefficients. The normalized angular variable is $x\in[-1,1]$. For a term with coefficient in an interval $c\pm d$ multiplying $x^j$ the mean is enclosed by the midpoint term $c/(j+1)$ if $j$ is even, zero if odd, with error $d/(j+1)$ in **both** cases. The error estimate still holds for coefficients varying with $x$, including Taylor remainder coefficients after products. For the first and second angular moments increase the exponent by one or two. In the radial variable $s\in[0,1]$ the mean of each degree-$n$ Bernstein basis polynomial of index $l$ is $1/(n+1)$ and its mean after multiplication by $2s-1$ is
$$
                  (2l+1-n)/((n+1)(n+2)).
$$
After multiplication by $(2s-1)^2$ the mean is
$
 \frac{1}{n+1}\left(1-\frac{4(l+1)(n+1-l)}{(n+2)(n+3)}\right).
$
The stress entries are affine in $(2s-1,x)$ and the two columns of a potential test are affine in $s$ and $x$ respectively. Therefore all required means use only the six moments of total degree through two. This computes the two Gram means, $[A_i^\top P_i]$ and $[\|P_i\|_F^2]$ on real rectangles, including all within-cell variation.

Write $T$ by its entries $z=(T_{11},T_{12},T_{22})$. For the pointwise Gram entries $(a,b,c)$ the quadratic matrix for $\|2A_iT\|_F^2$ is
$$
 H_i=4\begin{pmatrix}a&b&0\\ b&a+c&b\\0&b&c\end{pmatrix}.
$$
For $J=A_i^\top P_i$ use $u_i=2(J_{11},J_{12}+J_{21},J_{22})$. Then
$$
       [\|R_i\|_F^2]=[z^\top H_i z]-2[u_i^\top z]+[\|P_i\|_F^2].
$$
The script chooses the nine affine coefficients of $z$ as midpoints from a nine-variable solve and evaluates this formula at that choice. Optimality of the stress is immaterial. Finally it sums with the actual cell areas and applies (1).

## How the centers may move

The [signed-distance gluing criterion](./R940-independent-static-corrections-give-a-whole-motion-by-averaging-signed-distances-in-material-labels.md) still works with an arbitrary common positive continuous metric $h$ in place of $g$ for the Gram and derivative tests, and with arbitrary continuous fields $U_t:TM\to\mathbb R^3$ in place of $dX_t$ in its derivative test. Keep the position test relative to $X_t$ and keep the original three mirror actions. In particular the derivative centers need not be integrable. The output spectral conclusion then uses $h$.

Indeed use $U_t$ for the derivative variance in the proof. It has rank two since its distance from each admissible differential is below $q_0=.00036$ in the $h$ norm and the latter has smallest singular value at least $\sqrt{1-\eta}$ for $\eta=.35\cdot10^{-6}$. Use the oriented normal of $U_t$ for the pointwise normal comparisons. Its projection onto each admissible tangent plane has norm at most $q_0/\sqrt{1-\eta}$. The orientation argument along the segment of differentials is unchanged, giving a normal chord below $.0003601$. No derivative of $U_t$ enters the construction, and the position and tube arguments still apply directly. All constants in the original output remain valid.

If both centers differ from their respective original derivatives by at most $\Delta$ in the original $g$ operator norm, the two Gram tests imply
$$
 \sqrt{1-\eta}\,|v|_h
 \le |dY_i v|\le (\sqrt{1.000106}+\Delta)|v|_g+q_0 |v|_h .
$$
Consequently the total derivative changes in the old metric are bounded by
$$
 \Delta+q_0\,\frac{\sqrt{1.000106}+\Delta}{\sqrt{1-\eta}-q_0}.
$$
At $\Delta=.0004605$ this is below $.000821$. The last row of the table then contradicts the $.35$ ppm input requirement. Thus the derivative center must move by more than $.0004605$ from the old differential on one of the two inputs for this version of the gluing criterion.
