# R1237. One optical mean controls finite accumulation of the resonant oscillator spectrum under non-small angular potentials

**结论范围：** 已证下述无限维谱与真实径向设计结论；有限核、完整帽边界、宏幅准入和全闭管仍须实际解决，本条不是本课题完成证明。

Consider the actual finite negative pocket used in R1236. In its native coordinate, its reference has $Q=(x/T)^2-1$ through both turning points and their two retained positive buffers, with a fixed positive quadratic irrational $T$. We first prove a full-line model result on all even nonzero Fourier frequencies. We then recover the physical axial-height potential, account for genuine lower-order optical changes on the interior of the negative pocket and allow positive-side second-order changes that vanish to the order of the canonical root extension. The result is a Fredholm criterion at zero. It neither rules out a finite kernel nor pays the other cap's return equations at a large amplitude.

## Arithmetic, sparsity and the physical measure

On the $\pi$-periodic angle use the even frequencies $m=2,4,\ldots$, with both signs for the complex model, equivalently both sine and cosine sectors. Omit the angular mean. On this Hilbert space $\mathcal H$ define the self-adjoint direct sum with its graph domain of
$$
 H_m=-\partial_x^2+m^2(x^2/T^2-1),\qquad -\infty<x<\infty .
$$
When a multiplier does not preserve the omitted mean, multiplication means its orthogonal compression to $\mathcal H$. Coefficients are themselves $\pi$-periodic. Real mirror-even coefficients also preserve the cosine sector used in R1236. At an actual cap the mean is solved with its physical radial boundary conditions; adding the unrestricted full-line free Laplacian at $m=0$ would change the spectral claim.

Write the irreducible integral equation of $T$ as $A T^2+B T+C=0$, with conjugate root $T'$. Both are real and $T'\ne T$; $A$ here denotes the quadratic's leading coefficient only. The normalized Hermite basis diagonalizes each channel with eigenvalues
$$
 \lambda_{mj}=\frac{m}{T}(2j+1-Tm),\qquad j=0,1,\ldots,\quad m>0.
