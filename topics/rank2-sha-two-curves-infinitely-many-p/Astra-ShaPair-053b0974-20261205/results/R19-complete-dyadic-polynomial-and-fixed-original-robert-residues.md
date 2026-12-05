# R19. The complete dyadic polynomial and the two original Robert residues

This note continues [#84 R25, (1),(2),(6),(7)](../../Astra-ShaPair-93e06dda-20261205/results/R25-single-explicit-elliptic-polynomial-for-the-original-ordinary-digit.md), commit 5ea0f80a5af0f5350dfdbcd86b05ca32a29624c0. We retain both actual curves, their old central identity and the endpoint \(9\alpha^{-2}x^p v\) of its complete polynomial. No assertion of nonvanishing as the split study prime varies follows here.

Write \(A_2=(p-1)^2/2\), \(p=4n+1=\pi\bar\pi\) at the connected prime and \(\alpha=\bar\pi\bmod\pi\). The curve is \(y^2=x^3-x\) with \(D=d/\omega,\ \omega=dx/(2y)\). Keep \(v=-D^{p-2}x/\alpha\), \(Dv=-x\), \(\mathscr T=L(D^4)\), \(\mathscr T_-=\sum_{j>0}L_jD^{4j-1}\) as in R25, so all terms in these two operators contain a positive derivative. Let \(T_0=(0,0)\), \(\tau h(Z)=h(Z+T_0)\), and put
\[
 q=y/x,\quad u=x+1/x,\quad s=q^4,\quad
 e=q-\alpha^{-1}q^p,\quad w=(v+\tau v)/2 .
\]
The actual signed old sum for \(d\) will be denoted by
\(\ell_d(h)=\sum_P\gamma_P h(P)\), with the original \(P=P_b\) of R12. The old reindexing of R25 after (7) shows
\(\sum_P\gamma_P K_p([\pi^{-1}]P)=(p/d)\ell_d(K_p)\).

## The complete dyadic projection

Write the old set as \(C_d+S_d\), where \(2C_d=T_0\), \(S_d\) is its signed odd \(d\)-torsion set, and opposite odd coordinates have equal Jacobi symbol. Indeed in the tame product decomposition the marks of R12 are \(P_b/\beta=(1+\bar\lambda b)/(d\bar\lambda)\), the dyadic component has exact annihilator \(\bar\lambda=(1-i)^3\), and the odd coordinate ranges through the full unit residues modulo \(d\) with their norm symbol. The odd sign of the fixed scalar identifying this coordinate is the same for \(s,-s\). Thus \(P\mapsto T_0-P\) preserves the full signed list. For every odd function \(K\) this yields
\[
             \ell_d(K)=\ell_d(K^-),\qquad K^-=(K-\tau K)/2.            \tag{1}
\]
The chord with \(T_0\) gives \(\tau x=-1/x,\ \tau q=-q\). Differentiation gives \(Dq=u,\ u^2=q^4+4,\ Du=2q^3\). The original ordinary primitive satisfies
\[
             \tau v-v=e,\qquad w=v+e/2,\qquad Dw=-q^2/2.               \tag{2}
\]
To prove the identity on all of the curve, R25 (5) gives the principal part \(-\alpha^{-1}t^{-p}+t^{-1}\) of \(v\) at \(O\) in \(t=-1/q\). This makes the principal parts of \(\tau v-v\) and \(e\) identical at \(O\). Both functions change sign under \(\tau\), so their principal parts also agree at \(T_0\). They have no other poles and their constant difference is anti-invariant, hence zero. There is also \(q=(D\log x)/2\), so \(e=(D^{p-1}/\alpha)q\) by logarithmic Cartier.

For a completely explicit value of \(w\), let \(\rho=1+i\). Then \(k_\rho=U([\rho]Z)-\bar\rho U(Z)=q/\rho\) is R14's fixed dyadic slope. The chord and its derivative give \(x([\rho]Z)=-i q^2/2\) and \(y([\rho]Z)/x([\rho]Z)=u/(\rho q)\). Both \(v\circ[\rho]\) and \(\bar\rho w\) are invariant under \(\tau\), and their possible poles are \(O,T_0\). At \(O\) the principal parts are identical because \([\rho]t=\rho t+O(t^5)\), \(\rho^p=\rho\) in the residue field, and \(\rho^{-1}=\bar\rho/2\). Translation gives agreement at \(T_0\), and oddness kills the remaining constant. Thus \(w=v\circ[\rho]/\bar\rho\). R25 (6) evaluates it as
\[
  w=\frac{u}{2q}\,V_p(-s/4),\qquad
  V_p(t)=\sum_{k=1}^n\frac{(1/4)_k}{(3/4)_k}\,t^k.                 \tag{3}
\]
All the divisions by \(q\) in what follows cancel against \(V_p(0)=0\) when necessary.

Put
\[
 B= -\tfrac32w^2e-\tfrac18e^3-\tfrac32wu+\tfrac34 e q^2-\tfrac12Du
                   +9\alpha^{-2}\bigl(\tfrac12u^p w-\tfrac14q^{2p}e\bigr).
\]
The original polynomial of R25 satisfies the identity of rational functions
\[
 K_p^-=-\tfrac12\,\mathscr T^2 q
   +\alpha\,\mathscr T_-(we+u/2)
   +\tfrac{\alpha}{6} D^{p-3} B .                                    \tag{4}
\]
Indeed \(\mathscr T^2q^p=0\) before spectral reduction. The anti-parts of \(v,x\) are \(-e/2,u/2\), their invariant parts are \(w,q^2/2\). For the cube use \(((w-e/2)^3-(w+e/2)^3)/2=-3w^2e/2-e^3/8\). Taking anti-parts of \(vx,Dx,x^pv\) and using commutation with \(D\) proves (4), including the \(u^pw\) term.

## One fixed integral operator and two fixed differential forms

R25 writes \(K_p=q\,\mathcal P_p(x^2)\) with \(\deg\mathcal P_p=3n\), \(\mathcal P_p(0)=0\), and leading coefficient \(\alpha^{-1}\). Since \(x^2+1/x^2=s+2\), (4) has the form
\[
   K_p^-(q)=q\,\widehat{\mathcal P}_p(q^4),\qquad
   \widehat{\mathcal P}_p(s)
       =\tfrac12\bigl(\mathcal P_p(t)+\mathcal P_p(t^{-1})\bigr),
       \quad t+t^{-1}=s+2 .                                          \tag{5}
\]
Thus \(\widehat{\mathcal P}_p\) has exact degree \(3n\) and leading coefficient \(1/(2\alpha)\). The two marked rows use the very same polynomial. This single-variable statement uses the sign in (1); \(K_p\) on all of \(E\) can distinguish \(t\) and \(t^{-1}\).

All three terms of (4) can be obtained in the single basis \(q^{4j+1}\) with the same fixed integral operator
\[
 \mathcal J q^k =
 k(k+1)(k+2)(k+3)q^{k+4}
 +8k^2(k^2+5)q^k
 +16k(k-1)(k-2)(k-3)q^{k-4}.                                        \tag{6}
\]
This is \(D^4\), since \(D^2q^k=k(k+1)q^{k+2}+4k(k-1)q^{k-2}\). No negative powers are created when the indicated low-degree coefficients vanish. For the middle term its input is \(u[1+V_p(-s/4)(1-s^n/\alpha)]/2\). Apply \(D^3\) first, using \(Dq=u,\ Du=2q^3\), to put it into the same basis. Then \(D^{4j-1}=\mathcal J^{j-1}D^3\). The endpoint input \(B\) in (4) is \(q^3\) times a polynomial in \(s\), as follows from (3), \(u^2=s+4\), \(u^{p+1}=(s+4)^{(p+1)/2}\) and \(q^p=q s^n\). Apply \(D^2\) first, then \(\mathcal J^{n-1}\). These are finite polynomial operations retaining every term, including the terms containing the \(p\)-th powers. The bandwidth of \(\mathcal J\) is fixed and its finite sections grow with \(p\).

Let \(R_d\) be the actual signed Robert unit, normalized at \(O\), so that \(d\log R_d=f_d\omega\). It is a fixed rational function \(r_d(q)\) in \(q=-1/t_{\rm old}\), by [#17 R6, (3),(8), commit 119d0638](../../Astra-ShaPair-4ec5e805-20261203/results/R6-one-fixed-rational-coleman-unit-and-minimum-mellin-order.md). That result already gives the original dyadic coordinate, its paired fibers and signed divisor. One may check descent directly. Its divisor at \(P,-P\) has multiplicities \(2\gamma_P,-2\gamma_P\). Indeed the even part of \(\sum_P\gamma_P U(P+Z)\) is \(-f_d/4\), its central constant is zero, and chord addition gives \(f_d(Z)=4\sum_P\gamma_P y(P)/(x(Z)-x(P))\). The involution \(Z\mapsto T_0-Z\) preserves that divisor by (1). Its fixed points \(2Z=T_0\) are dyadic and away from the divisor, so the invariant multiplier of \(R_d\) is one. The degree-two coordinate \(q\) has poles at \(O,T_0\) and is invariant under this involution, so it generates the fixed function field.

The complete digit of R25 (2) is precisely
\[
              -\frac{A_2\alpha}{2}\left(\frac pd\right)
                       {\rm Res}_{q=\infty}K_p^-(q)\,d\log r_d(q).     \tag{7}
\]
Indeed on \(E\) the sum of the residues at the finite \(q\)-values in the divisor of \(R_d\) is \(4\ell_d(K_p^-)\), by oddness of \(K_p^-\) and the multiplicities just checked. Both factors descend, so on the degree-two quotient this finite sum is \(2\ell_d(K_p^-)\). The residue theorem gives (7). No roots of the old divisor need be chosen to take this residue.

The auxiliary source for the entire \(L\) in (4) can also be kept fixed on primes with \(4\mid\operatorname{ord}_p(2)\). For \(k=4j\) let \(\zeta(z)=z^{-1}-\sum G_k z^{k-1}\). The original \(q=\rho U(\rho z)-2U(z)\) has
\[
         [z^{k-1}]q=(2-\rho^k)G_k=(2-(-4)^j)G_k .
\]
The factor is a unit modulo \(p\) because when \(4\mid\operatorname{ord}_p(2)\), both \(-1\) and \(4\) are even powers in the subgroup generated by \(2\), whereas \(2\) is not. Thus all \(L\)-coefficients are recovered from the Laurent jets of the same original \(q\) that appears in the first term of (4). These jets are taken in the invariant coordinate through \(k-1\) for \(k\le p-5\), so the reduction is integral as in R25. More generally \(h_N=D\log\psi_N=N\zeta(Nz)-N^2\zeta(z)\) gives \([z^{k-1}]h_N=(N^2-N^k)G_k\) for \(4\mid k\). A quadratic nonresidue \(N\) makes every multiplier nonzero since \(p\equiv1\bmod4\); \(N=2\) works whenever \(4\mid\operatorname{ord}_p(2)\). The finite Laurent calculation already recovers \(L\) without an arithmetic Frobenius quotient. None of (3)–(7) replaces \(L\) by a bounded list of prime-independent coefficients.


## Fixed order on the two original divisors and an explicit minor

Let \(\mathcal S\) be the union for \(d=137,219\) of the distinct numbers \(s(P)=q(P)^4\) on the actual signed old list. Its monic squarefree polynomial \(G(S)\) has rational coefficients. Indeed adjoining all four multiples by Gaussian units to a single list gives the entire primitive torsion for the ideal \(d(1+i)^3\). The odd projection is already all primitive residues modulo \(d\), and the four units give all dyadic generators of exact annihilator \((1+i)^3\). The ideal is also stable under complex conjugation, so the full primitive set is Galois-stable over \(\mathbf Q\). The rational \(q^4\) is unchanged by the four units, proving the assertion. The degree-eight map \(q^4\) has fibers \([\epsilon]P,T_0-[\epsilon]P\) for \(\epsilon\in\mu_4\); all eight points are distinct on the primitive sets since the only exceptional points have dyadic order. Each single dyadic slice meets this fiber in \(P,T_0-P\), with the same \(q\) and the same nonzero Jacobi weight. The two \(d\)-supports are disjoint since multiplication by units and translation by \(T_0\) preserve the odd order ideal. Thus
\[
 m=\deg G=\tfrac12\{(137-1)^2+(3^2-1)(73-1)^2\}=29984 .
\]

Exclude the fixed primes of bad reduction for this support and \(p\le4(m-1)\). After the **complete** computation in (4) take the remainder \(Q_p=\widehat{\mathcal P}_p\bmod G\), of degree \(<m\). The functions \(\mathcal J^j q\) have respective top terms \((4j)!q^{4j+1}\), \(0\le j<m\), and the remaining terms are \(q^{4a+1}\), \(a<j\), by (6). Hence there is a unique polynomial \(B_p(X)=\sum_{0\le j<m}b_{p,j}X^j\) such that
\[
                    B_p(D^4)q=q\,Q_p(q^4).
\]
The original normalization \(f_d(Z)=2\sum_P\gamma_P q(P+Z)\) is [R6, (1) and its marked definition](R6-first-division-moment-formula.md). On both complete original rows (7) becomes exactly
\[
       \frac{A_2\alpha}{2}\left(\frac pd\right)
                  \sum_{0\le j<m} b_{p,j}\,(D^{4j}f_d)(O).             \tag{8}
\]
The same fixed set of characteristic-zero Taylor coefficients works for every remaining ordinary prime, and the same \(B_p\) works on both curves. The polynomial \(B_p\) still depends on \(p\). The operation of taking the remainder follows the complete differential calculation because invariant derivatives need not descend to the quotient by \(G\).

The two fixed rows in (8) have rank exactly two. More precisely every two distinct positive-index columns are independent in characteristic zero, so outside a fixed finite set of primes this holds for every pair \(1\le j<k<m\) at once. In particular the two specified columns \(j=1,2\) suffice. To see this, R6 (1) states for every odd integer \(a>2\)
\[
 (D^{a-1}f_d)(O)=-4\,(\bar\lambda d/\beta)^a(a-1)!
                     L(\bar\psi_d^{\,a},a).
\]
For \(a\ge5\), put \(h=a/2\). Every unramified Hecke Euler factor has root of absolute value \((N\mathfrak l)^{-h}\), so
\[
 \zeta_{\mathbf Q(i)}(h)^{-1}
 \le |L(\bar\psi_d^{\,a},a)|\le\zeta_{\mathbf Q(i)}(h).
\]
The inequalities hold also with the ramified factors omitted, by bounding each modulus above by \((1-r)^{-1}\) and below by \((1+r)^{-1}\ge1-r\). Also \(\zeta_{\mathbf Q(i)}(h)=\zeta(h)L(h,\chi_{-4})<\zeta(5/2)<3/2\) for \(h\ge5/2\), the first strict inequality following from the alternating Dirichlet beta series, the second from \(1+2^{-5/2}+\int_2^\infty t^{-5/2}dt<3/2\). If columns \(j<k\) with \(a=4j+1,\ b=4k+1\) were dependent, their cross ratio would give
\[
 (219/137)^{b-a}
   =\left|\frac{L(\bar\psi_{137}^{\,b},b)\,L(\bar\psi_{219}^{\,a},a)}
                   {L(\bar\psi_{219}^{\,b},b)\,L(\bar\psi_{137}^{\,a},a)}
     \right|<(3/2)^4 ,
\]
which is impossible since \(b-a\ge4\) and \(219/137>3/2\). The fixed Taylor coefficients are algebraic, so the nonzero minors remain nonzero modulo every good place outside the finite divisors of their numerators and denominators. The zeroth column vanishes by the original central identity. Thus simultaneous vanishing of both digits puts the positive-index coefficient vector of \(B_p\) in a specified fixed codimension-two subspace after reduction. A vector supported on one or two positive indices cannot give simultaneous zero. This does not bound the number of primes with a general \(B_p\) in that subspace.
