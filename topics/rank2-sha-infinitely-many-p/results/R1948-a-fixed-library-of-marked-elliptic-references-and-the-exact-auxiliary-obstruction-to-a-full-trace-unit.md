# R1948 — A fixed library of marked elliptic references and the exact auxiliary obstruction to a full trace unit

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-a-fixed-library-of-marked-elliptic-references-and-the-exact-auxiliary-obstruction-to-a-full-trace-unit.md)。以下保留全部证明正文。

# A fixed library of marked elliptic references and the exact auxiliary obstruction to a full trace unit

Let \(E:y^2=x^3+225\), \(K=\mathbf Q(\omega)\), \(S=x^3\), and let \(G\) be the full original conductor-90 function, with its complete 648-mark character and the six rotations. For an oriented split auxiliary prime \(\pi\) of rational norm \(\ell\) write \(D=(\mathcal O_K/\pi)^\times/\mu_6\). We work at a good study prime \(p>5\) with \(p\mid\ell-1\), at a chosen place of \(K\) over \(p\). All fixed old denominator and ramification primes may be excluded. We retain the entire pushforward to the \(p\)-part of \(D\).

For a prime-to-\(p\) torsion point \(A\ne O\), write \(Z(A)\) for its reduced zeta value in the fixed Néron frame. It is algebraic and integral at good primes prime to its order, from the expansion at a simple torsion zero of \(\sigma(nz)/\sigma(z)^{n^2}\). Form the actual reference
\[
              b_A(P)=\frac16\sum_{\epsilon\in\mu_6}Z(A+\epsilon P).
\]
The addition formula cancels the antiholomorphic dependence. More explicitly,
\[
 b_A(P)= Z(A)-\frac{x(A)^2y(A)}{S(P)-S(A)}.
\]
The formula includes the case of a vanishing numerator. Its value at \(O\) is \(Z(A)\). If \(A\) has order prime to \(\ell\), the six-unit distribution on the nonzero \(\pi\)-kernel gives its total mass
\[
          \mu_\pi(b_A)=\frac{\pi Z(\pi A)-Z(A)}6 .
\]
Since \(\ell\equiv1\bmod p\), its reduction is \(J_\pi(A)/6\), for the division logarithm \(J_\pi(P)=\pi Z(\pi P)-\ell Z(P)\). Thus vanishing of this particular augmentation can be checked directly in the original elliptic functions.

## Rigidity from all chords at a small fixed level

Let \(n\in\{5,6,9\}\), or more generally \(n\ge5\) coprime to \(p\ell\). The simultaneous vanishing of \(\mu_\pi(b_A)\bmod p\) for all nonzero \(A\in E[n]\) is equivalent to the existence of a unit \(\epsilon\in\mu_6\) such that
\[
                   \pi\equiv\epsilon\bmod n\mathcal O_K,\qquad
                   \pi\equiv\epsilon\bmod\mathfrak p .
\]
The converse follows immediately from \(Z(\epsilon A)=\epsilon^{-1}Z(A)\). For the forward implication write \(v=(\pi\bmod\mathfrak p)^{-1}\), and let \(T=[\pi]\) act on the reduced \(E[n]\). The hypothesis gives \(\overline{Z(TA)}=v\overline{Z(A)}\) for every nonzero \(A\). For \(x(A)\ne x(B)\) the points \(A+B, TA+TB\) are nonzero. The reduced zeta addition formula implies
\[
       \frac{y(TA)-y(TB)}{x(TA)-x(TB)}
                     =v\,\frac{y(A)-y(B)}{x(A)-x(B)} .
\]
Vertical pairs are preserved because \(T\) commutes with negation. Hence the map
\(A\mapsto(x(TA),v^{-1}y(TA))\) preserves the direction of every chord of \(E[n]\setminus\{O\}\). This finite set contains a noncollinear triple: no line meets a smooth cubic in more than three distinct points. For such a triple the proportionality factors on the three difference vectors must be the same, by independence of two sides. Comparing any further point with two of the three anchors gives the same factor. Thus \(x(TA)=h x(A)+b\), \(y(TA)=v h y(A)+c\) with \(h\ne0\). Negation forces \(c=0\). Inserting these relations in the equation of the curve and comparing at more than three distinct \(x\)-coordinates gives \(b=0\), \(h=v^2\), and \(v^6=1\). These scalings are exactly \([v^{-1}]\) on the curve in the chosen complex-multiplication marking. The six roots of unity reduce injectively and give all six roots in the algebraic closure of the residue field. Write \(\epsilon\) for the unique lift of \(v^{-1}\). Faithfulness of \(\mathcal O_K/n\) on \(E[n]\) and injective good reduction at \(p\nmid n\) prove the first congruence; the second holds by definition.

