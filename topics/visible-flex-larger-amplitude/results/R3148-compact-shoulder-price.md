# R3148. A direct continuum price for a nonuniform Cartesian update on the 393 clock

Use the R3116 unscaled $P$, $g_*=F_0^*e$ and R3124 level 2 at full strength. Take its actual compact Cartesian field $U$ times the linear hat $h(t)$ at knot 19 of the 393 clock. The new position is $Y=P+hU$. The following test is on
$$
 K=[t_{18},t_{20}]\times [0,3]\times [0,\pi/2],
$$
including all material directions. The reflected copies cover the entire support. On its complement $Y=P$ with the same spatial differential. In particular no estimate of polar division or of the inverse collar map enters here. R3124 supplies the full reach, both endpoints and displacements independently of the following metric calculation.

## Relative Gram on compact patches

Use each of the two physical clock intervals, all 72 angular spans, and all radial subintervals obtained from the original shoulder pieces, three correction layers, R3124 stored radial knots and the cutoffs at $.12,.24,2.2,3$. Let $W$ be a fixed symmetric matrix on one such product. The program chooses the binary entries from the inverse square root at the spatial middle node. No exact square root property is needed. Form
$$
 C=Wg_*W-I,\qquad D=10^9 W(Y^*e-g_*)W,\qquad V_\pm=\pm D-\tau C,
 \qquad \tau=1.49.
$$
If $\|C\|\le k<1$ and $\lambda_{\max}(V_\pm)\le m$, the corresponding sign of the relative error in ppb is bounded by
$$
 \tau+\frac{m-\tau}{1-k}\quad(m\ge\tau),\qquad
 \tau+\frac{m-\tau}{1+k}\quad(m<\tau).
$$
In fact $W$ is then invertible, and the excess over $\tau$ divides by the directional value of $I+C$. This comparison uses the full tensor, so no net of tangent directions is involved.

## Three finite cosine projections

For any scalar, vector or symmetric matrix function on $[-1,1]$, put $x=\cos\theta$. With $0<d<n$ sample at $\theta_i=i\pi/n$. The projection uses $0\le j<n$, with coefficients
$$
 a_j=\frac2n\,\gamma_j\min\{1,(n-j)/(n-d)\}
 \sum_{i=0}^n{}' f(x_i)\cos(j\theta_i),
 \qquad \gamma_0=1/2,\quad \gamma_j=1\ (j>0).
$$
Here the prime gives both endpoint samples half weight. This de la Vallée Poussin mean of the cosine expansions reproduces every polynomial through degree $d$. To bound its norm take the largest absolute row sum of the map from samples to values at the $8n+1$ nodes $i\pi/(8n)$, then multiply by $\sec(\pi/16)$ with outward reserve. Indeed each scalar sample list of unit maximum gives a cosine polynomial of degree at most $n-1$. The trigonometric norm inequality applies, and the same bound follows in any real norm by duality. Take the product $L$ of these bounds for the three axes.

Use the time coordinate $1-2u$, the radial coordinate affinely mapping the strip onto $[-1,1]$, and the angular coordinate affinely mapping the **single spline span in longitude** onto $[-1,1]$, oriented from $1$ to $-1$. Thus longitude itself is a cosine-affine function of the new angle. The sample counts and reproduced degrees $(n,d)$ are
$$
 (16,12),\qquad (d_r+4,d_r),\qquad (36,28).
$$
The first is exact for the Gram by the physical clock. Use the R2300 radial truncation on the coframe with degree at least eight, taking twice this degree for $d_r$. The tensor field on the strip has degree at most eight after its quintic cutoff, including derivatives. We interpret the taper with exact endpoints $11/5,3$. Where the binary64 approximation to $11/5$ is used for splitting, the tiny crossing interval has length below $2\cdot10^{-16}$. The derivative discrepancy of the two extended cutoff polynomials there is below $4\cdot10^{-30}$. This is covered by the coframe reserves. Evaluate the tensor directly by clamped cubic basis recursion with the exact R3124 reflected control rule.

After radial truncation, products of uncorrected coframes have angular frequency at most 256. A product with the new field is a polynomial of angular degree at most three times a harmonic of frequency at most 128. Products of two added terms have angular degree at most six. For a frequency $m$ on a span of width $\pi/144$, degree $s-1$ interpolation at the $s$ Chebyshev zeros has scalar sine or cosine error at most
$$
 2(m\pi/576)^s/s!
$$
by the monic nodal polynomial and the derivative remainder. Use $s=29$ for the first products, $s=26$ in the mixed terms before multiplying by the angular cubic, and keep the last products exactly. This interpolation is an existence bound only. It supplies a function of the three reproduced degrees.

Here are details on the small error charges. The program checks Fourier mass below 32 per coframe component at the time and radial nodes, frame Frobenius norm below 40, and absolute tensor contraction load below $.0001$. Using $m=256$ or 128 respectively, six coframe components and both Grams, the angular approximation charge on $D$ at those time and radial nodes is below $2\cdot10^{-10}$ ppb uniformly in angle. The mixed term uses the global R3124 first derivative bound. The approximation defect between nodes is a polynomial in time and radius and extends by the two usual secants with product below 40. The projected nodal charge is multiplied by $L$ in the same way as any other evaluation error. The charge on $C$ uses only the reference Gram and omits $10^9$.

