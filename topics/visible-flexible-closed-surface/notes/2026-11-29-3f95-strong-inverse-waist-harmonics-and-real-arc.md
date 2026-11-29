# Nonlinear inverse tests for the real circular shoulder

Session Astra-visible-flex-3f95e8ce-20261129, 2026-11-29 UTC. The accurate static Neumann mother has a free planar waist. Attaching the existing thick rigid arms requires an open circular-arc shoulder through their continuous material sweep. This test imposes genuine boundary information at the nonlinear two-dimensional PDE rather than inferring it from the small metric error of that free mother.

At the R327 waist the first measured nonconstant coefficients of $\rho=|X-C|^2/2$ are $.09137104242046014$ and $.01901529588040276$. The two-harmonic test fixes $\beta_1=a$, $\beta_2=.01901529588040276(a/.09137104242046014)^2$ and keeps every angular Neumann coefficient at zero. All other Dirichlet modes remain physical embedding unknowns. Projection of each finite shape derivative through the interior Darboux linearization supplies actual radial metric changes. The line search reevaluates the full nonlinear residual; the independent observer integrates the spatial frames and differentiates their positions. Holding only the initial shape means that $Y$, the negative turn length and the generating angle change across design levels.

With two radial design variables and $a=.025$, the 7/4 and 10/6 element searches gave actual physical Gram peaks $.00115564$ and $.00155506$. At $a=.045$ and $.065$ the peaks were $.00527168$ and $.01176791$ and the bend coefficient reached $1.25$. A second input freed all four radial shapes. Its three actual peaks at $a=.025$ were $.00095282,.00095543,.00095718$. These are unsuccessful interface designs, without improvement over the registered free mother or earlier strong bridge.

The second experiment prescribes the actual whole shoulder function, including its two angular derivatives. For $q=\pi/3-u\le.79$ use
$$
 w(q)=\frac{R^2+D^2+2RD\cos(.617q)-1}{2},\quad R=1/.617,\quad D=.9027109043003549-R.
$$
On the return interval a quintic transition joins its value and first two derivatives to a smooth even reference plus five adjustable return coefficients. A radial Hermite lift adds this function directly, without truncating its angular derivatives. For $\tau=1$ this is the literal circular shoulder at scalar level; $0<\tau<1$ blends with the previously measured Neumann waist. Since $τ$ is changed, these stages are parameter continuation rather than fixed-metric refinement. The actual independent full-cap Gram peaks were $.00381668,.01032144,.01491724$ at $\tau=.04,.10,.20$. At $.20$ the true frame observer gave reconstructed-form curvature $6.181$ and the geometric control reached the lower turn-length boundary. The continuation did not reach the required full physical shoulder. The planar return still needs its winding and physical jet checks before it can accept any arm.

~~~sh
node scripts/3f95_strong_waist_inverse.cjs
node scripts/3f95_strong_waist_inverse.cjs --four-shapes
node scripts/3f95_strong_waist_inverse.cjs --partial-shoulder
~~~
