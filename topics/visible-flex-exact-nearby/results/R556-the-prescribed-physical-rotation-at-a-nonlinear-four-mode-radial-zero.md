# The prescribed irrational rotation at a nonlinear radial zero through frequency nine

Here $z$ denotes displacement from the negative-quintic comparison field; the external auxiliary column is frozen at the historical positive-quintic input. The correction gives both coordinate radii and verifies the unchanged shooting and rotation estimates. [Source sign and corrected shooting coordinates](../notes/2026-12-07-e68bc6c3-R549-physical-quintic-sign-and-shooting-coordinates.md)

There exists $|x|<6\cdot10^{-6}$ for which the R549 nonlinear material equations in $E_3=\operatorname{span}\{1,\cos3\theta,\cos6\theta,\cos9\theta\}$, both projected genuine polar-cap slope primitives, both gauges and the exact physical rotation equation $\rho=\alpha_{1693}$ hold simultaneously. The second shell coefficient is zero. In the physical field and metric
$$
 v=v_b-q_3+xd_1 A+z,\qquad w=w_b\exp(xd_1+g\,\delta\eta)
$$
the solution obeys $\|(z,16\delta\eta,\delta\kappa)\|<3.592606\cdot10^{-9}$, using $H^1(d\tau\,d\theta/(2\pi))$ on the whole material annulus. The metric and turning circles used for the rotation are those of this same solution. The four annular angular equations are exact on the continuous meridian. [R560](R560-an-all-frequency-signed-half-turn-gap-at-a-nonlinear-meridional-zero.md) gives the second phase and a uniform weighted principal gap at the narrowed solution below. [R559](R559-complete-positive-cap-coercivity-at-the-prescribed-nonlinear-rotation.md) controls both full raw cap graphs there. The auxiliary coefficient and the remaining angular matching equations are still open.

The input is the physical 7232/96 field of R497, state SHA256 $27\mathrm{cddce}\ldots\mathrm{e203}$ and material clock $86\mathrm{e3bde}\ldots\mathrm{b8b8}$. Use the R536 dyadic four-mode quintic $q_3$, its original physical cosine polynomial $A$, and the fixed smooth first R540 pulse with $h=1/64$, shift $1/16$, spacing $7/32$ and smoothing width $1/32$. The base amplitude and micro-metric coordinates are $4.061398403453756\cdot10^{-6}$ and $6.581255954053919\cdot10^{-7}$. Every cost below for the low equation is uniform on the larger scalar budget $|x|\le6.25\cdot10^{-6}$. We use the physical return only for $|x|\le6\cdot10^{-6}$. [R549 shooting equation](R549-a-full-radial-nonlinear-zero-through-physical-frequency-nine.md) · [Normalized signed low response](R553-a-strictly-ordered-physical-foot-on-the-nonlinear-four-mode-solution-graph.md) · [Reproducible directed calculations](../notes/2026-12-07-e68bc6c3-R556-expanded-radial-lock.mjs) · [Numerical bounds and integer integrals](../notes/2026-12-07-e68bc6c3-R556-expanded-radial-lock-receipt.json)

## Uniform inverse and residual on the larger interval

Write $p=v_\tau$, $a=v_\theta$, $(X,M,C)=(B_{11},B_{12},B_{22})$ in the orthonormal frame, $W=2v-(p^2+a^2)/w^2$, $J=W^{-3/2}$, $F=XC-M^2-KW$ and $V=2K+3F/W$. The source of the smooth input has auxiliary coordinate zero. At fixed $x$ the external weak column is $l_b b_b/l_x$, held fixed as in R549. It is continuous in $x$. Let $L_x$ denote the raw derivative at that smooth input, with both genuine caps, and $B$ the R512 material operator. The global scalar gauges use the same reference values for every $x$.

Set $d=d_1$ and $\ell=7/2048$. The bounds $|d|\le\ell^2$, $|d'|\le\ell$, $|d''|\le1$ imply $|\Gamma|<7.302\cdot10^{-11}$ and $|\Gamma'|<2.137\cdot10^{-8}$. Expanding the R539 frame formula with $\Gamma=xd$, scalar change $\Gamma A$, and $|A^{(j)}|<2.32,.789,3.132$ for $j=0,1,2$ gives, relative to the smooth zero-shell state,
$$
 |\Delta W|<1.05\cdot10^{-7},\quad
 (|\Delta X|,|\Delta M|,|\Delta C|)<(6.0\cdot10^{-6},1.7\cdot10^{-8},4.5\cdot10^{-8}).
