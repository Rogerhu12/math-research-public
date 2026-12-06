# R496. An invertible infinite-dimensional radial part of the full mixed Jacobi operator

Take the actual 2244-node degree-64 balanced R487 scalar with physical amplitude $-5.739030447708013\,10^{-8}$ and zero compact metric phase. Use its true continuous annular coefficients, the fixed real radial correction cutoff and the complete physical threefold angular sector, including its mean. There is a closed infinite-dimensional subspace on which its genuine weak Jacobi form is coercive through both physical turning circles. Its inverse from the dual of the meridional derivative norm to that norm is less than $62.94$. This construction eliminates every meridional component between a mode-dependent set of nodal values at every angular frequency. The remaining infinite nodal system retains the characteristic resonances.

Let $I=[0,T]$ be the finite material clock between the polar cuts. For each Fourier index $j\in\mathbb Z$ choose a partition of $I$ containing the cuts and any fixed interior matching or amplitude-anchor latitudes, with maximal width at most
$$
 h_j=(500+100|j|)^{-1}.
$$
Choose the same partition for $j$ and $-j$. For example equal subintervals on each side of the finitely many required latitudes suffice. Let $\mathcal Z$ consist of all $u\in H^1(I\times S^1)$ in the threefold symmetry class whose individual coefficient $u_j(t)$ vanishes at every node of that coefficient's own partition. Any fixed $u_j\in H^1(I)$ has a continuous representative, so the shared subspace is closed. It contains smooth interval-supported functions already for the constant angular mode, and contains all angular indices simultaneously.

In the material angle the frequency of $u_j$ is $3j$. Per-cell Dirichlet Poincaré and Parseval give
$$
 \|u_\theta\|\le \sup_j(3|j|h_j/\pi)\|u_\tau\|\le.01\|u_\tau\|,\qquad
 \|u\|\le \sup_j(h_j/\pi)\|u_\tau\|\le\|u_\tau\|/1500.
$$
These inequalities hold on the whole subspace and use no commutation of the Jacobi operator with individual Fourier projections. Thus $\|u_\tau\|$ is a complete norm on $\mathcal Z$. Complete the actual variable-coefficient principal square pointwise, writing $D=-\widetilde A_{ss}>0$, $b=\widetilde A_{s\theta}/\widetilde A_{ss}$ and $d=\widetilde A_{\theta\theta}-\widetilde A_{s\theta}^2/\widetilde A_{ss}$. The weak form of R476 on zero cut traces is
$$
 \mathcal E(u)=\int D|u_\tau+b u_\theta|^2-d|u_\theta|^2-V_c |u|^2 .
$$
At the specified scalar, the [continuous angular and radial certificate](../notes/2026-12-06-e68bc6c3-R487-low-schur-balanced-n64.md) gives $W>.6319375$, $W<7$, $-B_{\theta\theta}>.3886175$, $|B_{s\theta}|<1.140$, $|B_{ss}|<8.150$, $|B_{\theta\theta}|<7.524$ and $w<1.721$. The independent true meridian bounds give $|K|<9.55$, $|k|<9.512$. Substitution in $D=-B_{\theta\theta}/W^{3/2}$ and $b=-B_{s\theta}/B_{\theta\theta}$ yields $D>.0209833$, $|b|<2.934$. For $d$, the genuine convex combination involves $(B_{ss}-B_{s\theta}^2/B_{\theta\theta})/W^{3/2}$ and $K/(B_{\theta\theta}\sqrt W)$, giving $|d|<30.914$. Keeping the off-shell term $V_c=3w^2\det(B)W^{-5/2}-kW^{-3/2}$ gives $|V_c|<1772$. Therefore
$$
 \mathcal E(u)\ge[.0209833(1-.01\cdot2.934)^2-.0001\cdot30.914-1772/1500^2]\|u_\tau\|^2>.0158911\|u_\tau\|^2 .
$$
Boundedness of the full form and this coercivity give the claimed inverse on $\mathcal Z$ by the Hilbert-space representation theorem for coercive forms.

To identify its complement, interpolate each individual Fourier coefficient by continuous affine functions on its own partition. The derivative of the interpolant $Pu_j$ is the cell average of $u'_j$, an orthogonal projection. In particular $\|(Pu)_\tau\|\le\|u_\tau\|$ and $\|[(1-P)u]_\tau\|\le\|u_\tau\|$. Apply the two Poincaré estimates to $(1-P)u$. The triangle inequality for the derivative, angular and value triple now gives
$$
 \|Pu\|_{H^1}\le(1+\sqrt{.01^2+1500^{-2}})\|u\|_{H^1}<1.010023\|u\|_{H^1}.
