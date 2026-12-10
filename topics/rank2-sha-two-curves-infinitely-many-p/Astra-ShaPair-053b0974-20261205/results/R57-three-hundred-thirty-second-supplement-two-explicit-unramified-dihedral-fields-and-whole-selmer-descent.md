# The two explicit unramified dihedral fields and the full usual Selmer groups of the original twists

R57 Supplement 332. Write \(E_t:y^2=x^3-t^2x\), \(K=\mathbf Q(i)\), \(N=\mathbf Q(\sqrt{-3})\), and \(F_d=\mathbf Q(\sqrt{-d})\), for \(d=137,219\). The quadratic twist \(E_1^\chi\) of \(E_1\) by the character cutting out \(\mathbf Q(\sqrt t)\) has the displayed model \(E_t\). The characters for \(t\) and \(-t\) give isomorphic models; their descents from a common splitting field differ by the CM endomorphism \(i\). Keep the two Galois character labels throughout.

Let
\[
\begin{array}{c|c|c|c|c|c}
d & k_d & \delta_d & t_d=\delta_d\bar\delta_d & T_d & c_d^\pm\\\hline
137&K&-11+4i&137&\mathbf Q(\sqrt{137})&-22\pm2\sqrt{137}\\
219&N&5+4\sqrt{-3}&73&\mathbf Q(\sqrt{73})&10\pm2\sqrt{73}.
\end{array}
\]
Define \(M_d=k_d(\sqrt{\delta_d},\sqrt{\bar\delta_d})\). The following identifications hold for every sufficiently large rational prime \(p\), simultaneously for every \(n\ge1\), and for \(p^\infty\). Write \(S_j(p^n)=\operatorname{Sel}_{p^n}(E_j/\mathbf Q)\), with the usual local Kummer conditions at all places. Give each copy of \(S_j(p^n)\) in the right side of (1) the indicated action of \(G_d=\operatorname{Gal}(M_d/\mathbf Q)\).
\[
\begin{split}
 \operatorname{Sel}_{p^n}(E_1/M_{137})
    &\simeq \big(S_{137}(p^n)\otimes\chi_{137}\big)
       \oplus\big(S_{137}(p^n)\otimes\chi_{-137}\big),\\
 \operatorname{Sel}_{p^n}(E_1/M_{219})
    &\simeq S_{219}(p^n)\otimes\chi_{-219}.                       \tag{1}
\end{split}
\]
The same formulas hold for the actual \(p^n\)-torsion, or \(p\)-primary part, of the Tate–Shafarevich groups. The maps on each one-dimensional summand are restriction followed by the actual quadratic-twist isomorphism. Formula (1) holds for arbitrary good ordinary and supersingular primes outside a fixed finite set. It imposes no new bound on the surviving summands.

### The unramified fields and the actual periods

In each \(k_d\), the ideals of \(\delta_d,\bar\delta_d\) are distinct primes of norm \(t_d\). The two squareclasses are independent. The degree four biquadratic extension over \(k_d\) has sign changes on the two square roots. The nontrivial automorphism of \(k_d/\mathbf Q\) lifts to their interchange, giving the dihedral group of order eight. The product of their square roots generates \(T_d\). The product of the quadratic characters of \(k_d\) and \(T_d\) cuts out \(F_d\). A single sign change composed with interchange fixes \(F_d\) and has square the simultaneous sign change. Thus \(M_d/F_d\) is cyclic quartic. At an odd prime above \(t_d\), exactly one of the two quadratic generators has odd valuation and the other is a unit. The resulting absolute ramification index is two. At dyadic places both generators are units congruent to one modulo four in \(\mathcal O_{k_d}\). The monic polynomial of \((1+\sqrt{\delta_d})/2\) has integral coefficients and unit discriminant there, and likewise for its conjugate. Thus \(M_d/k_d\) is unramified at two, including in the Gaussian case. At the other primes ramified in \(k_d\), both generators are units and the extensions are unramified (at 3 in the second case). The only ramification in \(M_d/\mathbf Q\) has index two at the primes ramified in \(F_d/\mathbf Q\). Consequently \(M_d/F_d\) is unramified everywhere. For \(d=137\) it is the unique unramified cyclic quartic extension, since the class group is cyclic of order eight. For \(d=219\) it is the Hilbert class field, since the class group is cyclic of order four.