$$
For example the directed R539 transfer against the degree-96 base, including the fixed quintic, costs $9.556\cdot10^{-8},5.837\cdot10^{-6},1.472\cdot10^{-8},4.164\cdot10^{-8}$ in $W,X,M,C$; adding the zero-shell quintic-only prices ($|\nabla^2q_3|$ componentwise $<1.006\cdot10^{-9}$) gives the displayed two-point bounds. On the support, $w\in(1.5816,1.594)$, $W>1.1488$, $-CJ>.38682$, $|X|<.0401$, $|M|<.1781$, $|C|<1.097$, $|p|<2.096$, $|a|<.1781$ and $|K|<.0181$. Here the measured smooth shell value $-CJ>.38682848$ has room for both pointwise transfers; the support is inside old radial group 56. The separate bound $|F|<10^{-5}$ used below follows from the pointwise source bound in the next paragraph, $W<4.426$ and the shell-free full-angle estimate.

Differentiate the smooth geometric weak source with respect to $x$, obtaining the three coefficients $U_2,U_1,U_0$ of $d'',d',d$. In particular
$$
 U_2=J(W+AC),\qquad U_1=J[(uA+p)(X-C)+VpA+2M(a-A')].
$$
Use the R540 shell-free angular $L^2$ bounds $.00876716,1.02551,2.209$ for these three rows; the pointwise bound for $U_2$ is $.04794$. Multiplication with a two-point absolute difference uses $e_{fg}\le |f|e_g+|g|e_f+e_fe_g$. Applying this to the displayed formulas and the undifferentiated $U_0$ formula of R553 gives absolute changes $1.773\cdot10^{-7},.000218,.001117$. For $J$ use the relative change $1.501|\Delta W|/(1.1488-|\Delta W|)$. Integrating in $x$, adding $7.33\cdot10^{-9}$ to the weighted projected density at zero, then dividing by $1.5816^2$ gives $\|P_3(FJ)\|_{L^2_\theta}<3.367\cdot10^{-8}$ on the support. For the unprojected bound take the full shell-free upper $4.017\cdot10^{-8}(1.594)^2$ and estimate $U_1,U_0$ pointwise by the same product formulas. This gives $|FJ|<1.882\cdot10^{-7}$. The shell-free weighted upper also follows directly from the complete $2.887\cdot10^{-9}$ shell-free density times $1.5928^2$. The shell-free angular residual comes from the original R497/R536 determinant expansion; no angular truncation precedes that pointwise estimate. [Original angular moment and alias bounds](../notes/2026-12-07-e68bc6c3-R540-angular-moment-residual.md)

For the weak difference of unit columns integrate the $d''$ term by parts. The coefficients of $d'\phi_\tau,d'\phi_\theta,d'\phi$ are, up to overall sign, $-U_2,JAM,J[(a-A')M-pC]$. Their differences are bounded by $1.773\cdot10^{-7},7.835\cdot10^{-8},4.110\cdot10^{-7}$. The $d\phi$ row costs $.001117$. Since $\|d'\|_2<.0002308$, $\|d'\|_1\le2\ell^2$, $\|d\|_1\le2\ell^3$ and the trace is $<1.000008$, the full weak unit-column difference from zero is $<1.435\cdot10^{-10}$. The support avoids both caps and gauges.

Apply the R539 material-form transfer with $3.55\cdot10^{-8},2.6\cdot10^{-7}$ as the local projected and unprojected bounds. Set the auxiliary Dirichlet bubble and its jumps to zero, as this is the smooth reference. The field, scaled metric and exterior column costs against $B$ are $<.000034759,.000088674,.0000003501$. Their Euclidean product bound is $<.000098$, the relative perturbation is $<.445557$ and $\|L_x^{-1}\|<8437.434$. We use $M=8452.69$ below. The two complete caps outside the compact perturbation are those of the shell-free smooth field.

