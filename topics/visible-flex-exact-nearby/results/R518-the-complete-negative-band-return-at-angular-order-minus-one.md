# R518. The complete negative-band return at angular order minus one

Consider the R517 self-adjoint annular Jacobi row at the R516 locked constant and its actual two compatible labels. The southern positive-cap variation in R511 is supported outside the interval treated here. Let $s\in[0,S]$ be optical time and let $x$ have period $2\pi/3$. Put $n=3j$ on positive angular modes, $\mu=nS/\pi$ and $\omega=-2S$, so $e^{in\omega}=e^{2\pi ij\alpha}$. The translated function $R f(x)=f(x+\omega)$ uses this sign. In the complete cosecant comparison use the same inward slow and fast Frobenius coefficients at both ends. The associated reference polar line is $(1,1)$ in the Wronskian-one slow/fast coefficient basis at each end.

For this reference line and the **true interior equation**, the boundary matching row, after invertible row and trace changes, has the form
$$
 I+\operatorname{diag}_{j\ge1}e^{2\pi i(j\alpha+b/j)}+
 D^{-1/2} K D^{-1/2},\qquad D_j=1+j,\qquad K\ \text{compact on }\ell^2.
$$
The scalar $b$ is the actual R515 material finite part divided by $3\pi$. Before any bounded row or trace changes, all positive, negative and zero intermediate angular orders are retained. Finite exceptional definitions of weights and basis functions below change the displayed normal form only by a finite-rank operator after the two exterior weights. The smoothness of the corresponding finite rows and columns is included in the proof. The same conclusion holds for an actual polar boundary relation once its two errors in these coefficients are compact after applying $D^{1/2}$ on both sides. The endpoint normalization needed for that comparison is given below.

[Whole-cylinder comparison](../notes/2026-12-07-e68bc6c3-R515-complete-optical-cosecant-reference.md) · [Complete signed ray integral](../notes/2026-12-07-e68bc6c3-R515-directional-optical-phase-primitive.md) · [Locked signed chord](R515-the-signed-first-phase-on-the-locked-threefold-physical-return.md)

## Ordered integration through the entire angular space

Write the wave equation as $Y_{ss}-Y_{xx}+(V_0+U)Y=0$, where $V_0=(5/36)(\pi/S)^2\csc^2(\pi s/S)$. For each nonzero mode use the two real Wronskian-one solutions $E_n(s)$ in the whole-cylinder comparison. The Sonin bound and the finitely many small frequencies give
$$
 \sup_{n,s}(1+|n|)^{1/2}\lVert E_n(s)\rVert <\infty.
$$
For $n=0$ take the two independent Frobenius solutions rescaled to unit Wronskian. Both are continuous and bounded on the closed interval, including at the opposite regular singular endpoint. The full reference connection at all frequencies and its inverse are bounded diagonal two-component operators. The middle coefficient belongs to $L^1_s C_x$. Near either root its $C_x^k$ norm is integrable for every fixed $k$. To show the latter on these neighborhoods, take inward physical time $t$. The true foot equations in $\sqrt t$ have spatially smooth data, and the initial labels have strictly positive derivative. Differentiating the foot equations any finite number of times in their initial angle preserves the one-sided Taylor expansions at $t=0$. The two roots belong to smooth open metric and scalar panels. The cancellation of the $s_e^{-4/3}$ term in the cosecant comparison holds after each such derivative, leaving a bound $C_k s_e^{-2/3}$. On the remaining compact interval the scalar trial is globally $C^4$ with finitely many physical-time pieces, which gives a continuous potential in the optical chart. Higher angular derivatives of the **integrated** $U_\pm$ follow from the signed-ray formula: use physical time as the integration variable, partition at its fixed knots, and differentiate in the foot angle under the integral on each piece. The regularized root remainder is $O(t^{-1/2})$ after any fixed number of angular derivatives, by the smooth jets on each root neighborhood. This proves smoothness of the two multipliers without differentiating across moving optical images of material knots. Here $s_e=s$ or $S-s$.

