# R204. An incompatible characteristic on the returned 9012-node M48 annulus

On the actual accepted 9012-node M48 Hermite field with SHA-256 `6a8fc71e79a9c309ada1e0cc0658bbff98704b1762c96fcaa7e108a3e81a8e08`, there is a material point where the radial derivative multiplier vanishes and the undivided Darboux residual exceeds $0.1504$ for every finite choice of $p_x$. The underlying metric is the original thirteen-control a253 metric `25b77868…`. This field passes all 1,748,328 finite projected equations with maximum $4.65\cdot10^{-10}$ or less. The conclusion identifies a property of this specific Hermite field.

Use zero-based cell 6534 and define $x=(3x_{6534}+5x_{6535})/8$ from its actual stored binary64 nodes treated as exact reals. This gives exactly
$$
 x=62177560360965059/1125899906842624 .
$$
The material radius is approximately $1.25183\cdot10^{-10}$. There is a characteristic at this radius for a real angle in $(574/100000,575/100000)$ radians.

## Proof

Write $E=1+w^2$, $B=p_\theta-u_\theta$, $S=1+p+E u_{\theta\theta}$ and $D=1-w^2(u_\theta^2+(1+p)^2/E)$. The original undivided determinant equation is $S p_x+N=0$ with
$$
 N=A\big(2p+p^2+(1+p)u_{\theta\theta}+w^2u_\theta^2\big)-E B^2 .
$$
At any zero of $S$, substitute $u_{\theta\theta}=-(1+p)/E$ and use $E=1+w^2$. This gives the exact compatibility condition
$$
 N=-AD-EB^2 .
$$
It remains to exhibit a zero and bound the right side there using the literal angular height and slope of the saved field.

Evaluate each of the 97 coefficient functions in the actual cubic Hermite interpolant exactly at $5/8$ of the cell. Its four Bernstein controls are the stored left value, the left value plus one third of the cell length times its stored derivative, the right value minus one third of the cell length times its stored derivative, and the right value. These are rational numbers. The selected $x$ belongs to the interior of a single positive original micro quintic $a(x)$. On this piece $w=ra$ and $A=1+a_x/a$. The checker finds the unique containing piece from the recorded geometry and evaluates both polynomials by de Casteljau's algorithm at a rational argument. R194 bounds the micro material radius by $11\cdot10^{-6}$ for either chart origin. At the selected $x$, the checker verifies $11\cdot10^{-6}a(x)<1/40000$ and that all macro windows start above that radius bound. Thus $1\le E\le1+1/40000^2$, and the exact piece gives $-.151250<A<-.151248$.

For each nonzero physical frequency $n=2,4,\ldots,96$, both $n\theta$ endpoints lie in $[0,1]$. Sine is increasing and cosine decreasing there. The 19-term alternating Taylor polynomial through term index 18 and the next, negative term bound each point value from above and below. Evaluation uses integer fractions. Combine these intervals linearly with the signed exact $u_n,p_n$ to enclose $p$, $u_\theta$, $u_{\theta\theta}$ and $B=\sum n(u_n-p_n)\sin(n\theta)$. In the product $E u_{\theta\theta}$ use the full interval for $E$. This gives
$$
 -7.260\cdot10^{-6}<S(574/100000)<-7.259\cdot10^{-6},\qquad
 4.3329\cdot10^{-5}<S(575/100000)<4.3330\cdot10^{-5}.
$$
Consequently continuity in the real angle gives a zero inside the stated open interval. Throughout the closed interval the checker bounds $D>.999$ and $.02848<B<.02884$. Substituting the actual tighter rational endpoints into $(-A)D_{\min}-E_{\max}\max |B|^2$ gives a lower bound exceeding $.150417865174$; this applies at every zero in the bracket. At each such point $S p_x+N=N>.1504$ independently of the finite radial derivative. This proves the claim.