Apply the lemma at all three levels \(5,6,9\). The unit lift at the study place is unique and \(\operatorname{lcm}(5,6,9)=90\). Consequently the three fixed lists fail simultaneously precisely when \(\pi\) is the same global unit modulo \(90\mathcal O_K\) and modulo \(\mathfrak p\). In particular failure implies \(\psi_{225}((\pi))\equiv1\bmod\mathfrak p\), since the conductor-90 arithmetic CM character divides a generator with unit residue modulo 90 by that unit. Every pole of every reference considered here has order a proper divisor of 90.

## A finite list over the fixed field

Let \(F=K(E[90])\). All these raw references belong to \(F(S)\). After excluding a fixed finite set of primes one can choose elements \(e_1,\ldots,e_s\) furnishing a basis of its integral algebra over \(\mathcal O_K\) and a perfect trace pairing there. Equivalently use any fixed \(K\)-basis of algebraic integers and invert its trace determinant. If one \(b_A\) has nonzero mass in a fixed residue embedding, then some
\(V_{A,i}=\operatorname{Tr}_{F/K}(e_i b_A)\in K(S)\) has mass a unit. In fact \(6\mu_\pi(b_A)\) is integral throughout the finite étale algebra at \(\mathfrak p\) and is nonzero in its reduction; perfection of the trace pairing gives the claim even when a residue degree is divisible by \(p\).

Take the fixed \(K\)-rational reference \(V_*\) with \(V_*(O)=1\) and nonzero Bianchi cusp period \(L_*\) from [the complete subgroup trace](../notes/2026-12-11-a-power-saving-for-complete-small-subgroup-traces-and-large-minors-after-the-primary-projection.md). Add \(kV_*\) to \(V_{A,i}\) for \(k=0,1,2,3\). At most one choice kills the value at the origin modulo \(\mathfrak p\), at most one kills the mass modulo \(\mathfrak p\), and at most one kills the cusp period in characteristic zero. The second assertion uses the already nonzero mass of \(V_{A,i}\) if the slope vanishes. Thus one candidate has all three desired properties. Divide by its value at the origin. Candidates with identically zero normalization or period may be removed once and for all. All functions so obtained belong to a single finite library over \(K\). Their polar marks are disjoint from the primitive old order-90 set. Their additional fixed pole orders from \(V_*\) are prime to 90; all are kept in the actual correlation.

For a generator \(P\) on the auxiliary axis, put \(\Theta_{G,P}=\sum_{a\in D}G([a]P)[a]\) and define \(\Theta_{V,P}\) likewise. The true convolution
\[
 C_\pi(a)=\frac16\sum_{Q\in E[\pi]} V(Q)G([a]Q),\qquad
                 \sum_a C_\pi(a)[a]=\Theta_{G,P}\,\iota\Theta_{V,P}
\]
holds with \(\iota[a]=[a^{-1}]\); the origin contributes zero. For a candidate with unit mass, every pushforward of the second factor to a \(p\)-group ring is a unit. This follows by reduction to the residue field, where the augmentation ideal is nilpotent. Thus all augmentation ideal memberships and primitive character valuations of the original function are recovered with zero local precision loss, including the full complementary-subgroup trace. The fixed denominators and the constants in the Bianchi correlation estimates can be taken simultaneously for this finite list.

