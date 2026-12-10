# The faithful anticyclotomic tower and the original good supersingular Rubin line

Let \(K=\mathbf Q(i)\), \(E_s:y^2=x^3-s^2x\), and \((d,b)=(137,1)\) or \((219,3)\). Take the simultaneous sufficiently large inert study primes of R297–298. The comparison of elliptic units below only requires the four curves to have good supersingular reduction and the fixed old and smoothing scalars to be study units. Use the R282 choices of arithmetic Gaussian Hecke characters \(\psi_s\), conductor generators \(f_s\), real generators \(\Omega_s=\Omega_1/\sqrt s\) of the Néron period lattices, rational smoothers \(c_s\equiv1\bmod f_s\), and complete marked Robert functions \(R_{c_s,s}\). Choose compatible algebraic and complex embeddings. For \(h\) a finite character of \((O_K/p^r)^\times\) trivial on rational units, write
\[
 L_s(h)=L_{pf_s}(\overline{\psi_s(h\circ\psi_s)},1).
\]
Here the finite Hecke character on ideals is \(\mathfrak a\mapsto h(\psi_s(\mathfrak a)\bmod p^r)\). Removed Euler factors are those of the indicated complete old modulus and the study prime. Conjugation of ideals identifies the two usual complex orientations. The formula uses finite values divided by \(\Omega_1\) as embedded algebraic quantities.

Let \(F=K_{(p)},O=\mathbf Z_{p^2},\pi=-p\). The local isomorphism \(I_s:E_s\to E_1,\ (x,y)\mapsto (x/s,y/s^{3/2})\) is available over \(F\), since rational study units are squares in its residue field. It satisfies \(I_s^*\omega_1=\sqrt s\,\omega_s\). On complex period lattices this is multiplication by \(\sqrt s\), so the compatible division points \(P_{s,r}\) with coordinate \(\Omega_s/\pi^r\) all map to \(P_{1,r}\). Choose the corresponding local Tate bases. Thus the division fields are identical at every depth. Write \(\psi\) for the resulting local Lubin–Tate character. Its unramified coefficient conjugation is denoted by \(\psi^c\). Write \(\Gamma^-\) for the anticyclotomic quotient of the principal units, \(\Lambda=O[[\Gamma^-]]\), and put
\[
 \theta(a)=\omega(a)^{p-1},\qquad \rho(a)=a/\bar a,\qquad \rho_1=\langle\rho\rangle .
\]
Here \(\omega\) is the Teichmüller lift. Both \(\theta\) and \(\rho_1\) are trivial on rational units and \(\psi\theta/\psi^c=\rho_1\) on Galois elements. Since \(h_K=1\), the local principal anticyclotomic Galois group is the global group. The global faithful character is the actual \(\theta\circ\psi_1\) of R282, including its dyadic part. Replacing \(\psi_1\) by \(\psi_s\) in either finite angle has no effect because their ratio is quadratic and the local angular character kills \(-1\).

Choose one generator \(v_+\) of the BKO positive signed local line in the common twisted unit module, using the Tate bases above. In the BKO convention (3.14) define \(\mathscr L_s\in\Lambda\) from their ground elliptic-unit classes for the individual curves, Néron periods and this generator. Coefficient Frobenius \(\sigma\) acts on \(\Lambda\) through \(O\), fixing the group variables. For a finite \(p\)-power character \(\nu\) of \(\Gamma^-\), including the trivial character, put \(\alpha=\rho_1\nu\). Then
\[
 \boxed{\ \frac{L_d(\theta\nu)}{\Omega_1}\mathscr L_b^\sigma(\alpha)
       =\frac{L_b(\theta\nu)}{\Omega_1}\mathscr L_d^\sigma(\alpha).\ }       \tag{1}
\]
It is an equality of cross products, including at characters at which both complex central values vanish. The proof constructs the equality without dividing by any local resolvent.

## The full old Mellin comparison

