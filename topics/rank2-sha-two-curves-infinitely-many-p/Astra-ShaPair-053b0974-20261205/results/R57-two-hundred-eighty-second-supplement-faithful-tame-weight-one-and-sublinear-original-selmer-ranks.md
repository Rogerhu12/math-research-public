# An order-\(p+1\) elliptic-unit component and sublinear residual Selmer ranks on common supersingular primes

**R57 Supplement 282. Proved simultaneous intermediate upper bounds for the original usual residual Selmer groups. Both original completion standards remain open.** Root and independent global review read the complete proof, including the precise original local condition, the dyadic and study Gauss factors, the actual ideal reindexing, the faithful-orbit average and the single-place norm estimate. Frozen draft: 21973 UTF-8 bytes, SHA-256 e4057cdd1858a7ed3a7a0ef82f89050978747197d3b8c4e7ebbb853fe0d33667. The final bibliography title for arXiv:0906.2749 has been corrected to the primary-source title. No new numerical run is used.

Let \(d=137,219\), \(K=\mathbf Q(i)\), \(A_d:y^2=x^3-d^2x\), and \(r_d(p)=\dim_{\mathbf F_p}\mathrm{Sel}_p(A_d/\mathbf Q)\), with the usual local Kummer conditions. Write \(\varphi\) for Euler's totient. For each fixed \(\eta>0\), outside at most \(O_\eta(X^\eta)\) primes \(p\le X\) inert in \(K\), both inequalities
\[
                 r_d(p)\le \bigl(\tfrac14+o(1)\bigr)\varphi(p+1)                 \tag{1}
\]
hold. The error \(o(1)\) tends to zero with \(p\) for fixed \(\eta\). In particular there are infinitely many common inert primes with
\[
               \max_{d=137,219}r_d(p)\ll p/\log\log p.                           \tag{2}
\]
For each fixed \(\epsilon>0\) the primes with both \(r_d(p)<\epsilon p\) contain all but a relative-density-zero subset of a fixed Dirichlet progression. These bounds include the finite part of \(\mathrm{Sha}[p]\). They do not give an upper bound independent of \(p\).

The proof substitutes a finite-order character of exact order \(p+1\) into the weight-one elliptic-unit class. Its residual character is that of the pure weight \(p\) studied in R280. The integral local functional uses the entire first division layer instead of a derivative at the origin. The change makes its coefficient field cyclotomic. A central-value average proves nonvanishing in the specified faithful orbit for almost every moving \(p\). All valuations below are at the one chosen place \(K_{(p)}=\mathbf Q_{p^2}\), normalized by \(v_p(p)=1\).

## The character and the original local condition

Fix either \(d\), and temporarily omit it from the notation. Use the Hecke character \(\psi\), conductor \((f)\), period generator \(\Omega\), smoother \(c>1\) and \(K\)-rational Robert function \(R_c\) of R280. Thus \(c\) is a rational integer congruent to one modulo \(f\), prime to \(6\), and only finitely many fixed study primes are excluded. Let \(D\) denote differentiation with respect to the invariant Néron differential. Put
\[
 N=p+1,\quad \omega(a)=[a]\in\mu_{p^2-1}\ \ (a\in\mathbf F_{p^2}^{\times}),
 \quad \rho(a)=\omega(a)^{p-1},\qquad \theta=\rho\circ\overline{\psi}_p .
\]
Here \(\overline{\psi}_p\) means the *residual* \(p\)-adic representation on \(A[p]\), in its Gaussian basis. Identify the roots of unity in a fixed algebraic closure of \(\mathbf Q\) and its two chosen completions, compatibly with \(i\). At a prime-to-\(fp\) ideal \(\mathfrak a\), \(\theta(\mathfrak a)=\rho(\psi(\mathfrak a)\bmod p)\). Its restriction to the study units in the ideal convention is \(\rho\); the associated idèle character restricted to the local units is \(\rho^{-1}\). It is trivial on \(\mathbf A_{\mathbf Q}^{\times}\). In fact its values on all good rational idele uniformizers are one, since \(\psi((n))=\chi_{-4}(n)n\) for \((n,2d)=1\), and a finite order Hecke character of \(\mathbf Q\) trivial on all good primes is trivial. It satisfies \(\theta^c=\theta^{-1}\). The character on the full \(p\)-division group has order \(N\); its dyadic component is essential. At the study place the local Lubin–Tate reciprocity convention on the *Galois* group is the one in R280.

