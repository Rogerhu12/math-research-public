# One residual Frobenius condition for every two-variable Gauss valuation

R57 Supplement 338. Use the notation of R333. Write \(C=e\lim_m (O\otimes\mathrm{Cl}(F_m))\), \(\Lambda=O[[Z_1,Z_2]]\) centered at the actual Tate character, \(k=\mathbf F_{p^2}\), \(J_i=\operatorname{Fitt}_{\Lambda,i}(C)\), and write \(g_f(t)=\min_\nu(v_p(f_\nu)+t|\nu|)\), for positive integers \(t\). Its extension to an ideal is the minimum over the ideal. Thus \(G_i(t)=g_{J_i}(t)\) in R333. Put \(L=L_1\), the sum of all but the largest elementary length of \(C_1\). The module for the residual Frobenius condition is
\[
                 \overline C=C/(p,Z_1,Z_2)C=C_1/pC_1.
\]
There is a union of at most \(L+2\) proper \(k\)-linear hyperplanes of \(\overline C\) such that every \(z\in C\) outside it after reduction satisfies
\[
 x(z)\in O^\times,\qquad
 g_{\operatorname{Fitt}_{\Lambda,0}(C/\Lambda z)}(t)=G_1(t)
                   \quad\text{for every positive integer }t.       \tag{1}
\]
Here \(x\) denotes the primitive strict Mordell–Weil character on the true specialization, with the implicit evaluation at that point on the left. The set of good residual classes has proportion at least \(1-(L+2)/p^2\), hence at least \(1/2-o(1)\) for either original curve as \(p\) grows. An additional Frobenius condition in a fixed auxiliary field is independent of this good set in the precise splitting sense below. An independent pair of primes suffices to read the entire profile with proportion \(1-O(p^{-2})\).

## A coefficient for each active degree

Choose a finite presentation of \(C\) with relation matrix \(B\) on \(b\ge1\) generators. Modulo \((Z_1,Z_2)\), the primitive \(O\)-linear functional \(x\) annihilates \(B(0)\); an integral change of basis puts this functional in the first row. The first row of \(B\) therefore has entries in \((Z_1,Z_2)\). Expansion of every maximal minor in that row gives
\[
                   J_0\subset (Z_1,Z_2)J_1,\qquad
                   g_{J_0}(t)\ge t+g_{J_1}(t).                   \tag{2}
\]
This includes zero ideals. If \(b=1\), we use the empty minor equal to one. For every \(d\) occurring as a minimizing total degree of some coefficient of a size \(b-1\) minor for at least one \(t\ge1\), let \(b_d\) denote the minimum valuation of the degree-\(d\) coefficients of those minors. All such \(d\) belong to \([0,L]\). Indeed \(g_{J_1}(1)\le L\) by evaluation at the trivial wild character. One term attaining \(g_{J_1}(1)\) has degree at most \(L\) and value at most \(tL\) at every \(t\ge1\). A term of degree larger than \(L\) has strictly larger weighted value.

For each active \(d\), fix an integer \(t_d\) for which \(b_d+t_d d=g_{J_1}(t_d)\), a monomial \(Z^\nu\) of degree \(d\), and a minor \(B_{I,J}\) whose coefficient there has valuation \(b_d\). Adjoin a column \(v\in\Lambda^b\), and take the determinant \(P_J(v)\) on the columns \(J\) and the new column. Consider
\[
          \ell_d(v) = p^{-b_d}[Z^\nu]P_J(v)\pmod p .              \tag{3}
\]
It is integral and depends only on \(v(0)\bmod p\). To see this, an entry of \(v\) of positive total degree \(j\) multiplies a complementary minor of total degree \(d-j\). Each such coefficient has valuation at least \(b_d+t_d j\), so it contributes zero in (3). The constant terms use only coefficients of valuation at least \(b_d\). The omitted basis vector for \(I\) gives a unit in (3), so this linear functional is nonzero. If \(v\) is a relation column or any linear combination of relation columns, \(P_J(v)\in J_0\) and (2) gives valuation \(>b_d\) at \(Z^\nu\). Thus \(\ell_d\) descends to a nonzero \(k\)-linear functional of \(\overline C\).

For \(z\) with \(\ell_d(\bar z)\ne0\), the chosen augmented minor has a degree-\(d\) coefficient of valuation exactly \(b_d\). Its valuation realizes \(g_{J_1}(t)\) at every \(t\) for which this degree minimizes. Every maximal minor after adjoining a column belongs to \(J_1\), so equality holds. Avoid all these at most \(L+1\) hyperplanes and also the kernel of the nonzero reduction of \(x\). This proves (1) including the density bound. No generic residue-field extension is used for the class \(z\); the Gauss valuation itself retains the independent variables of R333.

