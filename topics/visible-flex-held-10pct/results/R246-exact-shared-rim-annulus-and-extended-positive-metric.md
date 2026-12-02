# R246. The exact annulus of the shared 32-component rim, and positive curvature to radius .265

**Proved.** For the common Cartesian rim with canonical word hash b0d6edf1 and its own six refined polar controls 406c31f3, the original marked metric admits an exact embedded $C^2$ isometry on $9/500\le r\le1283/5000$. Its two scalar height traces have all the specified nonconstant modes, its outer mean is fixed, and its inner mean is selected uniquely by zero angular rotation defect. Both translational periods vanish. Over each entire boundary circle the true radial derivative differs from the prescribed adjacent physical port by less than $1.3780\,10^{-4}$ at the inner end and $1.515\,10^{-5}$ at the outer end.

On the *metric* alone one can extend the positive-curvature calculation to $r=.265$, with $K>.00310958$ everywhere on $[.018,.265]$. Thus a Dirichlet interface can be placed there without changing any parameter of $g_*$. The preceding embedded annulus and its outer height are certified at $.2566$. A boundary at $.265$ requires the continued data of the chosen spatial rim and a new boundary calculation.

## Fixed material and extended positive domain

Take the unchanged R212 fixed metric with exterior c9ab1417. Its literal $R,W$ words come from raw packet 9ce5681d and its thirteen amplitude words from metric packet acbedf77. On any original active support let $x=(r-l)/(h-l)$ and $B=64x^3(1-x)^3$. The rotational slope is the base
$$w_0=\frac{15Wr}{8R}\left(1-\frac{2r^2}{3R^2}+\frac{r^4}{5R^4}\right)$$
plus the original additive multiples of $B$, except that support index 1 contributes $-c_1w_0 B$. A support contributes zero outside its original interval. Differentiate this exact expression, put $E=1+w^2$, $p=rww'$, and use $K=p/(r^2E^2)$. Values and first derivatives of every added bump vanish at both switches, so the endpoint values agree from either side.

At the original switches within this interval and at $.2566$, subdivide and then use cells at most $.0001$ wide. The list of cutting radii in millionths is
$$18000,30000,45000,50000,65000,70000,100000,120000,150000,160000,200000,220000,240000,250000,256600,265000.$$
For every cell, evaluate the displayed expression and its analytic derivative by interval products and quotients on the full closed radial interval. Decide active supports by its interior midpoint. The source uses outward integer endpoints of scale $2^{240}$, imports all original binary64 words as exact dyadics, and uses rational support endpoints. No angular sample enters this calculation. Over all 2,470 cells the global bounds are
$$.00310958585<K<.16538669758.$$
On $[.2566,.265]$ alone the upper bound is $.03251991629$. This proves the claim about the external interface radius.

## Both specified spatial traces on the common rim

Install all final x-, y- and z-coordinate words supplied in `parameters/keep-shared-shoulder/joint-32-base-trust.json` (32547cec) in the 9ce5681d base, in the signed final-word convention of R244. The canonical packet has SHA-256 b0d6edf1145c33f73d681f69d7e28037941a1037352ff8028a3f583f56367d44. At the pole use `parameters/keep-joint-polar-edge/joint-32-fine-polar.json`, SHA-256 406c31f329aa19fc2ea0c0dde5ed7d52396acb98f5904768cce5d41ba137d0dc. Its actual three seven-word jets have concatenated SHA-256 dcb87ff8bf791f946f1666c9c64a2ab133f7b62abb69d6c448625fc3812af314. Transport this common rim from its own true angle, with its own speed and normal, to $b=.2566$ by the R244 source with 1024 angular nodes, 224 shape modes and RK4 step at most $.000035$. Take the two resulting 97-word real cosine traces through physical frequency 192. Their concatenated SHA-256 is 24a7f8f0fa3f09d5e86fd99c5a929260338d2a94e9f31c08167a258e9dbacf3a. The finite outer height words define the mathematical Dirichlet trace. The companion radial words define the physical slope used in the error comparison.

Solve the original Dirichlet equations on the R243 grid with all original material supports, 313 radial cells and 256 angular nodes in a half-period. This is an original solve with the common-32 inputs. The unscaled full original nodal residual is $2.89711831\,10^{-13}$, the sampled minimum concavity statistic is $.0276562072$, and the sampled minimum vertical determinant is $.9937786459$. The little-endian binary64 nodal height words have SHA-256 a55eb26f892dbea21bfe4704c7f7e4f6d8cdf96d37128262da05706826c917f4. Retain the cosine coefficients through 192, set the nonconstant endpoint heights from the physical inputs, and take the first two radial coefficient derivatives from the seven-point local cardinal interpolant. The resulting quintic trial has jet SHA-256 a8245e824078268cc3263739584412642c174adde5f1935d6fc4af7eb7bd3913 and grid SHA-256 0d923d08dc744d784075b2c2d9978706c7b838bdafcf2480104b6a554cffa7e0. This trial selects a reference, not the solution of the continuous equation.