Put \(\phi=\psi\theta\). On \(G_K\), \(\phi\bmod p=\overline\psi_p^{\,p}\). Write \(w\) for the Honda coordinate for the formal group of \(A\), with \([-p]w=-pw+w^{p^2}\) and linear tame units. Write \(w_1\) for a primitive first-layer point, so \(w_1^{p^2-1}=p\). For Coleman norm-compatible units in the full division tower define
\[
 L_\theta(g)=\frac{w_1^{-(p-1)}}{p^2-1}
       \sum_{a\in\mathbf F_{p^2}^{\times}}\rho(a)^{-1}(D\log g)(\omega(a)w_1).
                                                                            \tag{3}
\]
Using the normalized Honda invariant differential in (3) changes its comparison with the Néron differential by a unit which can be kept throughout. If \(D\log g=\sum b_mw^m\), (3) is \(\sum_{k\ge0}b_{p-1+k(p^2-1)}p^k\); it is integral over the unramified study integers and reduces to \(b_{p-1}\). The tame action on (3) is \(\psi\theta\), and its wild action is \(\psi\): differentiating substitution by \([t]\) multiplies by \(\psi(t)\), while the wild units fix \(w_1\). Thus the integral local Iwasawa specialization from R280 gives (3) on the whole \(H^1(K_{(p)},O(\chi_{\rm cyc}\phi^{-1}))\), where \(O=\mathbf Z_{p^2}\). More explicitly, its tame isotype is \(\omega^p\), so the local \(H^2_{\rm Iw}\) and valuation components vanish there, and one may successively specialize the two wild generators. The Honda differential agrees with the ordinary derivative through degree \(p-1\) in the displayed computation. The characteristic-\(p\) Cartier identity for \(d\log g\) gives \(b_{p-1}=(b_0)^p\bmod p\) on unextended units. After applying the same Frobenius to scalar coefficients it gives the residual semilinear identification of the weight-one finite kernel with \(\ker\bar L_\theta\). The actual norm-compatible unit \(\beta-w\), where \(\beta^{p^2-1}=1+p\) and \(\beta\in1+pO\), has \(b_{p-1}\) a unit. Hence \(\ker\bar L_\theta\) is the reduction of its integral kernel.

Use the rational kernel of (3) and its Tate orthogonal on \((K_{(p)}/O)(\phi)\). The R280 injection of the original residual Selmer group into the \(p\)-torsion of this discrete Selmer group works unchanged: the coefficient map is again \(x\mapsto x^p\) on \(\mathbf F_{p^2}\), it takes the actual local Kummer subspace to the annihilator of the indicated kernel, and residual inertia makes the global map injective. Away from \(p\) good unramified residual classes map into the discrete unramified condition, and a fixed bad local Kummer quotient is zero for all sufficiently large \(p\). The complex absolute value of the good eigenvalue \(\phi(\mathfrak q)\) is \(\sqrt{N\mathfrak q}>1\). On the coefficient and dual error groups in Rubin II.2.2.2 the same central element \(-1\) has sign minus; \(\theta(-1)=1\). The twist factors through the same global division tower. The full integral system of R280, with twist \(\phi^{-1}\) in place of \(\psi^{-p}\), has ground localization (3) evaluated at the Coleman function \(R_c\). Its tame Euler polynomial at every new prime is \(1-\phi(\mathfrak q)^{-1}\mathrm{Fr}_{\mathfrak q}^{-1}\). These statements retain the corestrictions to auxiliary ray subfields and the unchanged old marked orbit. Once the bottom logarithm is nonzero, Rubin II.2.2.10(ii) and the usual CM plus/minus descent from \(K\) give
\[
                         r_d(p)\le v_p(L_\theta(R_c)).                        \tag{4}
\]

## The algebraic number, its orbit and its exact central value

Let \(P\) be the algebraic division point with complex coordinate \(-\Omega/p\) modulo \(\Omega\mathbf Z[i]\). Choose the local compatible torsion basis ending at this \(P\). For \(u\in\mathbf Z\) put
\[
 h(P')=(D\log R_c)(P'),\qquad
 V_u=\sum_{a\in\mathbf F_{p^2}^{\times}}\rho(a)^{-u}h([a]P),\qquad
 {\cal U}=\{1\le u<N:(u,N)=1,\ u\equiv1\bmod4\}.
\]
Then \(L_\theta(R_c)=w_1^{-(p-1)}V_1/(p^2-1)\), up to the harmless differential-frame unit. For *every* \(u\in{\cal U}\), expansion of the same integral \(h\) at the same place gives
\[
                             v_p(V_u)\ge u/N.                                \tag{5}
\]
Indeed the Taylor powers selected start at \((p-1)u\) and increase by \(p^2-1\). The additional term \(r_d(p)\) in (4) is available only for \(u=1\).

