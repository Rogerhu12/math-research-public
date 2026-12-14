# R3944. The projected change of second form under a common normal displacement

Apply R3868, with the common height carried throughout. Relative to the pressure reference, twice the common height times the change of second form costs below 2.834 ppb. Use [49272255557](https://github.com/Rogerhu12/math-research-public/actions/runs/49272255557) on the three native slabs, fourth variant in each. Only the shoulder supporting the graph enters.

Use R3936 and R3940 on each native radial cell. Take all correction bounds covering the cell and add the uniform pressure bounds $(1.2\cdot10^{-6},3.2\cdot10^{-7},.00068,.000093,.000026)$ in order $x,q,xx,xq,qq$, by GLOBAL_PRESSURE_JET of [49267778056](https://github.com/Rogerhu12/math-research-public/actions/runs/49267778056) on the 60 exteriors, and R3524 with R3620 divided by 128 on 36 and 37. Use the spectral bounds separately on initial, moving and difference terms, and add the two correction bounds in absolute value for a difference. Take H from R4131 over all closed height rectangles touching the native cell. Where $10^9 |H|\le .066$ use $2(.066)6.0477$ by the curvature cap and R3848.

Split radius at most $.001$ wide, angle into 576 intervals per quadrant. Fix a frame by the inverse Cholesky factor of the native initial Gram at the center. To obtain first derivatives throughout use the center with pure Taylor bounds $h_x M_x+h_q M_q$ where $h$ denotes a half-width and $M$ bounds the respective derivatives. For second derivatives use the four corners with linear interpolation in each axis, so the reserve is $(h_x^2M_{xx}+h_q^2M_{qq})/2$. For each bound sum absolute harmonic and polynomial coefficients per Cartesian entry before Euclidean summation, taking each native time control separately. For a moving minus initial bound subtract the initial coefficients first. In the frame apply absolute entries of the congruence, taking Frobenius norm for first derivatives and the larger eigenvalue of the matrix of nonnegative entry bounds for second derivatives. Write $d_i,q_i$ for the first and second reserves including the corrections above, $i=0,1$, and $q_s$ for the difference reserve.

Use the positive rational Bernstein weights for the native motion on 16 equal subdivisions of each slab by de Casteljau. At the spatial center take the oriented cross-product normal of the mean of the 26 transformed tangent controls as test normal $n_1$. Take the single center normal $n_0$ initially. The true transformed least stretches are above $\ell=1-d_0-10^{-6}$ by R3848. For the moving normal add to $d_1$ the maximum Euclidean norm of each center tangent control applied to $n_1$. With this adjusted value $u_1$ and $u_0=d_0$, normal distances are at most
$$
 e_i=s_i\sqrt{2/(1+\sqrt{1-s_i^2})},\qquad s_i=u_i/\ell.
$$
Indeed the sine of the angle is bounded by $s_i$, by restriction to the orthogonal complement of the true normal. Use distance two unless the center-to-mean deviation of every tangent control plus $d_i$ is below $\ell$, which guarantees the acute orientation by nonsingularity along the matrix segment. Use two also for $s_i\ge1$.

Project the four second derivative corner tensors onto the corresponding test normals. Take the norm of their projected difference, maximizing over corners and moving time controls. This bounds the interpolated difference by positivity. Add
$$
 \min(q_0+q_1,\ q_s+q_0(|n_1-n_0|+e_0+e_1))
 +\sum_i\min(e_i B_i,\ e_i A_i+e_i^2B_i/2).
$$
Here $B_i$ is the maximum Frobenius norm of a corner tensor in the frame and $A_i$ that of its part orthogonal to $n_i$. Indeed the two reserve terms are projected onto the true normals and their difference uses the common interpolation weights. For each corner tensor the difference of the true normal and the test normal has component along $n_i$ of magnitude at most $e_i^2/2$. Divide by $\ell^2$, take the smaller of this bound and $6.0477$, then multiply by $2\cdot10^9 |H|$.

For arithmetic use the measured triangular factors as the actual frames. [49275254854](https://github.com/Rogerhu12/math-research-public/actions/runs/49275254854) checks the same 2513 spatial rows on each slab. Frame entries are below six, initial center Gram error below $10^{-14}$, center tangent control entries below $1.001$, moving mean cross lengths above $.999$, and $d_0,d_1$ below $.017,.020$. Adding both to the maximum center-to-mean deviation gives below $.049$, so the orientation and all denominators have strict slack. All native coefficient caps used for the spatial extensions are below 6113.

The native first derivative coefficient mass per entry is below $3.1$. Use the R3459 exports with 26 angular terms and six powers, and R4131 on H. Each extra derivative multiplies the mass by at most $5/.0038$ (or 25 in angle). For the absolute sums of third extra derivatives, round relative to the **differentiated** masses. A difference of two coefficients costs at most the sum of their separate errors. This error is multiplied by at most $h_x^2/2$ for three radial derivatives, or $h_q^2/2$ when the last two are angular. Even $10^3$ binary64 roundings on
$$
 2(3.1)\sqrt3\,(5/.0038)^3(.00051)^2
$$
cost below $10^{-8}$. Positive subdivision weights use fewer than 200 roundings and relative error below $10^{-13}$. Thus first jets after the frame have error below $10^{-9}$ and the framed corner tensors below $.000002$, using $10^3$ roundings on the mass $3.1(5/.0038)$ per entry and row sums below 12. The additions $10^{-7}$ in the derivative bounds and $10^{-6}$ in the least stretch therefore suffice. Normalization of the measured cross products incurs less than $10^{-12}$ against the measured tangents by the frame checks. Even using the computed test normals directly, the measured normal projections of the center derivatives are covered by their $10^{-7}$ reserve. Even the entry mass bound $3.1(5/.0038)12^2$ gives framed tensor norm below $3\cdot10^6$. Thus $.0002$ covers corner errors, direct projections, normal roundings and final arithmetic including division. The three fourth-variant maxima before this addition are below $2.34218,2.67287,2.83337$.

The remaining normal square in R3868 costs below $.000000004$ ppb using the curvature bound twice. Consequently R3848 gives a full price below $3.81$ ppb after replacing the initial metric ($2\cdot10^{-6}$ relative allowance suffices by R4131) and choosing the fixed smoothing in R3868. This sharpens its upper bound on the same motion.

SHA-256

    c8d825a87fea82e9b3ca67994eac541133a101238308f852c53a6079334202a8
    2f663c39bc9605bc26cc1cd8d792cf8389d3d689c9d3775fc7e4c6f887cdd758
    2317f5a31d899ef9275608d91cd65803b608238afbe13653fc65dc7391c94862
    bfa45ba723a64119314f1e21644ed34941d297ae6c61d8c6d6e7d1184d12bb29
