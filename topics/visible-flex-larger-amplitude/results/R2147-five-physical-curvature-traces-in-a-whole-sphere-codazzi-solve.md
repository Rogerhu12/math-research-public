# R2147. Five actual fixed-input curvature traces in a whole-sphere Codazzi solve

**Numerical test on the original R2118 initial sphere.** At the same five physical times, three nested global spaces of 13, 29 and 54 vector fields reduce the largest independently tested normalized Gauss moment at the endpoint from $.162814$ to $.074334$ to $.028367$. Their largest residual against an unused Codazzi test field falls from $.786074$ to $.151515$ to $.036160$. The finest endpoint pointwise Gauss residual is still $1.2860$, and the candidate principal-curvature norm reaches $3.2824$. These are responses of finite second-form fields on the original metric. They do not provide reconstructed positions or certify a tube. [R2118](R2118-one-ppm-on-a-single-thick-closed-motion.md) · [Whole-sphere reconstruction](R2139-reconstructing-whole-sphere-maps-from-one-nonzero-gauss-residual.md) · [Weak-moment criterion](R2143-weak-gauss-moments-for-global-positions-and-curvature.md)

## Common physical input and finite response

Use the R2118 material parameters, initial embedding $P_0$, its actual $g_0$ and its initial second form $B_0$ throughout. Choose the outward normal and the sign of R2139. At each $t=0,1/4,1/2,3/4,1$ evaluate the six actual position jets of $P_t$. Let $\mathcal B_t$ be its physical second fundamental form in the original material coordinate indices. Define the target scalar $H_t=\tfrac12\operatorname{tr}_{g_0}\mathcal B_t$. The denominator here uses the frozen initial metric. The trial second form is
$$
 B_{t,n}=B_0+(H_t-H_0)g_0+\mathcal D V_{t,n}.
$$
For all vector fields $Z$ in the chosen finite space the coefficients solve
$$
 \int \mathcal D V_{t,n}:\mathcal D Z\,dA_0
 =\int (H_t-H_0)\operatorname{div}_{g_0} Z\,dA_0 .
$$
Here $\mathcal D$ denotes the trace-free symmetric gradient. The sign follows by integration by parts in $\operatorname{div}\mathcal D V=d(H_t-H_0)$. The known $B_0$ is included exactly. This makes the zero response at the initial frame an algebraic identity.

Use the initial physical coordinate functions $(x,y,z)=P_0/2$. At each total order $d=1,\ldots,n$, include the gradients of $x^{2a}y^{2b}z^{2c}$ for $a+b+c=d$, and the positively rotated gradients of $x^{2a+1}y^{2b+1}z^{2c+1}$ for $a+b+c=d-1$. The latter odd scalar and the tangent-plane rotation both change sign under a reflection, giving invariant vector fields. For a globally defined ambient polynomial $f$, its material Hessian is the restriction of the Euclidean Hessian to the tangent plane plus $(\nabla f\cdot N_0)B_0$. In an oriented initial orthonormal frame form both this trace-free Hessian and the trace-free symmetric rotated Hessian. This evaluates the global test fields through the actual waist, shoulder and polar charts without numerical differentiation of $H_t$.

The fit uses both all original radial grids (352 shoulder, 224 disk cells), product Gauss order 2, and 18 angular panels per quadrant. The independent evaluation on the same material uses order 3 and 21 panels. Reflection supplies all eight sectors. Every spatial direction is shared across all five times and the Gram matrix is factored once per level. After diagonal normalization the smallest retained eigenvalues of the 13-, 29-, and 54-dimensional fits are $.0394232$, $.000939501$ and $.0000133019$. All columns were retained at the specified relative cutoff $10^{-11}$.

## Independent measurements

At each time compute the residual $D=K_0-\det(g_0^{-1}B_{t,n})$ against the 20 invariant monomials $m=x^{2a}y^{2b}z^{2c}$ with $a+b+c\le3$, including the constant. The table reports the largest absolute value of $\int m D\,dA_0/\int m\,dA_0$. It also tests the Codazzi weak equation against every unused test direction through level five, reporting the largest absolute integral residual divided by $\|\mathcal D Z\|_{L^2(dA_0)}$. Included-direction residuals and all signed moments are retained separately in the report. This is a finite family of continuous tests in fixed material coordinates. The quadratures are floating-point evaluations.

| Order | Time | Largest Gauss moment | Largest unused Codazzi test | Peak sampled $|D|$ | Peak sampled $\|g_0^{-1}B\|_{\rm op}$ |
|---:|---:|---:|---:|---:|---:|
| 2 | 1 | .16281416 | .78607424 | 1.77302744 | 3.12609354 |
| 3 | 1 | .07433419 | .15151461 | 1.45584689 | 3.36936936 |
| 4 | 1/4 | .00688989 | .01490126 | .46892820 | 2.94091330 |
| 4 | 1/2 | .01133312 | .02166335 | .66378642 | 2.87040658 |
| 4 | 3/4 | .02096636 | .03103147 | .98989156 | 2.93982251 |
| 4 | 1 | .02836663 | .03615998 | 1.28600494 | 3.28239465 |

At the common initial time all residuals vanish and the sampled initial curvature norm is $3.01498177$. Because successively larger trial spaces remove old directions from the unused set, that column alone compares different lists. At every level the unused set includes the same entire fifth level; the reported values bound the responses on those common unused directions from above. The Gauss-moment column uses precisely the same 20 observables for all levels and all times.

These figures show that enriching the global response can reduce the actual low-order integrals on one input while leaving large pointwise errors and curvature excursions. The finite weak equations do not give the exact full Codazzi tensor assumed by R2143. A nonstationary branch meeting the uniform curvature budget, all-time weak moment cancellation and final physical displacement thresholds remains to be found.

## Reproduction

The [self-contained workflow](https://github.com/Rogerhu12/math-research-public/blob/07bb7ad8e4d3a3cdeb4caef40f37cad7f2a45813/.github/workflows/larger-6b811939-whole-sphere-codazzi-moments.yml) restores the three physical jet readers by pinned source blob, checks R2118 NPZ SHA-256 99623fed03fa4cb0b78a59c644280d4961e297b03cecf613bbe167d6c8cd65e6 and uses NumPy 2.2.6, SciPy 1.15.3 and python-flint 0.8.0. [Public run 48867042975](https://github.com/Rogerhu12/math-research-public/actions/runs/48867042975), job 150273067100, artifact 16566635231. ZIP SHA-256 4c7ec0e6be6244177c907cb85792ad7194d3106d2fb435da832f2302b5961a2b. JSON SHA-256 33873d35f53c6774bdae27da8ec0d5aa0b5fceae77b0b88ca064e337453c2233.
