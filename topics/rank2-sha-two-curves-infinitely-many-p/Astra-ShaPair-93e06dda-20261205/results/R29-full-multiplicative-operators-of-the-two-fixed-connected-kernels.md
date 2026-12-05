# R29. The complete complex Mellin operators of the two fixed connected-trace kernels

**Proved intermediate result.** The genuine second inner operator is uniformly invertible on every counting-norm space, with an explicit lower constant, and the first is uniformly invertible on the odd Hilbert space with polynomial logarithmic loss. The complete second inner-trace array has sharp total absolute size of order p^(3/2). These assertions retain the original Robert row. The actual outer Gaussian coefficients preserve the original fourth-divisibility criterion, for which no infinite nonvanishing has been proved.

Let \(K=\mathbf Q(i)\), \(O=\mathbf Z[i]\), \(E:y^2=x^3-x\), \(\lambda=(1+i)^3\), and let \(\beta>0\) be the primitive real period for \(dx/(2y)\). Take either \(d=137\) or \(219\). We use the exact \(f_d=D\log R_d\), old points and Jacobi signs of [053b R6](../../Astra-ShaPair-053b0974-20261205/results/R6-first-division-moment-formula.md), commit 1c4c43efba5ba369a493347f953430250ea39acb. We use the two fixed functions and the finite-flat normalization of [R28](R28-two-fixed-kernels-for-the-full-original-ordinary-fourth-digit.md), commit 7fc40e2c32c3b7c262827522e3985ff0ec7d6403. The pointwise finite-character Euler formulas and their nonvanishing are already in R6; the full operator estimates, sharp actual-array norm and specified outer coupling below are the additional statements. Take any sufficiently large split \(p=\pi\bar\pi\) with primary connected \(\pi\) and a complex embedding preserving \(K\). Write the image of the primitive division point as \(T=\beta u/\pi\bmod\beta O\), \(u\in G=(O/\pi)^\times\). We identify \(G\) with \(\mathbf F_p^\times\), write \(m=p-1\), and use counting norms throughout. Define
\[
 U_j(t)=u_j([t]T),\quad u_1=-x/y,\quad u_2=\tfrac12u_1(u_1\circ[2]),
 \qquad F_{j,d}(t)=(D^j f_d)([t]T).
\]
Here \(u_1(O)=u_2(O)=0\). The precise inner traces of R28 are
\[
 A_{j,d}(a)=\frac1p\sum_{t\in G}U_j(at)F_{j,d}(t).
 \tag{1}
\]
On arbitrary functions \(V\) of parity \((-1)^j\) let \(\mathcal A_{j,d}V(a)=p^{-1}\sum_t V(at) F_{j,d}(t)\). This includes the complete original weights after any linear combination of multiplicative shifts of \(U_j\).

## Genuine multipliers and the absolutely convergent second operator

Write \(R_c V(a)=V(ac)\), \(\widehat V(\theta)=\sum_{a\in G}\theta(a)V(a)\), and \(b_d=d\bar\lambda u\bmod\pi\). Thus the multiplier of \(R_c\) is \(\theta(c)^{-1}\). Let \(n\) range over primary generators of ideals coprime to \(2d\pi\) (the conjugate prime \(\bar\pi\) is retained). Write \(n_\pi=n\bmod\pi\), \(\chi_d(t)=(t/d)\), and put
\[
 c_{j,d,\pi}=-4(-1)^j j!\,(d\bar\lambda/\beta)^{j+1}
                     \frac{\pi^{j+1}}p\,\chi_d(p).
\]
For every even function \(V\), the exact full operator at \(j=2\) is
\[
 \mathcal A_{2,d}V=c_{2,d,\pi} R_{b_d^{-1}}
                \sum_n \chi_d(Nn)\,n^{-3} R_{n_\pi}V .
 \tag{2}
\]
At \(j=1\), on odd functions, the exact multiplier is
\[
 \widehat{\mathcal A_{1,d}V}(\theta)
 =c_{1,d,\pi}\theta(b_d)\,
    L^S(1,\xi_{\theta^{-1}})\widehat V(\theta),\qquad
 \xi_{\theta^{-1}}((n))=\chi_d(Nn)\theta(n_\pi)^{-1}\bar n/n,
 \tag{3}
\]
where \(S\) consists of the Gaussian primes dividing \(2d\pi\).

