# One extra degree-p local layer and a single quadratic Robert-unit product for the actual primary

R57 Supplement 363. We give a finite local reading of the leading coefficient in R362. It is not a specialization of the pure-weight direction of R313. The group-ring calculation works in the presence of wild ramification, without dividing by the wild group order.

Use the fixed marked systems, Néron bases and smoothers of R306, with \((d,b)=(137,1)\) or \((219,3)\). Fix any sufficiently large inert study prime \(p\). All fields in the construction are **local** over \(P=K_p\), \(O=\mathcal O_P\). Let
\[
 F_n=P(E_1[p^n]),\qquad D_n/P\ \text{the anticyclotomic layer of degree }p^n,
 \qquad L_n=F_nD_n .
\]
Use the tower inside the division tower \(F_\infty\). There is a single prime at each stage and these extensions are totally ramified. In fact the local CM character \(\psi\) identifies the division Galois group with \(O^\times\) by Lubin–Tate. The local quadratic twists are trivial over \(P\) since every rational \(p\)-adic unit is a square in the unramified quadratic extension. Thus all four curves can use the same tower, with compatible bases as in R306. Write \(\Delta=\mu_{p^2-1}\), split the principal units by the two eigenspaces of conjugation, and fix a generator \(\gamma\) of the minus quotient \(\Gamma\) along the anticyclotomic line. Then \(L_n\subset F_{n+1}\) has Galois group
\[
 G_n=\Delta\times P_n,\quad
 P_n\simeq (\mathbf Z/p^{n-1})\times(\mathbf Z/p^n),\qquad [L_n:F_n]=p.
\]
This follows by taking the logarithm of the principal units. Write \(a(g)\in\mathbf Z/p^n\) for the exponent of \(\gamma\) in the projection of \(g\in G_n\).

For \(s=d,b\) take the principal part of the complete R306 Robert value at the chosen primitive \(p^{n+1}\)-division point and norm it from \(F_{n+1}\) to \(L_n\); call this unit \(u_{s,n}\). Write principal units \(U(L)\) additively in modules. Put \(O_n=O/p^n\), and in \(O_n\otimes_{\mathbf Z_p}U(L_n)\) form the two finite sums
\[
 \begin{split}
  Q_{d,n}&=\sum_{g\in G_n}
       \psi(g)^{-1}\binom{-a(g)}2\,g u_{d,n},\\
  R_{b,n}&=\sum_{g\in G_n}\psi(g)^{-1}g u_{b,n}.
 \end{split}                                                        \tag{1}
\]
The coefficient \(\psi(g)\bmod p^n\) is well-defined by \(F_n\subset L_n\); the binomial polynomial has denominator two. In multiplicative notation these are actual products, using the two \(\mathbf Z_p\) coordinates of \(O\) separately. There is a unique \(q_{d,n}\in O_n\) with
\[
                        Q_{d,n}=q_{d,n}R_{b,n}.                        \tag{2}
\]
These scalars are compatible. For their limit \(q_d\), in the common positive-line basis of R306,
\[
 q_d=\frac{f_d(c_d^2-c_d)}{f_b(c_b^2-c_b)}
                   \frac{[T^2]\mathscr L_d}{\mathscr L_b(0)},\qquad
 v_p(q_d)=2\nu_d+
        \operatorname{length}_{\mathbf Z_p}\mathrm{Sha}(E_d/\mathbf Q)[p^\infty],
                                                                         \tag{3}
\]
where \(\nu_d\) is the finite height valuation of R360. Use \(+\infty\) for an infinite length or the valuation of zero. We use the arithmetic reciprocity and twisted-unit convention (5) of R306.

## Freeness before the twisted evaluation