For clarity, write $d_L=.000098$ and $n=1+Md_L$. The original shell-free R539 signed projection, its parameter restoration and the R553 first Ritz projection give the following bound, including the outer cap primitives,
$$
 \begin{aligned}
 \|L_x^{-1}\mathcal N_x(0)\| \le{}&
 e+n(9.07365\cdot10^{-10})+
 M(1.176\cdot10^{-16}+4\cdot10^{-16}+10^{-15}+d_L e)\\
 &+|x|[n(.000077557+.000013634)+M(1.435\cdot10^{-10})]
 <2.7460\cdot10^{-9},
 \end{aligned}
$$
where $e=1.336288\cdot10^{-11}$. The last line integrates the smoothly varying source column; $\|L_x^{-1}B\|\le n$. There is no term from differentiating the frozen column along the base because its auxiliary coefficient there is zero. [Restored base parameters and signed projection](../notes/2026-12-07-e68bc6c3-R539-signed-first-projection.md)

## A common strong tube for every low zero

Use R549's ten shooting coordinates, consisting of four southern values, four slopes, $\delta\eta$ and $\delta\kappa$. For its affine-to-nonlinear homotopy take energy radius $3.63\cdot10^{-9}$, middle six-jet bounds $2.24$ times the original first directional bounds, and both polar and cut bounds $2$ times their original values. In the old table of 96 radial groups only group 56 can meet the new support. On that group take the maximum of each old entry and the corresponding entry
$$
 (2.588,.09,.77,1.13,.34,.14,60,1.594,.633,.391,2.42,.815,.894,.146,.035,.0181).
$$
These bound in order the original R539 inverse radial coefficient, radial, mixed and two first-order coefficients, potential and amplitude column, two radius bounds, absolute log slope, $J|X-C|/\inf D$, $J,D,|JM|,|JX|,|K|$ with $D=-CJ$. Substitution of the preceding common support bounds gives each entry. The amplitude uses $|g'|<.565, |g''|<5.484, |g|<1.235$ on this band. For the original group strong source add $3.05\cdot10^{-8}$ to its previous shell floor $5.59948\cdot10^{-9}$; the rest of this same group uses the old shell-free price. This covers both the compact support and its complement pointwise in time.

The full weak nonlinear remainder is $<9.3770\cdot10^{-14}$. The R549 estimates for all four exterior coordinates at each end retain the complete holomorphic polar graphs, including their means. With a starting linear step bounded by $2.80\cdot10^{-9}$, every zero of every slice of the homotopy inside the closed tube has energy $<3.592606\cdot10^{-9}$. Ratios to the strong boundaries are $<.943614$ in the middle, $<.803435$ on each positive collar, and $<.695865,.662332$ at the two cuts. The radial matrix is the compression $P_3[(1-s)D_0+sD_h]P_3$ up to overall sign. The initial infimum is $>.09$ and its change in the tube is $<.001$. Thus IVP continuation, compactness of the zero set and nonzero low slice degree follow on the **whole enlarged interval** exactly by the ten-dimensional R549 shooting argument. For the affine slice the same strong bounds apply with the nonlinear remainder zero. In particular this step does not require continuing a locally unique branch from the smaller box.

## Ordering both parameter faces against the physical irrational target

Let $\Theta'(\theta)=Q_{N,0}(\theta)$, $Q=-wC/\sqrt W$, where the north circle and its angular density are evaluated at the comparison field $v_b-q_3$. The signed control observer encloses each quintic jet in a symmetric interval and so includes this field. Since the controls and all their jets vanish near that circle, the same $\Theta$ applies to every smooth input on this interval. The new 730 radial panels with 1024 angle cells give
$$
    Q_{N,0}(f_x)\,\partial_x f_x>.00517906290,\qquad |x|\le6\cdot10^{-6}
$$
for the true positive foot of the smooth input. In the same terminal coordinate the zero-shell foot is within $2.634925\cdot10^{-10}$ of the R516 physical lock: the shell-free comparison bounds its volume in the moving terminal metric by $2.634924\cdot10^{-10}$, and conversion into the fixed $\Theta$ costs a factor $<1.000000002$. [Enlarged smooth physical column](../notes/2026-12-07-e68bc6c3-R549-expanded-smooth-x-column.md) · [Zero-shell comparison in the common terminal coordinate](../notes/2026-12-07-e68bc6c3-R540-first-order-physical-foot.md)