Use the signed identity, whole-cell polynomial norm enclosure, and comparison proof of R243. Here $U$ denotes the negative of the finite height. Recompute all three original signed polynomials on every cell, including all endpoint branches. The complete row SHA-256 is b6912cfeee9d36d9ad186d0996e6b8abfdb80fa97c2fd74dbfa89552f9865fe5. The independent input-specific inequalities obtained are
$$
 \sup|EF_U|<4.792825\,10^{-5},\quad \inf B_n>.15258305,\quad
 .07751510<J_n<.56786007 .
$$
With the R243 backward correction $\phi_N$, fixed outer derivative $-2\,10^{-7}$ and $10^{-7}$ residual margin, the corrected tangential Hessian exceeds $.15258206$ and the corrected $EF$ exceeds $1.00740\,10^{-7}$. Its initial derivative is bounded in absolute value by $.000137756$, its inner translation is less than $2.48586\,10^{-6}$, and the common gradient norm for the full $U+\phi_N+tk$ family is less than $.08213025$. At one extreme its outer slope is $U_r(b)-2\,10^{-7}$; at the other extreme its inner slope is $U_r(a)$. The full signed angular integrations give
$$
 -1.33994836\,10^{-8}<\langle\Omega\rangle_b-1<-1.33994815\,10^{-8},\qquad
 1.9651219\,10^{-10}<\langle\Omega\rangle_a-1<1.9651421\,10^{-10}.
$$
These computations enclose the full circle integrals, using the R243 directed 4,096-point rule, its polynomial exactness and analytic remainder.

For completeness, the positive determinant and tangential Hessian bounds make the lower comparison a strictly convex subsolution of the original Darboux problem. R240 supplies the unique convex Dirichlet solution for each parameter, with the uniform gradient bound. At the outer contact the solution's radial derivative is at most the subsolution derivative, and at the inner contact it is at least the subsolution derivative. The angle integrand increases with slope on the positive tangential branch. The true solutions at the two heights thus have strictly opposite constant rotation defects. Continuity and the strict R240 comparison in the relative height give exactly one zero. The half-turn symmetry then cancels both translational periods of the flat horizontal development. The global half-turn center, the uniform gradient bound below $.083$, and the star-shaped circle argument of R243 give an embedded projected annulus. The lift solves the original fixed metric exactly.

Finally compute both forward comparison functions on these same 313 cells. With $y(a)=0$ the outer slope is less than $2.08594\,10^{-6}$ and the area is less than $1.63794\,10^{-7}$. With $y(a)=.000011$ the outer slope is less than $1.30870\,10^{-5}$ and the area exceeds $2.78852\,10^{-6}$. Both signed residuals have margins above $10^{-7}$. Therefore R243's two-sided comparison proves
$$
 -1.639\,10^{-7}<m_*<2.487\,10^{-6},\quad
 |v_r(a)-U_r(a)|<.000137756,\quad
 -1.30870\,10^{-5}<v_r(b)-U_r(b)<2.08594\,10^{-6}.
$$
The outward sums of absolute coefficient differences from the neighboring ports are $<3.11418\,10^{-8}$ and $<2.05956\,10^{-6}$. Addition proves the uniform physical slope claims. The true nonconstant Neumann traces and the neighboring fields still need to match for a closed surface.

## An actual nested radial refinement and both signs on the inner circle

Bisect **each** of the preceding 313 cells, retaining all old nodes, all angular modes, the 256 angular nodes, both physical ports, the original windows and the free relative height. Solve the original equations on the resulting 626 cells. The maximum nodal residual is $1.155569\,10^{-12}$, taken here only as a numerical root diagnostic. The new height words have SHA-256 fa64e4e82500ccac1393e1c6894f4b73e4730e3921e946149fb16dd4a6c81939, quintic jet words 2ba2409589f31bbb01218788f60a7499b9658131472fabf8c34df6a3629a13a4 and grid 20daf73493bde16eec2c99af3d8ccfd6c23cfb7be8b4d719a967d054e293c928. The true continuous cell rows have SHA-256 3f0d16007a5df143d05f182ea483f2a5f49c4dd9b3a469cd05ed8b2d0cd058ef. Their full signed polynomial bounds give
$ \sup|EF|<1.147212\,10^{-5},\qquad B_n>.1530470,\qquad .08238999<J_n<.542412. $
Thus the continuum residual bound decreases by a factor greater than four at this actual radial refinement. The implicit zero-period annulus is the same exact one, by the uniqueness in the relative height and the Dirichlet uniqueness of R240. The following sharper comparison now holds on **every** angle:
$
 -1.799\,10^{-8}<m_*<2.992\,10^{-8},\qquad
 \|v_r(a)-s_{\rm core}\|_\infty<2.035\,10^{-6},\quad
 \|v_r(b)-s_{\rm rim}\|_\infty<2.369\,10^{-6}.