Write \(H_d\) for the irreducible two-dimensional representation of \(G_d\). It is the induction of either faithful character \(\nu,\nu^{-1}\) of \(\operatorname{Gal}(M_d/F_d)\). For 137 these are exponents 2,6 on the group of order eight, and for 219 they are exponents 1,3 on the group of order four. Use the **weight-two** vector of \(E_1\) in precisely the old quaternionic class sum used in the five-axis calculation R328 (the dyadic tests of R289 and R291). In the respective orders of the powers of the prime class above 3 and the prime class above 5, the ground value vectors are
\[
(1,0,-1,0,1,0,-1,0),\qquad(-3,1,1,1).
\]
Their \(\nu\)-sums are \(4,-4\), respectively, with the same answer for \(\nu^{-1}\). The sums are the complete toric periods up to nonzero common volume factors. The quaternionic Waldspurger formula for these same vectors, now with the unramified finite character inserted in the sum, implies
\[
                         L(E_1\otimes H_d,1)
               = L(E_1/F_d,\nu,1)\ne0.                          \tag{2}
\]
Indeed a nonzero period gives nonzero central value regardless of the scalar of its local test integral. There is no need to divide by a potentially zero product of local factors. The unramified character is trivial on the local compact units and on rational central ideles. This use of the actual ground vector is distinct from comparison of the two divided **principal** high-weight periods on the supersingular study ray.

### Two rank-zero elliptic twists over a real quadratic field

Choose the square roots with \(\sqrt{\delta_d}\sqrt{\bar\delta_d}=\sqrt{t_d}\). Their sum and difference give
\[
                   M_d=T_d(\sqrt{c_d^+},\sqrt{c_d^-}).
\]
For the reverse inclusion their sums recover the two original square roots, and their product \(\delta_d-\bar\delta_d\) generates \(k_d\). The product \(c_d^+ c_d^-\) equals \(-64\) for 137 and \(-192\) for 219. In both cases the two real embeddings give opposite signs on \(c_d^+\). The quadratic character \(\lambda^+\) of \(T_d\) associated to \(c_d^+\) and its conjugate \(\lambda^-\) are distinct, so \(\operatorname{Ind}_{T_d}^{\mathbf Q}\lambda^\pm=H_d\). In particular the *elliptic* twists \(C_d^\pm=(E_1)_{T_d}^{\lambda^\pm}\) satisfy
\[
                         L(C_d^\pm/T_d,1)\ne0.                   \tag{3}
\]
This is induction of the full Galois representation, so the factors at the dyadic and ramified places are included.

Both elliptic curves are modular over \(T_d\). The representation of \((E_1)_{T_d}\) is induced from the base-changed Gaussian Hecke character on \(K T_d\); the two infinity types are different, so the induction is cuspidal. Twisting by the genuine quadratic Hecke character of \(T_d\) keeps cuspidality, parallel weight two and trivial central character. The sign at one real embedding of the twisting character does not affect this statement: the discrete-series Langlands parameter is isomorphic to its determinant-sign twist. Also \(2\) splits in both \(T_d\), since \(137\equiv73\equiv1\bmod8\). At either dyadic place, \(E_1\) has its original supercuspidal representation of \(\mathrm{GL}_2(\mathbf Q_2)\). This follows from its Jacquet–Langlands occurrence on the Hamilton algebra and potential good reduction (so the local parameter has zero monodromy), or directly from its ramified dyadic CM induction. A character twist preserves supercuspidality even if the character is ramified at this place. Thus the finite non-principal hypothesis for the Hilbert Gross–Zagier–Kolyvagin theorem is satisfied on both sides. Theorem 4.3.2 of S.-W. Zhang's *Arithmetic of Shimura curves* (Tian–Zhang), Sci. China Math. 53 (2010), p. 588, gives both the Mordell–Weil rank and **finiteness of the whole Tate–Shafarevich group** in analytic rank at most one under this hypothesis. Item (3) is the finiteness assertion. The Hilbert eigenform has rational Hecke eigenvalues from the elliptic curve; its associated abelian variety is isogenous over \(T_d\) to \(C_d^\pm\). Finiteness also passes through such an isogeny. Equivalently apply the elliptic-curve formulation of Darmon–Rotger–Zhao, *The Birch and Swinnerton-Dyer conjecture for Q-curves and Oda's period relations*, Theorem 1.2 and §2.1. The theorem just applied permits CM; the separate non-CM rank-zero result in Zhang's Theorem 4.3.3 is unnecessary. Hence \(C_d^\pm(T_d)\) and \(\operatorname{Sha}(C_d^\pm/T_d)\) are both finite. In particular their usual Selmer groups vanish at every \(p^n\) outside one fixed finite set.

