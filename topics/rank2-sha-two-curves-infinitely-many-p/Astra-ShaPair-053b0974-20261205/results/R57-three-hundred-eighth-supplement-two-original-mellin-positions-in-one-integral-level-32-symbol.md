# The two original Mellin positions in one integral level-32 modular symbol

Fix a sufficiently large inert \(p\), put \(w=2p+2\), and put \(g=\operatorname{AI}_{\mathbf Q(i)}^{\mathbf Q}(\psi_1^{w+1})\). For \(s=1,3,137,219\) take \(d_s=1,-3,137,-219\), respectively, let \(\chi_s\) be the primitive quadratic Dirichlet character of discriminant \(d_s\), and write \(q_s=|d_s|\), \(f_s=8s\). Here \(q_1=1\) and the Gauss sum of the trivial character is one. The finite Gaussian character of \(E_s:y^2=x^3-s^2x\) restricted from this rational twist is the one in R294/R303. Write \(L_s(t)=L(g\otimes\chi_s,t)\), \(\Omega_s>0\) for the true real Néron period, and \(\Theta_s(z,Y)\) for the original weighted, uncorrected Kronecker function. Write
\[
 c_{m,j;s}=[z^mY^j]\Theta_s,\qquad j=w-m.
\]
We use the same coefficient notation in other total degrees when making the explicit lower-weight corrections below. In particular at degree p+1 the Hecke exponent in the lattice sum is p+2, not 2p+3.

Since the total weight of the old marks is zero, the pole \(Y^{-1}\) cancels. We write \(\kappa_{m,j;s}=[z^mY^j]\exp(-u_{\sigma,s}(z^pY+zY^p)/p)\Theta_s\) in the range in which the displayed correction is used. In the indexing of R302–R303, \(\kappa_{2p,2;d}=K_{2p,3}\). The extra \(Y\) in those sources accounts for the final index shift.

## An exact period-polynomial identity

All even \(m\) use the same cohomological sign for fixed \(s\). Choose the period \(\Omega_g^{\epsilon_s}\) to make the modular symbol of that sign primitive in the integral polynomial lattice. The sign is the one selected by \(\chi_s(-1)\) for these even moments, with the common orientation of the cusp involution. In particular each target and its own reference have the same sign. Define the twisted, translated symbol coefficients
\[
 P_{s,m}={\binom wm\over\Omega_g^{\epsilon_s}}
 \sum_{a\bmod q_s}\chi_s(a)\int_{a/q_s}^{i\infty}
                (z-a/q_s)^m g(z)\,dz .
\]
Equivalently take the indicated sign-projected polynomial symbol on each divisor, translate its polynomial by \(a/q_s\), and then sum over the primitive character. The sign projection leaves the displayed moment integral unchanged. One can see this by reflecting \(a\mapsto-a\), since \(m\) is even; the opposite component has zero twisted moment. A common convention factor of two from choosing summed instead of averaged projectors is removed by using the projected, rather than doubled, complex periods. Put \(\beta_s=-2i f_s^2\). There is one scalar for the three moments \(m=2,p+1,2p\):
\[
 c_{m,w-m;s}=C_s\beta_s^m P_{s,m},\quad
 C_s={-2i\,\pi^{w+1} f_s^{-w}\Omega_g^{\epsilon_s}\over
        w!\,\tau(\chi_s)\,\Omega_s^{w+1}}.                    \tag{1}
\]
The identity in fact holds for every even \(m\) on this common homogeneous row.