$$
Thus $P$ is a bounded projection on the full Hilbert space, its kernel is precisely $\mathcal Z$, and its closed range carries the nodal norm $\|P u\|_{H^1}$. Given arbitrary data and remaining nodal unknowns, the unique bubble component is recovered by the exact inverse above. Substituting yields the exactly equivalent Schur problem on the nodal range. The cap graphs act only on the nodal unknowns because every coefficient's endpoint trace in $\mathcal Z$ is zero. The chosen interior point gauges also vanish on this subspace. The finite physical and multiplier forcing columns transform by the same bounded elimination. No invertibility of the remaining nodal Schur operator has been used.

There are $O(1+|j|)$ meridional nodes for the indicated example partition of each coefficient, and infinitely many coefficients remain. The result does not give a uniform inverse for every angular truncation of that system, a small-divisor estimate, or a full nonlinear zero. It can be applied with new constants on a different physical field once the changes in the true coefficients have been enclosed there.

[Directed all-mode price](../notes/2026-12-06-e68bc6c3-R487-low-schur-paired-operator-price.mjs) · [Meridian and full angular operator formulas](../notes/2026-12-06-e68bc6c3-R487-low-schur-far-tail.md)


### The complete turning bridge on the final physically refitted field

The same infinite-dimensional elimination holds on the whole intrinsic metric bridge of the 7232-node degree-96 final physically refitted trial, with zero nodal traces at its two ends. This includes both genuine curvature turning circles and the entire negative band between them. For this assertion the final [bridge strip certificate](../notes/2026-12-06-e68bc6c3-R487-low-schur-root-bridge-strip.md) pays $-B_{\theta\theta}>.35177188$, while $W>.63100457$ and $|W|<7.000933$. The two measured common-metric meridional Hessian differences add to less than $.000874194$, and the mixed differences to less than $.066390825$. Add the prescribed log-radius and slope changes at the old scalar. The true curvature difference obeys $|\delta k|<.02994$ by the [directed curvature-column enclosure](../notes/2026-12-06-e68bc6c3-R487-low-schur-physical-curvature-column-receipt.json). Substitution yields $D>.01899009$, $|b|<3.4296$, $|d|<34.2842$, $|V_c|<1794$. The same mode-dependent partitions now give $\mathcal E(u)>0.0134844\|u_\tau\|^2$ on the genuine all-mode radial subspace and inverse norm below $74.16$. The exterior polar regions are separate from this final-field bridge statement. [Directed price and input binding](../notes/2026-12-06-e68bc6c3-R487-low-schur-root-bridge-strip.mjs) · [Receipt](../notes/2026-12-06-e68bc6c3-R487-low-schur-final-bridge-radial-receipt.json)

## Angular decay after exact elimination of the meridional subspace

At the final physical state on the two-turn bridge choose a second, finer meridional grid $h_j\le(4000+12000|j|)^{-1}$. The previous real-axis estimates retain their stated grids. Let $N$ be the Hilbert space of the piecewise linear nodal extensions on these finer grids with the ordinary physical $H^1$ norm; take any consistent zero or free trace convention at the interval endpoints. Let $Z$ be their zero-nodal complement and write $S=L_{NN}-L_{NZ}L_{ZZ}^{-1}L_{ZN}$ for the genuine weak Schur form on $N$. Here $L$ is the corrected scalar Jacobi part on this bridge and $V_c$ retains its off-shell term. Write $P=P_{|j|\le46}$ and $Q_n=P_{|j|>n}$ in the material Fourier index, with physical frequency $3j$. Write $X_b$ for nodal fields with norm $\|\langle D\rangle^b u\|_{H^1}$, $\langle D\rangle_j=(1+9j^2)^{1/2}$. Two directed bounds on the same true Schur are

| $n$ | Strip for $Z$ elimination | $\|Q_nSP\|_{X_0\to X_0^*}$ | $\|Q_nSP\|_{X_0\to X_{-1}^*}$ | Product |
| ---: | ---: | ---: | ---: | ---: |
| 2048 | .0057 | $<.003104$ | $<19.08$ | $<.05921$ |
| 4096 | .0059 | $<1.921\,10^{-8}$ | $<.000237$ | $<4.54\,10^{-12}$ |