$$
For a fixed bounded energy interval there is at most one such $j$ for each sufficiently large $m$. If $n=2j+1$, the nonzero integer
$$
 \mathcal N=A n^2+Bnm+Cm^2=A(n-Tm)(n-T'm)
$$
stays bounded on an infinite sequence with bounded $\lambda_{mj}$. Taking a subsequence of fixed $\mathcal N$ shows every finite limit belongs to
$$
 \mathcal L=\left\{\frac{k}{A T(T-T')}: k\in\mathbb Z,\ k\ne0\right\}.      \tag{1}
$$
The exclusion of $k=0$ uses irrationality. Congruence, parity and representation restrictions can remove additional lattice values. Moreover the positive integers $m$ appearing in the spectral strip $|\lambda|\le R$ have consecutive gaps tending to infinity whenever the set is infinite. If two such large $m,m+d$ had bounded distance on a sequence, take a subsequence with $d>0$ fixed. Then $n_{m+d}-n_m=Td+O_R(1/m)$ is an integer converging to the irrational $Td$, a contradiction. For the two signs of one nonzero frequency the distance is $2m$.

Let $P_R=\mathbf 1_{[-R,R]}(H)$ and let $V=V(x,\theta)$ be bounded real, continuous in $x$ and smooth in $\theta$ with bounded angular derivatives (two uniform derivatives already suffice for the compactness argument). Define
$$
 \overline V=\frac1\pi\int_{-T}^T
   \frac{\langle V(x,\cdot)\rangle_\theta}{\sqrt{T^2-x^2}}\,dx .
$$
Then $P_R V P_R-\overline V P_R$ is compact for every fixed $R$. To prove the diagonal claim let $\psi_{mj}$ be the normalized Hermite state. The position operator in that channel is $\sqrt{T/(2m)}(a+a^*)$. Every odd centered moment vanishes. For the moment $2l$, only words with $l$ creation and $l$ annihilation factors can return to level $j$. Their number is $\binom{2l}{l}$, each coefficient is $j^l+O_l((1+j)^{l-1})$ as $j\to\infty$. Since $j/m\to T/2$ in the strip, the limiting moments are $\binom{2l}{l}(T^2/4)^l$. These are the moments of $dx/(\pi\sqrt{T^2-x^2})$ on $[-T,T]$, by the substitution $x=T\cos s$. Uniform higher moment bounds give tightness and uniform integrability of each fixed power. Any weak limit has these moments, is supported on $[-T,T]$ by the even moments and Markov's inequality, and is unique by polynomial approximation there. Consequently the integral of every bounded continuous angular mean against $|\psi_{mj}|^2$ tends to the displayed $\overline V$.

For the off-diagonal part first use an angular trigonometric polynomial for $V$. Every one of its fixed nonzero shifts eventually misses every other occupied mode, by the gap statement. The opposite signs of the same $m$ are separated too. Lower frequencies in a bounded strip have finite radial multiplicity. Thus all off-diagonal terms of this compression are finite rank for that polynomial. The uniform bound on its angular Fourier tail in the sup norm gives compactness for the original $V$. No angular derivative cost is hidden in this **$L^2$** statement.

## A zero-energy Fredholm test without a small-potential hypothesis

If a finite real $z$ has positive distance from $\overline V+\mathcal L$, then $H+V-z$ is Fredholm of index zero. Indeed on the complement of $P_R$ the compression of $H+V-z$ is invertible for $R>|z|+\|V\|$, with inverse norm at most $(R-|z|-\|V\|)^{-1}$. This assertion follows from the diagonal free resolvent and the bounded-perturbation series; both signs of high energy are included. The Schur complement on $P_R\mathcal H$ is
$$
 P_R(H+\overline V-z)P_R+K_R
 -P_R V(1-P_R)\big[(1-P_R)(H+V-z)(1-P_R)\big]^{-1}(1-P_R)V P_R
$$
with $K_R$ compact. At infinity in the $P_R$ basis the first diagonal term is bounded away from zero by at least half the distance in the hypothesis, by (1) and compactness of the energy interval. Its inverse modulo compact operators has norm bounded by the reciprocal of that half-distance. Choose $R$ so large that $\|V\|^2/(R-|z|-\|V\|)$ is smaller still. The Schur complement is invertible modulo compact operators and the block elimination has Fredholm index zero, also immediate from self-adjointness. This proves the claimed sufficient test even if the angular oscillation of $V$ is large compared with the original near-zero gap. The test also applies at $z=\overline V$ itself because a whole interval about zero is missing from (1). This argument makes no claim that every point of the indicated shifted lattice is in the essential spectrum. Nor does the Fredholm property alone imply a quantitative norm for the reduced inverse over a family of states.

## The true axial-height equation and exact finite optical changes

In the native $r=1/U$ chart of R1236 let $b=-U'/U>0$ on the retained interval. Then $p=r/b$, $dr/dx=br$, $b'=b^2-Q$ and $p_r=Q/b^3$. Multiplying the homogeneous physical height equation $(p A_r)_r-m^2p_r A/r=0$ by $b^3r$ gives $A_{xx}-2(b'/b)A_x-m^2QA=0$. Thus $u=A/b$ has the Schrödinger potential $m^2Q+W_b$, where
$$
 W_b=2(b'/b)^2-b''/b=Q'/b-2Qb'/b^2 .
$$
This is an order-zero potential on the compact physical chart, bounded through each true simple zero. Its optical mean vanishes exactly:
$$
 \frac{W_b}{\sqrt{-Q}}
    =-2\left(\frac{\sqrt{-Q}}b\right)' ,\qquad
 \int_{-T}^{T}\frac{W_b}{\sqrt{-Q}}\,dx=0.                          \tag{2}
$$
In the core $1/(\pi\sqrt{T^2-x^2})=1/(\pi T\sqrt{-Q})$. Both boundary terms in (2) vanish since $b>0$ at the roots. One can extend $W_b$ outside the retained pocket and buffers by bounded smooth functions for the auxiliary whole-line operator; its mean is independent of the extension. The real R1236 horizontal and slope scalings conjugate the reference physical height equation as shown there. In particular no uncancelled mean has been silently added by converting a physical height to the oscillator variable.

The actual free metric gives a finite, geometric way to alter the optical well while keeping the scalar in the test fixed. Set $\rho=\sqrt{-Q}$ and $dt=\rho\,dx$ on the reference negative interval. Its optical length is $S=\pi T/2$. Set $\ell_0(t)=\log\sqrt{\rho(x(t))}$. On a compact interior subinterval choose a smooth real change $\ell_1-\ell_0$ supported away from both roots. Construct a different physical coordinate by $dx_1=e^{-2\ell_1(t)}dt$, set $Q_1(x_1(t))=-e^{4\ell_1(t)}$, and translate the unaltered right germ when its $x$-coordinate changes. Both simple-root germs and the total optical length are unchanged. To make a physical rotational graph solve $b_1'=b_1^2-Q_1$, $U_1'=-b_1U_1$ from positive entrance data. This construction is on its actual range $0<b_1<\infty$, $U_1>0$ through the exit; it holds on a neighborhood of the known physical state, or can be checked separately for a finite change. It does not prescribe the same outgoing $U_1,b_1$ after an arbitrary redesign.

The identity $u=\rho^{-1/2}v$ puts the zero-energy equation on the well into the form
$$
 -v_{tt}+\big(\ell''+(\ell')^2+W_b/\rho^2\big)v=m^2 v .
$$
For an extra scalar angular potential one adds its division by $\rho^2$ as well. Comparing at the same $t$ and transforming back to the original oscillator chart is exact at zero, with a smooth positive change of source density and unknown on the compact changed portion. After the two $W_b$ terms whose respective integrals vanish by (2), the change of the native arcsine mean from the free metric is precisely
$$
 \Delta\overline V=\frac1{\pi T}\int
          \big[(\ell_1')^2-(\ell_0')^2\big]dt .                        \tag{3}
$$
To see the density factor, the equivalent $x$-potential change from changing $\ell''+(\ell')^2$ in $t$ is $\rho_0^2$ times that change; $dx/\rho_0=dt/\rho_0^2$. The difference of the compactly changed second derivatives integrates to zero. For $W_b/\rho^2$ the same factor gives the physical integral in (2) for either profile. This compares the equations at zero and does not identify operators at arbitrary energy without their corresponding positive spectral weights.

For an explicit family satisfying (3) with zero right side, choose two compact functions $g_i$ with $\int g_i'g_j'=\delta_{ij}$, with the vector $a_i=\int\ell_0'g_i'$ nonzero. Such choices exist on any interval where $\ell_0''$ is not identically zero, as happens for the true oscillator. If $R_\gamma$ denotes planar rotation, put $\ell_1=\ell_0+\sum_i[(R_\gamma-I)a]_i g_i$. The integral difference is exactly $2a\cdot (R_\gamma-I)a+|(R_\gamma-I)a|^2=0$ for every finite $\gamma$. This is an exact degree of freedom in radial design, subject to the physical Riccati range and the other true return conditions. One may instead choose a compact $g$ with $\int\ell_0'g'\ne0$ to move the mean to first order. A separate non-small angular potential in the same pulled-back scalar equation contributes its own physical optical mean. Holding the mean of the radial part fixed does not automatically control that additional contribution.

## Non-small principal changes on the positive wings

The following statement explains why the positive sides of the two turning circles need their own proof. Write $y=|x|-T$ separately on each positive wing. Take a real symmetric divergence perturbation $B_+=-\partial_i(y^3e^{ij}\partial_j)$ there, zero on the negative pocket, with compactly supported smooth one-sided coefficients in $x,\theta$ up to the root. Use angular compression as above. More generally a compact perturbation supported strictly inside the positive wings need not have the displayed factor there. Assume the actual combined principal form is strictly elliptic on the positive part and comparable near the two roots to $\xi_x^2+y\xi_\theta^2$. Along the straight interpolation with the reference the same comparisons hold uniformly (the forms are convex combinations). Bounded zeroth order terms can be added to $V$. Then $H+B_+$ is self-adjoint on the graph domain of $H$, its resolvent differs compactly from that of $H$, and adding the **same** bounded $V$ to both preserves this compact-resolvent-difference conclusion. In particular the sufficient lattice test just proved does not require a small norm of the positive-wing coefficient on this model.

**The root graph bound.** Here $Q=(x/T)^2-1$ on the full line. Begin on compact smooth finite Fourier sums. For the mode $m$ put $F=-u''+m^2Q u$, and use only the side $y>0$. Let a smooth cutoff $\chi$ be one on $0\le y\le\delta$ and zero by $2\delta$, with first two derivatives bounded by $C/\delta,C/\delta^2$. Use a second cutoff $\chi_2$ equal to one up to $2\delta$ and zero by $4\delta$. Constants can be chosen independently of small $\delta$ where $c_1 y\le Q\le c_2 y$ and $Q''$ is bounded. With $w=y\chi_2$, integration by parts gives
$$
 \|(wu)'\|^2+\|m\sqrt Q\,wu\|^2
   =\Re\langle F,w^2u\rangle+\|w'u\|^2
   \le C(\delta^2\|F\|\,\|u\|+\|u\|^2).
$$
The boundary term at the root is zero; no boundary condition on $u$ is imposed. Set $K=\|u\|+\delta\sqrt{\|F\|\,\|u\|}$. This controls $\|yu'\|+\|m y^{3/2}u\|\le CK$ where $\chi$ is supported. Now set $v=y^2\chi u$. Both $v$ and $v'$ vanish at $y=0$. Its equation has right side $y^2\chi F-2(y^2\chi)'u'-(y^2\chi)''u$ of norm at most $C(\delta^2\|F\|+K)$: the differentiated weights are bounded by $Cy$ and $C$ on the full support, including the changing cutoff. Squaring the equation and integrating the cross term gives
$$
 \|v''\|^2+m^4\|Qv\|^2+2m^2\|\sqrt Q\,v'\|^2
 \le \|-v''+m^2Qv\|^2 +m^2\|Q''\|_\infty\|v\|^2 .
$$
The last term is bounded by $C\delta K^2$. On $y<\delta$ this controls $y^2u''$, $m^2 y^3u$ and $m y^{5/2}u'$ with bound $C(\delta^2\|F\|+K)$, upon subtracting the differentiated weights. It controls all terms of $B_+$ there, including $y^2u_x,y^2u_\theta$ from differentiating a coefficient. Square-sum in $m$; for the mixed product in $K$ use Cauchy–Schwarz. Multiplication by the smooth coefficients after these derivatives is bounded on $L^2$ and the orthogonal projection is a contraction. Consequently the part of the output on $0<y<\delta$ has norm at most $\varepsilon\|Hu\|+C_\varepsilon\|u\|$ for any $\varepsilon>0$ on choosing $\delta$ small. This is a localized positive form estimate. It asserts no bound on a global unweighted gradient by the graph of the indefinite $H$.

**A common graph, including the other part of the wing.** On the rest of the compact coefficient support, a slightly larger fixed collar is uniformly elliptic throughout $H_t=H+tB_+$ for $0\le t\le1$. There
$$
 \|u\|_{H^2(K)}\le C_{\delta}\{\|H_t u\|_{L^2(K')}+\|u\|_{L^2(K')}\}
$$
for nested compact and open collars $K\Subset K'$ strictly in that wing. The usual interior energy test with a radial cutoff first controls one derivative; testing with a localized backward difference of a forward difference controls two by ellipticity and bounded first coefficient derivatives. These tests still work for the compressed equation: angular translations, $x$ differences and radial cutoffs preserve the $\pi$-periodic mean-zero subspace, so each test can be paired directly with the projected source while the differential form in that pairing is the true positive form. Prove the estimate on both sine/cosine sectors together and then restrict any invariant mirror symmetry. The coefficient bounds and interior margins are uniform along the fixed interpolation. The far part of $B_+$ is therefore bounded by $C_\delta(\|H_tu\|+\|u\|)$. Combining with the root estimate and absorbing, using $Hu=H_tu-tB_+u$, yields
$$
 \|Hu\|+\|u\|\le C(\|H_tu\|+\|u\|),\qquad
 \|H_tu\|+\|u\|\le C'(\|Hu\|+\|u\|),
 \tag{4}
$$
uniformly in $t$; use also the far estimate at $t=0$ for the second inequality. This extends by the graph core to the common domain. Each $H_t$ there is symmetric, as its coefficients are symmetric and the normal coefficient of the perturbation vanishes at the root. At $t=0$ both $H_t\pm i$ are onto, and (4) gives a uniform inverse bound in the common graph norm whenever they are onto, since symmetry controls $\|u\|+\|H_tu\|$ by $\|(H_t\pm i)u\|$. The boundedness of $B_+$ from this graph to $L^2$ extends surjectivity in steps of uniformly positive length by the bounded-inverse series. This proves common-domain self-adjointness and the uniform graph estimates.

**The spectrally bounded and unbounded pieces of a resolvent.** In the window $|\lambda_{mj}|\le R$, the probability mass of $\psi=\psi_{mj}$ on either exterior half-line tends to zero. The moment proof above gives weak convergence, and the limit gives zero mass even to the closed half-line beyond its endpoint. On that half-line the exact identity for $s\ge1$ is
$$
 \|(y^s\psi)'\|^2+m^2\int Q y^{2s}|\psi|^2
       =s^2\int y^{2s-2}|\psi|^2+\lambda_{mj}\int y^{2s}|\psi|^2 .
$$
There is no boundary contribution, and Hermite decay handles infinity. Absorb the last term into half the positive $Q$ term plus $C_{R,s}\int y^{2s-2}|\psi|^2$, since $R y^2\le m^2 Q y^2/2+C_R$ for $y>0$, $m\ge2$. First $s=1$, then $s=5/2$, give
$$
 \|y\psi'\|+\|m y^{3/2}\psi\|=o(1),\qquad
 \|m y^{5/2}\psi'\|+\|m^2 y^3\psi\|=o(1).
$$
These are for each fixed $R$ as $m\to\infty$ in its strip. On compact wing supports also $\|y^3\psi''\|=o(1)$ by the eigen-equation and boundedness of $Q$ there. The same bounds pay the regular parts strictly away from the root. It follows that $B_+ P_R$ is compact into the **whole output space**, not just after another $P_R$. For a fixed angular Fourier shift of a coefficient it maps each high incoming channel to a distinct outgoing channel, with norm tending to zero; each high incoming channel has only one radial state in this spectral window. Truncate the shifts, then take their limit in operator norm by the summable uniform Fourier bounds for the coefficients and their differentiated terms. The projection omitting the angular mean can only decrease the bound.

This compactness alone does not make $B_+(H-i)^{-1}$ compact. Instead use the actual resolvent identity with both factors:
$$
 (H_t-i)^{-1}-(H-i)^{-1}
       =-t(H_t-i)^{-1}B_+(H-i)^{-1}.
$$
The right side restricted to $P_R$ is compact by the previous result. On $1-P_R$ its norm is at most $C/\sqrt{R^2+1}$, since $(H_t-i)^{-1}B_+$ on its initial dense domain extends boundedly by taking the adjoint of $B_+(H_t+i)^{-1}$, bounded by (4). The factors $1-P_R$ and $(H-i)^{-1}$ commute. Letting $R$ increase proves compact resolvent difference. For a common bounded $V$, apply the bounded perturbation resolvent factorization on both sides at an imaginary parameter of modulus greater than $\|V\|$; it multiplies their original compact resolvent difference by bounded pre- and post-factors. Thus their essential spectra coincide.

The same essential-spectrum criterion holds for the central model cut with Dirichlet conditions at two fixed circles strictly inside the exterior positive buffers. For this comparison compactly extend the changed coefficients beyond the desired cuts, preserving uniform positivity; they may be continued unchanged in a neighborhood of each cut and cut off further outside. Start with the decoupled free modal Dirichlet operators on the three intervals. They are self-adjoint by their ordinary radial realization. The argument of (4) works on each interval, including a strictly elliptic Dirichlet boundary: use tangential differences there, and recover the double normal derivative from the positive coefficient. Under angular compression the normal coefficient acts as $P a P$ on the mean-zero subspace, with a bounded inverse there by pointwise positivity of its quadratic form. These estimates also hold for the uncut graph on each strict interior collar. The outer Dirichlet parts have compact resolvents, since they are strictly elliptic with confinement $m^2 Q\to\infty$ outside the compact changed-coefficient region (control the compact region by ellipticity/Rellich and the remaining tail by its positive quadratic form). A zeroth bounded perturbation preserves this property. For the cut versus uncut comparison choose a smooth compact radial cutoff $\chi=1$ near both new boundaries, supported in strictly positive collars. By local $H^2$ estimates up to those boundaries and Rellich, $\chi$ times either resolvent and the first-order commutator on the uncut resolvent are compact. Multiplication by $1-\chi$ makes a function in the uncut domain an admissible function of the cut domain. Apply both resolvents to the resulting commutator identity and add back the two compact cutoff parts. Their resolvent difference is compact. This argument uses positive collars and their actual derivative control, rather than compactness of the complete mixed-type graph.

## Keeping the changes on one physical cap design

There is a local, simultaneous prescription for the radial entrance, the two true radial exit data, the optical mean, and the retained two-mode weld. This prescription is made before the movie metric is chosen. It shows that (3) gives a genuine direction in the geometric design space even after the two endpoint data are restored.

Use a compact change of $\ell$ as above on the negative part of the R1236 reference. Leave space in the **first** unperturbed positive cone on the outside of the pocket, before the compact two-mode control on a subsequent positive interval. The native equation extends there with constant $Q=h^2$ and originally $b=h$. Fix a cut $X$ in the first cone after the planned two controls. On the right of the changed well one uses the translated native coordinate throughout this argument, so the cut is at the same coordinate relative to the right germ. The initial physical scale and the changes of radius and slope from R1236 remain fixed. To keep the true outgoing radius and slope require both $U(X)$ and $U'(X)/U(X)$ to retain their values, where $U''=QU$ and $U,U'$ start with the original entrance data. Two smooth variations $v=\delta Q$ on disjoint subintervals of this first positive cone suffice. At a positive solution, set $j=\delta U/U$. The exact variation equations with zero left input, evaluated at $X$, give
$$
 j'(X)=U(X)^{-2}\int^X U(s)^2v(s)\,ds,\qquad
 j(X)=\int^X U(s)^2v(s)\left(\int_s^X U(z)^{-2}\,dz\right)ds .
$$
The positive inner integral is strictly decreasing in $s$. Choose a nonnegative bump of nonzero mass in each of two ordered intervals. Their two column ratios are strictly ordered, so the $2$ by $2$ derivative is invertible. The ordinary finite-dimensional implicit theorem fixes both data exactly for all sufficiently small negative-well redesigns. Positivity of $Q$ on the two bumps, and $0<b<\infty$ and $U>0$ on the whole physical segment, persist by compact ODE stability. Since $Q=h^2$ on an open neighborhood of $X$, the restored values restore the whole radial germ there. In particular $r=1/U$ and $p=r/b$ really match, after the same physical scaling as in R1236. Further physical support and the true outer turn are unaffected. Anchor the physical height on that turn and integrate the new slope inward. The disk's height constant can move, as allowed by the plane portal construction. The inner disk still has the same radius and the same incoming slope germ. The two repairs do not enter (2) or (3): they are strictly outside the actual negative interval. If the changed radius coordinate of the right turning point was translated, that translation is accounted for by integrating to the corresponding translated $X$, without imposing an unneeded coordinate-length condition.

On another disjoint physical subinterval of the remaining cone, vary $\log p$ by a smooth compact function $g$, keeping height anchored on the outer turn. One may leave such an interval both before and after the compact detuning of R1236. On this subinterval the original height mode is $A=a_+e^{my}+a_-e^{-my}$ for $y=\log r$. For a mode satisfying the true inward bank and true midpoint weld, Green's identity for $(pA_r)_r-m^2p_r A/r=0$ gives a derivative of the scalar mismatch proportional to
$$
 \mathcal I_m(g)=\int 2m^2g(y)
      \big[(1-m)a_+^2e^{2my}+(1+m)a_-^2e^{-2my}\big]dy .
$$
The constant of proportionality is nonzero by uniqueness for the homogeneous radial equation and its ordinary Wronskian, as in R1236 (6). The two exponential functions are independent and $A$ is nonzero. For $m=2$ a compact $g$ can therefore be fixed with $\mathcal I_2(g)\ne0$. It acts downstream of $X$ in actual material radius, so the two restored data at $X$ are independent of this last scalar. Its compact support leaves the waist's real $f$ and $L$ fixed. A third implicit solve now preserves the full two-mode weld while the negative-well change varies. The three control derivatives form a triangular system. The optical-length and mean identities were exact before solving it and stay exact. Any prescribed finite list of initially nonzero radial determinants stays nonzero upon shrinking this particular design interval. The R1236 reference radius and diameter inequalities are open under these small smooth physical changes. No uniform size of that interval in terms of a requested finite rim deformation follows from this argument.

The arithmetic theorem itself allows non-small bounded potentials. Its application to a nonlinear cap linearization has explicit hypotheses. On Hu's two canonical negative half-cylinders the normalized scalar equation has the form in (7.36), with fixed middle transmission (7.37) and fixed derivative-flux row (7.38). Undo the *reference* radial coordinate and dependent-variable conjugations on each half. When the normalized characteristic length and angular degree really agree with that reference and the same middle transmission is in force, the two resulting principal operators coincide on the negative interval. A changed normalized scalar potential contributes its difference multiplied by the fixed radial coordinate derivative squared, with the sign of the scalar potential in the chosen operator. The reference gauge then cancels the fixed transmission on joining at the middle. More explicitly, for a scalar equation with radial principal coefficient one, changing $\xi=\xi(x)$ and multiplying the equation by $\xi'(x)^2$ to restore unit $x$ coefficient multiplies its zeroth change by that same positive factor; the reference scalar conjugation commutes with a multiplier. The coordinate derivative is smooth and nonzero through each simple root in the reference normalization. One can allow finitely many radial jumps in the resulting bounded $V$: the limiting arcsine measure gives each jump zero mass, so the diagonal convergence proof stays valid under this change. Uniform angular Fourier tails are still needed. Independent Dirichlet data or a rotating transmission matrix at the middle would be a different operator.

On positive neighborhoods where the genuine continuation has the form of Hu (7.41), subtracting the reference leaves a symmetric second-order form with coefficients vanishing at least cubically at the root, and zeroth order terms. Under the fixed smooth radial map and its scalar conjugacy the cubic order of the principal change is preserved. Indeed substituting $u=h(x)v$ in its symmetric quadratic form multiplies the principal change by smooth bounded Jacobian and $h$ factors, and integration by parts in the common quadratic form puts the terms with one derivative on $h$ into bounded zeroth order coefficients. The common source density is taken consistently on both halves. One uses the common symmetric form in the reference oscillator coordinate, multiplying by the fixed density which gives unit radial principal coefficient and conjugating the dependent scalar as at the reference. This suffices at zero energy. The preceding positive-wing argument applies when the combined forms stay uniformly positive on the strict collars and comparable to the reference at the roots. These coordinate statements are hypotheses to establish for a large state; the near-state construction and estimates of R1234 give them on its own neighborhood. The arithmetic result does not assert that a non-small state's characteristic return has been corrected to the same fixed length and transmission.

Thus the compressed nonzero even-frequency, central Dirichlet problem has an actual index-zero test from one optical mean, without a smallness requirement on all of its angular or positive-wing coefficients. On the physical graph, the radial part of this mean has the explicit value (2), can be altered by (3), and can be kept at its reference value while repairing the real outgoing data and the two-mode weld. To obtain a fully closed large static surface one must additionally solve the angular mean including its coupling with the nonzero modes, the finite kernel and cokernel rows, the true pole or plane-tail and midpoint rows, and the nonlinear return determining the canonical coordinates themselves. The spectral argument here gives neither a uniform reduced-inverse bound for all those states nor control of the curvatures and the signed normal product of their actual positions. The finite waist target in R1236 and the positive-radius small exact movie proven there remain distinct.

The canonical equations cited here are in Boyang Hu, *Smooth isometric bending of a closed sphere*, §§7–9, particularly (7.36)–(7.41); the argument uses the indicated portions. R1234–R1236 record the actual boundary charts, root normalization and physical height conventions used above. The arithmetic, graph-domain and radial design calculations in this note are analytical and used no numerical experiment.
