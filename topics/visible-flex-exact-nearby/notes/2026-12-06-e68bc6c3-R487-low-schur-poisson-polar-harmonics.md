# The two true polar graphs on the physical shooting interval

Use the final R497 state with SHA256 **27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203**. Replace its scalar by $v_b+c$ for any real $|c|\le10^{-8}$ at the fixed physical metric. Use each genuine cap defined by these complete scalar Dirichlet data in the negative branch of R484, and convert its full normal graph to the conormal convention of the same shifted annular trial. With $H^{1/2}$ and $H^{-1/2}$ on the physical angular circle, the following dimension-independent bounds hold.

| Cap | True normalized support $\|H/d_0-1\|$ on the entire cap | Actual cap DN distance to $a_*|D_\theta|$ | Raw trial graph distance to the fixed reference |
| --- | ---: | ---: | ---: |
| South | $<.000088644$ | $<.000357728$ | $<.000378239$ from $.225620999|D_\theta|$ |
| North | $<.0000048410$ | $<.000036175$ | $<.000038449$ from $.143429934|D_\theta|$ |

The middle column holds on every analytic translate $|\Im(3\theta)|\le\log1.01$. The last column is the real material operator norm, including the constant harmonic. The full weighted norms of the raw conversion coefficients $(m,n)$ are respectively less than $(.000004572,.000001531)$ and $(.000001645,.00000002122)$. All intervals here already include the movement of the recovered center $d_0$ along the entire real shooting family.

**The true nonlinear cap.** Use the outward polar clock $\tau\le0$ ending at the cut. The weighted Wiener norm on coefficient histories is the sum of $1.01^j$ times the full meridional supremum for each physical harmonic $3j$. The common R484 constant shooting chart gives $|d_0(c)-d_0(0)|<4.80\,10^{-9}$ and the normalized Dirichlet norm below $.001181175,.000139511$. With $x=\|T\|/.989153$ the true curvature trace obeys $\|A\|\le x$. The R478 balls $r=.0025,.00030$ are still invariant: $2x+6.42b_*\le r$, where $b_*=r^2/(1-r)+e_*r$ and $e_*=\sup|k/\rho^2-1|=0,.000022$. In particular $\|a\|+\|b\|\le r$ throughout both analytic caps.

For the signed meridional reconstruction write $Y/d_0=\xi U+\upsilon V+(1+D)N$. Use the notation $T_s=H_0(1+e_*)/(1-r)$, $c_0=.9997$, $L=w_{\rm cut}/c_0$ from the cap energy proof. It gives from the cut three-component bounds a number $d_{\rm old}$ controlling $\|D\|$, and then
$$
 \|\xi\|_{c_0}+\|\upsilon\|_{c_0}\le X
 =L[|H_0-1/|d_0||+H_0(d_t+(e_*+r+r^2)/(1-r))+T_s d_{\rm old}] .
$$
The subscript $c_0$ inserts $e^{-c_0\tau}$ in the history supremum; $d_t=0,.00005$ bound $|1-\rho/(wH_0)|$. The cut norms are recomputed with the enlarged actual $d_0$ intervals. In particular $X<.009628,.001552$. Integrate the exact normal equation $D_s=-L_{\rm curv}\xi-M_{\rm curv}\upsilon$ **with this second tangential estimate** from the cut. Since $w(\tau)\le w_{\rm cut}e^{c_0\tau}$ and $\|L_{\rm curv}\|+\|M_{\rm curv}\|\le T_s$,
$$
 \|D\|_0\le d=.000343201x+\frac{T_s w_{\rm cut}X}{2c_0}.
$$
The angular sum outside each meridional supremum is preserved by applying the estimate coefficientwise to the Wiener convolution. This gives the first numerical column.

**The harmonic extension of the first curvature harmonic.** In the R478 half-line formula take the homogeneous incoming term with *all* the true angular cut coefficients,
$$
 \Phi=\sum_{j\ge1} A_j \exp\!\left(\int_0^\tau(3j-u(1+c_g))\right)e^{3ij\theta},
 \qquad c_g=k/\rho^2.
$$
Write its cosine and sine coefficient fields as $a_L,b_L$. The exponent for each harmonic is nonpositive, since $3j>u(1+c_g)$ and $\tau\le0$. The nonhomogeneous kernels of R478, including the homogeneous correction from $m(0)$, give $\|a-a_L\|+\|b-b_L\|\le6.42 b_*$. The normalized cofactor in the genuine cap energy equals
$$
 {t\over (1+D)^2}
 \begin{pmatrix}1+a&-b\\-b&1-a+(c_g-1+a^2+b^2)/(1+a)\end{pmatrix},
 \qquad t=\rho/(wH_0).
$$
Its difference from $I+\left(\begin{smallmatrix}a_L&-b_L\\-b_L&-a_L\end{smallmatrix}\right)$ has pointwise operator norm on each complete translated cylinder bounded by
$$
 h=\frac{d_t+(1-d)^{-2}-1}{1-r}+6.42 b_*+\frac{e_*+r^2}{1-r}.
