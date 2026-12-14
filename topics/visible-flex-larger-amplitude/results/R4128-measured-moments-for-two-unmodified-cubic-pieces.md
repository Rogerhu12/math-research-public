# R4128. Measured moments for two unmodified cubic pieces

Use R3732's final motion on 38 and 20. At each moving clock the prices in ppb are below $.431677,.421$ respectively. Use [49300299094](https://github.com/Rogerhu12/math-research-public/actions/runs/49300299094) and R4028's two parities on each piece. Keep its exterior and all strips whose largest reading after the first three entries of the 19-vector is at most $.361$. In R4028's formula this gives below $.421$, even with the B cost $.0149$. On each piece sort the other tuples (reading, strip number, left, right) decreasingly. Use three groups in cyclic order. This covers $672=224+224+224$ and $86=29+29+28$ additional strips.

Use R4084's compression and take four intervals in its pressure weights as in R3800. Instead of bounding the absolute second derivatives use the measured cosine tensors. Write $V,G$ for the numerator in ppb and denominator before interpolation, with $G$ independent of time. For each chart entry of the computed interpolating polynomial weight the absolute coefficients at indices $(i,j,k)$ in radius, quadrant sector and time quarter by
$$
 \frac{63}{262144}
 \left[(i\pi/X)^{10}+1.566(j\pi/Q)^{10}+1.566^2(k\pi/T)^{10}\right].
$$
Sum over the indices and three entries to give $H_V,H_G$. This bounds the operator error of ten-point interpolation from the values of each polynomial on uniform grids in its cosine angles with $X,Q,T$ panels. Indeed apply R3138 successively to the three angles, with even periodic continuation, using absolute row sum $<1.566$ by R3979 on the preceding axes. For a real symmetric triple the sum of its three absolute entries bounds its matrix norm.

On each grid filter in all three axes with R3138's single filter, multiplying each cosine mode by $1.75-.75\cos(i\pi/X)$ in radius and likewise in the other variables. Set $s$ to the smallest grid eigenvalue of the filtered $G$ and $p$ to the largest filtered absolute quotient, by the displayed Cholesky calculation in price4128. The convex representations on the three axes tensorize with identical weights on numerator and denominator. Thus at any point the jointly interpolated denominator in a chart unit direction is some $d\ge s$, with interpolated numerator absolutely at most $pd$. The bound is therefore
$$
 \frac{p s+H_V+.00029}{s-H_G-10^{-6}},
$$
since the corresponding expression with $d$ decreases. Use $(18,28,48)$ or $(36,64,96)$, $(56,92,180)$ wherever these improve the first. All branches have $s-H_G>.02$ by the run. The grid here evaluates the interpolating polynomial itself, so its arithmetic cost is separate from any trigonometric interpolation error of the physical functions.

Apply R4084 through the time interpolation nodes but retain the following smaller numerator allowance. Keep $.00012$ for uniform pre-interpolation errors, $10^{-5}$ for R3964's angular dilation, and $10^{-6}$ for aliases. At a node each pressure column before its time combination has component evaluation error at most $4\cdot10^{-8}$ in nanounits by R3740. The pressure row has absolute sum below $4.51$. Its computation adds less than $2\cdot10^{-9}$ per component including accumulation. Indeed for four intervals the interior second derivatives in unit knot coordinates are the two outer second differences for indices one and three, and six times the middle difference minus these two, divided by four, at index two. Use linear extrapolation for the two end rows. Thus each entry has magnitude below 16. For the five cardinal entries together an error below $10^{-12}$ follows by 40 roundings on these entries with $0\le t\le1$. Multiply by 1050 per raw entry as in R3740. Therefore allow $\sqrt6(1+4.51)\cdot4.2\cdot10^{-8}$ in combined Frobenius error for moving and initial pressure.

The Chebyshev time factors for the unperturbed motion are now taken from Arb with error below $2\cdot10^{-16}$. The other phases and powers use R3800. Allow $10^{-13}$ times coefficient mass through the three matrix multiplications. Indeed these have lengths at most $166,17,33$, even budgeting two roundings per term and 100 further roundings on powers and phases. For either tangent this gives $2\cdot10^{-11}$ including all entries, and for the packed Gram data $10^{-8}$. The actual pressure differential has norm below $1300$ in nanounits by GLOBAL_PRESSURE_JET in R3924 and R3524. With unperturbed tangent norm at most three the nodal price error including both squares and additions is below
$$
 6\sqrt6(5.51)(4.2\cdot10^{-8})+4(1300)(2\cdot10^{-11})+10^{-7}<.000004 .
$$
Use R4084's product of three cardinal norms below 28. Thus $.00029$ leaves over $.000045$ for postprocessing.

Postprocessing uses three cosine transforms with row sums below $2.01$ and lengths at most 33. For the time transform its exact inverse has row sums at most 33. Since the reported transform is below six per entry, the input is below 200 by the inverse applied to the output with rounding error below $10^{-13}$ times input maximum. This costs below $10^{-7}$ on reconstruction. The measured time coefficients before the space transforms have entries below six. Each further forward transform has absolute rounding below $10^{-12}$ per coefficient including the tabulation from Arb, using at most 80 roundings and row sums. Each tensor has at most $33\cdot17\cdot25$ modes and filtered evaluation multiplies absolute sums by at most $2.5^3$. Even using $6(2.01)^2$ per numerator coefficient and 200 roundings on each filtered evaluation path, the summed grid error from that evaluation is below $.000001$. The corresponding cost on $G$ with 425 modes, amplification $2.5^2$ and input entries below four is below $10^{-8}$. For the quotient no accuracy assumption on the Cholesky proposal is needed. The run checks both $pG\pm V$ on the filtered data directly by the smaller eigenvalue formula, obtaining at least $-10^{-9}$ on computed values of entries below 80. Their intrinsic sign-test roundoff is below $10^{-10}$. The positive moments require relative enlargement below $10^{-9}$ with fewer than 50000 operations along each sum. All these errors fit the remaining allowance at $p<8$. For the denominator $G$ also use R3800 before the $10^{-6}$ deduction, allowing $10^{-7}$ within it for this grid step.

Finally add $10^{-7}$ and apply R3580. FINAL_CUBIC gives bounds below $.431669,.431677,.431673$ on 38 and $.411935,.411935,.411933$ on 20.

SHA-256

    ccb3e930b785114bc3baacbd1cf1bf42846971db96a3775df9a0f375d6abec64
    f22e026a4ff80c90d14d4c1fa91f869514d7feb7b27c33542d13c2524016f15d
    dce2a43e77a2da455e206e3f81e2043fe2670966cd926d7093ab86819d7408c9
    8410e56b31ff1e2f6c840af57694d66ae06f394f4c4bfdbf9e7b649938716e9f
    d9ba7225f67c31773b7cc298060d8dc65fb302e68098f5d426a2454e30ca4fde
    a0652ed69bd72819aa4b20336c0b7284fa7a49ddb84d337299a8c9aad354f9f9