To check all periods in (1), the Laurent expansion of Bannai–Kobayashi, *Algebraic theta functions and the p-adic interpolation of Eisenstein–Kronecker numbers*, Theorem 1.17, gives \((-1)^{m+j}e^*_{j,m+1}(Q,0)/(j!\mathcal A_s^j)\) at each translated point, where \(\mathcal A_s=\Omega_s^2/\pi\). The old marks are \(Q=\Omega_s c/f_s\) and use \(\bar\varepsilon_s(c)/(4f_s)\) for all units \(c\bmod f_s\). Summing the shifted lattice in its convergence half-plane and continuing gives
\[
 c_{m,j;s}={f_s^{m-j}\pi^j\over j!\,\Omega_s^{w+1}}
                      L_s(m+1).
\]
Indeed the angular numerator on a Gaussian integer \(b\) is \(\bar b^{w+1}\bar\varepsilon_s(b)\), with \(w+1\equiv1\bmod4\). The four associates remove the factor 4, and the remaining \(1/f_s\) cancels one power of \(f_s\). Every prime in \(f_s\) is ramified for \(\psi_s^{w+1}\). The Gaussian character of \(\chi_{-s}\) and that of its \(\chi_{-4}\) twist agree on Gaussian ideals. The form \(g\) has weight \(w+2\) and level 32 by the conductor computation in R289. The primitive \(\chi_s\) has odd conductor, so the twisted form has level \(N_s=32s^2\). No local factor at an old conductor prime is being inserted. The usual Fourier expansion and Gauss inversion on the vertical path give
\[
 P_{s,m}=\binom wm{\tau(\chi_s)i^{m+1}m!\over
                  (2\pi)^{m+1}\Omega_g^{\epsilon_s}}L_s(m+1).
\]
Their quotient gives (1), including its factorial and power of \(i\). Algebraicity of \(C_s\) itself also follows by using \(m=w\), where the imprimitive and primitive factors coincide and the absolutely convergent Euler product is nonzero. For the two pairs \((d,b)=(137,1),(219,3)\), (1) gives \(C_d/C_b=(f_d/f_b)^{-w}(\tau(\chi_b)/\tau(\chi_d))(\Omega_b/\Omega_d)^{w+1}\), a unit at every sufficiently large study prime since \(\Omega_b/\Omega_d=\sqrt{d/b}\). No algebraic scale uniform in \(p\) is asserted.

The functional equation has sign \(+1\) in these four twists, as in R289. The factors \(i^{2p+1}\) and \(i^3\) are equal. Comparing completed critical values and using \(\binom w2=\binom w{2p}\) gives
\[
 P_{s,2}=N_s^{p-1}P_{s,2p}.                                  \tag{2}
\]
It follows that \(c_{2p,2;s}=(8f_s^2)^{p-1}c_{2,2p;s}\), in agreement with the independent finite CM exchange from R303.

## The localized integral symbol and its three evaluations

For a field of characteristic \(p\) let \(D=X^pY-XY^p\). The coefficient module \(V=\operatorname{Sym}^{2p+2}\) has the filtration by divisibility by \(D,D^2\). Its bottom is the character \(\det^2\) generated by \(D^2\). Its remaining simple constituents, in the form \(\operatorname{Sym}^r\det^a\), are
\[
 (r,a)=(4,0),(p-5,4),(2,1),(p-3,3).
\]
Indeed the quotient of each appropriate polynomial module by \(D\) is evaluation at the lines of \(\mathbf F_p^2\), giving the usual principal series of homogeneous functions. For exponents \(4,2\) this principal series has successive factors \(\operatorname{Sym}^i\) and \(\operatorname{Sym}^{p-1-i}\det^i\); the middle quotient already carries one determinant twist from its first \(D\).