Use the R3096 node arithmetic with 320-bit Arb for basis and trigonometric values, eight-term blocks accumulated in extended precision for the Fourier evaluation, and extended precision for the Gram subtraction before congruence. The angular trigonometric recurrence restarts every twelve modes and every conversion checks $2^{-52}|x|+2^{-135}$. For the added field each basis product and two contractions of length four cost at most $10^{-14}$ times their absolute load plus $10^{-25}$ at the coframe. The script adds $10^{-17}$ and $1.3\cdot10^{-16}$ times the computed tangent stack norm for this and the final addition. The old coframe errors $e_0,e_f$ contribute with $r_i=2.45\|W\|_F e_i$ through $2s_i r_i+r_i^2$, where $s_i$ bounds the respective preconditioned coframe operator norm. The old R3096 reference error is included separately in $C$. The unit estimates $s_i$ use the bound $k$ and the check that every entry of the computed $D$ has modulus below 40 ppb.

## Maximizing a reconstructed matrix

For a cosine polynomial with matrix coefficients $A_{ijk}$, a first bound on its maximum eigenvalue is the largest eigenvalue of $A_{000}$ plus the sum of the operator norms of all remaining coefficients. This also gives the reference norm bound $k$ by using the operator norm for the constant. If needed, evaluate the polynomial on the product of cosine grids. On a subgrid of refinement factor $r$, charge
$$
 \frac{\pi^2}{8r^2}\sum_{ijk}\left(
 \frac{i^2}{n_t^2}+\frac{j^2}{n_r^2}+\frac{k^2}{n_q^2}
 \right)\|A_{ijk}\| .
$$
Each sum bounds one pure second derivative times the squared spacing divided by eight. The sum of the costs suffices by telescoping the linear interpolations, each of norm one. Apply first to scalar unit Rayleigh tests and then take the supremum. The program refines only necessary tiles by factors $2,4,8,16$ and retains earlier bounds when stronger. The uniform reconstruction error is restored once per estimate, without differentiating the omitted terms.

The projection row sums get $10^{-10}$ reserve before taking products. Beyond propagated node errors the calculation includes $10^{-6}$ for $k$, $10^{-5}$ ppb for the reconstructed signed bound and $10^{-6}$ ppb after division. For example the three forward contractions have absolute row sums at most two each, lengths at most $17,81,37$ and input component maxima below 40. The error of one fitted component from rounded cosine matrices, weights and these contractions is below $2\cdot10^{-11}$ per coefficient. There are fewer than $47000$ coefficients. The reverse evaluation with matrix entries bounded by one has error below $10^{-12}$ times the absolute coefficient sum plus $10^{-10}$, using the same lengths. These allowances also cover the short eigenvalue formulas, positive sums of norms and angular approximation extension.

## A strict improvement on the whole support and no increase elsewhere

The [verifier](https://github.com/Rogerhu12/math-research-public/commit/792fa9b6008a432ded435e99b3a72f6a072c064d) in [run 49069768124](https://github.com/Rogerhu12/math-research-public/actions/runs/49069768124/job/150940357000) covers all 712 common radial subintervals, all 72 angular spans and both closed clock intervals. Its signed estimates combined give the following upper bounds in ppb.

Interval | Whole support of the physical update on this interval
---|---:
$[t_{18},t_{19}]$ | 1.491775461
$[t_{19},t_{20}]$ | 1.491770603

The [R2300 point test](https://github.com/Rogerhu12/math-research-public/actions/runs/48995238459/job/150698750186) on the unmodified $P$ gives a lower bound $1.49281027626$ ppb at the exact knot $t_{19}=.0133805901580126$ and $(x,q)=(.023188143078557245,.2630912411596668)$, using the binary64 inputs. This point is in $K$. Hence on $K$ and its reflected copies the decrease of the **actual** maximum exceeds $.0010348$ ppb. On their complement no error changes. The global error is consequently nonincreasing and still below $2.03454379$ ppb. Global strict decrease needs a bound on the unchanged part.

There is also an all-step and native version. Let $P_0=F+C_{393}$ as in R3116 and write $Z=(1-\lambda)P+\lambda P_0$ with any continuous $0\le\lambda(t)\le1$. The same witness works, since $P$ and $P_0$ agree at the knots. On this region the corrected $P+hU$ has differential norm below $\sqrt{1+1.492\cdot10^{-9}}$ on initial unit vectors. Passing to $Z+hU$ costs less than $.000166$ ppb by the R3104 differential remainder below $8.289\cdot10^{-14}$. Let $E_K$ denote the peak restricted to the whole closed region including its reflections. For $0\le w\le1$,
$$
 E_K(Z+whU)\le E_K(Z)-.000859 w .
$$
Indeed interpolation of squared lengths subtracts the variance. In ppb it costs at most $.0000094 w(1-w)$ on the contracting side by the R3124 level 2 differential bound $9.689\cdot10^{-8}$ and the factor $1.00001$ to convert to initial unit vectors. On the expanding side it helps. Use the corrected bound $1.491775461+.000166$ and the common lower witness. When $Z=P$ the coefficient of $w$ can be increased to $.0010254$.

All these motions retain the R3116 endpoint positions and hence the material and image displacement bounds. For their geometry use R3128's uniform curvature bound $3.024231$ and the R3124 test with $d<9.689\cdot10^{-8}$ and $h_{\rm Hess}<2.036\cdot10^{-5}$ on the shoulder. The covariant vector Hessian bound $3.2$ holds by convexity using R3116 and R3104. The resulting curvature bound is below $3.02426$. The R3124 support argument gives reach above $.330655>D_0/10$ throughout. Thus every partial step preserves the full geometry, and the actual whole-sphere whole-time peak never exceeds the starting $E(Z)$.

Artifact 16661201085 contains `compact-hat-certified.json` with SHA-256 `f393dbc032ec40e003eb28466432f8274d7267b2de45bc9e2f23de2d6cff7f16`. The physical field is exactly the R3124 array with SHA-256 `d4aa203cc62b0b61214eb2d69c2f9c887d9286fac9f4849a602e076937068a1f`.