For every inert \(p\equiv-1\bmod90\), the explicitly nonanomalous split auxiliary factor of [the Artin–Schreier division construction](../notes/2026-12-11-the-actual-artin-schreier-coordinate-on-the-full-prime-to-p-quotient-of-an-auxiliary-division-orbit.md) qualifies for this fixed library. If its \(p\)-Sylow has order greater than \(p\), the order-\(p\) quotient still has a simple exact trace description. Write \(\lambda:D\to\mathbf F_p\) for its quotient logarithm and take all of \(\ker\lambda\). Let \(c=\lambda(-p)\) and choose \(z\in L=\mathbf F_{p^{2p}}\) with \(z^{p^2}-z=c\). For the primitive division points interpolate \(Y(s_a)=z+\lambda(a)\). The fixed field \(k=\mathbf F_{p^2}\) contains the coefficients of \(Y\), and the full invariant algebra is \(k[Y]=k[U]/(U^p-U-u)\) with \(u=z^p-z\) and \(\operatorname{Tr}_{k/\mathbf F_p}u=c\). If \(c=0\), take \(z=0\); this algebra is then \(k^p\), and each quotient coefficient contains the complete field traces from all Frobenius orbits in its fiber. In both cases the absolute traces \(T_i=\operatorname{Tr}(Y^iG)\) give \(2M_2=T_2-(2z+1)T_1+(z^2+z)T_0\). The formula remains valid in the split algebra, with no replacement by a single Frobenius orbit.

Finally, even in the simultaneous fixed-level failure case an individual true reference can be recovered at a small extra level. If the common unit is \(\epsilon\), take a rational prime \(s\nmid 90p\ell\) with \(\pi\not\equiv\epsilon\bmod s\mathcal O_K\). One can choose \(s\ll\log(2\ell)\): otherwise the product of all eligible rational primes up to a sufficiently large multiple of \(\log(2\ell)\) divides \(\pi-\epsilon\), whose modulus is at most \(1+\sqrt{\ell}\). Chebyshev's bound for the prime product yields a contradiction; deleting \(p,\ell\) costs at most two logarithms of the cutoff if they occur in that product. The chord lemma at level \(s\) supplies a nonzero mass. The same trace-pairing descent works locally since the prime-to-\(p\) division field is unramified at \(p\). Here the field and trace element may vary, so the uniform global constants asserted above pertain to the fixed library. The comparison of the physical column with a global Euler-system bound is an additional input; an augmentation unit in a reference cannot alone give a bound on the order of the original central zero.

## Two disjoint split families at every required precision

Fix \(p\equiv-1\bmod90\). For each \(j\ge1\) and \(\epsilon\in\{\omega,-\omega\}\), put \(d=\operatorname{ord}(\epsilon)\), \(x=-p\), \(y=x^{p^{j-1}}\), and
\[
   \alpha_{j,\epsilon}=(y^p-\epsilon)/(y-\epsilon^{-1})\in\mathcal O_K .
\]
This is a polynomial in \(y\), as \((\epsilon^{-1})^p=\epsilon\). Its absolute norm is \(\Phi_{d p^j}(x)\), with \(d=3\) or \(6\). The primes \(2,3,p\) do not divide this norm: at \(p\) the constant term is 1; at \(2\) and \(3\) use \(x\equiv1\) and \(\Phi_{dp^j}(1)=1\). Every rational prime \(\ell\) dividing the norm therefore has \(\operatorname{ord}_\ell(-p)=dp^j\), so it splits in \(K\) and has \(v_p(\ell-1)\ge j\). The two conjugate factors \(\alpha_{j,\epsilon},\bar\alpha_{j,\epsilon}\) are coprime, since a common prime would divide \(\epsilon-\epsilon^{-1}\), supported at 3. On an oriented prime factor \(\mathfrak l\mid\alpha_{j,\epsilon}\) the Frobenius \(-p\) has exact order \(p^j\) in \(D=(\mathcal O_K/\mathfrak l)^\times/\mu_6\). Distinct pairs \((j,d)\) give disjoint rational prime supports.