For the proof, the finite Fourier transform of (1) is \(\widehat V(\theta)\widehat F_{j,d}(\theta^{-1})/p\). The two old pole orbits in the differentiated expression for \(f_d\) coincide after the combined changes \(P_b\mapsto T_0-P_b,\ t\mapsto-t\) because \(\theta(-1)=(-1)^j\). This gives the factor \(-4(-1)^j j!\) of R6 (6). In the old-plus-division lattice, the numerator is \(\pi(1+\bar\lambda b)+d\bar\lambda ut\) with denominator \(d\bar\lambda\pi\). Reduction at the old modulus gives the original \(\chi_d(Nn)\chi_d(p)\); reduction at \(\pi\) gives \(t=n_\pi/b_d\). The dyadic condition chooses exactly one primary generator per odd ideal. This is the CRT proof of R6 (7) with any character of the indicated parity: no faithfulness hypothesis was used. For \(j=2\) the absolutely convergent sum is as in (2). This includes the trivial \(\theta\), where the omission of \(t=0\) deletes the Euler factor at \(\pi\) even though the trivial character itself has no conductor there. For \(j=1\) the continued \(K_2\) calculation of R6 gives the boundary value (3); before continuation the individual term is \(\chi_d(Nn)\theta(n_\pi)^{-1}(\bar n/n)(Nn)^{-s}\). This checks the orientation of the translations in (2) and (3).

There are absolute positive constants independent even of the finite character such that, for every \(1\le t\le\infty\),
\[
 \frac12|c_{2,d,\pi}|\,\|V\|_t
 \ \le\ \|\mathcal A_{2,d} V\|_t
 \ \le\ \frac32|c_{2,d,\pi}|\,\|V\|_t .
 \tag{4}
\]
Indeed every translation is an isometry and the \(n=1\) coefficient is 1. The absolute tail is at most \((1-2^{-3/2})\zeta(3/2)L(3/2,\chi_{-4})-1<1/2\). The strict bound here is the already rationally certified \(U_2<3/2\) of [c9c9 R39](../../Astra-ShaPair-c9c9d1e4-20261205/results/R39-a-nonzero-two-character-katz-determinant-and-three-local-orders.md), commit 34145998c64849bf2f214b2e84f8de1f5e352b0d; we use that registered bound directly. Deleting additional primes only decreases the absolute tail. The inverse after removing \(c_{2,d,\pi} R_{b_d^{-1}}\) is the convergent Neumann series and has norm at most 2. We have \(|c_{2,d,\pi}|=8|d\bar\lambda/\beta|^3\sqrt p\).

In particular
\[
                   \sum_{a\in G}|A_{2,d}(a)|\asymp_d p^{3/2}.
 \tag{5}
\]
The rational \(u_2\) is even and nonzero on an open disk of positive area. The Gaussian grid \(E[\pi]\) has mesh comparable to \(p^{-1/2}\), giving a lower bound of order \(p\) for \(\sum_t|U_2(t)|\). Each of its finitely many simple poles has fixed nonidentity order four, so its distance to the grid is \(\gg p^{-1/2}\): apply \([\pi]\) and use the fixed finite nonzero set of possible images of that pole. Counting grid points in dyadic annuli gives the matching upper bound. This proves (5) using the actual \(u_2\) and the actual old rows.

## The first operator on all odd modes

Writing \(L=\log(ep)\), we have uniformly on the odd subspace
\[
       c_d L^{-10}\|V\|_2\le\|\mathcal A_{1,d}V\|_2
                                  \le C_d L\|V\|_2 .
 \tag{6}
\]
Here \(|c_{1,d,\pi}|=4|d\bar\lambda/\beta|^2\). We prove the requisite bound at 1 without an ineffectively estimated real zero.

For \(\nu=\xi_{\theta^{-1}}\) or \(\xi_{\theta^{-1}}^2\), write its imprimitive Dirichlet series \(L^S(s,\nu)\) as a Gaussian lattice sum with a bounded periodic coefficient times the angular factor \(e^{-2ih\arg n}\), \(h=1\) or 2. The coefficient includes both the primary condition and the omitted-prime mask, also in the squared character. A period ideal is \(M_0\pi O\) for a fixed rational \(M_0\) depending only on \(d\); put \(q=N(M_0\pi)\asymp_d p\). For one residue class of this ideal the cumulative angular sum on \(0<|n|\le R\) is \(O(1+R/\sqrt q)\), uniformly in the residue. Indeed the integral of the angular function on the disk about zero is zero. Give each point its square cell of area \(q\); the boundary cells contribute \(O(1+R/\sqrt q)\) after dividing integrals by \(q\), and the cells near zero cost \(O(1)\). At distance \(r\ge 2\sqrt q\) the angular derivative is \(O(1/r)\); the integrated discrepancy from the cell center divided by \(q\) is \(O(\sqrt q/r)\). Summing by annuli gives the same bound. The finitely many small cells, including omission of zero, do not affect it.

Summing over all residues bounds the partial ideal sum up to \(X\) by \(O_d(q+\sqrt{qX})\). The trivial initial lattice bound up to \(q\), followed by partial summation of the tail from \(q\), yields
\[
 |L^S(s,\nu)|\ll_d L,\qquad
 |(L^S)'(s,\nu)|\ll_d L^2\qquad(1\le s\le2,\ s\ {\rm real}).
\]
Specifically the initial absolute sums with weights \(1/Nn,\,\log(Nn)/Nn\) are \(O(L),O(L^2)\) by disk counting. For the tail the integrals of \((q+\sqrt{qx})(1+\log x)/x^2\) from \(q\) are \(O(1+\log q)\); without the logarithm they are \(O(1)\). These estimates give ordinary convergence and the stated derivative at 1.