$$
In fact the maximum row norm of the matrix before multiplication by $t/(1+D)^2$ is at most $1/(1-r)$, using $0<c_g\le1$ and $\|a\|+\|b\|\le r$. The coefficient sum estimates on each row and column give the same bound for the spectral norm.

Use the flat full Poisson extension $J$ on each half-cylinder. Between physical harmonics with nonzero indices $k,\ell\in3\mathbb Z$, the trace-free linear matrix has zero Poisson pairing for $k\ell>0$: the two diagonal products cancel and the mixed products cancel. The constant input also has zero gradient. If $k\ell<0$, the only coefficient that can contribute has $3j=|k|+|\ell|$. Its modulus on either translated circle, in the boundary homogeneous $H^{1/2}$ normalization, is at most
$$
 \frac{2\sqrt{|k\ell|}}{|k|+|\ell|}\,1.01^j|A_j|\le1.01^j|A_j|.
$$
This follows by integrating the two Poisson factors $e^{(|k|+|\ell|)\tau}$ times the radial decay factor in $\Phi$, bounded by one. Replacing the homogeneous weight by the inhomogeneous $H^{1/2}$ weight only decreases this bound. For each fixed row and for each fixed column the admissible $j$ are distinct and $j\ge2$. Thus the entire Poisson-to-Poisson compression of the displayed trace-free matrix costs at most $\sum_{j\ge2}1.01^j|A_j|\le x$. In particular its entire first-harmonic contribution vanishes exactly, on every analytic translate.

The cut-to-cut analytic cap proof gives the remaining zero-trace perturbation $e_{YY}=E_A+P_0/(4c_0^2)$ and either mixed perturbation $e_{JY}=E_A+P_0/(2c_0\sqrt{2c_0})$, where $E_A=(1+d_t+(e_*+r+r^2)/(1-r))/(1-d)^2-1$ and $P_0=2H_0w_{\rm cut}^2/(|d_0|(1-d)^3)$. The preceding computation gives $e_{JJ}\le x+h+P_0/(2c_0)$. Therefore exact elimination of every zero-trace meridional function gives the middle column from $a_*[e_{JJ}+e_{JY}^2/(1-e_{YY})]$. Here $a_*=H_0/d_0(c)^2$. A separate certificate for the actual $\sum_{j\ge2}1.01^j|A_j|$ can be substituted for $x$ in $e_{JJ}$ alone.

**Conversion to the actual raw boundary graph.** The complete old two-cut conormal receipt explicitly charged $z E_{\rm old}$ in its angular normal mismatch, $z=w\rho|d_0(0)|$, $E_{\rm old}\ge.042347 x_{\rm old}$. The same strictly smaller floors for the old assigned budget as in the signed forcing proof apply. For the final state the true angular charge can be replaced by $z[b_*+.000343201x(1+2x+1.401b_*)]$. Indeed the exact angular discrepancy is the derivative of $I(1+u|D_\theta|^{-1})^{-1}[(B-A)+BD-D-(aD)^\circ]$ times $z$; both Fourier multipliers for this derivative have norm at most one. Retain the previously proved signed full unshifted mismatch. Along the shooting interval add the uniform R484 mean and angular normal derivative changes to these two bounds. This gives full derivative errors $\|\partial_\theta(p_b-p_c)/w^2\|<.000014227,.00000019704$. For the values use the unshifted $3.212\,10^{-9},2.076\,10^{-10}$ with the R484 mean and oscillatory increments. The two exact raw conormal identities of the original proof now give the displayed $m,n$ bounds. They use the true cut support, center and curvature input throughout the shifted domain.

Finally multiplication on $H^{\pm1/2}$ costs at most eight times the $1.01$ Wiener norm on the real circle. The raw graph is $(1+m)\Lambda+n\partial_\theta$. Add $8[(a_*+\delta)\|m\|+\|n\|]$ to the middle-column price $\delta$, and the change from the actual $a_*$ to the fixed coefficient stated in the last column. This proves the two complete raw errors including all omitted modes in either argument. It supplies a polar boundary term for the remaining full meridional and angular matching problem.

[Initial complete polar energy](2026-12-06-e68bc6c3-R487-low-schur-final-cap-energy.md) · [True cap history bounds and full Poisson reduction](2026-12-06-e68bc6c3-R487-low-schur-final-analytic-cap.md) · [Original measured conormal and its assigned charges](2026-12-06-e68bc6c3-R487-low-schur-cap-trial-flux-interface.mjs) · [Signed nonlinear boundary mismatch](2026-12-06-e68bc6c3-R487-low-schur-signed-material-forcing.md) · [Whole physical constant-shooting interval](2026-12-06-e68bc6c3-amplitude-final-physical-constant-cap-rows.md) · [Integer kernel](2026-12-06-e68bc6c3-R487-low-schur-poisson-polar-harmonics.mjs) · [Short receipt](2026-12-06-e68bc6c3-R487-low-schur-poisson-polar-harmonics-receipt.json)