Let \(e=e_\omega\) be the tame idempotent \(g e=\omega(g)e\) for \(g\in\Delta\), \(\omega\) the tame part of \(\psi\). For any finite level \(L\) containing \(F_1\) with wild group \(J=\operatorname{Gal}(L/F_1)\), put
\[
                        M_L=e(O\otimes_{\mathbf Z_p}U(L)).
\]
For two such levels \(L\supset L'\), norm gives exactly
\[
                   (M_L)_{\operatorname{Gal}(L/L')}=M_{L'}.            \tag{4}
\]
Here are details relevant to the possible integral error. Use first the pro-\(p\) completion of the multiplicative group. Its continuous characters to \(\mathbf Q_p/\mathbf Z_p\) are the degree-one classes for the trivial discrete coefficient by local reciprocity. Inflation–restriction for \(L/L'\) has outer terms in degrees one and two on the finite Galois group with trivial coefficients. Their tame action is trivial because the tower is abelian. Project onto the nontrivial dual tame component after scalar extension; both errors are killed. Dualizing gives (4) for completed multiplicative groups since restriction is dual to norm. The valuation group has trivial tame action and the prime-to-\(p\) roots are absent in the completion, so the same conclusion holds for principal units.

The \(p\)-power roots of unity have tame character given by the cyclotomic character, namely \(\omega^{p+1}\), not \(\omega\). Thus \(M_L\) is \(O\)-torsion free. Its rational representation is given by the local logarithm and the normal basis theorem. The rational representation of the full group on \(L\) over \(\mathbf Q_p\) is two copies of the regular representation since \([P:\mathbf Q_p]=2\). Hence the \(O\)-rank is \(2|J|\). By (4) two lifts of an \(O\)-basis at \(F_1\) generate \(M_L\) over the local group ring \(O[J]\), by Nakayama. Equality of ranks now proves freeness of rank two over this ring. Compatible lifts can be taken through the full division tower by surjectivity of norms, and form a basis at every intermediate level by (4). Consequently the norm limit \(M\) is free of rank two over the two-variable wild group ring, with exact base change to every \(M_L\) above.

## A group-ring injection without an averaging denominator

Set \(A=O_n[T]/T^3\), and consider
\[
                  \Theta(g)=\psi(g)(1+T)^{a(g)}\in A^\times .
\]
The binomial expansion through degree two makes this a character of \(G_n\). Evaluation of \(M\) at \(\Theta\) is thus obtained from \(M_{L_n}\). Equivalently, first twist by the inverse Tate basis and pass to the anticyclotomic quotient as in R306 (5), then reduce modulo \((p^n,T^3)\). Indeed the twisted action of \(g\) is \(\psi(g)^{-1}g\), so the relation for the untwisted action is exactly \(\Theta(g)\). The two constructions agree on the given marked unit classes.

For \(x\in O\otimes U(L_n)\) write
\[
                \mathcal N_\Theta x=\sum_{g\in G_n}\Theta(g)^{-1}gx
                     \in A\otimes_{\mathbf Z_p}U(L_n).
\]
The map extended \(A\)-linearly factors through evaluation, and embeds that evaluation as a split \(A\)-submodule. Indeed the tame sum equals \(|\Delta|e\), with \(|\Delta|\) invertible in \(A\). In a free \(O[P_n]\)-basis, on each copy the remaining map sends a scalar to its multiple of \(\sum_{g\in P_n}\Theta(g)^{-1}g\); reading the identity coefficient is a left inverse. This proves the assertion over the indicated ring with nilpotents.

In R306 (5) write \(F_s(T)=f_s(c_s^2-c_s)[f_s]\mathscr L_s(T)\), using the same positive-line basis after the fixed identifications. Here \(F_b\) is an integral unit by the fixed rank-zero calibration there, and \(T^2\mid F_d\) by R358. The image of the donor unit is therefore primitive and spans the positive line. The image of the target equals
\[
              T^2\frac{[T^2]F_d}{F_b(0)}
                        \ \text{times the image of the donor}.
\]
Applying \(\mathcal N_\Theta\) preserves this equality. Taking its quadratic coefficient gives exactly (2) and the first equality in (3). The reference constant coefficient is primitive: reduce the split injection modulo \(T\) and then modulo \(p\); the image of the donor is still primitive. This proves uniqueness. The limit and the second equality in (3) follow from the fixed series and R362, since every remaining constant factor is a study unit.

## Explicit finite test

The reference \(R_{b,n}\) itself descends from \(F_n\): grouping by \(\operatorname{Gal}(L_n/F_n)\) in (1) norms the donor to its \(p^n\)-division value, because \(\psi\bmod p^n\) is trivial on that subgroup. In particular (2) shows that the quadratic product, despite its weights, also descends modulo \(p^n\)-th powers. The inclusion on the indicated tame component after reduction is injective. One can see this from the regular-module argument, as inclusion following norm is the trace of that subgroup and the unweighted group-ring trace embeds the coinvariants over \(O_n\).

For a fully finite computation in \(L_n\), write \(e_L=(p^2-1)p^{2n-1}\) for its absolute ramification index, \(\mathfrak m\) for the maximal ideal, and \(B=n e_L+\lfloor e_L/(p-1)\rfloor+1\). It suffices to work with
\[
         (1+\mathfrak m)/(1+\mathfrak m^B)
\]
modulo its \(p^n\)-th powers. Indeed the logarithm and exponential are inverse beyond valuation \(1/(p-1)\); dividing the logarithm of an element of \(1+\mathfrak m^B\) by \(p^n\) stays in that range. Thus the omitted subgroup consists of \(p^n\)-th powers. In a fixed \(\mathbf Z_p\)-basis of \(O\) the test \(Q_{d,n}=0\) amounts to two ordinary power-membership tests in that finite group.

In fact **one** power test suffices. Take coordinates \(1,i\) and let \(\operatorname{Re}_p\) select the first, equivalently half the unramified trace. For any \(x=x_0+i x_1\) in the tame \(\omega\)-component, take \(\delta\in\Delta\) with \(\omega(\delta)=i\). Then \(\delta x_0=-x_1\). Thus the first coordinate detects zero, even modulo \(p^n\). For the concrete single product
\[
 \mathcal P_{d,n}=
     \prod_{g\in G_n} (g u_{d,n})^{
          \operatorname{Re}_p(\psi(g)^{-1})\binom{-a(g)}2}
\]
choose arbitrary integer representatives of the exponents modulo \(p^n\). We have proved
\[
 \boxed{\quad
 \mathcal P_{d,n}\in U(L_n)^{p^n}
     \quad\Longleftrightarrow\quad
 n\le 2\nu_d+\operatorname{length}_{\mathbf Z_p}
                     \mathrm{Sha}(E_d/\mathbf Q)[p^\infty].\quad}
\]
The first failure, if any, occurs at an odd index by the alternating elliptic pairing. Failure at \(n=1\) gives both a unit height and zero original primary. At \(n=2\nu_d+1\) failure is equivalent to zero original primary, even without the unit-height assumption. In particular any single failed power test detects finiteness, without first knowing the height valuation. No claim that these failures occur at infinitely many study primes is made.