For comparison, the *uneliminated* bare weak block at 2048 is below $5.80\,10^{-11}$ and its corresponding one-derivative price is below $3.57\,10^{-7}$. The products in the table bound the two coupling factors around a tail inverse from $X_{-1}^*$ to $X_0$, using self-adjointness on the real grid. The norm of that tail inverse, its resonant modes and the finite buffer have separate obligations. An inverse expressed in optical midcircle trace norms also requires compatible interior trace and extension bounds before using the displayed product.

**Complex coercivity on the whole $Z$.** Write $z=3\theta$. The [final strip certificate](../notes/2026-12-06-e68bc6c3-R487-low-schur-root-bridge-strip.md) and the preceding continuous input prices give $\Re(-B_{\theta\theta})>.35177$ at the real axis and $>.07716$ at $|\Im z|=.0145$. Similarly $\Re W>.63100$ at the real axis and $>.56833$ at $|\Im z|=.017$. On the smaller full strip $|W|<7.001$, $|B_{\theta\theta}|<7.736$, $|B_{s\theta}|<1.21$, $|B_{ss}|<8.152$, $|K|<9.582$, $|k|<9.543$, $w^2<2.968$. In particular the angular-Hessian bound here uses $7.524$ for the degree-64 base and less than $.210587$ for its common-metric angular Hessian change, plus $.000186$ for the fixed-scalar metric change on this bridge at Möbius strip $.0375$. The bridge contains both turning circles. All estimates below use the physical, angularly translated coefficients of the same frozen metric and scalar.

For $s=|\Im z|\le r=.0145$, set $T=.35177-.27461s/r$ and $W_l=.63100-.06267s/.017$. The harmonic maximum principle on the periodic half-strip interpolates both real-part lower bounds. For either right-half-plane field $J=-B_{\theta\theta},W$, the imaginary part of $\log J$ vanishes on the real axis and has magnitude at most $\pi/2$ on its two outer boundaries. The same maximum principle bounds $|\arg J|$ by $\pi s/(2r_J)$, for $r_J=.0145,.017$ respectively. Consequently $D=-B_{\theta\theta}/W^{3/2}$ lies in the sector $|\arg D|\le\alpha=(\pi s/2)(1/.0145+1.5/.017)$, with
$$
 \Re D\ge D_*=T\cos\alpha/7.001^{3/2}.
$$
In the weak energy write $E,G,V$ for positive upper bounds of the mixed, angular-principal and potential coefficients. The raw angular-principal part and the fully corrected part have bounds $8.152W_l^{-3/2}$ and $(1.21^2W_l^{-3/2}+9.582W_l^{-1/2})/T$; use their maximum since the correction cutoff is real radial in $[0,1]$. Also take $E=1.21W_l^{-3/2}$, $D^*=7.736W_l^{-3/2}$ and
$$
 V=3(2.968)(8.152\cdot7.736+1.21^2)W_l^{-5/2}+9.543W_l^{-3/2}.
$$
Let $h_0=1/12000$, $h_1=1/12000$, and $\|y\|_D^2=\int\Re D\,|y_\tau|^2$. The two modal Poincaré inequalities give $\|y\|\le h_0\|y_\tau\|$ and $\|y_\theta\|\le h_1\|y_\tau\|$. Thus the real part of the complex-translated form on $Z$ is at least $c\|y\|_D^2$, where
$$
 c=1-(2Eh_1+Gh_1^2+Vh_0^2)/D_*>0 .
$$
Translation is made first in the full complex threefold Fourier space, which includes both parities. Its underlying $Z$ remains unchanged because the meridional partitions depend only on $|j|$. This gives inverses at every angle translate in the entire chosen strip, by coercivity and norm equivalence, including the full infinite set of meridional unknowns.

**Bounds for the eliminated form.** In either mixed block, terms against $y_\tau$ use the pointwise inequalities $|D|/\sqrt{\Re D}\le\sqrt{D^*/\cos\alpha}$ and $|B_{s\theta}W^{-3/2}|/\sqrt{\Re D}\le\sqrt{1.21^2W_l^{-3/2}/(T\cos\alpha)}$. Against $y_\theta,y$ use the above Poincaré bounds. Cauchy--Schwarz shows that the correction $L_{NZ}L_{ZZ}^{-1}L_{ZN}$ has norm at most $(C_t^2+C_a^2+C_v^2)/c$ from $X_0$ to $X_0^*$ on the strip, with
$$
 C_t=\sqrt{D^*/\cos\alpha}+h_1 E/\sqrt{D_*},\quad
 C_a=\sqrt{1.21^2W_l^{-3/2}/(T\cos\alpha)}+h_1 G/\sqrt{D_*},\quad
 C_v=h_0 V/\sqrt{D_*}.