For clarity, the complete algebraic-to-analytic comparison, with the ideal convention above, is
\[
          V_u=-\frac{fp}{\Omega}(c^2-c)\rho(f)^u
                         L_{fp}(\overline{\psi\theta^u},1).                  \tag{6}
\]
Complex conjugation over an \(L\)-series character now has its usual complex meaning. In the product \(R_c\) of CLS II (18)–(20), let \(b\) run over the different \(\psi(\mathfrak b)\bmod f\). These are exactly the kernel of the finite character \(\varepsilon\) given by \(\psi((x))=\varepsilon(x)x\): \(\varepsilon\) on the four units is their inverse, so every ideal prime to \(f\) has precisely one Gaussian generator in that kernel. The unshifted old points have coordinates \(b\Omega/f\). For the derivative at \([a]P\), the unsmoothed Kronecker arguments are \(-a\Omega/p+b\Omega/f\). In (19) the extra term involving the complex conjugate of the argument cancels between the two terms \(c^2 E_1^*(z,L)\) and \(c E_1^*(cz,L)\) in the log-derivative of (18), because \(c\) is a real integer. Sum these terms over \(a,b\) with the indicated weight. Since \(c=1\bmod f\) and \(\rho(c)=1\), the smoothed term is the same sum times \(c\), giving the factor \(c^2-c\). For the underlying ideal sum, set \(x=-(pb-fa+fp k)\), \(k\in\mathbf Z[i]\). Then \(\varepsilon(x)=1\) because \(\varepsilon(-1)=\varepsilon(p)=-1\); and \(x=fa\bmod p\). All \(\psi(\mathfrak a)\) for \((\mathfrak a,fp)=1\) occur exactly once. The weight \(\rho(a)^{-u}\) becomes \(\rho(f)^u\theta(\mathfrak a)^{-u}\). Apply this reindexing first in the absolutely convergent half-plane for CLS II (21), then continue to \(s=1\). Scaling the lattice and the minus sign in \(x\) give \(-fp/\Omega\) at this point. This proves (6), using their complete-cell \(E_1^*\) definition at weight one. Both characters in (6) have the same \(L\)-series, since \(\psi\theta^u\) is carried to its complex conjugate by conjugation of ideals. In particular the central values are real.

All elements \(C V_u\) are algebraic integers for some fixed positive integer \(C=C_d\) independent of \(p\) and \(u\). The function \(h\) is a rational function with all its poles at fixed torsion points of orders dividing one fixed integer; none is the origin. At all fixed bad places first pass to a fixed extension with good reduction and rational polar points, then clear the finitely many vertical divisors of \(h\) by \(C\). At every place of residual characteristic different from \(p\), reduction preserves the exact order of a nonzero \(p\)-division point. Its reduction cannot equal an old pole of order prime to \(p\). At \(p\) the curve has good supersingular reduction, all \(p\)-division points reduce to the origin, and the old polar points retain their prime-to-\(p\) orders. Thus evaluations of \(C h\) are integral everywhere. Teichmüller weights are algebraic units. This also proves integrality under every embedding.

For \(\sigma\in G_K\) inducing exponent \(u\) on \(\mu_N\), \(\sigma P=[b]P\) with \(b\ne0\), so \(\sigma V_1=\rho(b)^uV_u\). Since \(i\in\mu_N\), the exponents which occur over \(K\) are precisely \({\cal U}\), of size \(\varphi(N)/2\). In particular \(V_1\) is nonzero if any \(V_u\) is nonzero. Further, \(V_1^N\in K(\mu_N)\) and the exact norm is
\[
        N_{K(\mu_N)/K}((C V_1)^N)=\prod_{u\in{\cal U}}(CV_u)^N.              \tag{7}
\]
The place \(p\) is inert in \(K\); it has Frobenius \(-1\) in the *rational* cyclotomic field \(\mathbf Q(\mu_N)\). For (7) one may take the valuation of each factor at the fixed chosen embedding. Formula (5) supplies them separately, rather than transporting under different primes of the cyclotomic field.