## Size of the exceptional set

Let \(N=p^2-1=[F_1:K]\), so \([F_1:\mathbf Q]=2N\). For the two fixed curves, \(|\mathrm{disc}(F_1)|^{1/(2N)}\le C p\) with a fixed constant \(C\). Indeed the residual Hecke character cuts out this abelian extension over the Gaussian field; each character of its Galois group has old conductor dividing the fixed conductor of the original CM Hecke character, and conductor exponent at the inert \(p\) at most one by tameness. The conductor–discriminant formula and \(\mathrm N(p)=p^2\) give the claim. Minkowski's ideal bound represents every ideal class by an integral ideal of norm at most \((C' p)^N\), with a fixed \(C'\). Therefore with \(\sigma=1+1/\log p\),
\[
     h(F_1)\le (C'p)^{N\sigma}\zeta_{F_1}(\sigma)
              \le (C'p)^{N\sigma}\zeta(\sigma)^{2N},\qquad
     \log_p h(F_1)\le N(1+O(\log\log p/\log p)).
\]
Conjugation of **coefficients** in \(O/\mathbf Z_p\) interchanges the two different idempotents for \(\omega,\omega^p\), acting trivially on the input class group. Each contributes the same \(O\)-length. The total \(O\)-length after scalar extension is \(v_p h(F_1)\). Consequently
\[
           2L\le2\,\operatorname{length}_O C_1
                 \le v_p h(F_1)\le(1+o(1))p^2 .
\]
The exclusion in (1) leaves the asserted proportion. The class-number estimate bounds the number of active tests. It gives no bound independent of \(p\) for a plateau value or a first plateau.

## Genuine split primes and the two original roots

For each \(M\), the group \(\overline C\) is a quotient of the \(p\)-class group of \(F_M\), by the exact norm control in R333. Every \(\overline C\) element is represented by an ordinary ideal class, since the tame \(\mathbf Z_p[D]\)-action maps onto \(O\). Hence class field theory realizes the test by unramified Frobenius over \(F_M\). In fact the extension required for the residual label is pulled up from the maximal elementary unramified \(\omega\)-quotient over \(F_1\). It is disjoint from \(F_M/F_1\) since \(p\) is totally ramified in the latter. Chebotarev, conditional on a prime of \(K\) splitting in \(F_M\), gives the uniform distribution on this one fixed residual quotient up to conjugacy. Reduced conjugation acts by nonzero scalars, so all exclusions above are well defined for prime ideals of \(K\).

Given a finite cutoff \(T_0\), take \(M>T_0 L\), choose any split prime \(\mathfrak q\) in the indicated cell, and let \(w\) be a prime above it. Any lift \(z\in C\) of the \(e\)-part of its class in \(C_M\) satisfies (1). BKS reads \(\operatorname{Fitt}_{O[H_M],0}(C_M/O[H_M][w])\) as the ideal of all genuine rank-two Stark contractions, with the same smoothing as in R331. Upon each of the generic character evaluations in R333 for \(1\le t\le T_0\), its valuation is exactly \(G_1(t)\), since \(G_1(t)\le tL<M\). Thus one actual prime at level \(M\) recovers the entire finite window, and the same first-division residual condition works for every higher window. This does not require that one prime split in infinitely many levels.

For \(d=137,219\) take the common torsion compositum at level \(M\). It has relative degree at most two over either individual field. The two elementary residual unramified extensions remain full on that compositum and have trivial intersection there: old inertia at 137 acts by \(-1\) on the first residual module and \(+1\) on the second. This gives independent uniform distributions, just as for the two original strict Mordell–Weil quotients. For any fixed finite Galois \(L_0/K\), exclude \(p\mid[L_0:K]\); the relative degrees imply that one may in addition prescribe any old Frobenius conjugacy class compatible on the intersection with the torsion compositum. A single \(\mathfrak q\) good throughout both profiles therefore has conditional proportion at least \(1/4-o(1)\).

For the two-prime version, choose two splitting primes independently with the same fixed old restrictions. At a given hyperplane for one curve the probability that both fail is \(p^{-4}\). The union bound over both curves and all active degrees gives \(O(p^{-2})\) for the probability of any joint miss. One may also require both original strict coordinates to be units for both primes at an additional \(O(p^{-2})\) cost. At every depth in the window take the smaller of the two valuations of the actual rank-two Stark ideals. The result is \(G_1(t)\) for both originals. These conclusions certify measurement of the whole Newton profile. They do not give any independently small difference \(\delta_1(t)\) or a plateau for an infinite set of study primes.