For any candidate low zero interpolate its physical field and amplitude on the straight segment from its own smooth base. The homogeneous column size is the actual $H^1\oplus\mathbb R^2$ bound above; no contraction of a proposed solution graph is used. Re-evaluate the R549 first-variation integrals on 8726 closed panels at $|\delta\eta|<2.27\cdot10^{-10}$, $|\Gamma''|\le6.25\cdot10^{-6}$. The root half-widths $10^{-10},10^{-9}$ follow from $|g''|<2.221,4.467$ there and the R549 real derivative lower bounds $20,2.2$. On the interpolation, allow a factor $1.001$ in the original radius, $D^{-1}$ and $J^{1/3}$, and an additive $.0002$ before that factor in $|X/C|,|M/C|$. To check these allowances use the $2.24$ middle tube and the previous shell prices: the three total frame changes relative to the degree-96 field are below $.000029$, $W>.630$, $-C>.386$, $|p|/w<1.514$ and $|a|/w<.514$. The determinant expansion with $|X|<8.153,|M|<1.143,|C|<7.6$ gives $|F|<.00060$ on the interpolating band. The two turn uncertainty intervals are included. The flux term $|Fp/(CW)|$ is below $.009$. For the suffix exponential use $e^I<1.04$: the original upper integral is $.015657$ and an additional $.011$ per unit time on length $<1.56$ covers this flux, the change in $uX/C$ and the old nearby reference correction. The directed calculation retains the signed primitive of $g''/(2\sqrt{-k})$ at both ends of every panel. Before the endpoint charts its complete volume costs
$$
 7.675846\|z\|_{H^1}+13.192431|\delta\eta|,
 \qquad\text{jointly }<2.773494\cdot10^{-8}
$$
by quadrature on $(z,16\delta\eta,\delta\kappa)$. [Physical ray formula and signed amplitude primitive](../notes/2026-12-07-e68bc6c3-R549-projected-rotation-drift.md)

The two true endpoint velocities are $e_i=z_\theta/(w\sqrt W Q)+c_0\dot t_i$, $c_0=-M/C$. Integrate their odd flows $T_i$ as in R549. For the trace one may use $\|z_\theta\|_\infty<6.02\,\|z\|_{H^1}$, by the weighted one-dimensional trace for the three nonconstant material modes. Thus this gradient is below $2.17\cdot10^{-8}$, and $|\dot t_i|<4.62\cdot10^{-10}$. The R549 angular bounds $|C_\theta|<6000$, $|M_\theta|<950$, $|(c_0)_\theta|<50000$, $|\partial_\theta\log Q|<16000$ still hold (the new shell is zero there). With $w\sqrt W Q=-w^2 C>.384$ these give $|T_i-\mathrm{Id}|<6.0\cdot10^{-8}$, and $(T_i^{-1})'<1.0012$. For instance $|(\log(-w^2 C))_\theta|\le6000/.386$, $|z_{\theta\theta}|\le9\|z_\theta\|_\infty$. The angular shift costs $16000(6\cdot10^{-8})$ in $\log Q$, the time shift costs at most $100000(10^{-9})$, and the fixed-point log change is $<.00012$. Hence $(T_N^{-1})'Q_{N,0}(T_N^{-1}f)/Q_{N,s}(f)<1.004$. In the fixed $\Theta$ coordinate each actual reparametrized foot is within $1.004(2.773494\cdot10^{-8})$ of its smooth input. Relative to the reference locked foot the two faces therefore have opposite strict signs, with absolute margin at least
$$
 6\cdot10^{-6}(.00517906290)-2.634925\cdot10^{-10}
 -1.004(2.773494\cdot10^{-8})>2.9650\cdot10^{-9}.
$$

Since the end charts commute with reflection, the reflected negative foot has the reverse ordering and its inverse yields the corresponding strict order of full return lifts. A strict comparison with a lift of irrational rotation forces strict rotation-number comparison, by R553's monotone semiconjugacy argument. This proves the opposite signs of $\rho-\alpha_{1693}$ on the two faces **where the ten low rows vanish**.

Finally adjoin the real control $x$ as an eleventh shooting coordinate. The true physical return and its chosen rotation lift are continuous in the open shooting tube (simple physical turns, strictly positive $Q$ and continuously varying ODE). On its boundary, either the ten low rows do not vanish, or $x$ is on an end face with the strict rotation sign just proved. Homotope the last row from the rotation difference to $x$ in its consistent orientation. These boundary alternatives exclude a zero throughout. At the end the last row is $x$ and the degree equals the nonzero slice degree at $x=0$ by excision and the product formula. Specifically, excise around the compact zero set on that slice and then freeze the first ten rows at $x=0$ there; along this second homotopy any common zero must have $x=0$. The original eleven-dimensional degree is nonzero. No uniqueness or continuous choice of low roots is required.