$$
For a real angular translate $\gamma$, rotations conjugate the full form, its blocks and their Schur correction. Holomorphic dependence of the weak coefficients, bounded inversion on $Z$ and the identity theorem now give the same Fourier-entry relation throughout the strip. Equivalently each matrix entry acquires the factor $e^{s(k-j)}$ at the translate $-is$. This argument uses bounded forms on fixed Hilbert spaces and can be applied first to individual Fourier entries. It avoids assuming that an unbounded exponential Fourier weight acts on arbitrary $H^1$ fields.

If such a translated operator has norm $M$ on both boundaries of a strip of width $s$, its block from $|j|\le m$ to $|k|>n$ has norm at most $M C_s$, and its one-derivative output price is at most $M(1+3(n+1))C_s$, where
$$
 C_s=e^{-s(n+1-m)}\sqrt{1+e^{-4sm}} .
$$
Indeed use the opposite translates on the positive and negative output tails, which are orthogonal. The sum of the squared norms of the two translated low inputs is at most $(e^{2sm}+e^{-2sm})\|u\|^2$. For one derivative $(1+3k)e^{-sk}$ is decreasing at $k\ge n+1$ in every case in the table. These arguments preserve the meridional $H^1$ norm and its dual because the angular Fourier components are orthogonal there. On the bare block use the wider strip $.0145$ and the bound $D^*+2E+G+V/[3(n+1)]$, where the last saving follows by the high-frequency Poincaré inequality on the test field. Add the two estimates and restrict to even fields.

This statement concerns the two-turn bridge and the indicated meridional elimination. The remaining nodal system must incorporate both cap interfaces, the controlled metric column for the actual phase equation with moving roots, the physical amplitude column, the KW border, the center gauge and the amplitude anchor. The estimates above supply no inverse for this remaining system. [Directed Schur calculation](../notes/2026-12-06-e68bc6c3-R487-low-schur-eliminated-angular-decay.mjs) · [Two angular cuts](../notes/2026-12-06-e68bc6c3-R487-low-schur-eliminated-angular-decay-receipt.json)

## The complete physical annulus of the final field

For the final state `27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203` the original real-axis meridional grids $h_j\le(500+100|j|)^{-1}$ give a genuine inverse on their entire infinite zero-nodal subspace, over the closed material annulus **from the southern small cap cut through both turns to the northern cut**. Include the two physical metric bridge joins in every partition. Then
$$
 \mathcal E(y)>.00792222\|y_\tau\|^2,\qquad \|L_{ZZ}^{-1}\|<126.228 .
$$
This statement uses the true whole-domain residual $|F|<1.885\,10^{-9}$ of the same physical scalar, established on all 11906 closed cells and all angles in run 47661161077. It extends the earlier bridge conclusion. The two genuine small disks outside these annular cuts have their own complete Dirichlet graphs. [Whole-field residual receipt](../notes/2026-12-06-e68bc6c3-R487-continuous-physical-residual-receipt.json) · [Final cap energy](../notes/2026-12-06-e68bc6c3-R487-low-schur-final-cap-energy.md)

To establish the real type globally, use $\det B=KW+F$. Both exterior regions are strictly positive, with $K>.019$ and $W>.63100457$. The diagonal $B_{\theta\theta}$ is strictly negative at the joins by the bridge proof and cannot reach zero while $\det B>0$. Also $|B_{ss}|<8.152$ on the complete annulus by the two common-field comparisons and the fixed-scalar metric bound. On the subset $w\ge.47$ of either exterior region repeat the preceding **real-angle** Hessian transfer. Its numerator of the common-metric field price is less than $.036660127\cdot.9987$ and now the radius denominator is greater than $.4699$: the logarithmic difference between the actual comparison metrics is below $.000006$. Here $|u|<1.001$ on bridge and exterior regions alike, and on a slope support $w_A>.9988$. The fixed-scalar metric price remains below $.000185489$ because the slope-change term vanishes outside its support. Thus
$$
 -B_{\theta\theta}>.3886175-.000185489-.036660127\cdot.9987/.4699>.3105165.
$$
These field estimates follow directly from the same angular first-derivative histories after losing their strip to the real axis. They use the actual radius denominator at the latitudes under consideration.

