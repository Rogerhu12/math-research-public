# A continuous low angular Jacobi inverse across both physical turning circles

On the final refitted R487 physical scalar with SHA256 **27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203**, restrict the weak corrected Jacobi form to $4.65\le\tau\le6.60$, with zero Dirichlet trace at both ends. Use all meridional dependence and the physical even angular span $\cos(3j\theta)$, $0\le j\le m$, with normalized angle measure. The interval includes both true turning circles. Give $H^1_0$ the norm from $|x_\tau|^2+|x_\theta|^2+|x|^2$. Then the following statements concern the genuine angular Galerkin operator on this infinite-dimensional real space:

| $m$ | Most rapid physical oscillation | Morse index | Reduced nodal $H^1$ gap | Full meridional inverse $(H^1_0)^*\to H^1_0$ |
| ---: | ---: | ---: | ---: | ---: |
| 3 | 9 | 3 | $>.00599519$ | $<578.589$ |
| 7 | 21 | 20 | $>.0002634192$ | $<13815.628$ |

The polar trace states, other angular modes, the two original gauges and the physical parameter and phase equations belong to the remaining global system.

**True fields and angular quadrature.** The run used the same degree-96 balanced $C^4$ field in the same physical clock as R496 and R497. The scanner adds 5071 prescribed positive-length meridional panels, retaining the true balance joins $5.05,6$. It splits at all original trial knots and uses 10754 closed joint intervals on the test cylinder. It integrates the acceleration Bernstein coefficients from the true scalar boundary values at both ends and restores the two exact central moments. Each angle evaluation is a signed fixed-point sum of all coefficients at a doubled-angle algebraic cosine or sine node. R496's separate continuous positivity proof intersects the point ranges for $W$ and $-B_{\theta\theta}$. The four coefficient arrays are
$$
 W^{-3/2}B_{\theta\theta},\quad -W^{-3/2}B_{s\theta},\quad
 W^{-3/2}(B_{ss}-\chi F/B_{\theta\theta}),\quad
 W^{-3/2}(2k+3w^2F/W).
$$
The weak energy has an overall minus sign in this convention. Their uniform moduli are below $25,5,200,3000$ in Möbius width $.035$ by the previous continuous-strip estimates. The material projectors compute all required cosine or sine moments through $2m$ on 1024 full-circle nodes, including the angular Jacobian. The analytic quadrature tail for every such moment is included. In operator norm the finite angular Gram error of a samplewise bound $b$ is at most $(1+2(m+1)\epsilon)b$, where $\epsilon$ is the analytic tail for the unit coefficient. This follows by bounding each error matrix entry and summing rows in the normalized trigonometric basis. The independent quadrature error for the actual analytic coefficient is at most $2(m+1)\epsilon$ times its indicated strip modulus. In particular none of the physical operator coefficients is replaced by an exact finite angular truncation.

**Meridional elimination.** Let $N$ be the piecewise affine function space on these panels and $Z$ the functions with zero trace at every meridional node. The interval Poincaré inequality gives $\|y\|\le h\|y_\tau\|/3$ on each panel and $\|y_\theta\|\le mh\|y_\tau\|$ for $y\in Z$. R496 gives
$$
 A(y,y)\ge c_0\|y_\tau\|^2,\qquad c_0=.01348,
$$
since each common panel has $h\le(500+100m)^{-1}$. Thus the exact nodal Schur is $S=A_{NN}-A_{NZ}A_{ZZ}^{-1}A_{ZN}$, retaining all meridional modes. Here $A_{NN}$ is priced by integrating each frozen angular matrix against the exact affine value/derivative products. Denote by $d_e,s_e,g_e,v_e$ the certified deviations of the four compressed coefficient matrices from their frozen matrices, and by $s_*,g_*,v_*$ their absolute bounds on this panel. The Loewner cost of the bare nodal uncertainty is bounded by $(d_e+s_e)\|x_\tau\|^2+(g_e+s_e)\|x_\theta\|^2+v_e\|x\|^2$.

For the cross term with a zero-nodal test, the constant radial frozen matrix integrates to zero against $x_\tau,y_\tau$. For the frozen mixed term against $x_\theta,y_\tau$, integrate by parts in $\tau$ and use $\|(x_\tau)_\theta\|\le3m\|x_\tau\|$. Its absolute contribution is bounded by $mh\,s_*\|x_\tau\|\|y_\tau\|$. The second mixed term costs another $mh\,s_*$, and the unfrozen time variation in the first term costs $s_e\|x_\theta\|\|y_\tau\|$. The angular and potential terms cost $mh\,g_*\|x_\theta\|\|y_\tau\|$ and $h v_*\|x\|\|y_\tau\|/3$. The source uses the following conservatively enlarged prices for the three coefficients of $\|x_\tau\|,\|x_\theta\|,\|x\|$:
$$
 k_d=d_e+\tfrac52mh\,s_*+\tfrac16 h^2(9m^2g_*+v_*),\qquad
 k_t=s_e+mh\,g_*,\qquad k_v=hv_*/3 .