At \(s>1\) the Euler inequality of R6, from \(3+4\cos t+\cos 2t\ge0\) at each retained prime power, gives
\[
  \zeta_K^S(s)^3 |L^S(s,\xi_{\theta^{-1}})|^4
                       |L^S(s,\xi_{\theta^{-1}}^2)|\ge1 .
\]
For \(\delta=L^{-12}\), \(\zeta_K^S(1+\delta)\ll\delta^{-1}\), because the fixed Dedekind zeta has a simple pole. Thus the middle absolute value at \(1+\delta\) is \(\gg_d L^{-37/4}\); moving to 1 costs \(O_d(\delta L^2)=O_d(L^{-10})\), which is smaller for all sufficiently large \(p\). In particular the asserted uniform \(L^{-10}\) lower bound holds. Formula (6) now follows from (3) by finite Plancherel with the same counting measure on both sides.

## The actual outer coefficients and the fourth-divisibility criterion

Use the Gaussian nearest representatives \(\lambda_{a,j,h}(r)\) of R28. For \(s\in G\) put
\[
 N_{j,d}(s)=\sum_{a\in G}\lambda_{a,j,h}(r) A_{j,d}(as),
 \qquad V_{j,h,r}(s)=\sum_a\lambda_{a,j,h}(r) U_j(as).
\]
The estimates (4) and (6) apply directly with \(V=V_{j,h,r}\) and output \(N_{j,d}\). Thus these are also estimates for the complete multiplicative translate family with the specified outer weights retained. For a study unit \(r\) this family is nonzero as a complex vector: at the chosen embedding \(\sum_a\lambda_{a,j,h}(r)\omega(a)^j\equiv r\bmod\pi^h\), and \(\sum_tU_j(t)\omega(t)^{-j}=mW_j(T)\ne0\) by R28 (1). These are the two factors of \(\widehat V_{j,h,r}(\omega^{-j})\); the multiplier of \(\mathcal A_{j,d}\) there is nonzero by (4) or (6).

At \(h=4,r=1\), R28's integral trace yields, for every \(s\),
\[
  3N_{1,d}(s^2)+N_{2,d}(s)/4
   \equiv \omega(s)^2(3N_{1,d}(1)+N_{2,d}(1)/4)\pmod{\pi^4}.
 \tag{7}
\]
Indeed reindexing \(a\) multiplies the original weights modulo \(\pi^4\) by \(\omega(s)^j\) in the \(j\)th family; there is no \(1/p\) loss at the connected place. The residue in (7) is nonzero precisely when \(v_\pi(c_p(d))<4\), by R28 (6).

When \(p\equiv5\bmod8\) the actual characteristic-zero combined trace in (7) has one common outer array:
\[
 3N_{1,d}(s^2)+N_{2,d}(s)/4
   =\sum_{a\in G}\lambda_{a,2,4}(1)
        \left(3A_{1,d}((as)^2)+A_{2,d}(as)/4\right).
 \tag{8}
\]
We have \(\lambda_{a,2,4}(1)=\lambda_{a^2,1,4}(1)\) by identity of the prescribed residues. Gaussian nearest representatives modulo \(\pi^4\) are unique for integral residues: the real and imaginary coordinates of \(z/\pi^4\), for integral \(z\), have odd denominator dividing \(p^4\), and cannot have half-integer ties. Therefore \(\lambda_{ia,1,4}(1)=-i\lambda_{a,1,4}(1)\), taking \(i\) at the designated place. The actual geometric relation \(u_1([i]Z)=i u_1(Z)\) gives \(A_{1,d}(ia)=iA_{1,d}(a)\). As \(i\) is a nonsquare when \(p\equiv5\bmod8\), splitting \(G=G^2\sqcup iG^2\) and counting the two square roots gives (8), including \(s=1\).

The sharp scale in (5) establishes the cost of an absolute inner-sum estimate. The invertibility assertions and their nonzero-family consequence concern the individual operators on a full finite group. They do not supply a nonzero reduction of the coupled trace (7) or (8); in particular none proves a bound below four for the marked valuation on infinitely many primes.

The operator that is invertible is the convolution by the full differentiated original row \(F_{j,d}\) on the indicated parity subspace. This does not assert invertibility of convolution by the already projected array \(A_{j,d}\), which retains the additional CM symmetry of \(u_j\). The estimates address R28 and are separate from 2b7a91ce's improvements of the R27 first-digit Fourier height, commit 4e42a81990bc0d1e95ff6d13a1a108ffbee91233.
