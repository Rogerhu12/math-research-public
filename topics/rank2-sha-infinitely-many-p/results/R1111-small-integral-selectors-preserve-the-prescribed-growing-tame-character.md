# Prescribed growing tame subgroups of the original ray-unit Kummer image

Take \(V=V_C(P)\) from the small-height theorem on the original E137 scalar-line norms, and choose one of its admissible Linnik primes \(\ell\) for each sufficiently large inert \(p\). The proof uses three established arithmetic properties of this very unit. It lies in \(I^{\rm ab}\), its conjugates have height at most \(C\log p\), and its logarithm has a nonzero characteristic-zero Fourier component on \(\widetilde\omega\eta\), where \(\widetilde\omega\) is the Teichmüller lift of the actual residual CM character of \(\Delta=\mathbf F_{p^2}^{\times}\) and \(\eta\) has order \(p\) on the projective \(\ell\)-ray. The last property retains the full-conductor Kronecker-limit formula of R1093. The same proof works for the single scalar-line norm once its height bound is known. Write \(k=\mathbf F_{p^2}\) and \([V]\) for the class in \(M=(I^{\rm ab})^\times/(I^{\rm ab})^{\times p}\). Group-ring operations are taken on the finite abelian field of definition. Its Galois group acts on the Kummer span of these values, independently of its chosen lifts.

Let \(m\mid p^2-1\), \(H_m\subset\Delta\) its subgroup of order \(m\), \(D=\varphi(m)\), and \(f=\operatorname{ord}_m(p)\in\{1,2\}\) (put \(f=1\) at \(m=1\)). Let \(\omega_m\) be the restriction of the actual CM character to \(H_m\). Take \(\tau\) generating the order-\(p\) subgroup of the actual projective ray; \(\eta(\tau)\) is a primitive \(p\)-th root since \(p\parallel\ell+1\). Then
\[
 e_{\omega_m}(\tau-1)^j[V]\ne0\quad\hbox{in }M\otimes_{\mathbf F_p}k
\]
for every \(0\le j<d_m\). The following bound holds with a fixed constant \(C_1\) independent of \(m,p,\ell\):
\[
 J=\min\left(\left\lfloor\frac{p-1}{2}\right\rfloor,
             \left\lfloor\frac{p^{f/D}}{C_1D^2\,2^{\nu(m)}\log p}\right\rfloor\right),
 \qquad d_m\ \ge\ \frac{\log\binom{p-1}{J}}{\log p},
\]
where \(\nu(m)\) is the number of distinct prime factors of \(m\). In particular for fixed \(m\) in every allowed congruence class of \(p\), \(d_m\gg_m p^{f/D}/\log p\) when \(f<D\), and \(d_m\gg_m p\log\log p/(\log p)^2\) when \(f=D\).

This applies simultaneously, on the same original \(V\) and \(\ell\), to every divisor \(m\le\log p/(8\log\log p)\) of \(p^2-1\). Indeed \(p^{f/D}\ge(\log p)^8\), while \(D^2\,2^{\nu(m)}\log p\le m^3\log p\le(\log p)^4\). For large \(p\) the minimum defining \(J\) is at least a constant times \((\log p)^4\). By monotonicity below \((p-1)/2\), using the subset size \(\lfloor c(\log p)^4\rfloor\) in the same estimate gives \(d_m\gg(\log p)^4\) uniformly on this range.

## An integral group-ring selector for the designated residual prime