At the full old modulus, \(y\equiv1\bmod90\) and the value of the geometric sum at \(1\) is \((1-\epsilon)/(1-\epsilon^{-1})=-\epsilon\). At \(p\) the same polynomial has constant term \(\epsilon^2\). Thus \(\psi_{225}((\alpha_{j,\epsilon}))\equiv-\epsilon\bmod p\). Since \(-\epsilon\ne1\) for both choices, some actual oriented prime factor \(\mathfrak l\) in each of these pairwise disjoint families has \(\psi_{225}(\mathfrak l)\not\equiv1\bmod p\). For this \(\ell\),
\[
          \#E(\mathbf F_\ell)=(1-\psi_{225}(\mathfrak l))
                               (1-\overline{\psi_{225}(\mathfrak l)})
                         \not\equiv0\bmod p .
\]
Indeed \(\ell\equiv1\bmod p\), so the two reduced eigenvalues are reciprocal. Thus every family at every depth contains an admissible genuine split conductor with a unit reference from the fixed library.

Here is the unramified integral formula at such a conductor. Write \(w=v_p(\ell-1)\), \(k=\mathbf F_{p^2}\), \(L_j=\mathbf F_{p^{2p^j}}\), and \(R=W_w(k), R_j=W_w(L_j)\) for the unramified integer rings modulo \(p^w\). Let \(\sigma\) generate \(\operatorname{Gal}(L_j/k)\) by \(p^2\)-power Frobenius. For a surjective quotient logarithm \(\lambda:D\to\mathbf Z/p^w\) put \(c_0=\lambda(-p)\), an element of order \(p^j\). The equality \(p^jc_0=0\) implies the existence of \(z\in R_j\) with \(\sigma z-z=c_0\): lift a finite-field normal basis to an integral normal basis of the unramified extension and reduce; in the regular cyclic module the kernel of the trace is the image of \(\sigma-1\).

Use the actual unramified lifts \(\widetilde s_a=S([a]P)\) on \(E\), and write \(\widetilde D(X)=\prod_a(X-\widetilde s_a)\). Arithmetic Frobenius permutes these lifts by \(-p\) by good reduction on prime-to-\(p\) torsion; the six-unit quotient removes the remaining rotation after \(p^j\) steps. Thus the lifts belong to \(R_j\), with all pairwise differences units. Interpolation gives \(\widetilde Y(\widetilde s_a)=z+\lambda(a)\) as an element of \(\widetilde A=R[X]/\widetilde D\), by Galois descent. In particular, for \(0\le i\le3\), the true augmented moments modulo \(p^w\) are exactly
\[
 \sum_{a\in D}{\lambda(a)\choose i}G(\widetilde s_a)
       =\sum_{r=0}^i{-z\choose i-r}
          \operatorname{Tr}_{\widetilde A/R}
                    \left({\widetilde Y\choose r}G(X)\right).
\]
The equality is Vandermonde's identity and all the factorials are units. The trace on the right includes every member of the kernel of \(\lambda\). For every old partial fraction \(r_B/(X-a_B)\), its contribution to the \(r\)-th trace is
\[
   -r_B\,\frac{\left({\widetilde Y\choose r}\widetilde D'
                   \bmod\widetilde D\right)(a_B)}{\widetilde D(a_B)} .
\]
This identity follows by the same simple-pole partial fractions over the unramified ring, with all denominators at old marks units. It uses the genuine division-point lifts, even for the higher residue digits. A single \(\widetilde Y\) need not generate the entire complementary invariant algebra integrally. Its first \(p\)-adic digit sees only the quotient modulo \(p\). The full geometric labels are separated by its \(w\) residue Witt coordinates, because their joint values are the distinct translates \(z+\lambda(a)\) in \(W_w(L_j)\).

By [the full first-division equivalence](../notes/2026-12-11-an-equivalence-on-the-entire-first-division-scheme-and-sifting-every-other-study-factor.md), infinite usual \(p\)-primary group forces the primitive single-axis coefficients through total degree three to vanish modulo \(p^w\) at every admissible split conductor. Here the opposite auxiliary Euler value is a unit by the computed admissibility. The unit lower triangular transformation above therefore forces **all four displayed old-pole traces to vanish modulo \(p^w\)** in each of the two disjoint families, with \(w\ge j\) unbounded for the same study prime. A fixed loss depending only on the study prime can be exceeded in this conclusion. The auxiliary division polynomial and quotient logarithm still vary with \(j\), so this assertion concerns the entire sequence of exact traces, without a limiting identification of distinct traces.
