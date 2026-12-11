# R1970 — Two old-mark-preserving isogenies generating both Jacobi directions at every study prime

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-two-old-mark-preserving-isogenies-generating-both-jacobi-directions-at-every-study-prime.md)。以下保留全部证明正文。

# Two old-mark-preserving isogenies generating both Jacobi directions at every study prime

Let \(p>5\), \(K=\mathbf Q(\omega)\), \(E:y^2=x^3+225\), and let \(G\) denote the sum of \(E_1^*(A+Z)\) over the original 648 markings at level 90. Use the character \(\lambda:(\mathcal O_K/\gamma)^\times\to\mathbf F_p\) of [the composite Jacobi angle](../notes/2026-12-11-a-composite-jacobi-angle-on-one-full-cm-division-group-and-its-exact-values-on-lang-maps.md), where \(u=-p\omega\), \(\gamma=\Phi_p(u)\), and \(\zeta_p\) reduces to \(u\) in its defining residue symbol. The conjugate ray character at \(\bar\gamma\) is given by \(s\mapsto\lambda(\bar s)\). Put \(\epsilon=\chi_K(p)\) and
\[
       a=1+\epsilon p\omega,\qquad b=a\bar a=p^2-\epsilon p+1.
\]
The two actual CM isogenies with parameters \(a^6,\bar a^6\) preserve the original full marking. In the coordinates \((\lambda(s),\lambda(\bar s))\) of the same full two-sided ray, their translation vectors, in that order, are
\[
 \begin{array}{c|cc}
 &a^6&\bar a^6\\ \hline
 p\text{ split}&(-3,0)&(0,-3)\\
 p\text{ inert}&(3,12)&(12,3).
 \end{array}                                                       \tag{1}
\]
In particular the two normalized complete distribution differences generate the full augmentation ideal after reduction modulo \(p\). On the anticyclotomic quotient, both give nonzero opposite directions. Except on a set of study primes of relative natural density zero, every finite ray group added at the two isogeny kernels has order prime to the study prime. This last assertion also holds for arbitrary powers of those kernels.

## Exact conductor and angle

The coprime ideals \((\gamma),(\bar\gamma)\) give the two independent quotient maps by the Chinese remainder theorem. If one wants the primitive conductor itself, write \(\gamma\mathcal O_K=\prod_{\mathfrak l}\mathfrak l^{e_{\mathfrak l}}\) and replace it by the squarefree ideal
\[
 \mathfrak f=\prod_{p\nmid e_{\mathfrak l}}\mathfrak l.
\]
Each local symbol is the reduction to its prime field followed by the surjective order-\(p\) power-residue character and the \(e_{\mathfrak l}\)-th power. Thus the map factors through \(\mathfrak f\) with that precise conductor. The ideal \(\mathfrak f\) is nonempty because \(\lambda(u)=1\). The two-direction formulas apply separately at the full \(\gamma\bar\gamma\) and at the primitive \(\mathfrak f\bar{\mathfrak f}\), retaining the original primitive \(E\)-points of whichever modulus is specified. There is no argument here that cancels Euler factors between the two marked theta elements.

The integer \(b\) is odd, is \(1\bmod3\), and is prime to 5 since \(-3\) is a nonsquare modulo 5. The ideals \(a,\bar a\) are coprime since their difference equals \(\epsilon p(\omega-\bar\omega)\) and \(b\) is prime to \(3p\). At any prime dividing \(b\), \(p^6=1\) in the residue field. At every rational prime dividing \(\gamma\bar\gamma\), the multiplicative order of \(-p\) is \(3p\), so these moduli are disjoint. Every rational prime in \(b\) splits in \(K\): outside 2 and 3 the order of \(p\) there is 3 or 6. Since \(a\) is a unit modulo 90, \(a^6\) belongs to the kernel of the order-six old character; hence \(a^6\mathcal A=\mathcal A\). The conjugate parameter has the same property. If individual old points are required to be fixed, \(a^{24}\) and \(\bar a^{24}\) are \(1\bmod90\): the unit exponents modulo \(2,5\) are 3 and 24, while modulo 9 every unit is a sign times \(1+\sqrt{-3}\,k\), whose cube is \(1\bmod 9\) because \(k^3-k\) vanishes modulo \(\sqrt{-3}\). This replacement multiplies the columns of (1) by four.

At inert \(p\), \(a=1+u\) has exponent \(1/2\), by the ratio of the two cyclotomic differences \((\zeta^2-1)/(\zeta-1)\). Also \(\lambda(b)=\lambda(p^3-1)-\lambda(p-1)=5/2\). Thus \(\lambda(\bar a)=2\). At split \(p\), \(a=1-u\) has exponent \(-1/2\) by the uniformizer calculation. Now \(\lambda(p+1)=1\), and
\[
 \lambda(p^3+1)=\lambda(p^6-1)-\lambda(p^3-1)=2-3/2=1/2 .
\]
Consequently \(\lambda(b)=\lambda(p^3+1)-\lambda(p+1)=-1/2\) and \(\lambda(\bar a)=0\). Multiplicativity gives (1), whose determinants are \(9\) and \(-135\), respectively. On the first power \(a\), the paired directions before the factor 6 are \((-1/2,0)\) and \((1/2,2)\) in the two cases. The difference of the coordinates is the primitive character \(s\mapsto\lambda(s)-\lambda(\bar s)\) of the ring class quotient: it kills rational scalars and anti-commutes with conjugation. Its conductor is the product of the rational primes below \(\mathfrak f\). Indeed it is nontrivial separately on the one-sided units of each of the two orientations of every such prime.