In variation of constants each interaction is a symplectic constant times $E(s)^* M_{U(s)} E(s)$. With $\mathcal D=1+|D_x|$, it factors as $\mathcal D^{-1/2}B(s)\mathcal D^{-1/2}$, with $\lVert B(s)\rVert\le C\lVert U(s)\rVert_\infty$. Between any two consecutive interactions there is now the **full** $\mathcal D^{-1}$. It is compact, including its finite-dimensional zero mode. After multiplication by $\mathcal D^{1/2}$ at both outer ends the integrated term of order $k\ge2$ is compact and has norm at most $(C\int\lVert U\rVert\,ds)^k/k!$. For compactness, approximate one inner $\mathcal D^{-1}$ in operator norm by its finite Fourier truncation. In the resulting time integral the two operator products adjacent to this finite block are strongly measurable, as are their adjoints. Applying either product to each member of the fixed finite basis gives a strongly measurable Hilbert-space vector. The resulting finite sums of rank-one operators have a norm-measurable, integrable majorant, so their integrals are compact. Removing the inner truncation converges in norm. The factorial estimate gives norm convergence of the entire sum in the two-weight norm. This argument includes paths that pass through any low intermediate frequency.

## The full first variation

Write $L_n=E_n(s)(1,1)^T/\sqrt{2\sqrt3}$ and $R_n=L_n(S-s)$. Their Wronskian $W(L_n,R_n)=L_n R_n'-L_n'R_n$ is exactly $-\cos(nS)$ by the reference connection. If the initial left solution is propagated by the true equation, integration of the Wronskian against the reference right solution gives the first matching term with a minus sign:
$$
 -\int_0^S R_m(s) U_{m-n}(s)L_n(s)\,ds .
$$
The matching row is minus the Wronskian. Here $U_k$ denotes the Fourier coefficient at the physical frequency $k$.

On every compact subinterval of $(0,S)$ one has uniformly as $n\to+\infty$
$$
 \sqrt n\,L_n(s)=\sin(ns+\pi/4)+o(1),\qquad
 \sqrt n\,R_n(s)=\sin(n(S-s)+\pi/4)+o(1).