On $w<.47$ in the northern exterior the [signed meridian certificate](../notes/2026-12-06-e68bc6c3-R487-low-schur-physical-radius.md) gives $1.440<W_N<1.441$ and $K=(.835-.795(w/W_N)^2)/W_N^2>.3613367$. The southern curvature $.998^2$ is larger. At each such point $|B_{ss}B_{\theta\theta}|=KW+F+B_{s\theta}^2$ by the exact determinant formula. Consequently
$$
 -B_{\theta\theta}>.0279692,\quad D={-B_{\theta\theta}\over W^{3/2}}
 \ge {K\over 8.152\sqrt{W_{\max}}}-{1.885\,10^{-9}\over 8.152 W_{\min}^{3/2}}>.01675212.
$$
On the remaining exterior $D>.3105165/(7.000933)^{3/2}>.01675212$. Its corrected positive-sign real principal matrix is positive definite. Indeed its determinant has numerator $KW+(1-\chi)F>0$, since $0\le\chi\le1$. Its angular diagonal $G$ satisfies
$$
 0<G\le (8.152+1.885\,10^{-9}/.0279692)W_{\min}^{-3/2}<16.264.
$$
On the complete annulus the genuine potential simplifies to $V_c=2kW^{-3/2}+3w^2FW^{-5/2}$ and $|V_c|<38.078$, using $|k|<9.543$, $w<1.722$ and the true residual.

On either exterior region positivity bounds the integrated principal energy below by $(x-y)^2$ for $x^2=\int D|z_\tau|^2$, $y^2=\int G|z_\theta|^2$, by pointwise determinant Cauchy--Schwarz and its integral version. The meridional nodal partitions include both joins, so the modal Poincaré bounds apply on each exterior region separately. There $x-y\ge(\sqrt{D_{\min}}-.01\sqrt{G_{\max}})\|z_\tau\|>0$. Subtract $\sup|V_c|\|z_\tau\|^2/1500^2$. Using the directed unrounded prices gives the exterior coefficient $>.0079222283$. The earlier real bridge coefficient $>.0134844$ applies on the same joined partitions. Adding the three energies proves the complete-annulus statement. It establishes the full scalar radial block, with all angular indices present; the nodal variables, cap matching and physical borders remain in the remaining system. [Integer audit](../notes/2026-12-06-e68bc6c3-R487-low-schur-final-complete-radial.mjs) · [Short receipt](../notes/2026-12-06-e68bc6c3-R487-low-schur-final-complete-radial-receipt.json)

## Final bidirectional comparison on the complete annulus

Run 47662135381, commit `092a08af57e72c893181cd95fb477601bf25a098`, bounded the remaining scalar angular Hessian changes on all 7233 closed common intervals and $|\Im y|\le.045$. Both stages use the identical fixed input and balanced $C^4$ field definitions as the earlier forward comparison. The endpoint-constrained primitive was evaluated from its nearest prescribed polar end. On the central bubble $b_0=x^3(1-x)^3$ has Bernstein coefficients $1/35$ at degree-seven positions 3 and 4, while $b_1=(2x-1)b_0$ has $-1/35,+1/35$ there. Solving the two integral moments using the forward and backward boundary boxes encloses the same complete continuous field, including both bubbles. At each merged interval the signed angular first and second derivative recurrences are applied to the joint coefficient differences before taking their weighted Fourier sums. The negative angular-diagonal difference budgets are $.000061764$ for degree 64 to degree 96 and $.000136822$ for degree 96 to its physical microrefit. The two mixed-Hessian difference budgets are $.000005243$ and $.000038255$. All four numbers are at the common metric, before adding its coefficient change.

Intersect each previously proved upper bound for a field component, whole meridian integral or polar restriction with the corresponding new independent upper bound, leaving the other quantities as in the paired comparison. The two-stage metric formulas then give the following full two-cut annular estimates for the final physical scalar:

| Range | Real $W$ | Real $-B_{\theta\theta}$ | Complex $\Re W$ | Complex $-\Re B_{\theta\theta}$ |
| --- | ---: | ---: | ---: | ---: |
| Actual final metric | $>.63157593$ | $>.38823342$ | $>.56890833$ | $>.24325552$ |
| Full R487 physical parameter rectangle at fixed final scalar | $>.63101840$ | $>.38547055$ | $>.56835080$ | $>.24049265$ |

