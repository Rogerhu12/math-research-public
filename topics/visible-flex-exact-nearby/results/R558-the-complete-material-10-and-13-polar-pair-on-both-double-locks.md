# R558. The true polar 10/13 Wronskian on both moderate double locks

**Proved.** On each of the actual R540 media, take the southern raw polar graph on the two R547 material heights and the northern adjoint raw graph on its two heights. Propagate the complete material equation between the two true simple turns. In input order 10,13, its full tested matrix $-\mathcal W$ lies in
$$
\begin{pmatrix}
[.26998867,.28450516]&[-.00431849,.01405918]\\
[-.00772891,.01748345]&[.01946765,.04858086]
\end{pmatrix}.
$$
Its determinant belongs to $[.0050102419609545,.0139301674841314]$ and its Euclidean inverse norm is below $57.781$. The cap graphs include their true polar cuts, the constant mode and all angular couplings. The central propagation also retains every intermediate mode. The conclusion concerns these two incident and two tested traces. The Schur complement with all other incident traces and transfer to the R556 nonlinear medium are separate obligations.

## Critical transfer between the two turning circles

Let $T_{12}$ take physical momentum at zero southern height to northern height. On the complete material $L^2$ threefold circle,
$$
                 \|T_{12}\|_{2\to2}<85.826 .
$$
We give the estimates used for the actual two media. The earlier [critical propagation note](../notes/2026-12-07-e68bc6c3-R547-critical-l2-propagation.md) defines the physical coefficients, orientation and closed-cell coverage. Use $t$ inward on either half, $A=1/a$, $\kappa=-k$, and the common physical section $\tau_m=5.45176731631273$. Write $p=\phi_\theta+z$, $z=\langle p\rangle$, with the material primitive gauge as in that note. Use positive constants $\omega,\mu$ and squared energies
$$
 E_1^2=\langle D y_\theta^2+a p^2/\kappa+\omega A y^2\rangle,\qquad
 E_0^2=\langle A y^2+\phi^2/(\kappa D)\rangle+\mu z^2/\kappa .
$$
With $J$ the drift Jacobian, $g_A=(\log(AJ))'$, $g_D=(\log(D/J))'$ along the drift. The full trial density identity computes these without a third derivative in the whole-band energy rates. Put $l=-(\log\kappa)'$. The three diagonal rates in $E_1^2$ are $(g_D,-g_A+l,g_A)$ and the only off-diagonal entry is bounded by $\sqrt{\kappa/\omega}\,|\omega-aV/\kappa|$. The three diagonal rates in $E_0^2$ are $(g_A,-g_D+l,l)$. The three couplings are bounded by
$$
 \sup\sqrt{a\kappa/\mu}|1-\mu V/\kappa|,\qquad
 \sup(|V|\sqrt a)\,\sup D^{-1/2}/(3\sqrt\kappa),\qquad
 \sup|c|/\sqrt{\mu D}.
$$
The $1/3$ follows from the inverse physical angular derivative on the full threefold mean-zero sector. Off-shell potential errors divided by $\sqrt\kappa$ are integrated with the directed simple-root weights. The integral of the positive part of the base $l$ is paid by the original signed logarithmic enclosures. After subtracting that scalar from the diagonal matrix, the remaining entries use the separate bounds on $l_+$ and $\min(l,0)$. The true compact shell changes the bound for its logarithmic integral by less than .035347 on the northern half. For the strong matrix evaluate the upper eigenvalue of its two-by-two corner and the uncoupled entry. For the weak matrix, a numerical positive test vector supplies a candidate; the checker encloses all three componentwise row quotients of the symmetric upper comparison matrix. Integrating the positive upper squared-energy rates and dividing by two bounds propagation from any intermediate source time. The angular and time bounds apply to the same selected physical medium throughout each propagation.

**Momentum lift.** Write $QJ=Q_e e^{\int\mathcal H}$, $\alpha=a/J$, $d=D/J$. In the drift chart the following exact correlated coefficients are used:
$$
 \alpha=\frac{wW e^{-\int\mathcal H}}{Q_e},\qquad
 d=\frac{e^{-\int\mathcal H}}{wW Q_e},\qquad
 \sqrt d\,\alpha=\sqrt{wW}\left(\frac{e^{-\int\mathcal H}}{Q_e}\right)^{3/2}.