$$
Squaring with the factor 3 and dividing by $c_0$ bounds the exact positive Schur subtraction by $b_d\|x_\tau\|^2+b_t\|x_\theta\|^2+b_v\|x\|^2$ per panel, $b_i=3k_i^2/c_0$. Consequently the source's two band matrices $L,U$ give genuine Loewner bounds $L\le S\le U$. The largest $b_i$ over the whole cylinder is below $.027240$ for $m=3$ and $.035197$ for $m=7$.

**Signed inertia.** Let $M$ be the exact material $H^1$ Gram matrix in the unnormalized cosine nodal basis. Each interior meridional node belongs to two panels and the smallest local value-mass eigenvalue is $h/6$. Including the factor $1/2$ for nonconstant cosines gives the global lower bound $M\ge h_{\min}I/6$ already from the value term. The source factors the binary midpoint bands $L-2aM$, $U+2aM$ into unit lower triangular, diagonal, transpose. It forms every nonzero reconstructed band entry independently and bounds its backward error by the computed residual, a floating product/sum charge, and the row sums of all directed conversion and assembly intervals. The residual of a range-$w$ triangular product has the same band. The largest row sum bounds its symmetric operator norm. The round audit produced $m_0=.00006407662215016957$ as a directed lower bound for the mass. If the two reconstructed matrices have the same number $k$ of negative diagonal pivots and the two backward norms are at most $r$, then
$$
 {\rm spec}(M^{-1/2}SM^{-1/2})\cap(-g,g)=\varnothing,\qquad
 g=2a-r/m_0 ,
$$
and the inertia of $S$ has negative count $k$, provided $g>0$. Indeed $S-g'M$ dominates the reconstructed lower factor for every $g'<g$ and $S+g'M$ is dominated by the reconstructed upper factor. The min--max principle proves the two claims. At $m=3$, take $a=.003$ and $r<3.077\,10^{-10}$. At $m=7$, take $a=.0003$ and the measured maximum of the two errors, $2.156695936148194\,10^{-8}$. This keeps a positive rigorously paid gap even though the automated target $.0003$ itself fails its stronger rounding gate. The Q128 audit uses the two full unrounded reported values separately. The nodal dimensions are 20280 and 40560.

**Full radial inverse.** Let $T:X_N\to H^1_0$ send $x$ to $x-y_x$, with $y_x=A_{ZZ}^{-1}A_{ZN}x$, and write $b_*=\max b_i$ and $q=h_{\max}\sqrt{1+9m^2}/3$. The preceding energy bound implies $\|(y_x)_\tau\|\le\sqrt{b_*/c_0}\|x\|_{H^1}$. On each panel $\int x_\tau (y_x)_\tau=0$ exactly. Cauchy--Schwarz on the remaining value and angular derivative terms gives
$$
 \|T\|^2\le1+(1+q^2)b_*/c_0+2q\sqrt{b_*/c_0}.
$$
The inverse on $Z$, measured in full $H^1$ and its dual, costs at most $(1+q^2)/c_0$. With $\iota$ the inclusion of $Z$, the operator identity $A^{-1}=TS^{-1}T^*+\iota A_{ZZ}^{-1}\iota^*$ follows by testing separately on $N$ and $Z$. The two upper bounds for $\|T\|^2$ are $3.024004$ and $3.619761$. Substitution gives the full inverse prices in the table and preserves the finite negative index because the genuine $Z$ block is positive. This certificate covers the stated complete meridional problem with its two prescribed Dirichlet circles.

[Physical run and input binding](2026-12-06-e68bc6c3-R487-low-schur-central-dirichlet-receipt.json) · [True field reconstruction](2026-12-06-e68bc6c3-R487-low-schur-bidirectional-elements.mjs) · [Physical quadrature](2026-12-06-e68bc6c3-R487-low-schur-true-physical-projection.mjs) · [True weak coefficients](2026-12-06-e68bc6c3-R487-low-schur-true-angular-weak-rows.mjs) · [Loewner bands and inertia](2026-12-06-e68bc6c3-R487-low-schur-true-meridian-elements.mjs) · [Posterior gap audit](2026-12-06-e68bc6c3-R487-low-schur-central-dirichlet.mjs) · [Radial coercivity](../results/R496-an-invertible-infinite-dimensional-radial-part-of-the-full-mixed-jacobi-operator.md)
