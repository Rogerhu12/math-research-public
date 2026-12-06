# Finite-energy Green coordinates on the entire physical cylinder

Use the material angle $\theta$ of period $2\pi$ and integrate against $ds\,d\theta/(2\pi)$. The global radial clock $s$ agrees with the southern outward polar time up to translation and with its negative in the north. On the finite annulus any bounded positive radial change of clock is allowed if the conductivity and trial are transformed together. Let $A=\sqrt{\det\gamma}\,\gamma^{-1}$ in these coordinates, $\gamma=(g-dr^2)/r^2$, $r=\sqrt{2v}$. Thus $A$ is symmetric positive definite with determinant one. Use $J(x,y)=(y,-x)$.

A continuous circle-valued lift $\Phi^*-\theta$ and a potential $H^*-s$ are single-valued and periodic. Assume they are locally $H^1$, with $H^*=s+\mathrm{const}$ and $\Phi^*=\theta+\mathrm{const}$ on both true caps. The constants at the two cuts are allowed to differ. More generally the existence argument requires the same degree and finite-energy departures on the ends. For a uniformly elliptic real $A$, write
$$
 R=A\nabla H^*-J\nabla\Phi^*,\qquad
 E_G^2=\int R^\mathsf{T}A^{-1}R .
$$
If $E_G<\infty$ there is a unique unit-flux Green gradient on the whole cylinder, with a degree-one conjugate. It obeys the **exact identity**
$$
 E_G^2=\int|\nabla(H-H^*)|_A^2+
             \int|\nabla(\Phi-\Phi^*)|_A^2. \tag{1}
$$
No bound on an angular Wiener contraction enters. Across an unmatched artificial cut this is an assertion about the weak transmission problem. For a regular closed augmented solution the Green pair supplies the global conformal coordinate and the axial conformal Killing vector used in [the threefold KW energy tests](../results/R502-a-uniform-threefold-axial-field-and-two-energy-tests-for-the-physical-border.md).

## Existence, period and orthogonality

Take the completion of compactly supported smooth potentials for the norm $\|\nabla u\|_{L^2}$, represented locally modulo a constant by Poincaré on increasing compact subcylinders. The inner product $\int\nabla u^\mathsf TA\nabla v$ gives an equivalent Hilbert norm. Riesz representation gives $u$ with
$$
 \int\nabla\eta^\mathsf TA\nabla u=-\int\nabla\eta^\mathsf TR
$$
for every test in the completion. For $H=H^*+u$, the current $p=A\nabla H$ has zero distributional divergence since $J\nabla\Phi^*$ does. Consequently its mean radial flux is constant. On each true cap $A\to I$ uniformly and $\nabla u\in L^2$. There is a sequence of circles escaping along the cap on which $\|\nabla u\|_{L^2_\theta}\to0$. The mean radial flux there tends to $1$, the flat trial flux. Hence its constant value is exactly $1$. Integrating the closed one-form $J^{-1}p$ gives a conjugate $\Phi$ of angular degree one, with $\Phi-\theta$ periodic. Subtracting the trial yields $J\nabla(\Phi-\Phi^*)=R+A\nabla u\in L^2$. The variational equation makes this last vector orthogonal to $\nabla u$. Expanding the square and using $J^\mathsf TA^{-1}J=A$ gives (1). For uniqueness among all finite-energy corrections, their gradients lie in the same completion. In fact the mean-free part is $L^2$ by the angular Poincaré inequality and can be cut off. Approximate the radial mean derivative in $L^2(\mathbb R)$ by compact smooth functions, then cancel each integral against a compact bump of equal integral and arbitrarily small $L^2$ norm by dilation. Each resulting radial derivative has a compact primitive. This proves the completion claim and uniqueness up to scalar constants.

## Joint absolute cap price throughout the physical ball

Both true R484 Dirichlet traces may range over their entire ball $\|T\|\le .00296745$. At the reference cuts both means belong to $(2.211876217925568,2.211876217925588)$. Allow $|\delta\langle v\rangle|\le2\cdot10^{-5}$ and $|\delta\log w_{\rm cut}|\le2\cdot10^{-5}$, preserving the R478 cap profiles and clocks. The north scale may vary with this cut radius. In the south the stated bound also allows the harmless estimate $w_{\rm cut}\le e^{-4+2\cdot10^{-5}}$. The exact R484 mean ratio belongs to $[1,1.001604]$, so the selected $|d_0|$ is between $2.09$ and $2.12$ throughout. The base northern cut has $w_{\rm cut}<.0097333034$. Write $H_0=.998$ in the south, $H_0=\sqrt{.835}/W_N$ in the north. The explicit northern R478 clock gives $x(5.2)<.0068$, $w_{\rm cut}=W_N x(5.2)$. Hence both $w_{\rm cut}<.0184$ and $w_{\rm cut}H_0<.0184$ in either cap. The full R478 shape price is $\|II\|<1.02\rho/w\le1.02H_0$.