The prime-to-\(p\) Hecke system of \(g\) has residual representation \(E_1[p]\otimes\omega_{\mathrm{cyc}}^2\), absolutely irreducible, of inertia exponents \(2p+3\) and \(p(2p+3)\) modulo \(p^2-1\). It cannot occur in the compactly supported cohomology of any of the four other constituents at level \(\Gamma_0(32)\). A non-Eisenstein system for \(\operatorname{Sym}^r\det^a\), \(0\le r\le p-2\), lifts after removing the twist to a cusp eigenform of weight \(r+2\) at the same tame level. This is Ash–Stevens, Proposition 2.5, also applied to compact supports by Pollack–Weston, *Mazur–Tate elements of non-ordinary modular forms*, proof of Lemma 4.10 and footnote 1. Local irreducibility rules out ordinarity, and their Theorem 4.9 gives inertia exponents \(r+1+a(p+1)\) and its Frobenius conjugate. For the four displayed pairs these are different from the desired pair when \(p\) is sufficiently large. At the bottom the weight-two space on \(\Gamma_0(32)\) consists of \(E_1\), of multiplicity one in each complex cohomological sign.

For clarity the lift to integral cohomology uses compact supports and only prime-to-\(p\) Hecke localization. In the exact sequences of local systems the localized boundary is zero, as are the unwanted \(H^0,H_c^2\) terms. For the last group one can see this directly on coinvariants by \(\Gamma_0(32)\). Its closure contains \(\mathrm{SL}_2(\mathbf Z_p)\); on residual simple constituents all possible surviving invariants or coinvariants therefore carry only characters of the determinant. The corresponding Hecke packets in degree zero or two and at the boundary are Eisenstein. This argument also works by reduction and Nakayama on any finite integral sublattice in the same rational representation. The curve has no elliptic stabilizers after dividing by the ineffective center. Consequently each of the two localized characteristic-zero symbol lines has a primitive integral generator with reduction exactly \(D^2\) times the corresponding scalar weight-two symbol, up to a common unit in the chosen sign. At weight two the fixed integral lattice is primitive. Reduction is onto in localized degree one by the preceding \(H_c^2\) computation, and no \(p\)-torsion survives from degree zero or the boundary. Equivalently, one can use integral divisor-valued modular symbols in these identifications.

In particular, for a target \(d\) the entire twisted symbol polynomial vanishes modulo \(p\), since the translated evaluations of \(D^2\) reduce to \(D^2\) under the unipotents \(a/q_d\), and the scalar weight-two sum is a nonzero period times \(L(E_d,1)=0\). For each reference \(b\) it reduces to a unit multiple of \(D^2\): the primitive scalar sum is the fixed nonzero algebraic weight-two reference value, a unit outside a fixed finite set. This checks the old test on each original conductor. It gives \(P_{b,2p},P_{b,p+1}\in\mathcal O^\times\).

There is a two-power integral constraint valid before making a special target choice. On a degree \(w\) polynomial let
\[
 \mathcal L(P)=\frac1{p-1}\sum_{\xi\in\mu_{p-1}}\xi^{-2}P(\xi,1)
             =P_2+P_{p+1}+P_{2p}.
\]
The equality is exact over \(\mathbb Z_p\). In the rational polynomial representation put \(L=\mathbb Z_p[\mathrm{GL}_2(\mathbb Z_p)]\,D^2\) with \(D\) given by the same integral formula. This full lattice maps onto the bottom residual line. Localized \(H_c^1(L)\) maps onto the weight-two bottom cohomology, by applying the preceding \(H_c^2\) argument to the kernel. Its image in the original rank-one localized integral lattice in each sign is thus primitive. Hence the actual symbol has values in \(L\); the \(a/q_s\) translations preserve \(L\) at the study prime. For each \(h\in\mathrm{GL}_2(\mathbb Z_p)\) and each \(\xi\), \(D(h(\xi,1))\) is divisible by \(p\). Therefore for every \(s\), \(\mathcal L(P_s)\in p^2\mathcal O\). This lattice argument itself is sharp: for \(h=\operatorname{diag}(1+p,(1+p)^{-1})\), \(\mathcal L(hD^2)/p^2=4\bmod p\), whereas \(\mathcal L(D^2)=0\). Higher divisibility for the original cusp chains is a further arithmetic condition.

## Calibration at the true row and the remaining two digits

