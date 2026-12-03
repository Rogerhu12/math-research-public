# The marked de Rham test of the two norm chains on a single curve

Corrected and incorporated in [R31](../results/R31-supplement-the-actual-norm-chain-triple-symbol.md). The syntomic edge sign below corrects this note’s earlier version. This concerns the geometric summands $r_i$ in R31, not the global finite corrections $g_i$. Take a common ordinary $p$, outside the finite set of bad primes of all models, markings, functions and extra finite cuts used below. One may restrict to the infinitely many ordinary $p$ splitting in the fixed field of definition of all cuts. Write $\omega_d=dx/(2y)$ on $E_d$, $d=a,b$, and let $\beta_d$ be the valuation-one root of $X^2-a_p(E_d)X+p$. With crystalline Frobenius on proper $H^1$, $\omega_d$ belongs to the $\beta_d$-line. Indeed for $p$ split in the CM field the two $\mathbf Q_p$-rational CM components are crystalline-stable lines, one equal to ${\rm Fil}^1$, and weak admissibility gives slope one on that line.

Use the actual $J,J_0,r_i,M_J$ of the marked note. The unique filtration-one compact lift $\omega_{a,c}\in {\rm Fil}^1H^1(E_a,J)$ is represented by the relative de Rham cocycle $(\omega_a,0)$. The boundary functions on a finite reduced set have filtration zero. Put $m=\omega_{a,c}\otimes\omega_b$. The restriction of $m$ to the tensor of the unmarked cohomologies lies in the holomorphic times holomorphic summand, hence factors through the angular quotient (the commuting CM/Artin part pairs to zero), so $m\in{\rm Fil}^0D_{\rm dR}(M_J^\vee(1))$ with the two twists and Poincaré duality understood. In particular $m$ measures an actual relative extension, not an arbitrary lifting from an absolute pure pairing. At the marked strict $h_p$, $\langle\omega_{a,c},h_p\rangle=0$: the invariant de Rham vector $h_p\in{\rm Fil}^0 D_{\rm dR}(H_{J_0})$ maps under the pairing into ${\rm Fil}^1\mathbf Q_p=0$. The restriction to ${\rm Fil}^0(T^\vee(1))$ is nonzero since the holomorphic tensor is nonzero; equivalently $m$ separates the one-dimensional angular local finite space by exponential duality.

Let $s=60006$,
$$
 C:\quad h^2=G(t)=411(st^2-1)(st^2-4)(st^2+2).
$$
The maps to $E_a,E_b$ are the $A=-1,c=1$ maps of R24, and direct differentiation gives
$$
 \pi_a^*\omega_a=180018\,t\,dt/h,\qquad\pi_b^*\omega_b=-822\,dt/h.
$$
The two actual functions $F_i$ are the monic multiples of
$$
 -323566543301-117679216644990t+56093074160971443t^2,\quad
 -6629628983+4411247480640t+1538386245432219t^2.
$$
They are the norms of the marked $t-t_i$ in R27/28. In each chain all other functions are on horizontal or vertical fibres; this includes the chord-and-tangent corrections for the elliptic bilinearity and the fixed 2-torsion translations. Norm of a function means exactly the two conjugate factors with multiplicity one in the convention $4z(P_i,Q)+2{\rm Tr}(z(U_i,V_i))=0$.

