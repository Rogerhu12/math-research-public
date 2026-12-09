# The two fixed Artin factors as abelian surfaces and the rank of their ordinary point logarithms

Use the actual two unreflected toric characters of R225 and R229. Put \(K=\mathbf Q(i)\), \(\theta=\delta_{-3}^{-1}\), \(\kappa=\theta^2=\chi_{-3}\circ N_{K/\mathbf Q}\), where \(\delta_{-3}\) is the quartic Kummer character on \(G_K\). Let \(\lambda_{137}=a=\chi_{137}\circ N\), \(\lambda_{219}=c=\chi_{73}\circ N\). We identify the ideal and Galois characters by the convention of those papers; simultaneous inversion of a quartic character does not alter its rational induction. For \(d=137,219\) write
\[
    e_d=\lambda_d\theta,\quad W_d=\operatorname{Ind}_{G_K}^{G_{\mathbf Q}}e_d,
    \quad (d,b_d)=(137,411),(219,73).
\]
The fixed Artin factor in R225 and R229 is \(W_d\): the actual Gaussian ideal characters on each surviving stratum satisfy \(\eta_X\eta_Y=e_d\) or \(e_d^{-1}\), and the elementary tensor decomposition of the two inductions contains \(\operatorname{Ind}(\eta_X\eta_Y)\). The other factor \(\operatorname{Ind}(\eta_X\eta_Y^c)\) is kept separate. The procedure below applies to the fixed summand for every allowed auxiliary label \(t\) and every such stratum. The proofs use \(E':y^2=x^3+3x\) and \(E_s:y^2=x^3-s^2x\), with \(\omega=dx/(2y)\) on their displayed equations.

There is an integral lattice in \(W_d\) and a corresponding abelian surface \(A_d/\mathbf Q\) with an explicit isogeny
\[
                  \mathcal I_d:E_d\times E_{b_d}\longrightarrow A_d
                  \quad\text{of degree }4.                         \tag{1}
\]
In particular all odd primary usual Selmer and Tate–Shafarevich groups split under this isogeny, at the same integer prime, including the primes inert in \(K\). Its complete matrix of ordinary logarithms on the rational Mordell–Weil group has rank exactly one in each surface and rank two in their direct product. The four scalar original point logarithms, one for each member of a rational rank-two basis on each of the original two curves, are linearly independent over \(\overline{\mathbf Q}\) at every good study prime after fixing the embeddings. This is compatible with the ranks of the matrices, taken over \(\mathbf C_P\).

## The integral Artin lattice and the two evaluations

Fix the complex embedding with \(i=\sqrt{-1}\), set \(w=3^{1/4}e^{\pi i/4}\), so \(w^4=-3\), and use all positive real square roots. For \(s=d,b_d\) put \(k_s=w/\sqrt s\) and define
\[
 \phi_s:E_s\longrightarrow E',\qquad (x,y)\longmapsto(k_s^2x,k_s^3y),
             \qquad \phi_s^*\omega'=k_s^{-1}\omega_s.              \tag{2}
\]
These are actual isomorphisms of the geometric curves, since \(k_s^4=-3/s^2\). Use \([i](x,y)=(-x,iy)\), whose action on \(\omega'\) is multiplication by \(i\). The integral geometric homomorphisms from \(E_s\) to \(E'\) are the free \(\mathbf Z[i]\)-module \(L_s=\mathbf Z[i]\phi_s\). If \(z\in\mathbf Z[i]\) we write \(z\phi_s\) for postcomposition by \([z]\). For \(\gamma\in G_K\) the ratio of the conjugated isomorphism to \(\phi_s\), as an endomorphism of the target, has differential \(k_s/\gamma(k_s)=\theta(\gamma)\chi_s(\gamma)\), where \(\chi_s\) denotes the quadratic character of \(\mathbf Q(\sqrt s)\). For complex conjugation \(j\), one has \(\bar w/w=-i\). Consequently the complete action on these coordinates is
\[
 \gamma(z\phi_s)=z\,\theta(\gamma)\chi_s(\gamma)\phi_s,\qquad
                   j(z\phi_s)=i\bar z\,\phi_s.                     \tag{3}
\]
At \(d=137\) the displayed restriction to \(K\) is \(a\theta\); at \(d=219\) it is \(c\kappa\theta=c\theta^{-1}\) since \(\chi_3|_{G_K}=\chi_{-3}|_{G_K}\). The latter is the conjugate constituent of \(c\theta\). Thus \(L_d\otimes\mathbf Q\) is a rational model of precisely \(W_d\), with both signs of the quartic toric character correctly accounted for. In each row \(b_d/d\) is three or its inverse; the \(G_K\) character on \(L_{b_d}\) is the conjugate of that on \(L_d\). From (3) the map
\[
      J_d:L_d\longrightarrow L_{b_d},\qquad
                          z\phi_d\longmapsto i\bar z\,\phi_{b_d}   \tag{4}
\]
is integral and Galois equivariant. For the archimedean generator, both ways of composing (3) and (4) return \(z\phi_{b_d}\). For an element fixing \(i\) equivariance follows from the conjugate characters just computed.

Define \(A_d=E'\otimes_\mathbf Z L_d^\vee\), where the dual lattice has the contragredient action. Concretely, over a splitting field a point is a homomorphism from the free lattice \(L_d\) to \(E'\); Galois acts simultaneously on its source and target, with inverse action on the argument. Choosing a lattice basis realizes this as the descent of \(E'^2\) with finite integral descent matrices. This constructs the indicated abelian variety over \(\mathbf Q\). Its étale realization is the tensor of that of \(E'\) with \(L_d^\vee\); the character is self-dual by (3). In fact the basis \(\phi_d,i\phi_d\) has an integral unimodular invariant dot product since the matrices in (3) are signed permutation matrices.

The map in (1) sends \((x,y)\) to the table
\[
        \left(\phi\longmapsto\phi(x)+(J_d\phi)(y)\right).
\]
In the ordered basis \((\phi_d,i\phi_d)\) of this table, and after applying \(\phi_d,\phi_{b_d}\) to the two inputs, it is the endomorphism of \(E'^2\) with matrix
\[
                \begin{pmatrix}1&i\\ i&1\end{pmatrix}.
\]
The descent of the map is precisely (4). Its geometric kernel consists of \((-iQ,Q)\) with \(2Q=0\). It therefore has order four and the map is surjective. The adjugate composite is multiplication by two. For any odd study prime \(P\) the two maps give inverse isomorphisms after inverting two on \(P\)-primary modules. This applies to global and local Kummer sequences and their maps into cohomology, hence to the usual Selmer and Tate–Shafarevich groups with \(P\)-power coefficients. In particular
\[
 \Sha(A_d/\mathbf Q)[P^\infty]\ \simeq\
 \Sha(E_d/\mathbf Q)[P^\infty]\oplus\Sha(E_{b_d}/\mathbf Q)[P^\infty].
\]
All rational rank and rank-zero inputs for these curves are the same ones used in R195/199/210: the original two curves have two independent rational points and rank two, while the two usual donors \(E_{411},E_{73}\) have nonzero complex central value and rational rank zero. With the usual rank-zero finiteness input for the donors, finiteness on the left is equivalent to the corresponding original usual primary finiteness.

## Rank of the complete ordinary logarithm matrix

The two geometric coordinate differentials on \(A_d\) in the chosen basis will be denoted by \(\omega_1,\omega_2\). Direct pullback in (1) gives
\[
 \mathcal I_d^*\omega_1=(k_d^{-1}\omega_d,\ i k_{b_d}^{-1}\omega_{b_d}),
 \qquad
 \mathcal I_d^*\omega_2=(i k_d^{-1}\omega_d,\ k_{b_d}^{-1}\omega_{b_d}).
                                                                    \tag{5}
\]
In particular \(k_d(\omega_1-i\omega_2)/2\) and \(k_{b_d}(\omega_2-i\omega_1)/2\) descend to \(\mathbf Q\): their pullbacks are the two individually normalized rational differentials on the factors, and pullback by a rational isogeny is injective on differentials in characteristic zero. Thus the absence of a second logarithmic direction below persists under an exact algebraic normalization.

A rational Mordell–Weil basis up to finite index for \(A_d\) is \(\mathcal I_d(P_{d,1},0),\mathcal I_d(P_{d,2},0)\) where \(P_{d,1},P_{d,2}\) are any independent rational generators up to finite index on \(E_d\). Let \(\ell_{d,j,P}=\log_{\omega_d,P}(P_{d,j})\) denote the usual abelian logarithm, using a common fixed embedding of algebraic numbers into \(\mathbf C_P\). These are nonzero at every good \(P\): on a finite extension a local point has a multiple in the injectivity neighborhood of the formal group logarithm, so a nontorsion point cannot map to zero. In the basis of (5) the complete two-by-two matrix is
\[
        \frac1{k_d}\begin{pmatrix}1\\i\end{pmatrix}
                   \begin{pmatrix}\ell_{d,1,P}&\ell_{d,2,P}\end{pmatrix}.
                                                                    \tag{6}
\]
Its rank is one in any algebraic frame. Both logarithmic columns lie in the same geometric elliptic factor. For \(A_{137}\times A_{219}\) the complete four-by-four matrix in the direct coordinates is block diagonal with blocks (6), and hence has rank two. One algebraically normalized differential and one nonzero point on each of the two distinct original factors do give a nonzero mixed two-by-two minor \(\ell_{137,j,P}\ell_{219,k,P}\). This smaller minor uses a choice of one point from each rank-two space. Neither it nor the zero determinant of (6) computes the signed angular derivative in R210 or the proper pairing in R225/229.

## Independent scalar logarithms and the strict local kernel

For an application of the \(P\)-adic analytic subgroup theorem the two \(j=1728\) twists must be treated on the same geometric elliptic curve. Map \(E_d\) to \(E_1\) by \(\tau_d(x,y)=(x/d,y/d^{3/2})\); then \(\tau_d^*\omega_1^{E}=\sqrt d\,\omega_d\). The field \(K(\sqrt{137},\sqrt{219})/K\) has group \((\mathbf Z/2)^2\), by the odd prime valuations in these two square classes. On the four points \(R_{d,j}=\tau_d(P_{d,j})\), this group acts with distinct quadratic characters for the two \(d\)'s, and it fixes \(\operatorname{End}^0(E_1)=K\). In a \(K\)-linear relation in the rationalized geometric Mordell–Weil group the two distinct character idempotents therefore separate the two rows. In either row ordinary complex conjugation fixes both points and conjugates their coefficients in \(K\). Taking real and imaginary parts leaves two rational relations among rationally independent points. It follows that the four \(R_{d,j}\) are \(K\)-linearly independent.

Fuchs and Pham, *Some applications of the p-adic analytic subgroup theorem*, Glasnik Matematički **51** (2016), 335–343, Theorems 2.1–2.2, apply here with a single geometric elliptic curve and its endomorphism field \(K\). Multiplying the four points by ordinary nonzero integers as needed puts their logarithms in the exponential neighborhood. Their logarithms are independent over \(K\), since clearing denominators in a dependence and exponentiating at a smaller common neighborhood would give a Mordell–Weil dependence. The published theorem gives their linear independence over \(\overline{\mathbf Q}\), and (2) for \(\tau_d\), i.e. the fixed factors \(\sqrt d\), gives the same result for the four \(\ell_{d,j,P}\). More generally one can adjoin \(1\) and the logarithms of any finite collection of \(P\)-adic units in \(\overline{\mathbf Q}^{\times}\) whose \(P\)-adic logarithms are rationally independent. This is Theorem 2.1 with its multiplicative factor. In particular it applies to any finite collection of the oriented split Gaussian prime ratios in the actual reference Hecke readings of R229, away from \(P\), because their disjoint prime valuations force rational logarithmic independence modulo torsion. These assertions concern linear relations with algebraic coefficients.

The strict local-log kernel on the rational Mordell–Weil vector space of one original curve, after tensoring with \(\mathbf Q_P\), is the line generated by
\[
              \ell_{d,2,P}P_{d,1}-\ell_{d,1,P}P_{d,2}.
\]
By the proved independence this line contains no nonzero vector with algebraic coordinates in that rational basis (also after extending the scalar field to \(\mathbf C_P\)). A nonzero strict Selmer vector with \(P\)-adic coordinates therefore cannot be declared to be a fixed algebraic Mordell–Weil lift by choosing a generator of the line. This statement concerns the known rational-point part of Selmer and assumes no prior finiteness of the original Tate–Shafarevich group.

The standard elliptic Stark formula does not identify the two readings under study with (6). For example, Darmon, Lauder and Rotger, *Stark points and p-adic iterated integrals attached to modular forms of weight one*, Forum Math. Pi **3** (2015), Lemma 1.5, give a zero Stark-unit eigenspace for a regular weight-one form induced from a real quadratic field split at \(P\). This is exactly the RM choice of the R229 master theta \(G_t\) at its inert study prime, with \(t\) selected for \((t/P)=+1\). Their §3.2, Lemma 3.2 and Theorem 3.3 concern a split prime of the common imaginary quadratic field, and the latter theorem also has its square-free level hypothesis. The de Rham pairing in R225/229 uses instead the complete logarithmic overconvergent input and the scalar \(c_P D_{d,P}\). The identification of the underlying fixed Artin factor in (1) does not identify this scalar with an algebraic linear form in the four point logarithms, or with a height in a fixed mixed extension. No cross-prime nonvanishing of either original signed derivative follows.

Published primary sources: https://hrcak.srce.hr/en/file/250856 ; https://doi.org/10.1017/fmp.2015.7 and the authors' text https://people.maths.ox.ac.uk/lauder/papers/DLR1.pdf .
## Root review and relation to the original problem

The root read the full actual frozen blob `9fa23c0df98f33166d486429b17bfa27064697d3` (12973 UTF-8 bytes), checked the conjugate Gaussian characters in the 219 row, the integral map (4), the degree-four kernel and the differential pullbacks. The two twists are geometrically isogenous; their four scalar logarithms were therefore tested on the single geometric curve, with the two quadratic character idempotents separating the rational-point rows. They were not treated as nonisogenous elliptic factors in the analytic subgroup theorem. The root directly read Fuchs--Pham Theorems 2.1--2.2 in the published PDF and the exact statements of Darmon--Lauder--Rotger Lemma 1.5 and Theorem 3.3 in the author PDF. The latter is used solely to delimit the available formula; its square-free-level and split-place hypotheses are retained.

The surfaces and isogenies are fixed over Q and preserve the entire usual primary Selmer and Sha groups for odd primes. Their known Mordell--Weil logarithm matrices have the ranks computed above, while the original signed period scalar has not been identified with an algebraic linear form in these logarithms. This result alone proves neither original completion criterion.