The complex strip is Möbius $|\Im y|\le.045$, containing physical $|\Im(3\theta)|\le.017$. For the actual metric there $|W|<7.000362$, $|B_{ss}|<8.151067$, $|B_{s\theta}|<1.140087$, $|B_{\theta\theta}|<7.524385$. In particular the original grids $h_j\le(500+100|j|)^{-1}$ now give **coercivity $>.01585427$ and inverse norm $<63.075$ on the complete final annular radial subspace**, by the first square-completion argument of R496. This comparison also proves real positivity of both positive polar transition blocks: their negative diagonal lower bounds exceed $1.2495392,1.2795744$ and their mixed entry is below $.00608716$. The complete nodal Schur and the three physical borders retain the obligations described above.

The normalized Hamiltonian generator on the full annulus has a direct block from $|j|\le46$ to $|j|>2048$ (or its reverse) of norm less than $1.562\,10^{-8}$ instantaneously. This is a generator bound before solving the meridional equations. The integrated change of the low generator only has the coarse bound $152.659$ and does not transfer a low inverse on its own. The corresponding normalized far-tail annular forcing bounds are $3.104\,10^{-15}$ for the frozen KW border and $9.855\,10^{-12}$ for the physical amplitude column. Port and unfrozen Green corrections are accounted for separately.

[True field elements](../notes/2026-12-06-e68bc6c3-R487-low-schur-bidirectional-elements.mjs) · [Signed derivative comparison](../notes/2026-12-06-e68bc6c3-R487-low-schur-bidirectional-hessian.mjs) · [Two short run receipts](../notes/2026-12-06-e68bc6c3-R487-low-schur-bidirectional-hessian-receipt.json) · [Combining the operator budgets](../notes/2026-12-06-e68bc6c3-R487-low-schur-bidirectional-operator.mjs) · [Resulting full bounds](../notes/2026-12-06-e68bc6c3-R487-low-schur-bidirectional-operator-receipt.json)

### Angular feedback through exact meridional elimination on the full final annulus

The complex strip in the preceding section also extends the earlier two-turn weighted Schur analysis to the **complete** final annulus. Use the finer grids $h_j\le(4000+12000|j|)^{-1}$, the same $X_b$ norms on their nodal extensions, and the same original, unscaled material angular basis. On $|\Im(3\theta)|\le.017$ use the uniform bounds $|W|<7.001$, $|B_{ss}|<8.152$, $|B_{s\theta}|<1.141$, $|B_{\theta\theta}|<7.525$. At width $s$ the harmonic real-part lower bounds are now $T=.38823-.14498s/.017$, $W_l=.63157-.06267s/.017$. Thus $|\arg D|\le2.5\pi s/(2\cdot.017)$. The [full residual receipt](../notes/2026-12-06-e68bc6c3-R487-continuous-physical-residual-receipt.json) covers all 195 Fourier coefficients of the degree-194 physical residual in the Möbius angle. Summing their directed bounds with $e^{.045j}$ gives $|F|<2.7927\,10^{-8}$ throughout this same physical strip and on the entire clock. Write this last number as $F_*$. In the translated weak form use
$$
 G=(8.152+F_*/T)W_l^{-3/2},\qquad
 V=2(9.543)W_l^{-3/2}+3(2.968)F_* W_l^{-5/2}.
$$
They follow from the exact corrected angular numerator $B_{ss}-\chi F/B_{\theta\theta}$ and the off-shell determinant identity above. All other steps of the exponential-weight argument apply on the **whole annulus**, since its two meridional positive real parts and its coefficient bounds are now uniform there.

| Tail begins beyond | Strip for meridional inversion | $\|Q_nSP\|_{X_0\to X_0^*}$ | $\|Q_nSP\|_{X_0\to X_{-1}^*}$ | Two-factor product |
| ---: | ---: | ---: | ---: | ---: |
| 2048 | $.0062$ | $<.0009680$ | $<5.952$ | $<.005761$ |
| 4096 | $.0064$ | $<2.191\,10^{-9}$ | $<.00002693$ | $<5.899\,10^{-14}$ |

In both rows $P=P_{|j|\le46}$, and the products account for one angular derivative between the two feedthrough factors. The underlying complex radial coercivity ratios exceed $.83924$ and $.75692$. The uneliminated **weak** head-to-tail block at 2048 is below $6.966\,10^{-14}$; this is a different norm from the Hamiltonian generator above. The computation accounts for all annular meridional components in $Z$. The exterior small caps, the surviving nodal resonances and the full phase and PDE borders remain separate. [Integer kernel, final whole mode](../notes/2026-12-06-e68bc6c3-R487-low-schur-eliminated-angular-decay.mjs) · [Complete-annulus receipt](../notes/2026-12-06-e68bc6c3-R487-low-schur-complete-eliminated-angular-decay-receipt.json)