For clarity begin on the affine $X_0=(E_a-J)\times(E_b-\{O\})$; restriction of the geometric class to this open preserves its mixed Hochschild–Serre projection, since the single puncture leaves $H^1(E_b)$ and $H_c^1(E_b)$ unchanged. Künneth gives $H^2(X_0)(2)=H_J\otimes V_b$. Thus $M_J$ is a crystalline convenient quotient in Besser–Loeffler–Zerbes (BLZ), *Finite polynomial cohomology for general varieties*, *Annales mathématiques du Québec* **40** (2016), 203–220, Theorem 3.1.3 ([published text](https://wrap.warwick.ac.uk/id/eprint/75855/7/WRAP_Leoffler_art%253A10.1007%252Fs40316-015-0041-7.pdf), DOI 10.1007/s40316-015-0041-7). On the elliptic residue summands the $p$-adic Frobenius eigenvalues have complex norm $p^{-1/2}$; on the angular tensor summand they have complex norm $p^{-1}$ and ordinary valuations $0,-2$. Thus neither $1$ nor $1/p$ occurs on $D_{\rm cris}(M_J)$. The hypotheses are independent of possible $\varphi=1$ on the *discarded* mixed Artin piece.

Remove from both factors the coordinates of all constant-axis rows, and mark all zeroes and poles of both $F_i$, the exceptional/nodal image locus of $C$, and the branch/infinity locus needed for the smooth affine model. On $C$ close the resulting finite inverse-image set $S_C$ under its Klein four group. Put $J'_d=\pi_d(S_C)$, $C^\circ=C-S_C$, $U'_d=E_d-J'_d$, $X'=U'_a\times U'_b$, $j:X'\hookrightarrow X_0$. Fibres of either degree-two map are deck orbits, so $\pi_d^{-1}(J'_d)=S_C$. Both $\pi_d:C^\circ\longrightarrow U'_d$ are finite; the image correspondence on $X'$ is a smooth closed curve after the indicated cuts. The restricted chain there consists only of the pushforward of $F_i$. All finite cuts and their reductions can be chosen once for both rows, independently of $p$.

On $U'_a$ again take the unique ${\rm Fil}^1$ compact relative lift of $\omega_a$, which extends by zero to the old compact test. On $U'_b$ take the unique $\varphi=\beta_b$ lift of $\omega_b$ to $H_c^1(U'_b)$: the boundary has finite permutation Frobenius, whose spectrum is disjoint from $\beta_b$. This lift is in ${\rm Fil}^0$, which suffices. Its pullback to $C^\circ$ is denoted $\eta_C$, extending the proper form $-822\,dt/h$. Put $\omega=\pi_a^*\omega_a$ on $C^\circ$. Both compact factor tests lift uniquely in degree one to the corresponding finite-polynomial cohomology for suitable annihilating polynomials because $H_c^0(U'_d)=0$ and the curves have good reduction. For the compact a factor use the polynomial with Frobenius roots $\beta_a/p,\zeta/p$ in twist one, with $\zeta$ the roots of unity on the finite boundary (one suffices if all cuts split). For b use root $\beta_b$ in twist zero. The product polynomial for $m$ thus has possible roots $\beta_a\beta_b/p,\zeta\beta_b/p$; none equals $1,p^{-1}$, by ordinary valuation or archimedean norm. The extension by zero $j_!$ of their product is a finite-polynomial lift of the old $m$. Applying BLZ Theorem 3.1.3 **on $X_0$** and the cup/trace projection formula for $j_!$ evaluates by the restricted chain on $X'$ (no quotient of the wider open's coefficient has been assumed). Compatibility of the motivic and syntomic pushforwards on the latter, as in BLZ Proposition 3.1.5, then gives, with product factor order $a,b$,
$$
 \langle m,\log_{\rm BK}r_{i,p}\rangle=+[\eta_C;\omega,d\log F_i].
$$
There are two signs here. The geometric syntomic trace order $F_i,a,b$ reverses to $b,a,F_i$, giving one minus because these three factors have odd degree. BLZ Remark 3.1.1 explicitly gives $r_{\mathrm{et}}=-\exp_{\mathrm{st}}(\mathrm{edge}_{\mathrm{syn}})$, giving the second minus. Their §1.4(1) identifies a de Rham vector $t$ with $[0,0,t]$, and (2) has inverse $[w,x,y]\mapsto y-\iota(P(\varphi)^{-1}w)$. Nekovář–Nizioł Remark 2.14 identifies the generalized exponential restricted to this third coordinate with the positive Bloch–Kato exponential. Thus the two signs cancel in the displayed formula. One converts the a-factor's compact representative to its ordinary representative in the presence of the already compact b-factor by naturality; the twist order on the right is $0,1,1$. As a normalization check, for a constant unit $u\in1+p\mathbf Z_p$, the syntomic primitive is $G_u=(1-p^{-1})\log u$, so its syntomic de Rham coordinate is $-\log u$; the extra minus produces the usual Kummer logarithm $+\log u$.