There is another direct check for 137 alone. The same induction works over \(K\), with quadratic labels \(\delta_{137},\bar\delta_{137}\). Here \(E_1^{\delta_{137}}\) and its conjugate have all their CM over \(K\) and (2) is their nonzero central value. Rubin's fixed imaginary-quadratic rank-zero CM theorem applies directly. The real-quadratic argument above treats 219 without any assertion of abelianness over the Gaussian CM field. Sources for the theorem with the finite non-principal hypothesis are [Zhang, §4.3, p. 588](https://archive.ymsc.tsinghua.edu.cn/pacm_download/355/9141-crmnote.pdf#page=16) and [Darmon–Rotger–Zhao, pp. 1–5](https://www.math.mcgill.ca/~darmon/pub/Articles/Research/50.Rotger-Zhao/DRZ-bis.pdf#page=2).

### Descent with the usual local conditions at every finite depth

For \(p\) odd the character idempotents for any of the biquadratic subgroups and the four one-dimensional rational characters of \(G_d\) have \(p\)-integral denominators. Restriction and corestriction over each intermediate extension of degree dividing eight compose to a power of two, invertible on all \(p\)-groups. The same assertion holds on the local extensions (taking the sum over primes above a place when appropriate), and on the local Kummer images since restriction and norm act on actual points. Consequently for the subgroup \(\operatorname{Gal}(M_d/T_d)\) and \(\lambda^\pm\), the corresponding two \(\lambda^\pm\)-parts of the usual Selmer group over \(M_d\) identify with the usual Selmer groups of \(C_d^\pm/T_d\). By (3) these two parts vanish for all \(n\) outside fixed primes. Their sum is exactly the faithful dihedral isotypic component: the central half-turn \(z\) acts by \(-1\) on both and by \(+1\) on the restrictions of the four rational linear characters; equivalently these are the only two characters of the biquadratic subgroup nontrivial on \(z\). Hence the full group over \(M_d\) is supported on the four rational quadratic characters. The decomposition is integral without any semisimplification of its finite \(p^n\)-torsion.

On the \(\chi\)-line of \(G_d\), restriction and the twist isomorphism now identify the group with \(\operatorname{Sel}_{p^n}(E_1^\chi/\mathbf Q)\). For 137 the four characters are \(1,\chi_{-4},\chi_{137},\chi_{-548}\), the last also denoted \(\chi_{-137}\) by its quadratic squareclass. The first two give the rank-zero curve \(E_1\), the last two give \(E_{137}\). For 219 they are \(1,\chi_{-3},\chi_{73},\chi_{-219}\). The first three give \(E_1,E_3,E_{73}\), with nonzero \(L\)-values from the fixed donor calculations (for \(E_3,E_{73}\) also the nonzero ground genus period). Thus these fixed rational curves have finite Mordell–Weil and Tate–Shafarevich groups. This proves (1). Applying precisely the same restriction and twisting on actual global points tensored with \(\mathbf Z/p^n\), and quotienting their Kummer images, proves the assertion for \(\Sha[p^n]\). Alternatively apply descent to the local kernels in \(H^1(-,E_1)\). All identifications commute with the coefficient transition maps, giving the claimed statement at \(p^\infty\).

In particular at 219 the entire study-prime Selmer group of \(E_1/M_{219}\) is fixed by the unramified quartic rotation subgroup and acts through its sign quotient over \(\mathbf Q\). At 137 both copies over \(\mathbf Q\) restrict to the same character for \(\operatorname{Gal}(M_{137}/K)\); their sum identifies with the twist Selmer group over \(K\). Large study primes do not divide eight, and neither finite dihedral rotation nor character orthogonality mixes these surviving summands with the faithful rank-zero one.
