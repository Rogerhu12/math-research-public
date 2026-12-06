# Directed continuous residuals of the two selected material directions

Use the final R497 scalar and clock, zero auxiliary multiplier, actual raw cap equations and the physical cosine basis used in the [corrected selection](2026-12-06-e68bc6c3-R487-low-schur-selected-polar-sign-audit.md). Both parameter coordinates are Euclidean, with the physical amplitude column scaled by $1/16$ and the KW column unscaled. The remaining nodal field uses the exact finite-element $H^1(d\tau\,d\theta/(2\pi))$ metric.

### Actual time and angular coefficients

Let $X,M,C$ be the two diagonal and mixed entries in the order $X=B_{ss}$, $M=B_{s\theta}$, $C=B_{\theta\theta}$, set $N=W^{-3/2}$ and $a=v_\theta$, $p=v_\tau$. On each complete balanced time cell one obtains the first four moments from the functions
$$D=CN,\quad S=-MN,\quad G=(X-\chi F/C)N,\quad V=(2k+3w^2F/W)N.$$
Physical moments through index 14 are integrated using 512 equally spaced points of the Möbius angle, with the exact physical angle Jacobian and its cosine or sine weights. The previous full complex strip $|\Im y|\le.045$ bounds the eight inputs by $18,3,20,45,1.33,850,210,43$, respectively. Apply the corresponding trapezoidal alias bound at each real time before using the closed time-polynomial enclosure. All dropped time powers and angular-basis radii are in the uniform error. For centers of $G,V$ the $F$ terms can be omitted at an absolute cost of $2\,10^{-8}$ and $7\,10^{-8}$, by R497, $-C>.38823$, $W>.63157$ and $w^2<2.966$.

With $c_1=\partial_\eta u$, $g=\partial_\eta\log w=\int c_1$, the raw gradient amplitude is $-c_1/\sqrt W$. Its value part is $g f_g+c_1 f_d$, where
$$
 f_g=-w^2 N[2(X+C+2Kv)+F(6v/W-1)],\qquad f_d=-N(pC-aM).
$$
These identities follow from $\det B=KW+F$ in the physical weak row. Omitting its displayed $F$ part in the polynomial center of $f_g$ costs less than $7\,10^{-7}$. Subtract the two meridian slope formulas with $\eta$ set to zero and one to compute the coefficient $c_1$ of their exact affine dependence, then integrate its directed time polynomial from time zero through every cell for $g$. This is algebraic coefficient extraction; the unit amplitude is not used as an admissible physical metric.

For the KW source $w^2\sqrt W\,\zeta/(4v^2)$, each frozen harmonic coefficient is the convolution of the actual finite-element broken line with the prescribed degree-16 compact radial kernel. Its exact midpoint value and derivative use the piecewise degree-18 primitive of the derivative jump response. The second derivative throughout a cell is bounded by $109395/(65536\sigma)$ times the sum of the absolute FE slope jumps in its support, with the actual binary64 $\sigma=.002$. Taylor's theorem gives a complete time model even across the smoothing endpoints. At a real node the hyperbolic tangent uses a Q160 table spaced at $1/2048$ followed by its quadratic expansion and full cubic remainder. Indeed $|\tanh'''|\le2$. The smooth cutoff is enclosed using monotonicity. Multiplying the complete time and angular models gives the signed weak source in the same units as the original border.

### Radial lifts and the exact remaining Schur response

On each original material element a frozen quintic trial extends the exact binary64 nodal values of each selected right or left vector. Its first and second derivative stencils are chosen separately to the left and right of the amplitude anchor. The prices enclose the entire resulting quintic. A successful certificate does not require any assumption about the accuracy of the stencils as derivatives of an unknown eigenfunction.

Write $P_j,Q_j$ for the moments multiplying the derivative and value of each test coefficient and include all actual parameter or gauge impulses. Subtract the proposed singular value times the opposing unlifted $P^1$ Riesz frame. For a signed primitive $I_j$ of $Q_j$, including the interior anchor impulse, integrate by parts on the complete meridian. In the bulk the coefficient is now $P_j-I_j-d_j$, for arbitrary frozen constants $d_j$, with two explicit endpoint functionals. Its gradient-dual squared uses weights $1/\nu_j$, where the ordinary material cosine masses are $\nu_0=1$ and $\nu_j=1/2$ otherwise. The endpoint squared uses $1/[\nu_j\sqrt{1+9j^2}]$. The joint two-mouth trace from full annular $H^1$ costs less than $1.000008$. Add both true raw polar graph errors against the directed trace norms of these particular trials.