Let \(D_s\) be the invariant derivative dual to \(\omega_s\), and sum over all units of \(O_K/(p)^r\). In the arithmetic convention of R282 put
\[
 J_{h,r,s}=\sum_{a}h(a)^{-1}D_s\log R_{c_s,s}([a]P_{s,r}).
\]
For \(r\ge1\), with \(h\) either trivial or of conductor dividing \((p)^r\), the complete-cell reindexing gives
\[
 J_{h,r,s}=\frac{f_s\pi^r}{\Omega_s}(c_s^2-c_s)h(f_s)L_s(h).            \tag{2}
\]
To see this, the old torsion sum in CLS II (18)–(21) has arguments \(a\Omega_s/\pi^r+b'\Omega_s/f_s\), with \(b'\) running over \(\ker\varepsilon_s\bmod f_s\), where \(\psi_s((x))=\varepsilon_s(x)x\). In the unsmoothed lattice sum put \(x=\pi^r b'+f_s a+f_s\pi^r k\). Since \(\psi_s((p))=-p\), one has \(\varepsilon_s(\pi)=1\). The new \(x\)'s run once through the distinguished generators of all ideals coprime to \(pf_s\). Indeed \(\varepsilon_s(x)=1\), and the finite old character is inverse to the four Gaussian units on those units. The auxiliary weight becomes \(h(f_s)(h\circ\psi_s)(\mathfrak a)^{-1}\). The complex-linear lattice scaling gives \(f_s\pi^r/\Omega_s\) at the center. CLS's antiholomorphic linear term cancels in the difference of the two smoothed complete Eisenstein functions. Multiplication of the new unit by the rational \(c_s\) permutes every sum, preserves the old packet, and preserves \(h\). Its scalar in the second term is \(c_s\) against \(c_s^2\) in the first. This leaves exactly \(c_s^2-c_s\). Reindex first in the absolute half-plane and then take the complete-cell continuation at \(s_{\mathrm{complex}}=1\). The omitted Euler factors remain the ones in (2), including when \(h\) has smaller conductor than the chosen depth. At \(r=1\) this is R282 (6). No varying denominator from trace is introduced in (2).

## Integral projection and identification with the good signed units

Let \(U\) be the inverse limit of principal local units in the full division tower. Take the principal parts of the actual \(R_{c_s,s}(P_{s,r})\) in \(U\), using the norm identities of R280; division by residue-field roots of unity does not affect their logarithmic derivatives. Denote the resulting integral units by \(u_s\). The local reciprocity convention is that \(g\) acts on a torsion point by \([\psi(g)]\). With \(D_1\) and the common coordinate of \(E_1\), the functional on an arbitrary \(x\in U\) is
\[
 J_{h,r}(x)=\sum_a h(a)^{-1}(D_1\log g_x)([a]P_{1,r}).
\]
Coleman substitution for the series \(g_x\) and the invariant chain rule give
\[
 J_{h,r}(g x)=\psi(g)h(\psi(g))J_{h,r}(x),\qquad
 J_{h,r}(u_s)=J_{h,r,s}/\sqrt{s}.                                  \tag{3}
\]
These equalities extend linearly to coefficients in \(O\). Multiplication of the common torsion basis by a local unit gives the corresponding character factor in (3); the period choices above fix the same basis to every depth.

The good local module is \(V=((U\otimes_{\mathbf Z_p}O)\otimes\psi^{-1})^\Delta\otimes_{\Lambda_2}\Lambda\), with \(\Delta\) the tame group. Write \(u_s^\circ\) for the projection of \(u_s\) with the selected inverse Tate basis. It uses the idempotent \(e_\omega\) on the untwisted units. If \(h=\nu\), (2) identifies its BKO Coates–Wiles specialization, in the individual Néron normalization, as
\[
 \delta_{\nu^{-1},s}(u_s^\circ)
 =\pi^{-r} J_{\nu,r,s}
 =f_s(c_s^2-c_s)\nu(f_s)L_s(\nu)/\Omega_s.                         \tag{4}
\]
Indeed projecting \(u_s\) by \(e_\omega=|\Delta|^{-1}\sum_\delta\omega(\delta)^{-1}\delta\) makes the invariant first derivative the unweighted average over the tame torsion points. This is because substitution by \([\delta]\) already contributes the factor \(\omega(\delta)\). The sum over the entire division group in BKO (2.1) cancels this average, and that formula divides by precisely \(\pi^r\) at depth \(r\). The \(\chi(\sigma)\) choice in BKO (2.1) gives \(\chi=\nu^{-1}\) here. Equation (3.3) there specifies \(\delta_{\nu^{-1},s}(z_s)=L_s(\nu)/\Omega_s\) for their global elliptic-unit class. Let \([f_s]\) denote the group element induced by the image of the local unit \(f_s\) in \(\Gamma^-\). Both projective conditions and all these group elements are integral.

Consequently
\[
 u_s^\circ=F_s v_+,\qquad F_s=f_s(c_s^2-c_s)[f_s]\mathscr L_s.       \tag{5}
\]
For completeness, evaluate the difference in (5) at arbitrarily deep finite characters on each conductor parity. In the signed splitting \(V=\Lambda v_+\oplus\Lambda v_-\), one local functional vanishes identically on the opposite line by definition and is nonzero on the selected basis at each matching character (BKO Th. 2.1 and Rubin Lem. 10.1 as in BKO Lem. 3.14). Applying (4) and BKO (3.3) gives zero for the remaining coordinate at every such character. A nonzero bounded Iwasawa series has finitely many zeros by Weierstrass preparation. Thus both coordinates of the difference vanish. This argument identifies the actual chosen old Robert system, and does not rely on uniqueness of a global lift from its value at one level. The multiplier \(f_s(c_s^2-c_s)[f_s]\) is a unit for all the stipulated primes.

## The faithful isotype

Coefficient Frobenius gives an integral semilinear isomorphism
\[
 V\xrightarrow{\sigma}\bar V
 =((U\otimes_{\mathbf Z_p}O)\otimes(\psi^c)^{-1})^\Delta
      \otimes_{\Lambda_2}\Lambda .
\]
It fixes the unit factor, applies Frobenius to the scalar factor and transfers the chosen inverse Tate basis to the conjugate basis. In particular \(e_{\omega^p}(u_s\otimes1)=\sigma(e_\omega(u_s\otimes1))\) with the compatible basis. The operation is coefficient Frobenius before applying any Fourier functional. For \(h=\theta\nu\), (3) shows that the functional now factors on \(\bar V\) at exactly \(\alpha=\rho_1\nu\). Applying it to the coefficient conjugate of (5) for each of \(d,b\) gives
\[
 \frac{J_{\theta\nu,r,d}}{\sqrt d}\,F_b^\sigma(\alpha)
 =\frac{J_{\theta\nu,r,b}}{\sqrt b}\,F_d^\sigma(\alpha).
\]
Substitute (2) and \(\sqrt{s}\Omega_s=\Omega_1\). The two types of old multipliers agree term by term because
\[
 \bar f_s\,\rho_1(f_s)\nu(f_s)
      =f_s\,\omega(\bar f_s/f_s)\nu(f_s)=f_s\theta(f_s)\nu(f_s).
\]
The rational smoothing factors are fixed by \(\sigma\). Cancellation gives (1), retaining both actual old markings.

## Central order and the missing numerical input

The donors \(b=1,3\) have fixed nonzero algebraic central values \(L(E_b,1)/\Omega_b\), hence these are study units outside a fixed set. The proof of BKO Cor. 4.11(i) in the JIMJ article (§4.2.2) gives \(\mathscr L_b\in\Lambda^\times\) in this case, equivalently by Lem. 3.14 and the integral ground Coates–Wiles map. On the R298 ray the faithful ground donor values are nonzero. At deep finite order \(p^n\) the conductor exponent is \(r=n+1\). Relative to \(\psi_s\theta\) the local sign changes by \((-1)^{r-1}\). Indeed the unitary unramified Gaussian factor has value \(-1\) at \(p\); the ratio of trace-zero root factors of the two anticyclotomic characters \(\theta\nu,\theta\) is \(\nu(i)=1\) by Fröhlich–Queyrut. Away from \(p\), the \(p\)-power character evaluates trivially on the conjugation-stable conductor and different. The faithful bottom has sign \(+1\) in R282, including the dyadic calculation. Thus the positive deep depths have \(n\) even. Rohrlich's theorem for Gaussian \(K\), or Jia Th. 1 applied to the fixed equivariant character \(\psi_s\theta\), gives complex nonvanishing of \(L_s(\theta\nu)\) at all sufficiently large such depths for each fixed \(p\).

Let \(\mu_d\) and \(\lambda_d\) be the content valuation and the Weierstrass degree of the good, nonzero Rubin function at this study prime. The donor is a unit. If \(\gamma\) generates \(\Gamma^-\), then \(v_p(\alpha(\gamma)-1)=1/\varphi(p^n)\) for \(n\ge1\). Every coefficient below the distinguished degree is divisible by \(p\), so at all sufficiently large positive depths (1) gives the exact relative valuation
\[
 v_p\!\left(\frac{L_d(\theta\nu)/\Omega_1}{L_b(\theta\nu)/\Omega_1}\right)
   =\mu_d+\frac{\lambda_d}{\varphi(p^n)}.                                  \tag{6}
\]
All moving local resolvents and the common units have cancelled. Write \(v_n\) for this valuation at a character of order \(p^n\) on the positive parity. At successive such orders well into the stable range, (6) gives
\[
 \lambda_d=\frac{p^2\varphi(p^n)}{p^2-1}(v_n-v_{n+2}),\qquad
 \mu_d=\frac{p^2v_{n+2}-v_n}{p^2-1}.
\]
These identities use only the bounded source and its two exact finite evaluations. In particular the first one eliminates the integral content without requiring a separate vanishing theorem. BHKO, arXiv:2408.13932, Theorem 1.5, states the additional assertion \(\mu_d=0\) for these characters. Its use is unnecessary for (1), (6), either two-level identity, or the following inequality. A useful inequality valid even at one finite positive depth with \(L_b(\theta\nu)\ne0\) is
\[
 \operatorname{ord}_{T=0}\mathscr L_d
 \ \le\ \varphi(p^n)\,v_p(L_d(\theta\nu)/L_b(\theta\nu)),             \tag{7}
\]
since \(\mathscr L_d^\sigma(T)=T^e G(T)\) with \(G\) integral. At the faithful bottom \(\nu=1\), the variable on the good line is \(\rho_1\) and its distance from the center has valuation one: a generator of the norm-one principal units maps to a generator under the square map since \(p\) is odd. Up to the explicitly computed first-layer normalizations of R282 and R298, this reads \(w_{d,p}\). The exact original representation occurs at the infinite-order argument \(\nu=\rho_1^{-1}\). The angular variables have not shifted the actual center to a finite character.

Here is the precise passage from the good Rubin line to the original usual Selmer group. Write \(T=\gamma-1\) and \(O=\mathcal O_{K_p}\). In Agboola–Howard, *Anticyclotomic Iwasawa theory of CM elliptic curves II*, use \(X_-\) for the Pontryagin dual of the minus Selmer group over the anticyclotomic tower, \(X_{0,-}\) for its signed ground counterpart, and \(X_0\) for the usual ground dual. In their §5 the two polynomials at level zero are \(\omega_0^+=1,\ \omega_0^-=T\). Proposition 5.3 gives a map \(X_0\to X_{0,-}/T X_{0,-}\) with finite kernel and cokernel. Theorem 5.2 gives a surjection \(X_-/T X_-\twoheadrightarrow X_{0,-}/T X_{0,-}\). Only this surjectivity is needed for the inequality. The global root number here is \(+1\), so Theorem 3.6 makes \(X_-\) a torsion \(\Lambda\)-module. Their Theorems 4.2 and 4.3, and the conclusion after Theorem 4.3, identify its characteristic ideal with that of the interpolating Rubin generator on the positive local line. Their cited local Conjecture 3.5 is the direct-sum decomposition proved by Burungale–Kobayashi–Ota in *Annals of Mathematics* 194 (2021). In the conventions of (4)–(5) the order at augmentation is \(\operatorname{ord}_T\mathscr L_d\): the two interpolations measure the same elliptic-unit class on a basis of the same free local line. Changing the basis multiplies the coordinate by a unit. Passing between character and inverse-character conventions, or conjugating the coefficient embedding, preserves the augmentation and its order.

Localize \(\Lambda\) at the prime \((T)\). This is a discrete valuation ring with residue field \(K_p\). Each summand \(\Lambda_{(T)}/T^a\) of the localized torsion module contributes one to the dimension modulo \(T\) and \(a\) to its length. The characteristic ideal gives that length, so
\[
 \operatorname{corank}_O\operatorname{Sel}_{p^\infty}(E_d/K)
   \ \le\ \dim_{K_p}((X_-/TX_-)\otimes_O K_p)
   \ \le\ \operatorname{ord}_T\mathscr L_d .
\]
The CM operation \([i]\) interchanges the two eigenspaces for \(\operatorname{Gal}(K/\mathbf Q)\); the positive one is the ground group over \(\mathbf Q\) after inverting 2. The left side therefore equals the usual \(\mathbf Z_p\)-corank over \(\mathbf Q\). It is even by R253, and it contains the rational Mordell–Weil rank two. An upper bound of three on (7) at infinitely many study primes for either label would therefore prove finiteness of the original primary group at those primes. Existing complex nonvanishing allows every fixed value of \(\lambda_d\) in (6). BHKO Th. 1.3(b) treats good Hecke characters at the coefficient prime and retains a degree constant in its asymptotic; its prime-to-study-prime mod-nonvanishing theorem concerns a different valuation. The R297 projective-cover lattice and R298 toric comparison are at the depth-zero tame supercuspidal type. At a deeper primitive character the inducing character has conductor exponent \(r\) and local automorphic induction from the unramified quadratic extension has conductor exponent \(2r\). No assertion about a single primitive quaternionic lattice at these levels is used in (1) or (6). No independent bound of three for the two original rows has been established here.

### Primary references

- Agboola and Howard, *Anticyclotomic Iwasawa theory of CM elliptic curves II*, Math. Res. Lett. 12 (2005), 611–621, Theorems 3.6, 4.2, 4.3, 5.2 and Proposition 5.3, especially pp. 617–620, https://web.math.ucsb.edu/~agboola/papers/bisi_mrl_2005.pdf.
- Coates, Liang and Sujatha, *The Tate–Shafarevich group for elliptic curves with complex multiplication II*, (11)–(12), (18)–(21), https://arxiv.org/abs/1005.4206.
- Burungale, Kobayashi and Ota, *p-adic L-functions and rational points on CM elliptic curves at inert primes*, JIMJ 23 (2024), §§2.1–2.2 and 3.1, Definition 3.13 and Lemma 3.14, https://doi.org/10.1017/S147474802300021X.
- Burungale, Kobayashi and Ota, *Rubin’s conjecture on local units in the anticyclotomic tower at inert primes*, Annals 194 (2021), 943–966, https://doi.org/10.4007/annals.2021.194.3.8.
- Burungale, He, Kobayashi and Ota, *Hecke L-values, definite Shimura sets and mod ℓ non-vanishing*, Theorems 1.1, 1.3(b), 1.5, https://arxiv.org/abs/2408.13932.
- Jia, *On L-functions of Hecke characters and anticyclotomic towers*, Acta Arithmetica 224 (2026), Theorem 1, https://arxiv.org/abs/2412.05867.

## Registration and scope of the source audit

This extends the actual first-layer comparisons R282, R297 and R298 to every depth, with the complete old Robert systems and the same local Tate bases. Their exact proof paths and prior mathematical commits are in [the session results index](../results.md). No arbitrary character-by-character local phase is introduced.

Root read the complete 17,400-byte v3 proof (SHA256 fd4451ae544fca338fc4de947a21af1378f95f5cc866cb0ffe58e468b065cbb1), including the finite-level Mellin reindexing, the integral identification by both signed character parities, the coefficient-conjugation shift, the two-depth cancellation of the general content invariant, and the passage to the original usual Selmer group. The author global_review checked each step. Root also read the relevant primary JIMJ formulas (2.1), Theorem 2.1, (3.3), Definition 3.13, Lemma 3.14 and the complete proof of Corollary 4.11(i). For the whole usual upper bound, root read the Agboola–Howard primary text, in particular Theorems 3.6, 4.2, 4.3 and 5.2, Proposition 5.3 and their proofs. The supersingular local decomposition used there is explicitly stated as a proved theorem in JIMJ Theorem 2.1, referring to the published Annals theorem. This registration does not claim that root obtained or read the inaccessible Annals PDF itself.

The BHKO preprint is used only to locate the additional claim about content and distinguish its scope. No assertion from its unreviewed proof is needed here. General content is retained throughout. These identities do not bound either original central order by three for an infinite set of study primes. In particular, nonzero complex values at arbitrarily deep finite characters do not give the required upper bound on their valuations. G1 and G2 remain open.