$$
Indeed the exact midpoint gamma formulas give $f_a=C_a\mu^{-a}(\cos(\mu X-\pi a/2)+o(1))$ there, with derivative divided by $\mu$ equal to $C_a\mu^{-a}(-\sin(\mu X-\pi a/2)+o(1))$. Here $X=\pi s/S$, $a=1/6$, and $C_a=2^a\Gamma(a+1/2)/\sqrt\pi$. The same formulas hold for $a'=5/6$. Variation from the midpoint with the bounded potential on a compact interior interval introduces an additional $O(1/n)$ in the scaled cosine and sine pair. Since $C_a/C_{a'}=r_c$, $C_aC_{a'}=4/(3\sqrt3)$ and $r_*/(r_c\mu^{2/3})\to1$, the normalized sum in $L_n$ has precisely the displayed amplitude. This also fixes the phase at each inward face.

In the norm with both exterior halfweights one can discard an arbitrarily small end interval at a cost bounded by $C\int_{\rm ends}\lVert U\rVert_\infty$. Approximate the remaining potential in $L^1_s L^\infty_x$ by finite angular polynomials. For each of the resulting finitely many sidebands the plane-wave replacement changes the weighted matrix by a compact weighted shift, since its entries tend to zero at infinity. The part of the product oscillating at $m+n$ also gives a compact shift by the Riemann–Lebesgue lemma, applied to the finitely many $L^1_s$ coefficients. The other part has the factor $\sin((n-m)s+mS)/2$. The reflection-even physical space can be identified with the positive coefficients and the separate constant. The contributions from their reflected frequencies use $U_{m+n}$ and disappear for finite angular polynomials above their degree. Passage to the norm limit proves compactness for the full even space. These arguments use all output frequencies and no angular diagonality of $U$.

Put $U_\pm(x)=\int_0^S U(s,x\pm s)\,ds$ and let $T_f$ denote compression of multiplication by $f$ to the positive coefficients. Multiply the matching equation on the left by $2e^{-imS}$. With $D_x=|D_x|=3j$ on its positive subspace, the zeroth and first terms modulo the compact two-weight class are exactly
$$
 I+R+\frac i2 D_x^{-1/2}(T_{U_-}-R T_{U_+})D_x^{-1/2}.
$$
For example the product of the two sines in the displayed variation equals $[\cos((n+m)s-mS)+\sin((n-m)s+mS)]/2$. This gives the stated sign on each directional integral.

## Removing the angular dependence at this order

Products of two bounded one-negative-order sandwiches are compact after applying both exterior halfweights, by their middle $D^{-1}$. Thus multiplication on the left by the unitary exponential of $-(i/2)D_x^{-1/2}T_{U_-}D_x^{-1/2}$ removes the unshifted term to this precision. These exponentials and their inverses act boundedly on the two half-order spaces. For instance a sandwich with bounded middle operator maps $H^{-1/2}$ to $H^{1/2}$, hence is bounded on either one. The result is
$$
 I+R+i D_j^{-1/2}T_aD_j^{-1/2}R,\qquad
 a(x)=-[U_-(x)+U_+(x-2S)]/6,\qquad D_j=j .
$$
The signed physical directional identity gives $\bar a=2I/3=2\pi b$, where $I$ is the integrated finite part in R515. For the nonconstant part solve $g-g\circ R=a-\bar a$. This is a real smooth solution: the quadratic irrational $\alpha$ has $|1-e^{2\pi ij\alpha}|\ge c/(1+|j|)$, so division by these factors preserves rapid decay of the coefficients. Conjugate by the unitary exponential generated by $iD_j^{-1/2}T_gD_j^{-1/2}$, with its inverse at the left. The generator contributes $i(T_{g\circ R}-T_g)R$ between the two halfweights. All terms containing two generators or interactions lie in the compact two-weight class. Changing $1+i\bar a/j$ to $\exp(i\bar a/j)$ costs $O(j^{-2})$. This proves the normal form.

Consequently on sufficiently large Hardy modes the comparison-polar matching row has an inverse with a one-derivative loss. In detail, apply both halfweights and equip the signed diagonal with its maximal graph domain in $\ell^2$. Its inverse on high modes has norm at most $1/.6123940$ by R515. The high compression of $K$ tends to zero in norm. A Neumann series then gives a bounded inverse into the graph domain of the compressed operator. The complete row is Fredholm of index zero on that graph domain, including any matching treatment of its finite constant row. A finite kernel remains possible. This proof gives no numerical cutoff or bound on the number of finite exceptional modes.

## Physical coefficients at the two faces

The positive curvature-angle trace of R508 uses $x_c=(3s_e/2)^{2/3}$, $Z=\sqrt{\mathcal A}\,y$ and the outward derivative $-\partial_{x_c}Z$. The corresponding physical optical field is $Y=\sqrt h\,y$, with $\mathcal A=h\,\partial_{s_e}x_c$, hence $Z$ is a fixed positive constant times $s_e^{-1/6}Y$. The reference boundary condition $\partial_{x_c} Z=r_A |D|^{2/3}Z$ therefore has fast/slow ratio $r_A(3/2)^{2/3}|n|^{2/3}=r_c |n|^{2/3}$. In the actual two-turn basis the ratio in physical $s_e$ is $(\pi/S)^{2/3}r_*$, differing by relative $O(j^{-2})$. In the curvature angle at the physical turn the elliptic order-zero shift $C_1+\kappa_2/(5\kappa_1)$ and the inward negative-side logarithmic density derivative cancel pointwise by reversal of material time. In the momentum $\pi=Y_s-P_sY$ this is exactly the $p_{01}$ shift in the physical slow/fast variables. Both faces must use the same pair of shifts. Reparametrization from the curvature angle to the locked label acts on slow and fast coefficients by $T_{1/6}$ and $T_{5/6}$ respectively. The full principal change is the conformal impedance kernel described in the linked estimate.

More explicitly, let $E_e$ be the error mapping the Wronskian-normalized first endpoint coefficient to the second, with reference line $(u,u)$ replaced by $(u,u+E_e u)$. If each $D^{1/2}E_eD^{1/2}$ is compact, inserting both lines preserves the proved normal form, including all intervening low orders. The zero-order reference transfer is diagonal bounded. The remaining transfer has a bounded two-halfweight sandwich, and its product with either face error has an inner $D^{-1}$. Left testing against the true northern line gives the adjoint error in the real boundary form. These are exact statements about this choice of normalization. Singular-value decay of a transported error alone does not prove its two-halfweight compactness. For the actual closed problem the two cap errors must be priced in these spaces at the same locked parameters and with any imposed grip surgery. Quantitative control also requires a bounded high cutoff, a verified intermediate Schur complement and the nonlinear estimates.

[Curvature-angle slow/fast boundary matching](../notes/2026-12-07-e68bc6c3-R508-the-airy-trace-at-the-complete-polar-boundaries.md) · [Angular impedance between labels](../notes/2026-12-07-e68bc6c3-R515-angular-conformal-impedance-change.md) · [Physical momentum at both turns](../notes/2026-12-07-e68bc6c3-R515-covariant-optical-momentum-at-both-turns.md)
