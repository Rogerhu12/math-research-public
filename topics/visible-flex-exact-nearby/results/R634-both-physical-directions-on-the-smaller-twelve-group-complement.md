# Both physical directions on the smaller twelve-group complement

**Proved.** At the same R607 lock take the **37380-trace** partition of [the full twelve-group estimate](R634-twelve-angular-groups-with-both-true-polar-reactions.md), with its three controls. The two true physical height directions at each end can be eliminated there too. This leaves a **37381-dimensional** Schur problem. The distinct 37545-trace calculation is not used.

We retain the two incoming cosines and two physical tests of [the complete physical Wronskians](../notes/2026-12-10-e68bc6c3-R634-two-physical-coordinates-through-all-exterior-histories.md), all negative propagation histories and the two whole polar Dirichlet solves. In particular the real four $H^{-1/3}$ bounds and the signed four intervals of the bare pair are unchanged. We give the improvements to the complex end-to-end bound and the real compression explicitly.

## 1. Dual bounds on the two complete complex polar collars

Use the common contour of [the forced pressure estimate](../notes/2026-12-08-e68bc6c3-R607-complete-forced-shooting-ports.md) in curvature angle, with derivative of the additional label set equal to one. Keep the original lower form $c>0$ on the whole zero-turn space, the restriction cost $\sqrt{K_0}$ from its real energy norm to the collar norm, and the original collar lengths $l_S=.005999,l_N=.014999$. Only the continuity estimate when a tent is one argument changes.

Write $G$ for the upper radial coefficient, $D$ for the upper angular coefficient after extracting $\kappa_+$ (the positive clock factor), $V$ for the absolute value coefficient, and $\nu$ for the absolute contour shear divided by $\sqrt{\kappa_+}$. At normalized shift $a$, in the notation of the original physical checker these are
$$
 G={q_+e^{h_t}\over w_-(.612)},\quad D={e^{h_t}\over q_-w_-(.612)},\qquad
 \nu={a\over 2l\sqrt{l k_0}} .
$$
Here $h_t$ bounds the integrated drift in that collar and $k_0 t\le\kappa_+(t)\le k_t t$. Indeed the physical contour is displaced by $(a/3)(1-(t/l)^{3/2})$. The displacement, original potential bound $V$, and the true-root $W$ bound are all reevaluated at the four actual shifts. 

For either argument let $X,Y$ be its absolute radial derivative and $\sqrt{\kappa_+}$ times its absolute angular derivative. The shifted principal form is majorized bilinearly by
$$
 G(X+\nu Y)(X'+\nu Y')+DYY'.
$$
The largest eigenvalue of this comparison matrix is $(T+\sqrt{T^2-4GD})/2$, $T=G(1+\nu^2)+D$. On the collar each function being paired vanishes at at least one end: the lifts at the far end and the homogeneous tests at the turn. Hence the volume $L^2$ norm costs at most $l$ times the radial derivative norm for **each** argument. We may therefore use
$$
 B=(T+\sqrt{T^2-4GD})/2+Vl^2,\qquad
 U_c=B+B^2K_0/c .
$$
This follows by pairing two collar lifts directly and then through the entire zero-turn inverse: each mixed dual row costs $B\sqrt{K_0}$. The volume improvement applies only to such couplings with a supported lift. Nothing discounts the potential in the original coercivity proof away from that support.

For one unit Fourier test at reserve $\eta$ the original common tent is still available. Also use a separate length $l_n=\min(l,(6/(k_t n^2))^{1/3})$ for each physical $n=3|j|$, using $l$ at zero. By Parseval for the sum of the tents its squared cost is bounded by the supremum over $j$ of
$$
 (1/l_n+l_n/3+k_t l_n^2 n^2/12)e^{-2\eta |j|}.
$$
The parenthesis is bounded by $1/l+l/3+(3/2)(k_t n^2/6)^{1/3}$, by checking the two length alternatives. Maximizing the last term times the exponential gives the additional squared upper bound
$$
 1/l+l/3+(3/2)\left(k_t/(6(e\eta)^2)\right)^{1/3}.