Let $\tau\le0$ be outward time from a cut. Write $c_0=.9997$. Since $u_{\rm out}>c_0$, the meridian length from the pole to $\tau$ is bounded by $\ell(\tau)=w_{\rm cut}e^{c_0\tau}/c_0$. At the cut the exact reconstruction is
$$
 Y=X_{\rm emb}-O=d_0[hU+\rho\phi'V+(1+D)N],\qquad
 |h|<.040044,\quad |\rho\phi'|<.02(3\cdot.004033/8),\quad |D|\le .0000012 .
$$
The change of $Y$ along a meridian has length at most $\ell(0)$; thus throughout the cap
$$
 2.07<|Y|<2.15 .
$$
By threefold equivariance the center is axial and $Y^\top=0$ at its pole. Along a unit-speed meridian with tangent $U$, the tangential covariant derivative obeys $\nabla_UY^\top=U+(Y\cdot N)S(U)$ in the convention $S=-dN$. Its magnitude has bound $1+2.15(1.02H_0)$. Integration from the pole yields the simultaneous bounds
$$
 |Y^\top|\le\frac{.0184+2.15(1.02)(.0184)}{c_0}e^{c_0\tau}<.059e^{c_0\tau},
 \qquad |Y\cdot N|=\sqrt{|Y|^2-|Y^\top|^2}>2.069 .
$$
In physical isothermal coordinates the real Beltrami modulus of the conductivity is
$$
 |\mu|=\frac{|Y^\top|^2}{(|Y|+|Y\cdot N|)^2}<b e^{2c_0\tau},\qquad b=.000204 .
$$
With the flat unit trial one has $R=(A-I)e_s$. Pointwise Cayley–Hamilton in dimension two gives $(A-I)A^{-1}(A-I)=A+A^{-1}-2I=(\mathrm{tr}\,A-2)I$. The two eigenvalues of $A$ are $(1\pm|\mu|)/(1\mp|\mu|)$; hence the **whole directional energy** equals $4|\mu|^2/(1-|\mu|^2)$. The integral over either infinite cap is at most $b^2/[c_0(1-b^2)]$. The joint absolute cap root-energy, including every angular frequency, is less than $.000288543<.000289$. Annular squared energy can be added directly to these two squared prices. The previously proved smaller strong angular norms at the particular reference caps use their actual smaller trace amplitudes; they are not needed here. [Reference means and cut radii](2026-12-06-e68bc6c3-R487-low-schur-final-cap-energy.md) · [Full true cap shapes](../results/R478-two-genuine-threefold-polar-caps-with-full-quantitative-boundary-graphs.md) · [Scalar cap chart](../results/R484-a-full-scalar-dirichlet-chart-on-both-threefold-positive-polar-caps.md) · [Directed rational price](2026-12-06-e68bc6c3-R487-low-schur-uniform-polar-green.mjs) · [Receipt](2026-12-06-e68bc6c3-R487-low-schur-uniform-polar-green-receipt.json)

## Both punctures and the genuine closed surface

On each actual R484 cap the map $n=Y/r$ satisfies $\gamma=n^*g_{\mathbb S^2}$. Its area factor relative to $g$ is $|Y\cdot N|/r^3>0$, so stereographic coordinates of $n$ yield an oriented regular $C^2$ isothermal coordinate $\zeta$ near its pole, centered at zero. Put $\xi=e^{s+i\theta}$ in the south and $\xi=e^{-s-i\theta}$ in the north. These are smooth material coordinates at zero. Indeed the R478 equations give $u_{\rm out}=1+O(w^2)$ smooth in $w^2$ with $d\log w/d\tau=u_{\rm out}$, so $w/e^\tau$ extends as a smooth positive radial factor. At the pole $dr=0$ by symmetry. The differential of $n$ is a nonzero similarity there, because $\gamma=g/r^2$ at the pole and the chart $\xi$ is isothermal for $g$. After choosing the orientation,
$$
 \zeta=a\xi+O(|\xi|^2),\qquad D\zeta=a+O(|\xi|),\qquad a\ne0 .
$$
It follows directly by differentiating the quotient that $\log|\zeta|-\log|\xi|$ has bounded material gradient on the punctured coordinate disk. In either cap $H\mp\log|\zeta|$ is weakly harmonic in $\zeta$ away from zero and has finite Dirichlet energy by construction and planar conformal invariance. Its real polar Fourier coefficients satisfy the separated harmonic equations. Finite Dirichlet energy excludes the mean logarithm and all negative radial powers, leaving a harmonic function on the disk. The conjugate gives $e^{H+i\Phi}$ in the south and $e^{-H-i\Phi}$ in the north a simple zero and nonzero derivative in $\zeta$. This proof needs only (1).

On a regular truly closed augmented sphere, $e^{H+i\Phi}$ is globally a single-valued meromorphic function in the oriented conformal structure, with a single simple pole. For a finite value $a$, the argument principle on the closed surface applied to $f-a$ gives exactly one preimage counting multiplicity: the integral of $d(f-a)/(f-a)$ around all zeros and poles is zero by Stokes on their complement. This makes $f$ globally one-to-one with nonvanishing conformal derivative. In the regular Green coordinate at either pole,
$$
 X=\nabla_\gamma H/|\nabla H|_\gamma^2
$$
is the signed Euler vector field (positive south, negative north). It is intrinsically smooth on the two round caps and $C^1$ in their material coordinates, with $X=0$, $DX=\pm\mathrm{Id}$ at the poles. Boundary integrals of $|X||\nabla X|$ around small punctures are $O(|\zeta|^2)$. Thus the global conformal-vector Bochner identity has no polar boundary energy. Regularity on each genuine cap makes no identification of unmatched traces across its artificial cut.

## Strong asymptotic at the reference caps when the Wiener Green criterion holds

The alternative complete-cylinder Wiener construction, if its contraction criterion holds, gives bounded first derivatives of $f=H+i\Phi$ with the coefficient sum outside the radial supremum and a positive angular weight. The following additional rates apply to that reference solution; the existence and pole statements above are independent of this criterion.

**Integrability of the derivative correction.** The earlier true-cap calculation gives the strong weighted bound
$$
 \sum_j1.01^{|j|}\sup_{\tau\le0}e^{-1.9994\tau}|\mu_j(\tau)|<
 \begin{cases}.000023191 &\text{south},\\ .00000060155&\text{north},\end{cases}
$$
for the actual Beltrami coefficient, with outward cap time $\tau$ measured from its respective cut. Fix $0<d<1.9994$ and any smaller common positive angular weight from the complete-cylinder construction. On the finite intervening annulus the radial weight $e^{d|s|}$ is bounded. Thus the weak source $g=f_{\bar z}=\mu f_z$ obeys the same weighted finiteness, with the angular coefficient sum outside the weighted radial supremum; multiply by convolution against the bounded unweighted-in-$s$ first derivative. Here $z=s+i\theta$. The exact cylinder identity is $f_z=1+\mathcal B g$. For the zero mode, the difference between $f_z$ and $f_{\bar z}$ is $-i f_\theta$ and its average is one. On each nonzero frequency the flat transform is the identity minus twice the one-sided exponential average of exponent $k=3|j|$. These formulas follow directly by solving the single first-order Fourier equation on the line; any additional bounded homogeneous derivative at nonzero frequency vanishes.

For either sign of transport and $t\ge0$,
$$
 \int_0^\infty k e^{-kt}e^{-d|s\pm t|}\,dt
 \le e^{-d|s|}\frac{k}{k-d}\le e^{-d|s|}\frac3{3-d}.
$$
The zero mode is unchanged. Consequently $f_s-1$ and $f_\theta-i$ are $O(e^{-d|s|})$ in the same strong norm. Integrating in $s$ gives a finite limit at both ends for $f-s-i\theta$ at each angle. Integrating the angular derivative estimate between two angles shows each limit is a single constant $b_\pm$. The angularly periodic remainder after this constant is again $O(e^{-d|s|})$ uniformly. The weighted estimate uses the actual cap decay and the complete frequency kernel, rather than only an unweighted bound on a numerical posterior.

[Complete-cylinder angular construction](2026-12-06-e68bc6c3-R487-true-green-beltrami-and-angular-tail.md) · [Reference cap strong coefficient bounds](2026-12-06-e68bc6c3-R487-low-schur-final-analytic-cap.md)