For the zero-nodal radial space $Z$, all endpoint and anchor impulses vanish, and a different frozen primitive constant is allowed on every original element. Apply this second estimate to the original lifted field, before the target Hilbert Riesz subtraction, obtaining $e_Z$ in the derivative dual. The true zero-nodal block has derivative-norm coercivity $d>.01348$ and the earlier positive form of its Schur correction has $H^1$ norm at most $b=.065167$ or $.085861$. Cauchy–Schwarz in the $A_{ZZ}^{-1/2}$ norm bounds the nodal-field feedback of the imperfect lift by $\sqrt{b/d}\,e_Z$. In the transpose, the two physical source columns are themselves tested on all of $Z$ by their cell-centered primitives. The extra Euclidean parameter cost is at most $d^{-1}(\|b_{\eta/16}|_Z\|^2+\|b_\kappa|_Z\|^2)^{1/2}e_Z$. The annular field and meridional function space here are continuous throughout. The angular cutoff remains $m=3$ or $7$.

### Criterion for two actual positive singular values

With $B$ the genuine reduced nodal border and $\mathscr D=\left(\begin{smallmatrix}0&B^*\\B&0\end{smallmatrix}\right)$, set $Q_i=(r_i,l_i)$. The directed upper bounds of the two residuals against $s_i$ give
$$
 \operatorname{dist}(s_i,\operatorname{spec}\mathscr D)\le
 \|\mathscr DQ_i-s_iQ_i\|/\|Q_i\|.
$$
Direct Gram bounds give the denominator. If the two positive intervals are disjoint and contained in $(0,g)$ for the previously established third-singular threshold $g$, then they contain two distinct singular values and exhaust all singular values below that threshold. This avoids a quotient by $g-s_2$. The numerical selection alone does not prove the required residual sizes. Omitted angular directions, the full physical phase row and strong nonlinear mapping estimates are separate from this material projection.

[Continuous coefficients](2026-12-06-e68bc6c3-R487-low-schur-ritz-coefficients.mjs) · [Signed bulk, endpoint and radial residual test](2026-12-06-e68bc6c3-R487-low-schur-ritz-residuals.py) · [Quintic and ball arithmetic](2026-12-06-e68bc6c3-R487-low-schur-ritz-polynomial.py) · [Directed raw cap and Gram estimates](2026-12-06-e68bc6c3-R487-low-schur-selected-cap-prices.py)

### The additional R501 metric normalization at zero multiplier

The stream above evaluates the original physical weak metric column at auxiliary zero. R501's normalized output has the additional value source, up to overall sign, $w^2 W^{-3/2}\chi F\dot C/C$. For unit physical amplitude, $\dot C=-2g(C+1)+c_1 p/w^2$, where $|g|<1.235$ and $|c_1|<13.261$. Use the complete full-radial and full-angular bounds $|C|>.38823342$, $|C|<7.525$, $W>.63157593$, $|p|/w<1.511$ and $w<1.722$. Then
$$
 \|w^2W^{-3/2}\chi F\dot C/C\|_{L^2}
 \le
 \frac{2(2.966)(1.235)(8.525)+13.261(1.722)(1.511)}
 {.38823342(.63157593)^{3/2}}\sqrt{\sup|F|\int\sup_\theta |F|}
 <6.846152\,10^{-7}.
$$
This extra source is purely of value order. On the zero-nodal test space its derivative-dual cost is smaller by at least $h_{\max}/\pi$, $h_{\max}\le1/1450$. Exact meridional elimination and the scaled amplitude column therefore add less than $4.281217\,10^{-8}$ in the true nodal operator norm, on either angular truncation. Turning off the old stored auxiliary value also removes its tiny amplitude derivative of the frozen weight, costing less than $6.307274\,10^{-11}$ before the amplitude rescaling and radial correction. The total transfer from the previous source is less than $4.281611\,10^{-8}$. The earlier shifted inertia comparisons already included a $2\,10^{-8}$ allowance in the field block; the symmetric R501 Gauss derivative at auxiliary zero uses that same base field without the old multiplier derivative. Any numerical residual quoted from the explicit stream must pay the first amount for the R501 metric column, and any use of the earlier third threshold for this version must pay the latter operator transfer. [Directed charges](2026-12-06-e68bc6c3-R487-low-schur-ritz-metric-row-transfer.mjs) · [Receipt](2026-12-06-e68bc6c3-R487-low-schur-ritz-metric-row-transfer-receipt.json)