## A narrower actual rotation lock from the two harmonic lifts

The same argument gives a solution with
$$
 |x|<3.25\cdot10^{-6},\qquad
 \|(z,16\delta\eta,\delta\kappa)\|<2.135727\cdot10^{-9}.
$$
At $|x|=3.25\cdot10^{-6}$ the strict end margin in the north primitive is $>1.4694\cdot10^{-11}$. For comparison the margin at $3.60\cdot10^{-6}$ exceeds $1.47474\cdot10^{-9}$. No additional PDE discretization is needed for these comparisons. [Directed combination](../notes/2026-12-07-e68bc6c3-R556-harmonic-lift-prices.mjs) · [Both meridional inverse bounds and physical face costs](../notes/2026-12-07-e68bc6c3-R556-harmonic-lift-receipt.json)

Write $N$ for the R512 piecewise-linear nodal space, including the two Euclidean coordinates, and $Z$ for its zero-nodal complement equipped with $\|\partial_\tau z\|$. Denote by $i_N,i_Z$ the actual embeddings into the material Hilbert space. On each radial element $\int n_\tau z_\tau=0$ exactly, since $n_\tau$ is constant in material time and $z$ vanishes at both ends. With $s=\sqrt{1+9m^2}/(1449\cdot3.14)$, the value and angular terms therefore give
$$
 |\langle i_N n,i_Z z\rangle_{H^1\oplus\mathbb R^2}|
 \le s\|n\|\|z_\tau\|,\qquad \|i_Zz\|\le H_Z\|z_\tau\|,\quad H_Z=\sqrt{1+s^2}.
$$
These statements require no orthogonality of the two subspaces in the full norm. Let $A_{ij}=i_i^*B i_j$ be the original R512 blocks and $S$ their reduced nodal Schur complement. The right and left lifts are respectively
$$
 E_R=i_N-i_ZA_{ZZ}^{-1}A_{ZN},\qquad
 E_L=i_N-i_ZA_{ZZ}^{-*}A_{NZ}^* .
$$
R512 gives $\|A_{ZZ}^{-1}A_{ZN}\|\le r_R=\sqrt{\alpha^2+\beta^2}$ and $\|A_{ZZ}^{-*}A_{NZ}^*\|\le r_L=\alpha$. The transposed lift has no gauge contribution on $Z$; in the other direction both physical columns enter $\beta$. Thus $\|E_j\|^2\le1+H_Z^2r_j^2+2s r_j$. Solving the two exact block equations gives the full inverse from the whole material dual
$$
 B^{-1}=E_R S^{-1}E_L^*+i_Z A_{ZZ}^{-1}i_Z^* .
$$
This factorization retains the nonsymmetric finite raw-cap/gauge terms. Substituting the two R512 values of $a_Z,\alpha,\beta,\|S^{-1}\|$ gives $\|B^{-1}\|<3011.35,1885.25$ for $m=3,7$ respectively. Both bounds cover every radial degree of freedom at that original input.

On the present enlarged $m=3$ family the already established complete $\|L_x-B\|<.000098$ now gives $\|L_x^{-1}\|<4272.0990$. In the earlier signed Newton estimate insert this value in both occurrences of $M$. The complete nonlinear remainder in the same common strong tube costs $<9.377\cdot10^{-14}$. Hence on every slice, every low zero in the tube obeys the sharper affine bound
$$
 \|(z,16\delta\eta,\delta\kappa)\|
 <1.312689\cdot10^{-9}+.000129983|x|+4.005948\cdot10^{-10}.
$$
Use the unrounded directed values in the face calculation. All prior strong, chart and transported metric bounds still apply. With $|x|\le3.25\cdot10^{-6}$ the reference and total volume cost is $<1.681727\cdot10^{-8}$ compared with the direct $3.25\cdot10^{-6}(.00517906290)$. The same relative degree on this narrower interval gives the conclusion. A sharper location of this root is not inferred from a pointwise lower bound on the derivative of the smooth input alone.