## The marked distribution and both finite differences

Use either of the two moduli above, denoted \(\mathfrak m=\bar{\mathfrak m}\), and a generator \(P\in E[\mathfrak m]\). Let \(R=\mathcal O[X,Y]/(X^p-1,Y^p-1)\) in the integral marked coefficient lattice at the study place, with fixed periods understood, and define
\[
 H=\sum_{s\in(\mathcal O_K/\mathfrak m)^\times}
       G(sP) X^{\lambda(s)}Y^{\lambda(\bar s)}.
\]
The CRT with 90 and the unique old unit representative of each ray class keep all 648 marks. For \(A=a^{6i}\bar a^{6j}\), \(i,j\ge0\), let \(H_A\) be the same sum with \(G(sP)\) replaced by \(\sum_{T\in E[A]}G(sP+T)\). The full weight-one Eisenstein distribution gives the exact identity
\[
 A^{-1}H_A=X^{-\lambda(A)}Y^{-\lambda(\bar A)}H.                    \tag{2}
\]
Indeed the two meromorphic principal parts in the distribution scale by \(A\), their antiholomorphic derivatives agree by \(N(A)=A\bar A\), and oddness at the unmarked level fixes the constant. Multiplication by \(A\) permutes the full old marking. Replacing \(s\) by \(As\) gives the two inverse powers in (2). All the \(A\)'s are units at \(p\). The points on the left can alternatively be partitioned by the exact annihilator of \(T\); within each stratum \((sP,T)\mapsto sP+T\) identifies the actual primitive source at the product of the specified coprime ideals. The stratum \(T=0\) is \(H\) itself. Any original smoothing with modulus coprime to those in use commutes with the identity.

Write \(U=X^{-\lambda(a^6)}Y^{-\lambda(\bar a^6)}\), \(V=X^{-\lambda(\bar a^6)}Y^{-\lambda(a^6)}\). Then all mixed differences \((U-1)^i(V-1)^jH\) are the explicit alternating binomial combinations of the normalized terms \(A^{-1}H_A\) in (2), with \(0\le i'\le i,\ 0\le j'\le j\) in \(A=a^{6i'}\bar a^{6j'}\). The invertible matrix (1) makes \(U,V\) group generators. Hence \((U-1,V-1)=(X-1,Y-1)\) even before reduction. Modulo \(p\), the normalized orbits in (2) have coefficient \(A^{-1}\equiv1\), and the \(p^2\) monomials \((U-1)^i(V-1)^j\), \(0\le i,j<p\), form a basis of the group ring. Degree-one differences therefore use precisely the punctured kernels modulo \(p\). At all degrees the identities retain the common original factor \(H\); independent translations provide no independent lower bound on the augmentation degree of that factor.

For the unpowered isogeny \(a\), choose the unique \(v\in\mu_6\) such that \(a/v\) belongs to the old kernel. The kernel of \([a/v]\) is \(E[a]\); the normalized full distribution formula (2) is valid already for \(A=a/v\), and likewise for the conjugate. The unpowered, unnormalized punctured distribution has an extra known constant \(a/v-1\) at augmentation. This distinction matters if the six old translates are kept separately. At inert \(p\), both unpowered kernels lie pointwise in \(E(\mathbf F_{p^{12}})\) at good reduction, since they are killed by \(b\mid p^6-1\) and quadratic Frobenius is \([-p]\). Their coordinates can be used after a common residue extension independent of \(p\)'s size. At split \(p\), the genuine Frobenius at either place is the corresponding \(\pi_p\) or \(\bar\pi_p\). Their vectors in the two-sided quotient are interchanged, with coordinate sum 1. This need not generate two independent Frobenius translations; it is the two isogenies of (1) that supply the independent directions.

## The density-one prime-to-study fibers

For either sign, if a nontrivial proper divisor \(d\) of \(b\) satisfies \(d\equiv1\bmod p\), its complement does too. Write these divisors as \(kp+1,mp+1\), \(k,m\ge1\). Their product is at least \((p+1)^2>p^2+p+1\), a contradiction. Thus, whenever \(b\) is composite, every prime \(\ell\mid b\) satisfies \(p\nmid \ell-1\). As all these primes split, the orders of the local unit groups at arbitrary powers of their two prime ideals are \((\ell-1)\ell^{t-1}\), prime to \(p\). Consequently the extra primitive strata in the preceding trace introduce no additional \(p\)-primary ray direction. At inert study primes they are also nonanomalous for the ordinary local group of \(E/\mathbf F_\ell\): \(p\mid N(1-\pi_\ell)\) in the inert quadratic field would force \(1-\pi_\ell=0\bmod p\mathcal O_K\), hence \(\ell\equiv1\bmod p\).

For a density statement, restrict study primes \(p\) first to either invertible class modulo 3, which fixes the sign. For each fixed prime \(l\equiv1\bmod3\), \(l>3\), the polynomial \(T^2-\epsilon T+1\) cuts out exactly two nonzero classes modulo \(l\). For any finite set of such \(l\), outside finitely many exceptions a prime value of the polynomial must avoid all the indicated classes. The prime number theorem for arithmetic progressions and CRT give an upper relative density \(\prod_l(1-2/(l-1))\). The sum of the reciprocal primes in this progression diverges, so these products tend to zero. This proof works as well inside any fixed admissible study progression by discarding the finitely many primes dividing its modulus. In particular, on a density-one subset of every such progression, one has both independent marked directions (1) and entirely prime-to-study fibers.