## Signs and the central Mellin sum

Let \(\lambda=\psi/(N\cdot)^{1/2}\) be the unitary Hecke character and compare \(\lambda\theta^u\) with \(\lambda\), for \(u\in{\cal U}\). Their inductions have trivial central character. The conductor at \(p\) has exponent one; every fixed old conductor exponent is unchanged. At each odd old prime \(\theta\) is unramified, since the ramified part of \(\psi\) at those places is a quadratic norm character. The product over the places of \(K\) above one odd rational prime of the unramified epsilon corrections is one: the local conductor exponents are conjugation-invariant and \(\theta\) is trivial on rational ideles. Infinity does not change.

For the dyadic prime use \(\varpi=1+i\). For the two curves the local unitary character has conductor \(\varpi^3\), and its restriction to \(\mu_4\) is \(u_0\mapsto u_0\). Indeed the fixed models are quadratic twists of \(y^2=x^3-x\) by rational discriminants \(137,-219\), both odd and \(1\bmod4\), so the dyadic twist is unramified. The four roots represent the entire unit group modulo \(\varpi^3\). The infinity component on a global root is its inverse, and the odd ramified norm characters are trivial on Gaussian roots. The twist reverses this unit character: its dyadic restriction on \(u_0\) is \(u_0^{p-1}\). Moreover \(\theta_2(\varpi)=-i\) because the study local value at \(\varpi\) is \(\rho(\varpi)^{-1}=i\), and the other finite components at this unit and infinity are trivial. Taking the \(u\)-th power keeps this value for \(u=1\bmod4\). The different at 2 is \(\varpi^2\), up to a unit; use the standard trace additive character and \(\varpi^5\) as the denominator in the primitive Gauss formula. Since \(\operatorname{Tr}(1/\varpi^5)=\operatorname{Tr}(i/\varpi^5)=-1/4\), the sums with inverse unit characters of the old and new characters are \(2+2i\) and \(-2+2i\), up to the same sign. Their ratio is \(i\); multiplying by the uniformizer term \((-i)^5\) gives one. In particular the shifted character remains primitive of exponent three.

At the study place \(\lambda(p)=-1\) and \(\theta(p)=1\) as a local value on the rational element. The residue Gauss sum of any nontrivial character \(\tau\) trivial on \(\mathbf F_p^\times\), divided by \(p\), is \(\tau(i)^{\pm1}\): sum first along each rational line. The trace-zero line gives \(p-1\) and every other line \(-1\) before its character weight; the sum of all line weights is zero. Here that value is \(-1\). Thus the relative epsilon factor at \(p\) is also \(+1\). The global root number agrees with that of \(A_d\), namely \(+1\). The primitive modular form of \(\psi\theta^u\) has level \(4N_{K/\mathbf Q}(f)\,p^2\), independent of \(u\). Consequently the exact central Mellin-splitting formula for weight two is
\[
  L(\psi\theta^u,1)=2\sum_{(\mathfrak a,fp)=1}
  \frac{\psi(\mathfrak a)}{N\mathfrak a}\,
  \rho(\psi(\mathfrak a)\bmod p)^u
                  \exp(-c_d N\mathfrak a/p),\qquad
            c_d=2\pi/\sqrt{4N_{K/\mathbf Q}(f)}.                            \tag{8}
\]
It follows by cutting the Mellin integral at the Fricke fixed height and applying the sign-\(+\) functional equation; at weight two the incomplete gamma factor is precisely exponential. We now use the right-hand side also at characters outside \({\cal U}\) as a finite-group Fourier transform. Its identification with the central value is needed only for \({\cal U}\).

## A faithful-orbit average with a power-saving exceptional set