For the triple symbol of BLZ Definition 3.2.2 on $C^\circ$ use $P_0=1-X/\beta_b,P_1=1-pX/\beta_a,P_2=1-X$. The two ordinary classes are pure Frobenius eigenvectors, with $d\log F_i$ the regulator of a unit. They meet the knight-move condition in BLZ's definition by these syntomic lifts on a good-reduction open (also compare their discussion of pure and unit classes on p. 10). The two de Rham cups $\eta_C\cup\omega,\eta_C\cup d\log F_i$ vanish since the products of unscaled Frobenius eigenvalues are $\beta_b\beta_a\ne p,\ \beta_b p\ne p$. The total polynomial has root $\beta_b\beta_a/p$ of valuation one and is nonzero at $1,p^{-1}$. Thus the ambiguity in ordinary degree-one lifts does not affect the symbol.

For an explicit cochain use an overconvergent good reduction Frobenius lift $\phi(t)=t^p,\ \phi(h)=h^p\sqrt{G(t^p)/G(t)^p}$ on the indicated wide open, taking the square root congruent to one. Over the dagger algebra choose an ordinary primitive $dG_a=(1-\phi^*/\beta_a)\omega$, which exists since the cohomology class is zero. Set
$$
 G_{F_i}=p^{-1}\log(F_i(t)^p/F_i(t^p)),\qquad
 w_i=G_a\,d\log F_i-(\phi^*\omega/\beta_a)G_{F_i}.
$$
The logarithm uses the branch near one; this holds after removing the fixed bad denominators. These primitives give good-reduction cocycles with common rigid/de Rham form and zero monodromy. For $P_1,P_2$ the polynomial cup identity in BLZ Proposition 2.4.1 and its cochain product from §1.3 has $a(X,Y)=1,\ b(X,Y)=pX/\beta_a$, and $P_1\star P_2=1-pX/\beta_a$. On a curve the exterior product of the two differential forms is zero. The resulting class on the one-dimensional edge in BLZ Proposition 3.4.1 has representatives $[w_i,0,0]$. Hence
$$
 \langle m,\log_{\rm BK}r_{i,p}\rangle
       = -{\langle\eta_C,[w_i]\rangle\over1-1/(\beta_a\beta_b)}.
$$
The compact/ordinary pairing can be computed by Frobenius reduction: only the primary component of $[w_i]$ for eigenvalue $p/\beta_b$ contributes. Constant changes of $G_a$ pair to zero by the cup condition above. For the b-deck involution $(t,h)\mapsto(-t,-h)$, $\eta_C$ is fixed and $\omega$ is negated. The displayed Frobenius commutes with this involution, so $G_a$ can be chosen anti-invariant. Equivalently, replace $d\log F_i$ and $G_{F_i}$ above by half the corresponding quantities for $F_i(t)/F_i(-t)$.

This computes the two *geometric* contributions from exactly the norm functions used in R31. The final original local scalar still subtracts $(\ell_2\langle m,\log g_{1,p}\rangle-\ell_1\langle m,\log g_{2,p}\rangle)/2$. No computed value for these canonical finite lifts, no original strict nonvanishing and no bound on an extra usual Tate–Shafarevich direction follows from this norm-chain formula.

For the original strict row $x=\ell_2\kappa P_1-\ell_1\kappa P_2$, this gives the exact scalar
$$
\langle m,\log_{\rm BK}\lambda(x,\kappa Q)\rangle
=-\frac{\ell_2\langle\eta_C,[w_1]\rangle-\ell_1\langle\eta_C,[w_2]\rangle}
 {4(1-1/(\beta_a\beta_b))}
-\frac{\ell_2\langle m,\log_{\rm BK}g_{1,p}\rangle-\ell_1\langle m,\log_{\rm BK}g_{2,p}\rangle}{2}.
$$
The two correction terms are exactly those in [R31](../results/R31-the-original-angular-regulator-and-two-finite-corrections.md), not free choices of local lifts.