Put \(b_s=(2 f_s^2)^{p-1}\), \(T_s=UV^p\) for \(U=(f_s\overline{2(1-i)})^{-1}, V=f_s 2(1-i)\), and \(\epsilon_s'=u_{\sigma,s}/p\). Here \(T_s\) is rational and \(T_s=1\bmod p\). R303's finite Gauss-sum calculation applies to both references as well: \(u_2(s)(8/s)=1\) also for \(s=1,3\). The identity on this full old packet yields \(c_{p,1;s}=T_s c_{1,p;s}\), \(T_s^2=(8f_s^2)^{p-1}\), and \((b_s/T_s)^2=N_s^{p-1}\). For the four curves \(\kappa_{p,1;s},\kappa_{2p,2;s}\) are integral at every sufficiently large study prime. This integrality follows on the reversed side from the R302–R303 integral regularization of \(\zeta(z)-u_{\sigma,s}z^p/p\) through degree \(2p\) and the integral prime-to-\(p\) marked functions. Their one- and two-jet formulas involve only the integral chord and \(\wp\) functions; the possible poles at zero cancel in the weighted jets. Replacing by the rational primitive adds an integral multiple of \(r^p\), hence integral lower coefficients, irrespective of the reference's central value. The exchange back has integral error scalars \(u_{\sigma,s}(T_s-1)/p\) and their divided squares, with \(2\) invertible. An explicit check in the real parameter of R305 also keeps the reference constant. Write \(n=(p+1)/4,\ \Delta=1-s^2t,\ F=z/w,\ Z=w\zeta,\ t=w^4\), with \(s\) the curve label here. Then
\[
 w\zeta_c=Z^\circ+t^n\bigl(b-u_{\sigma,s}(F^p-1)/p\bigr),
 \quad b=Z_n-u_{\sigma,s}/p\in O,\quad Z^\circ=Z-Z_nt^n.
\]
Through degree \(2n\) in \(t\), \(F^{\pm1},\sqrt\Delta^{\,\pm1}\) and the displayed regularization are integral by the binomial expansions in R305. In \((F^p-1)/p\) the entries below \(t^p\) are integral and \(2n<p\). In the full old products the first possible polar term is killed by \(\sum a_Q=0\), so \(tB_*,tC_*\) are integral there; \(A_*\) itself has the genuine constant \(c_{0,0;b}\). In particular the square term at \(t^{2n}\) is retained. This gives the preceding one- and two-jet integrality directly also for the rank-zero references.

The rank-zero reference has \(c_{0,0;b}\) a unit outside a fixed finite set. Therefore
\[
 c_{2p,2;b}=\kappa_{2p,2;b}+\epsilon_b'\kappa_{p,1;b}
                 +(\epsilon_b')^2c_{0,0;b}/2
\]
has valuation exactly \(-2\); \(u_{\sigma,b}\) is a study unit. Since \(P_{b,2p}\) is a unit, (1) gives \(v_p(C_b)=v_p(C_d)=-2\) for each pair. In particular \(c_{p+1,p+1;b}\) also has valuation \(-2\), by its own nonzero Dickson coefficient.

There is an exact identity at the two Mellin positions,
\[
 C_s\beta_s^{2p}\mathcal L(P_s)
      =(1+N_s^{p-1})c_{2p,2;s}-b_s c_{p+1,p+1;s}.                \tag{3}
\]
It uses (2) and \(\beta_s^{p-1}=-b_s\). To see what this says about the corrected values, put \(c_0=c_{0,0;s}\), \(K_1=\kappa_{p,1;s}\), \(K_2=\kappa_{2p,2;s}\), \(K_c=\kappa_{p+1,p+1;s}\). The right side of (3) equals
\[
 (1+N_s^{p-1})K_2-b_s K_c
 +\epsilon_s'\bigl(1+N_s^{p-1}-b_s(1+T_s^{-1})\bigr)K_1
 +\frac{(\epsilon_s')^2}{2}\bigl(1-b_s/T_s\bigr)^2c_0.          \tag{4}
\]
This expansion preserves the actual lower-weight modular form in \(c_{p,1;s}\). The \(K_1\) multiplier is integral and the fixed rank-zero term is a genuine square. For each original target, \(c_0=0\), and \(K_1=0\bmod p\) by the true finite Selmer row. Thus the residue of (3) is \(2K_2-K_c\bmod p\). The corrected central term here is not identified with the original finite-rank Selmer group.

Let \(r_d=\dim_{\mathbf F_p}\operatorname{Sel}_p(E_d/\mathbf Q)\). The required finite residual inequality can be read directly on the raw row. For \(j=1,2\) set \(K=pj+1,\ r=K-j\) and \(\alpha_d=d(1-i)^3,\ \Omega_d=\beta/\sqrt d\). Session 94578025 R11 (2)–(4) gives the integral normalized evaluation \(\eta^{-j}h_{j,pj,d}/j!\) on the two geometric Coleman-unit generators. Its finite global comparison gives
\[
 r_d\le v_p(h_{j,pj,d}/j!)
       =v_p\bigl((pj)!\, c_{pj,j;d}\bigr).                  \tag{6}
\]
For the second equality, divide R11 (4) by \(j!\) and use the Euler formula above with \(m=pj\). The quotient by \((pj)!\,c_{pj,j;d}\) is
\[
 -4\,\frac{\alpha_d^{pj+1}}{\bar\alpha_d^{\,j} f_d^{(p-1)j}}
                  \left(\frac{\Omega_d}{\beta}\right)^{(p+1)j+1}.
\]
Here \(f_d=8d\) is the real full-packet modulus used in this note. The mark in R11 has primitive Gaussian modulus \(\alpha_d\); the quotient accounts for both conventions, and is a study unit. Both expressions use the whole Euler factor at the study prime.

For precision about the first inequality in (6), R11's interpolation on each generator \(B_i\) has constant \(\delta_1(B_i)\) and difference in \(pZ O\langle Z\rangle\). The specialization of each Iwasawa variable is also in \(pZ O\langle Z\rangle\), by \(g\mapsto\exp(Z\log(g^p/\bar g))\). Thus on full local cohomology, evaluated at \(Z=j\), the residual map \(\eta^{-j}\mathcal T_{K,j}/j!\) is the original \(\delta_1\) and is surjective. Local finite duality gives the original usual residual finite line as the annihilator of its saturated kernel. The new character is \(\psi_d^{K}/\bar\psi_d^j\equiv\psi_d\bmod p\) at the inert coefficient place, with nontrivial residual tame character there. Thus global invariants cause no kernel in passage from \(p\)-torsion to the divisible discrete representation. At fixed bad places away from \(p\) exclude the finite set where \(E_d(K_v)/p\ne0\); at other places the unramified classes remain in the propagated condition since the new Frobenius has complex modulus greater than one. This embeds the whole original residual group over \(K\) into the new rank-one Selmer group. Its length over the unramified quadratic integer ring is \(r_d\), since multiplication by \(i\) exchanges the two conjugation eigenspaces. Apply Rubin, *Euler Systems*, II, Th. 2.2.10(ii), to the full twisted Robert system and this rational local kernel as in R280. The normalized map has unit image, and the fixed smoother's multiplier is a study unit because \(v^2-v^r\equiv v(v-1)\bmod p\). The abelian CM coefficients, nontrivial residual inertia, and the central \(-1\) with trivial cyclotomic character give the same vanishing of the two auxiliary \(H^1\) error terms as in R280. This gives (6) for the full finite residual dimension, including finite primary classes.

Since \(v_p((pj)!)=j\), hypothesis \(r_d\ge4\) gives \(v_p(c_{p,1;d})\ge3\) and \(v_p(c_{2p,2;d})\ge2\) directly. The identical bounds for their corrected entries follow from \(c_{0,0;d}=0\) and the triangular correction in (4).

R289 independently gives \(v_p(H_{p+2,d}^{\natural})\ge3\), while \(v_p(H_{p+2,b}^{\natural})=-1\). The ratio of the central \(c\)-values differs from this \(H\)-ratio by a study unit by (1), the two raw Hecke evaluations, and R289 (3), with the original \(f_d,f_b,\Omega_d,\Omega_b\). It follows that \(v_p(c_{p+1,p+1;d})\ge2\). Therefore the *two actual Mellin coefficients of this same level-32 primitive integral symbol*, and their complete sum, satisfy
\[
 r_d\ge4\ \Longrightarrow\
       P_{d,2p},\ P_{d,p+1},\ \mathcal L(P_d)\in p^4\mathcal O.     \tag{5}
\]
In particular, any one of the three valuations at most three suffices for the triviality of the whole original \(\mathrm{Sha}(E_d/\mathbf Q)[p^\infty]\), by rank two and the evenness of the usual residual dimension. An independent proof that the evaluations in (5) escape \(p^4\) for infinitely many study primes is still required. The integral Dickson lattice gives \(p^2\), and the discriminant-two class sums in R291 give the already established separate central criterion. No integral Jacquet–Langlands identification of the two symbol modules, or equality of their divided \(p^2\) classes, enters this argument.

## All four evaluations on the same plus sign

Keep the original Gaussian old weights, but on the rational Mellin side choose the primitive quadratic Dirichlet characters of positive discriminants \(1,12,137,876\) for \(1,3,137,219\), respectively. For \(s=3,219\) this replaces \(\chi_{-s}\) by \(\chi_{4s}=\chi_{-s}\chi_{-4}\). All four characters are now even. For the Gaussian form \(g\) one has \(g\otimes\chi_{-4}=g\) coefficient by coefficient: at odd \(n\) with \(\chi_{-4}(n)=-1\) no integral Gaussian ideal has norm \(n\); at even \(n\) the \(n\)-th coefficient vanishes by the dyadic conductor. The same statement holds for the weight-two \(E_1\) form used for the reference and ground rank-two evaluations. The two Dirichlet realizations therefore have the exact same Fourier twists and all their local factors coincide, including at 2. Their true newform level remains \(N_s=32s^2\).

Use the cusp moduli \(1,12,137,876\) and the one primitive \(\Omega_g^+\) in the definition of \(P_{s,m}^+\). Formula (1) follows by the same Gauss inversion with these conductors, and its constant \(C_s^+\) uses \(\Omega_g^+\) and the Gauss sum of the newly chosen character. The translations at these moduli are study-integral. The reductions are again \(D^2\) times their weight-two scalar sums: both reference sums are fixed nonzero algebraic values up to the fixed integral weight-two period and dyadic Gauss factors; both target sums vanish by analytic rank two. The same proof gives \(v_p(C_s^+)=-2\) for each reference and transfers it to each target. All four constants also have pairwise study-unit ratios directly by (1) since the cohomological period now cancels, the Gauss sums are units, and the Néron periods differ by the relevant algebraic square roots. Equations (2)–(5) hold with this single plus symbol. This identifies two fixed target cusp sums on the same Betti line for every sufficiently large study prime. The arithmetic question is whether both sums can vanish to the prescribed fourth precision at almost every such prime.

## A fourth-precision change of frame on the two target polynomials

Use the all-even version above, write \(P=P_d^+\), \(N=N_d\) and take \(P_m\) to be its \(X^mY^{w-m}\) coefficient. The sign projection implies that the entire polynomial is even in \(X\): reflection and the substitution \(a\mapsto-a\) multiply its \(m\)-th moment by \((-1)^m\), since the chosen twist is even. The polynomial \(P\) is zero modulo \(p\). Moreover every evaluation on integral vectors belongs to \(p^2O\) by the lattice argument. Hence
\[
 B=P/p\bmod p=DQ,\qquad Q=\sum_{j=0}^{p+1}Q_j X^jY^{p+1-j}.
\]
Indeed \(B\) vanishes at every point of \(\mathbf P^1(\mathbf F_p)\), and each of their distinct linear factors divides it. Their product is \(D\) up to a scalar. Thus \(Q\) is odd in \(X\), and \(B_m=Q_{m-p}-Q_{m-1}\), with omitted coefficients zero.

For clarity, already without the bad-prime assumption, \(P_{2p},P_2,P_{p+1}\) belong to \(p^2O\). For the edge this follows from (6) at \(j=2\), since \(r_d\ge2\) and \(v(C_d^+)=-2\); use (2) and then the integral three-term sum for the others. Consequently \(Q_1=Q_p=0\).

Let \(h(X,Y)=((1+pa)X+pbY,pcX+(1+pe)Y)\) with \(a,b,c,e\in\mathbf Z_p\), and use the substitution \(P\circ h\). For all target primes
\[
 \mathcal L(P\circ h)\equiv\mathcal L(P)\pmod{p^3}.
\]
The diagonal first-order terms multiply only those three coefficients, and the off-diagonal first-order terms involve only odd coefficients, zero identically. Higher terms are multiples of \(p^3\) since \(P\in pO[X,Y]\).

Under \(r_d\ge4\) the same calculation one power deeper gives
\[
 \mathcal L(P\circ h)\equiv -3p^3(b^2+N^2c^2)\,Q_3\pmod{p^4}.             \tag{7}
\]
To prove this, the three prescribed coefficients themselves are in \(p^4O\) by (5); first-order terms still vanish, and terms of order at least three in the substitution cost \(p^4\). Among terms of second order, the diagonal ones and those with one shift in each direction use the three prescribed coefficients. Terms with exactly one off-diagonal shift are odd. For \(S=\{2,p+1,2p\}\) the remaining contribution, divided by \(p^3\) and reduced, is
\[
 b^2\sum_{m\in S}\binom{m+2}{2} B_{m+2}
 +c^2\sum_{m\in S}\binom{w-m+2}{2} B_{m-2}.
\]
In increasing order of \(m\), the first three entries of \(B\) here are \(-Q_3,Q_3,0\) and the second three are \(0,-Q_{p-2},Q_{p-2}\). The two sums are \(-3Q_3,3Q_{p-2}\). The same completed functional equation as in (2) gives \(P_4=N^{p-3}P_{2p-2}\), since \(i^5=i^{2p-1}\) at these primes. Reduction after division by \(p\) now gives \(Q_{p-2}=-N^2Q_3\), proving (7).

Since \(-1\) is a nonsquare for these inert primes, \(b^2+N^2c^2\) vanishes in the residue field of the rational coefficients \(b,c\) only when both are zero modulo \(p\). This concerns the effect of changing the frame. Equation (5) has been proved for the original Mellin positions, not for arbitrary shears. Claiming the same divisibility in every frame would require an independent arithmetic argument; (7) exposes the unresolved neighboring coefficient in that claim.


The neighboring moment itself can be calibrated. In the following formula \(C^\circ=p^2C_d^+\) is a study unit, \(\beta=\beta_d\), the bars denote residue reduction, and all the factors are the actual ones in (1):
\[
 Q_{p-2}=\overline{\frac{1}{C^\circ\beta^{2p-2}}}\,
                 \overline{p c_{2p-2,4;d}}
     =\overline{\frac{u_{\sigma,d}}{C^\circ\beta^{2p-2}}}\,
                 \overline{c_{p-2,3;d}} .                                  \tag{8}
\]
The first equality uses \(B_{2p-2}=Q_{p-2}\). For the second equality use \(p>5\). In the Gaussian correction at \(Y\)-degree at most four only the \(z^pY\) term appears, and at \(z\)-degree \(2p-2\) only its first power can contribute. To verify integrality of the corrected coefficient, at each old \(Q\) take the logarithm of \(Y\Theta_{Q,0}(z,Y)\), a series with constant term one before taking the logarithm. The linear coefficient in \(Y\) is \(\zeta(z+Q)-\bar Q/\mathcal A\). After subtracting \(u_{\sigma,d}z^p/p\) this is integral through degree \(2p-2\): use the regularized zeta, the rational chord function and the fixed algebraic reduced value at \(Q\), whose simple poles at zero cancel. The binomial proof in R305 gives this regularization in its parameter \(w\), and \(z/w=F(w^4)\) and the inverse coordinate change are integral through degree \(2p+1\), since the first possible nonunit denominator \(4i+1\) is \(3p\). Degrees two through five in the logarithm use rational multiples of \(\wp(z+Q)\), its invariant derivatives and fixed initial terms of the logarithm of \(Y/\sigma(Y)\). These are integral at the fixed marked points for sufficiently large \(p\). Exponentiation through degree five costs only units. Thus \(\kappa_{2p-2,4;d}\) and \(c_{p-2,3;d}=\kappa_{p-2,3;d}\) are integral. Expanding the correction proves (8).

The residual exponent of this lower mixed evaluation is \((p-1)-3p=-1-2p=1-2(p+1)\), the selected line of \(E_d[p](-2)\). Its angular exponent modulo \(p+1\) is 1, unlike the fixed cubic pair with exponents \(3,-3\) of R294/R296. Cyclotomic twists do not change these angular exponents. Nor does a simultaneous change of frame supply an additional constraint: it transports the covector by the inverse matrix and hence preserves its original value. Keeping the covector fixed while moving the polynomial as in (7) is a different test.

The earlier whole-group inputs and their exact normalizations can be checked in [94578025 R11 (2)–(4)](../../Astra-ShaPair-94578025-20261204/results/R11-integral-geometric-basis-and-the-normalized-original-mixed-family.md), source blob `c9126ccb7aeebfe6f2e2d452e46a3a75744b91f8`, [R280, the global Euler-system proof](R57-two-hundred-eightieth-supplement-pure-weight-p-and-the-original-inert-residual-selmer-group.md), and [the mother finite-local-row argument](https://github.com/Rogerhu12/math-research-public/blob/d03bf6f632f62be6bae90dfdc48155f1d3e45119/topics/rank2-sha-infinitely-many-p/results/R1082-the-true-finite-local-row-forces-both-low-coefficients-of-the-original-mixed-critical-series-to-vanish.md). The last gives the residual vanishing at the first positions. In (6) the factorial valuation uses R11's full basis together with the rank-one Euler bound on the displayed residual conditions.

Primary references: Bannai–Kobayashi, Theorem 1.17, https://arxiv.org/pdf/math/0610163 ; Pollack–Weston, Theorem 4.9 and Lemma 4.10, https://arxiv.org/pdf/0906.1741#page=17 .

## Registration and verification

Root read the entire 20,640-byte v2 manuscript (SHA256 fabdd3cf607c63c0a4735f03a53658b58333e9bd686c3ae3653b7725edc6229a). The author literature_audit and global_review checked the Mellin scalings, localization, reference normalization, the two lower factorial payments and the single even-symbol comparison. The fourth-precision substitution above was computed independently by root, literature_audit and global_review. Root read the primary Bannai–Kobayashi Theorem 1.17 and Pollack–Weston Theorem 4.9, proof of Lemma 4.10 and footnote 1. The original finite bound (6) uses the registered integral basis and Euler-system argument rather than assuming that the corank statement in 94578025 R11 alone bounds the entire residual group. In (5), R289 supplies the central alternative by its (2) and the ensuing fourth-precision assertion. No unreviewed external preprint is required. The two original completion standards remain open.