$
Use the common convex sign for $v$ and the two physical comparison ports. Its reference inner shift is measured against the fine trial's height.

To prove this, take three forward profiles with $\phi(b)=0$, $y=\phi'$, increasing $y$ and initial slopes $0,5\,10^{-8},-2\,10^{-6}$. On each cell let $l$ be the left radius, $\bar F\ge |EF|$, $0<B_0\le B_n$ and $0\le J_n\le J_1$. With $\delta=10^{-10}$ choose a constant $d=y'>0$ satisfying
$
 d\left(B_0-\max(|y(l)|,|y(h)|)/l\right)
 \ \ge\ \bar F+\delta+J_1\max(0,-y(l))/l .
$
The sign correction $E(F_{U+\phi}-F_U)=(y/r)J_n+d(B_n+y/r)$ is then positive with margin $\bar F+\delta$. For its negative, the supremum is at most $-\bar F-\delta$, since $E(F_{U-\phi}-F_U)=-(y/r)J_n-d(B_n-y/r)$. Each signed tangential Hessian stays positive. The verifier evaluates this integer-rounded recurrence on every full original cell. It gives the following enclosing data; the displayed table uses numerical central values with the bounds rounded outward below.
$
\begin{array}{r|rr}
 y(a)&A=\int_a^b y\,dr&y(b)\\\hline
 0 &1.7980231191\,10^{-8}&2.6778211077\,10^{-7}\\
 5\,10^{-8}&2.9910294145\,10^{-8}&3.1778264564\,10^{-7}\\
 -2\,10^{-6}&-3.5023556124\,10^{-8}&1.6982252107\,10^{-7}
\end{array}
$
As in R243, mollify each join with endpoint slopes unchanged and area error below $10^{-12}$. Denote the profiles in order by $\phi_0,\phi_1,\phi_2$ and the resulting areas by $A_0,A_1,A_2$. Their small relative heights $-A_0,A_1$ lie in the previously certified existence interval: for the fine field its upper endpoint is $6.56391\ldots\,10^{-7}$ and its length exceeds $|y_N(a)|(b-a)>7.45\,10^{-6}$.

For the solution with relative height $-A_0$, compare with $U+\phi_0$ from below. On the inner circle its exact slope is at least $U_r(a)$, whose signed rotation defect lies between $2.13365\,10^{-10}$ and $2.13368\,10^{-10}$. For the solution with height $A_1$, compare with $U-\phi_1$ from above. Its inner slope is at most $U_r(a)-5\,10^{-8}$, whose signed defect lies between $-1.57250\,10^{-10}$ and $-1.57247\,10^{-10}$. Both estimates are full continuous angular integrals on the fine trial. They use the positive tangential branch, where the integrand increases with the slope. Strict monotonicity of the rotation of the exact solutions puts $-A_0<m_*<A_1$.

Comparing those same two functions at the outer circle bounds $v_r(b)-U_r(b)$ between $-3.17783\,10^{-7}$ and $2.67783\,10^{-7}$. For the inner boundary translate $U+\phi_2$ and $U-\phi_2$ by constants so each has exactly the chosen inner height. Since $-A_2>\max(A_0,A_1)$, the translated functions bound the true solution from below and above on the outer boundary. The two one-sided inner derivatives give $|v_r(a)-U_r(a)|\le2\,10^{-6}$. Finally the continuous sums of absolute cosine slope differences between the fine trial and the prescribed ports are below $3.43799\,10^{-8}$ and $2.050305\,10^{-6}$, proving the two displayed bounds. These finite bounds still permit physical slope differences.

## Reproduction

Run `joint_common_positive_annulus.cjs` in `scripts/resume_980f70e5`. In order the four inputs are `parameters/keep-shared-cap/raw-100.json`, `parameters/null-original-returns/keep/annulus-final.json`, `parameters/keep-joint-polar-edge/joint-32-fine-polar.json` and `parameters/keep-shared-shoulder/joint-32-base-trust.json`. Supply `metric` followed by the four inputs, `1` and an output path for the exact metric range. Supply `generate` followed by the same four inputs, `1` and a witness path, then `verify` followed by the same inputs, factor, witness and receipt paths for the annulus. Large generated fields stay outside the repository. The 194 defining port words and numerical trial were produced in the hosted V8 evaluator. Implementations with different elementary-function rounding may produce different transport hashes. A saved transport record can also be passed to the generator after an unused receipt-path argument; the defining 194-word check still applies. Signed continuous inequalities are recomputed from the supplied trial. Use factor 2 in the generate and verify steps for the nested 626-cell calculation and its three inner comparisons.