$$
For input $P$ in an incident material Fourier band $n\le|k|\le n'$ choose a time $t_*>0$. Subtract the zero-height trial with momentum $X_*P$ up to $t_*$ and zero thereafter, where $X_*$ denotes the push-forward of a circle density. The equation for the discrepancy has a height source before $t_*$ and a single momentum atom there. The latter can equivalently be obtained by shrinking continuous ramps on a regular interior interval. The strong source norm before the atom is at most
$$
 \sqrt{\big(\sup\sqrt d\,|\alpha_x|+n'\sup\sqrt d\,\alpha\big)^2+
             \omega\sup\alpha}\,\|P\|_2 .
$$
The weak source norm is at most $\sqrt{\sup\alpha}\,\|P\|_2$. The two atom prices are respectively $\sqrt{\sup\alpha/\kappa}$ and $1/(n\sqrt{\kappa\inf d})$. For the mean the latter is replaced by
$\sqrt{(\mu+(\int_0^{t_*}\sup|c|)^2/\inf D)/\kappa}$
using the primitive $X^{-1}-\theta$ and the actual mean equation. Each source and atom is multiplied by its remaining inward gain to the common section. The checker selects a valid time independently for each of the two energies, each root and each band. Both estimates continue to concern the very same exact trace. The integrated bound on $|\alpha_x|$ includes $|(\log Q_e)_x|$, $|(\log W)_\theta|J$ and $\int|\mathcal H_\theta|J$. At a true root the zero-initial-discrepancy limit follows for smooth data from the regular first-order material equations. Density extends the estimates to the stated trace space.

**All frequency pairs.** For any two traces at the common section, integrate the primitive once by parts in the conserved Wronskian. Cauchy–Schwarz in its three components gives
$$
 |\mathcal W(Z_S,Z_N)|
 \le \sqrt{\kappa_m}\max\{1,\sqrt{\langle a_m\rangle/(\omega\mu)}\}
                 E_{1,S}(\omega) E_{0,N}(\mu),
$$
and the estimate with the two traces reversed. The mean price uses $|\langle y\rangle|^2\le\langle a_m\rangle\langle A_m y^2\rangle$. This directly pairs the two physical traces and uses a single copy of the middle-section metric.

The positive input bands are $3\,2^p\le |k|\le3(2^{p+1}-1)$, with the constant input separate. Both signs belong to a single band. For $0\le p<29$ use the selected interior atom. For $p\ge29$ use $t_*=T2^{-2p/3}$ in the certified .0005 root window. Its uniform $\kappa\ge m t$ bound gives strong and weak constants $C_1 2^{p/3}$ and $C_0 2^{-2p/3}$. More explicitly the terms inside these constants, before the gain, are
$$
 T(6D_\alpha+2^{-29}(D_{\alpha x}+\sqrt{\omega A_+}))+
       \sqrt{A_+/(mT)},\qquad
 T\sqrt{A_+}+1/(3\sqrt{mD_-T}),
$$
where $A_+,D_-,D_\alpha,D_{\alpha x}$ enclose $\alpha,d,\sqrt d\,\alpha,\sqrt d\,|\alpha_x|$ in their respective upper/lower directions. Any of the tested admissible positive $T$ is sufficient. The finite-frequency constants and these tail bounds are computed independently for $\omega=1,2,4,8$ and $\mu=1/4,1/2,1,2$.

For each pair of finite input bands choose the smaller of the two Wronskian bounds and independently minimize over the admissible weights. For a head-to-tail pair sum the squares of $2^{-2p/3}$ starting at $p=29$. For the tail-to-tail entry set $r=2^{-1/3}$, and let $a_*,b_*$ be the two strong/weak pair constants in the two orientations. Taking the decaying orientation on the two strict triangular halves yields the Hilbert–Schmidt bound
$$
 r^{29}\sqrt{\frac{\min(a_*,b_*)^2+
                (a_*^2+b_*^2)r^4/(1-r^4)}{1-r^2}} .
$$
The resulting nonnegative comparison matrix has 31 rows and columns including both the mean and the infinite tail. For positive weights $u_i,v_j$ apply the rectangular Schur test $\sqrt{\max_i (Mv)_i/u_i\,\max_j(M^Tu)_j/v_j}$. Numerical singular vectors only select the positive weights. The final products, quotients and rounding margins are recomputed with 60-digit decimal arithmetic. Orthogonality is needed only on the incident boundary partition. This gives the stated $85.826$ without any projection inside the material equation. The comparison for nonconstant input at both ends is below $63.112$, and for input orders at least 8 at both ends it is below $21.878$.

## Closing the four raw polar pairings

The [complete signed cap tests and central material propagation](../notes/2026-12-07-e68bc6c3-R547-corrected-central-wave.md) give the intermediate matrix with its actual incident heights. The [strong conormal enclosure](../notes/2026-12-07-e68bc6c3-R547-strong-polar-conormals.md) bounds the southern defects by $.00260821,.00362170$ and northern defects by $.00188200,.00207145$. The [opposite full-wave height estimate](../notes/2026-12-07-e68bc6c3-R547-two-mixed-errors.md) gives $.262,.373$ from the south and $.745,.913$ from the north. For entry $(i,j)$ add the two mixed error prices and
$85.826\|\Delta_{S,i}\|_2\|\Delta_{N,j}\|_2$ for their propagated product. The combined prices, in row-major order, are below $.002857491,.003387715,.003985146,.004723145$. Outward endpoint interval multiplication gives the determinant, and $\|M^{-1}\|_2\le\|M\|_F/\det M$ gives the reported inverse. These are the physical raw graphs on the two moderate double locks, with the original finite low background corrections and the entire two simple-root shell ranges from R540.

[Two signed critical observers](../notes/r508_physical_material_integral/matched_critical_impulses.py) · [Infinite-frequency comparison](../notes/r508_physical_material_integral/matched_critical_comparison.py) · [Polar determinant arithmetic](../notes/r508_physical_material_integral/true_polar_pair_price.py) · [Short receipt, run identities and interval prices](../notes/2026-12-07-e68bc6c3-R558-true-polar-pair-receipt.json)