The \(N=p+1\) directions are the lines in \(\mathbf F_p^2\simeq\mathbf F_{p^2}\). The map \(\rho\) identifies their multiplicative quotient with \(\mu_N\). For a direction \(l\), its integral inverse image \(\Lambda_l\subset\mathbf Z[i]\) has index \(p\); let \(\lambda_l\) be the shortest nonzero Euclidean length in it. The contribution \(B_l\) is the sum in (8) with \(\psi(\mathfrak a)\bmod p\in l^\times\), omitting \(\rho^u\) and the factor two. We have uniformly
\[
          |B_l|\ll_d \log(p)/\lambda_l+1/\sqrt p,\qquad
                             \sum_l |B_l|^2\ll_d(\log p)^3.                 \tag{9}
\]
Indeed \(\psi(\mathfrak a)\) is a single Gaussian generator of the ideal and has length \(\sqrt{N\mathfrak a}\). Bound by all nonzero \(\Lambda_l\)-vectors with radial weight \(e^{-c_d R^2/p}/R\). The shortest vector extends to a lattice basis; parallel lattice lines are spaced \(p/\lambda_l\) apart, and \(\lambda_l\ll\sqrt p\). Counting in a ball of radius \(R\ge\lambda_l\) gives \(O(R/\lambda_l+R^2/p)\), by summing \(O(1+R/\lambda_l)\) points on each line. Dyadic summation yields the first estimate. At most \(O(T^2)\) directions have \(\lambda_l\le T\) for \(1\le T\ll\sqrt p\), since any such short nonzero vector determines its line. Thus \(\sum_l\lambda_l^{-2}\ll\log p\), proving the second estimate.

For a root \(z\in\mu_N\) of order \(h\), write \(b(z)=|{\cal U}|^{-1}\sum_{u\in{\cal U}} z^u\). Reduction of \({\cal U}\) modulo \(h\) is uniform on the units in the specified class modulo \((4,h)\). By the Chinese remainder theorem on the odd part the mean is a normalized Ramanujan sum, of absolute value at most \(1/\varphi(h_{\rm odd})\). On the 2-part it is zero if \(8\mid h\), otherwise of absolute value one. It follows that
\[
                |b(z)|\le 2/\varphi(h),\qquad \sum_{z\in\mu_N}|b(z)|
                                                      \le 2\tau(N).           \tag{10}
\]
Here \(\tau\) denotes the divisor-counting function. The mean of (8) on \({\cal U}\) is \(2\sum_l b(\rho(l)) B_l\).

Fix a small \(\eta>0\) and choose \(0<2e<\delta\), \(2e+2\delta<\eta\). Work in \(X/2<p\le X\), taking \(e,\delta\) also small enough that \(e<1/4\). Remove primes for which some \(v\in\mathbf Z[i]\) of length at most \(X^e\) with \(\bar v/v\notin\mu_4\) has \(\bar v/v\) of multiplicative order at most \(X^\delta\) in the residue field. For each \(v\) these primes divide
\[
              \prod_{1\le j\le X^\delta} N_{K/\mathbf Q}(\bar v^j-v^j),
\]
a nonzero integer with logarithm \(O(X^{2\delta}\log X)\). There are \(O(X^{2e})\) choices of \(v\), so the total exceptions are \(O(X^\eta)\), including summation over dyadic intervals. The element \(\rho(v)\) has precisely the order of the residue \(\bar v/v=v^{p-1}\).

For the remaining primes, directions with \(\lambda_l>X^e\) contribute \(O(X^{-e+o(1)})\) to the mean by (9),(10) and \(\tau(p+1)=X^{o(1)}\). In the shorter directions other than the two axes and the two diagonals, (10) is \(O(X^{-\delta+o(1)})\) and there are \(O(X^{2e})\) directions. Their total also tends to zero. The four directions excluded here are exactly the rational slopes of \(\bar v/v\in\mu_4\). For each such direction the points not exactly on its rational line have length \(\gg p\), so their total contribution is exponentially small. The nonzero diagonal generators have even norm and are excluded by \(f\). Ideals on the real or imaginary axes are \((m)\) with \(m>0\), and their selected generators are \(\chi_{-4}(m)m\), all real, with \(\rho=1\). Only \((m,2dp)=1\) occur. Their contribution tends to
\[
  \frac{1}{|{\cal U}|}\sum_{u\in{\cal U}} L(\psi\theta^u,1)
        =2L_{(2d)}(1,\chi_{-4})+o_{d,\eta}(1)>0.                            \tag{11}
\]
For this limit, partial summation of the bounded partial sums of
\(\mathbf1_{(m,2d)=1}\chi_{-4}(m)\) handles the Gaussian cutoff \(e^{-c_d m^2/p}\); omission of multiples of \(p\) costs an exponentially small amount. The Euler deletions at the fixed odd primes do not vanish. This proves actual nonvanishing for the full faithful orbit by (6),(7). In particular no pointwise positivity theorem is required.

## Single-place height and simultaneous supply