The checker `scripts/resume_a1252693/geometry/radial_exact_characteristic.py` and `m48-level2-characteristic.json` bind the exact angles, window, field, geometry, abscissas, source and finite-unit return. Decimal endpoint fields are accompanied by outward integer numerators over $10^{12}$. The remaining freedom in another nonlinear root on the same metric or in a sequence of genuinely refined annuli is outside this statement.

## The two 4693-node roots are in the positive radial chart

For the actual 4693-node M40 return `20a25324…`, $0.0452391805<S<1.778526755$ everywhere. For the corresponding M48 return `9e5971a6…`, $0.0734565404<S<1.720324433$ everywhere. Both fields satisfy $D>0.0756247468$. These bounds cover every point of every one of the 4692 Hermite cells and every real angular coordinate, with the same physical metric used above.

To prove the $S$ bounds, divide every saved state and radial derivative coefficient by two. The program checks exact round-trip scaling of the stored words. Since the constant part of the multiplier is one,
$$
 S_{\rm half}=1+p/2+E u_{\theta\theta}/2=(1+S)/2 .
$$
Apply the unchanged R194 certified multiplier algorithm to the halved coefficients on the literal new knots, using the full physical bounds on $w$ for the same metric. Its proof uses the four cubic Hermite Bernstein controls and both endpoints for $E$ on each cell. For each of these eight combinations it bounds the original trigonometric polynomial over all real angles by outward-rounded exact rational Chebyshev table entries and the second-derivative interpolation remainder. Multiply the resulting lower and upper bounds by two and subtract one. This gives the stated enclosures for the physical, unscaled $S$ in both annuli.

For $D$ the program uses the unscaled state. On each cell with R194 bound $|w|\le W_i$, at each of the four Bernstein controls form $t=\sum n|u_n|$ and $b=|1+p_0|+\sum_{n>0}|p_n|$. The physical expression satisfies $D\ge1-W_i^2(t^2+b^2)$ at that control, and the minimum of these bounds holds on the whole cell. Indeed, both angular linear forms interpolate by the same convex weights and the squared Euclidean norm is convex. Taking the minimum of the rational lower bounds over the complete mesh yields the displayed $D$ bounds.

The verifier `radial_regular_roots.py` binds the original R194 source and both independent unit records. Its receipts `m40-level1-regular.json` and `m48-level1-regular.json` give the unrounded rational bounds. In particular, radial inversion for each fixed one of these two fields is uniformly bounded angularly by $1/\inf S$ in $L^2$, also for every cosine Galerkin section by coercivity. The remaining unprojected determinant equations on those two fields require a separate check.


## Provenance and independent replay

The new 9012-node field is from run46909068630/job143560936419/artifact15625055532, ZIP SHA-256 `86e36d3e9805d4da9412acf67f127bf4c66de4ec7596cb32b4bbdf8ef8ddbf77`. The characteristic receipt is [m48-level2-characteristic.json](../scripts/resume_980f70e5/parameters/fixed-angular/m48-level2-characteristic.json), SHA-256 `d10955b5204bf2bd575934714167f6da827a89d48ddd7118dd2eba19aa699d25`. The positive-domain receipts are [M40](../scripts/resume_980f70e5/parameters/fixed-angular/m40-level1-regular.json) and [M48](../scripts/resume_980f70e5/parameters/fixed-angular/m48-level1-regular.json), SHA-256 `dd14ab34d6f7bec9ebef92808e3389eec833a790f9806cbc04b337468cd916fa` and `886256cf99c3324faaa0db28ad97423caf9492b1a7dc00922d16d92367304d91`. Root read both complete proof programs and independently reran the characteristic and both complete radius-angle checks; all three JSON files are byte-identical. The background radius and angular multiplier arguments are those of [R194](R194-fixed-high-annulus-continuous-multiplier.md), with its verifier source explicitly bound in the new certificates.

The new L2 native solve is not scheduled for this incompatible field. The two L1 native tasks and their same-height shoulders continue. Their positive chart certificates permit these subsequent calculations, while the remaining unprojected equations and genuine fixed-metric refinement are still required.