$$
Call the smaller available norm $L(\eta)$. The initial unit incidence uses the old single cosine tent with derivative price $3(2.011)j$. For the pressure at launch replace the former MU and test price by $U_c$ and $L(a-A)$, respectively, still combining both contours. Here $a=.00288$ south or $.00270$ north, $A=.00264$. The two non-pressure slots at launch remain below 64 each, and the new pressure allowance still suffices for the $1.04$ conversion of the Euclidean sum.

## 2. The derivative at the receiving turn

Use [the signed joint propagation](R634-two-physical-coordinates-in-the-nine-set-exterior.md) with $A_o=.00262\exp(-h)$, $h=.168$ or $.100$ according as the launch is south or north. Let $U$ be its bound for this launch (321000 or 975000 times the revised pressure allowance). The bound holds at each intermediate time on the remaining strip: the proof only charges nonnegative growth and the full positive variation. Write $\ell=.00002$. We will use the arriving data on width $a=A_o-\ell$ and the output on $C=A_o-2\ell$.

On the last $\ell$ use the exact [physical-gradient equation](../notes/2026-12-09-e68bc6c3-R634-two-contour-hardy-propagation-on-the-physical-clock.md) with $Y=y_\phi/\sqrt{wW}$:
$$
 D_0 Y=(\bar c_\phi-b)Y+P_\phi/q+kP/q .
$$
Use the reversed generator for backward passage. At the start of this last core the $Y$ norm is at most $U/\sqrt{\mu\ell}$ by the coupled energy, using the slope of the **receiving** root, $\mu_S=20.35,\mu_N=2.1964$. In the remaining-radius rule of the joint estimate subtract a constant $\ell$ at receipt and trace the smaller contours backwards. At each preceding slice the reserve is at least $\ell$, since the backward dilation has nonnegative exponent. Thus $\|P_\phi\|\le 3\sqrt2\,U/(e\ell)$ by the two-contour multiplier estimate in normalized curvature angle. The real composition and the multiplier from $\bar c_\phi$ together cost at most $\exp(1.5(.267336))$. No estimate on the imaginary part of the multiplier is needed. The last-core bound for $b$ uses the same signed identity as for the full wave, now with $|w'/w|<.392,\ \kappa\le30\ell<.000601$ and the whole integrated residual:
$$
 \int_{\rm last}\sup |b|
 \le .392\ell+{1.6\ell(.000601)\over 1.0019(.242)}
              +{1.6(1.593)10^{-6}\over .242(.612)}<.00003.
$$
Consequently, with $H=U\sqrt{w_+\,2.23}/1.3$ the old arriving height allowance,
$$
 {\|y_\phi\|_a\over H}
 \le 1.3\,e^{1.5(.267336)+.00003}
 \left({1\over\sqrt{\mu\ell}}+{3\sqrt2\over e(.9109)}+\ell(2.571)\right)
 <\begin{cases}104&\text{receiving south},\\302&\text{receiving north}.\end{cases}
$$
The norm is the root mean square over the two edges. The same proof applied up to an interior time, followed by the real trace limit, justifies use at the turning circle.

Denote the corresponding bound 104 or 302 by $v$. Use one full-length tent on the arriving contour; its cost in the edge-averaged norm is at most $H\sqrt{1/l+l/3+k_t l^2 v^2/12}$. Keep the new $L(a-C)$ for the other argument. For each shifted test use the corresponding edge of the arrived solution. The squares on the two Fourier half-lines, assigning the zero frequency only once, are bounded by the **sum** of the squares of the two edge bounds. Equivalently for exponential output the factor from the edge average is $\sqrt2$ for the height lift, just as for pressure. With $p_o=U/\sqrt{.995(.612)}$ this gives the single full reaction estimate
$$
 M_1=\sqrt2\left[p_o+U_c(a)L(a-C)\,H\sqrt{1/l+l/3+k_tl^2v^2/12}\right].