By Parseval on the full \(N\)-element line group, (8),(9) imply
\[
   \frac1{|{\cal U}|}\sum_{u\in{\cal U}} |L(\psi\theta^u,1)|^2
             \ll_d \frac{N}{\varphi(N)}(\log p)^3\ll_d(\log p)^4.             \tag{12}
\]
For primes surviving (11), the arithmetic–geometric mean inequality and (6) give an upper bound \(O_d(p(\log p)^2)\) for the geometric mean of \(|C V_u|\) over the indicated orbit. The right side of (7) is a nonzero Gaussian integer. Its complex absolute value is at least \(p^{v_p}\) since \(p\) is inert. Combining the upper bound with (4),(5) and removing the fixed \(C\) from the study valuation gives
\[
      r_d(p)+\sum_{u\in{\cal U}} u/N
           \le |{\cal U}|\big(1+O_d(\log\log p/\log p)\big).                 \tag{13}
\]
Möbius inversion on the odd part of \(N\) shows that \(\sum_{u\in{\cal U}}(u/N-1/2)=O(2^{\omega(N)})\). For each odd divisor the sum is over a fixed class modulo four times that divisor, and its discrepancy from its midpoint average is bounded absolutely. Since \(2^{\omega(N)}=N^{o(1)}\) and \(\varphi(N)=N^{1-o(1)}\), (13) yields (1). The exceptional sets for the two curves can be combined. The estimates in (1) compare only the original residual Selmer dimension, without assuming a finite original Tate–Shafarevich group.

For (2) take \(M=4\prod_{2<l\le y}l\). Choose a prime \(M<R<2M\). If \(L\) is a fixed Linnik exponent, for each \(b\in(\mathbf Z/R)^\times\) one finds a distinct prime \(p_b\equiv-1\bmod M,\ p_b\equiv b\bmod R\) with \(p_b\le X=C(2M^2)^L\). There are \(R-1\) such primes, while (1) removes only \(O(X^\eta)=o(M)\) when \(2L\eta<1\). All the remaining primes have \(M-1\le p\le X\), and hence \(\log\log p=\log y+O(1)\) by the prime number theorem. Since \(M\mid p+1\), Mertens' product gives
\[
     \frac{\varphi(p+1)}{p+1}\le\prod_{l\le y}(1-1/l)\ll 1/\log y.
\]
Letting \(y\) increase gives (2). Keeping \(M\) fixed, choosing \(y\) to make the product as small as a prescribed constant, and using Dirichlet's prime number theorem and the power saving in (11), gives the positive-density assertion. No ground estimate \(\max r_d(p)\le 3\) follows from these steps: the norm budget in (13) still has order \(\varphi(p+1)\).

### Sources

The elliptic functions, the complete-cell regularization and the ideal reindexing are those of Coates–Liang–Sujatha, *The Tate–Shafarevich group for elliptic curves with complex multiplication II*, (11),(12),(18)–(21), https://arxiv.org/pdf/1005.4206. The integral Euler-system bound and twisting are Rubin, *Euler Systems*, II.2.2.10(ii) and VI.6.3.5, https://www.wstein.org/people/rubin/book/hEulerSystems.pdf, with the full-division-tower integral specialization and weight-one finite local kernel verified in R280 using Dee, https://arxiv.org/pdf/math/9901155. The last least-prime argument requires only existence of an absolute Linnik exponent, for instance Xylouris, *On Linnik's constant*, Acta Arith. 150 (2011), 65–91, https://arxiv.org/abs/0906.2749. The average here varies the prime of conductor and selects the specified faithful order-\(p+1\) orbit with its dyadic character.

## Why the original residual dimension occurs in only one orbit factor

The residual tame exponent of psi times theta^u is 1+(p−1)u modulo p²−1. The two original Gaussian residual embeddings have exponents 1 and p. Therefore only u=0 and u=1 represent the original residual representation; of these only u=1 belongs to the faithful order-(p+1) orbit used above. Coefficient Frobenius sends u to 1−u. It does not send the full faithful orbit to copies of the original local Kummer condition. In (13) the extra term r_d(p) is thus available for exactly the one indicated factor. The other factors have their separately proved lower bound u/(p+1), with no imported original Selmer dimension.

This arithmetic distinction explains the remaining size of the norm budget. The common infinite prime supply in (2) does not bound either original Sha corank by zero. It gives no infinite set with r_d(p) at most three, and it gives no assertion about almost all original primary groups. The original targets continue unchanged.