Choose a generator \(g\) of \(H_m\), and put \(\zeta_m=\widetilde\omega(g)\) in the same complex identification as the Fourier coefficient. Write \(A=\mathbf Z[\zeta_m]\). The map \(\zeta_m\mapsto\omega(g)\) specifies a prime \(\mathfrak p\mid p\) of residue degree \(f\). Since \(p\nmid m\), \(pA\) is squarefree and
\[
 J'=\prod_{\substack{\mathfrak q\mid p\\\mathfrak q\ne\mathfrak p}}\mathfrak q
\]
has index \(p^{D-f}\) in \(A\). In the usual power basis take all integer coefficient vectors from 0 through \(\lfloor p^{1-f/D}\rfloor\). The box has more than \(p^{D-f}\) points, so two have the same class modulo \(J'\). Their difference gives a nonzero \(x=X(\zeta_m)\in J'\) with \(\deg X<D\) and all coefficient magnitudes at most \(p^{1-f/D}<p\). Thus \(x\notin pA\), and \(x\) is a unit modulo the designated \(\mathfrak p\). This includes \(J'=A\) when \(D=f\).

To kill all nonprimitive characters put
\[
 C_m(g)=\sum_{a=0}^{m-1}c_m(a)g^a,\qquad
 c_m(a)=\sum_{u\in(\mathbf Z/m)^\times}\zeta_m^{au}.
\]
These are rational integers. On any characteristic-zero character of \(H_m\), the polynomial evaluates to \(m\) if the character is primitive and 0 otherwise. This remains true modulo \(p\). Moreover \(\sum |c_m(a)|=D\,2^{\nu(m)}\): for \(d=m/\gcd(m,a)\) the coefficient is \(\mu(d)D/\varphi(d)\) with multiplicity \(\varphi(d)\). Set \(Y=X(g)C_m(g)\) and \(U=YV\) in additive notation for the multiplicative group. The sum of absolute coefficients of \(Y\) is at most \(D^2 2^{\nu(m)}p^{1-f/D}\). In particular
\[
 h(U)\le CD^2 2^{\nu(m)}p^{1-f/D}\log p.
\]
If the Fourier coefficient is defined using \(\rho(u)^{-1}\) and \(u\) acts on \(V\) by \(uV\), reindexing the sum shows that an operator \(Y\) multiplies the coefficient on \(\rho\) by \(Y(\rho(g))\). Hence on \(\widetilde\omega\eta\) the multiplier is \(mx\ne0\). The \(p-1\) conjugates \(U,\tau U,\ldots,\tau^{p-2}U\) are multiplicatively independent modulo roots of unity: a putative dependence gives a rational polynomial of degree \(<p-1\) vanishing at \(\eta(\tau)\).

The Amoroso–Zannier lower bound \(c_I>0\) for the height of nontorsion elements of \(I^{\rm ab}\) now applies. Two different products of \(J\)-element subsets of the stated \(p-1\) conjugates have nontorsion quotient, of height at most \(2J h(U)<p c_I\) when \(C_1\) is sufficiently large. They remain different modulo \(p\)-th powers in \(I^{\rm ab}\). Thus \(p^{d_m}\ge\binom{p-1}{J}\) for the dimension \(d_m\) over \(\mathbf F_p\) of the \(\tau\)-cyclic module generated by \([U]\). The ring \(\mathbf F_p[\tau]\) is \(\mathbf F_p[T]/T^p\) with \(T=\tau-1\), so its cyclic module has \(T^j[U]\ne0\) for every \(j<d_m\). By construction \(Y\bmod p\) is supported only on the Frobenius orbit of the specified primitive character. At \(f=2\) the two projections of \(T^j[U]\) in this orbit are conjugate under coefficient Frobenius, so both are nonzero. Since \(Y\) acts by a nonzero scalar on the \(\omega_m\) component, this proves the exact assertion for \(e_{\omega_m}T^j[V]\) itself. The fixed-\(m\) asymptotics follow from \(\binom{p-1}{J}\ge((p-1)/J)^J\).

The argument isolates the designated residue character even if the primitive characters of \(H_m\) occupy many residue Frobenius orbits. Different full \(\Delta\)-characters can have the same restriction to \(H_m\); the assertions at different divisors do not require the same full character to supply those restrictions. At \(m=p^2-1\) the estimate gives no positive \(J\). The projector on the prime-to-\(p\) part of the full \(\ell\)-ray, and the original terminal derivative on the full arithmetic \(\Delta\)-character, remain undetermined.

## Arithmetic inputs and the precise remaining restriction

The actual unit, its constant-normalized height and nonzero full-conductor complex Fourier component are proved in [R1110](R1110-small-height-proves-horizontal-primitivity-of-the-original-scalar-line-units.md). The only height lower bound used is Amoroso–Zannier, [*A relative Dobrowolski lower bound over abelian extensions*](https://www.numdam.org/item/ASNSP_2000_4_29_3_711_0/), Theorem 1.1, with base field I. The integer selector, Ramanujan-sum norm, packing count and comparison of the specified Frobenius orbit are proved above. No unproved distribution of study primes or reduction of the original full CM character is used.