$$
There is no diagonal approximation to the receiving Poisson map.

Use the unchanged real-interpolation exponents and ordinates in [the actual label calculation](R634-the-actual-inverse-labels-and-physical-arms-from-30000.md). Its pointwise three-lines estimate permits the derivative upper bound $1.031 M_e(1.671/M_e)^{.00142/[(1-.000025)(.00384893)]}$ in the readout. The displacement factor already accounts for the inverse; the multiplier $1.031$ dominates $e^{.0000635}/[(1-.000025)(1-.029768)]$. The new complete arm bounds are:

| Incident direction | From 24576 | From 64000 |
|---|---:|---:|
| S2 | 4.713504 | 3.992e−24 |
| S3 | 4.846848 | 4.105e−24 |
| N2 | 108.348536 | 9.176e−23 |
| N3 | 109.820161 | 9.300e−23 |

## 3. The nonuniform five-band compression

Return to the smaller twelve-group comparison, undoing its congruence by the positive square roots of the diagonal lower bounds. Thus each ordinary diagonal starts from $d_i$, the exceptional diagonal from $.1e$, and all directed costs still enter by the signed quadratic form. Subtract 680 on the band $[24576,27500)$ and 20 on the other four bands up to 64000. Use the same 96-input array, the previous seven-by-seven upper prices rounded **up** at $10^{-6}$ in the physical checker, and the same six $25.64$ subtractions. In the exceptional couplings multiply by $\sqrt{d_i e}$ when undoing the congruence. Eliminate the exceptional index first and the ordinary blocks in decreasing order. The twelve pivots are strictly above, respectively,
$$
 .05714,\ 104.24,\ 450.29,\ 471.00,\ 1100.56,\ 4096.47,\ 6076.80,\
 4284.91,\ 7873.94,\ 8468.21,\ 9744.98,\ 57.84 .
$$
Let $D_*$ equal the two indicated weights on the first five bands, with joint projection $P_5$. For data $f$ supported on them and full solution $x$, this yields
$$
 \|D_*^{1/2}P_5x\|^2\le
 \|D_*^{-1/2} f\|\,\|D_*^{1/2}P_5 x\|.
$$
The signing unitary preserves each weight. In physical Wronskian units the compressed pairing therefore costs at most $1/\sqrt3$ times the product of the two dual weighted norms. There is no restriction on intermediate visits outside these bands.

For either arm the bound from 27500 is the bound from 24576 times
$$
 r=(27501/24577)^{1/6}\exp[-.00141(27500-24576)].
$$
It follows that the first-five pairing uses $(1/680+r^2/20)/\sqrt3<.000858$ times the two full 24576 bounds. For the other terms use $29(n's+ns')$ with primes denoting the 64000 bounds, as in the original complete Wronskians. The four charges in row-major order are below $.437625,.450005,.443569,.456117$. Thus all four definite entry signs persist; the same signed products give $\det S<-7.6733$ and $\|S^{-1}\|<1.610$. The original two triangular factors give product inverse norm below 25574000, using the full-arm Euclidean sums with the uncompressed weak inverse bound 29 on either side.

The original 16384 low coordinates are still present at both ends. Complete the same physical directions on that subspace, then take the Schur complement on the remaining rows and columns. There are $37380+3-2=37381$ coordinates. The gauges, phase and control equations are retained by the same reversible elimination; no lower bound for the final complement is implied.

[Directed Q164 checker](../notes/r508_physical_material_integral/r634_two_physical_rows_at_24576.mjs): run locally with the sole argument `wider-ten-directional-arms.json` regenerated by the [twelve-group commands](../../../.github/workflows/exact-nearby-e68-r634-wider-twelve-material-groups.yml), input SHA-256 395e8beeb79d5b56c2fb7fe61bd6ebbe34c95f5d809cc07305dd623e247c652a. The older physical checker is verified by its Git digest. Only final diagnostics are converted to floating point. Output SHA-256 ed616d0a412d18ef5f250a1b13166dc960f021a3211a0ecf6611452855ada3b3.
