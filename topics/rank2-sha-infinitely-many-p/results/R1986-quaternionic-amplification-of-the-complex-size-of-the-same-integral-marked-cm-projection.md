# R1986 — Quaternionic amplification of the complex size of the same integral marked CM projection

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-quaternionic-amplification-of-the-complex-size-of-the-same-integral-marked-cm-projection.md)。以下保留全部证明正文。

# Quaternionic amplification of the complex size of the same integral marked CM projection

For the inert study prime \(p\), write \(r=p+1\). Retain the genuinely divided harmonic cusp form \(M=M_{c,p}\), its integer old function \(w_c\) on the **entire** residue ring, and the integral classical CM projector of [the Hecke localization proof](../notes/2026-12-11-the-theta-derivative-on-the-full-native-hecke-component-and-the-first-ordinary-operator-on-the-original-marked-norm-shell.md). Fix a selected weight-two CM Hecke eigensystem over the old cyclotomic field in the sense of that proof, including all old degeneracies and all twists agreeing at \(l\equiv1\bmod N\). Take its complete characteristic-zero lift \(\psi\Omega_p\), \(\Omega_p((\alpha))=\alpha^r\), and denote by \(e_p\) the Petersson projection to this whole packet. It is integral at \(p\) for all sufficiently large inert \(p\). The assertions below also hold for a fixed finite sum of the packets, and for their coefficient conjugates.

For each fixed positive integer \(n\) set \(x_{n,c,p}=n^{-r/2}[q^n]e_pM\). For every \(\varepsilon>0\) and all these study primes one has
\[
              |x_{n,c,p}|\ll_{n,N,w_c,\varepsilon}p^{-4/3+\varepsilon}.             \tag{1}
\]
On a relative-density-one subset of the inert primes the stronger bound is
\[
              |x_{n,c,p}|\ll_{n,N,w_c,\varepsilon}p^{-3/2+\varepsilon}.             \tag{2}
\]
The same set works for a fixed finite list of positions and packets. All archimedean conjugates satisfy the corresponding estimates. The elementary factor \(n^{-r/2}\) has support on fixed primes, and is a unit at all study primes exceeding \(n\). In particular it does not alter the original bad-prime divisibility.

## The finite old monoid and an orthogonal projector

Use the quaternion-order notation \(\mathcal O_B=\mathcal O_K+j\mathcal O_K\) with \(j^2=-1,\ j\alpha=\bar\alpha j\). Its integral matrix model is
\[
 Q\longmapsto H_Q=\begin{pmatrix}\alpha&-\bar\beta\\ \beta&\bar\alpha\end{pmatrix},
 \qquad n(Q)=N\alpha+N\beta,\qquad H_Q^\dagger H_Q=n(Q)I .
\]
Only this order, its norm and its finite old residue monoid \(D=\mathcal O_B/180\mathcal O_B\) are needed. Give \(\mathbf C[D]\) its orthonormal basis of delta functions. For any residue \(s\), let \(L_s e_a=e_{sa}\). This includes every nonunit and has norm at most \(\sqrt{|D|}\). Take the unitary symmetric-tensor norm on \(V=\mathbf C[D]\otimes\operatorname{Sym}^r\mathbf C^2\), for which \(e_1^r,e_2^r\) are orthonormal and \(\|\operatorname{Sym}^r H_Q\|=n(Q)^{r/2}\). Put
\[
 A_n=\frac1{12}\sum_{n(Q)=n}L_{Q\bmod180}\otimes\operatorname{Sym}^r H_Q .
\]
The twelve norm-one elements form a group, so \(A_1\) is an orthogonal projection and \(A_n=A_1A_nA_1\). For \(v=e_1^D\otimes(e_1^r-e_2^r)\), where \(e_1^D\) is the delta at the identity residue, and the functional \(\lambda=w_c\otimes(e_1^r+e_2^r)^*\), there is the exact signed identity
\[
                [q^n]M=\frac{12}{p}\lambda A_n v .                                 \tag{3}
\]
Indeed the four extreme matrix entries are \(\alpha^r,\bar\beta^r,\beta^r,\bar\alpha^r\), with \(r\) even. Their indicated contraction gives both genuine divided angular differences. Equivalently \(P_0(X,Y)=X^r+Y^r\) satisfies \(P_0\circ H_Q\equiv n(Q)P_0\bmod p\) as a polynomial, by the residue-field norm identity. The integral polynomial \(K(Q)=(P_0\circ H_Q-n(Q)P_0)/p\) satisfies \(K(QR)=K(Q)\circ H_R+n(Q)K(R)\). The difference of its values at the two coordinate axes gives exactly the summand of (3), including on singular residue matrices.

For each prime \(l\nmid 6N\), norm-\(l\) matrices modulo \(l\) provide one left lattice of index \(l^2\) for each line in \(\mathbf F_l^2\), with twelve choices of generator. Indeed at such \(l\) the order modulo \(l\) is \(M_2(\mathbf F_l)\), since the quaternion algebra has discriminant three and this order is maximal there. A norm-\(l\) generator gives the full inverse image of its column line by equality of indices. Each represented line has exactly twelve generators, by the norm-one group; the count of all norm-\(l\) elements is \(12(l+1)\) by the level-three theta identity \((3E_2(3\tau)-E_2(\tau))/2\). Similarly right lines give the opposite factorization. Counting the factorizations of a norm-\(ln\) element by a norm-\(l\) left factor now gives
\[
 A_l A_n=A_{ln}+l^{r+1}L_l A_{n/l},
\]
with a zero last term if \(l\nmid n\), and with \(L_l\) acting only on the residue factor. There is one line for a rank-one reduction and \(l+1\) for a zero reduction. Right factorization gives commutation. For \(l\equiv1\bmod N\), with \(180\mid N\), this is the exact tame Hecke recurrence on the modular form of weight \(r+2\). The operator \(A_l\) is self-adjoint, by \(Q\mapsto\bar Q\) (quaternion conjugation) and \(Q^{-1}\equiv\bar Q\bmod180\). On \(A_1V\) the operator \(A_l\) is self-adjoint also for \(l\equiv-1\bmod N\), because \(L_{-1}\) there is the identity for even \(r\). On a single connected modular component we need only the correspondence of norm \(l^2\), for which the transported Weil pairing returns to the same component. Its expansion has entries \(a_{l^2n}+1_{l\mid n}l^{r+1}a_n+l^{2r+2}a_{n/l^2}\): the possible diagonal residues are the identity or the scalar \(-I\), acting trivially in even weight. This also follows by composing the two degree-\(l\) maps *between* the determinant components and removing the usual central term. The Brandt recurrence gives exactly these three terms for \(A_nA_{l^2}\).

Diagonalize the commuting self-adjoint \(A_l\) for \(l\equiv1\bmod N\) on \(A_1V\). Let \(E\) be the orthogonal spectral projector for the target lifted eigenvalues, taking zero on the orthogonal complement of \(A_1V\). The map \(v'\mapsto\sum_{n>0}\lambda A_n v' q^n\) intertwines these Hecke operators by the recurrence. For the vectors obtained from \(v\) by their polynomials this also follows by applying those same polynomials to (3); no surjectivity assertion for a theta lift is used. One can take a single polynomial separating the finitely many distinct simultaneous eigensystems in both spaces before applying it to \(v\). Thus
\[
                  [q^n]e_p M=(12/p)\lambda E A_n Ev .                              \tag{4}
\]
If the monoid representation contains a restricted eigensystem absent from modular forms, its contribution to (4) is zero. For the inert amplifier below, refine \(E\) to the simultaneous target eigenvalues of the norm-\(l^2\) correspondences for \(l\equiv-1\bmod N\): every lifted packet contributing to the indicated modular projection has \(a_l=0\) by inertness, and \(a_{l^2}=-l^{r+1}\) since the even nebentypus takes value one at \(-1\). As before a common separating polynomial on the union of both finite spectra proves (4) with this refined \(E\). This avoids any assertion about the spectrum in an invisible part of the monoid space.

## A bound for each return to the two axes

For \(u=v\) or \(u=\lambda^*\), and for \(m_0\) prime to the tame level, let \(X_{m_0}=A_{m_0}/m_0^{(r+1)/2}\) on \(A_1V\). For absolute values of matrix coefficients one may keep \(u\) unchanged, since \(A_{m_0}=A_1A_{m_0}A_1\). Uniformly for \(r\ge2\),
\[
 |\langle u,X_{m_0}u\rangle|
 \ll_{\varepsilon,w_c} m_0^{-1/2+\varepsilon}
                +m_0^{1/2+\varepsilon}/r .                                        \tag{5}
\]
Indeed an extreme-to-extreme entry of the normalized \(\operatorname{Sym}^rH_Q\) has absolute value \((N\alpha/m_0)^{r/2}\) or \((N\beta/m_0)^{r/2}\). At a coordinate axis the number of possibilities is \(O_\varepsilon(m_0^\varepsilon)\), by unique factorization of ideals in \(K\) and its six units. For \(k=N\beta\) with \(1\le k<m_0\), the number of pairs with \(N\alpha=m_0-k\) is \(O_\varepsilon(m_0^\varepsilon)\) by the same divisor bound for both norms. Summing \(\exp(-rk/(2m_0))\) gives at most \(2m_0/r\); the term with the other extreme is identical. At good \(m_0\) the old translations are unitary and all old multiplicities have fixed norm. This proves (5).

Take inert primes \(l\equiv-1\bmod N\), \(L<l\le2L\). Their number \(H\gg_N L/\log L\) for large \(L\), by the prime number theorem in a fixed progression. Each \(X_{l^2}\) acts by \(-1\) on the refined \(E\). For distinct such primes \(X_{l^2}X_{s^2}=X_{l^2s^2}\); the diagonal product is \(X_{l^4}+X_{l^2}+A_1\) on \(A_1V\), by the recurrence. Apply (5) to the norm square of \(\sum_l X_{l^2}u\), and use that its target projection is \(-H Eu\). This gives
\[
 \|Eu\|^2\ll_\varepsilon
     H^{-1}(1+L^{2+\varepsilon}/r)+L^{-2+\varepsilon}+L^{2+\varepsilon}/r.
\]
Taking \(L=r^{1/3}\) yields \(\|Eu\|^2\ll_\varepsilon r^{-1/3+\varepsilon}\). For each fixed \(n\), the elementary estimate \(\|A_n\|\ll_n n^{r/2}\) includes all the old nonunit positions, by the monoid norm bound. Apply Cauchy–Schwarz in (4) to obtain (1).

## Split primes give a larger amplifier for almost every study prime

Take \(P<p\le2P\) and \(L=P^{1/2}\). For split primes \(l\equiv1\bmod N,\ L<l\le2L\), again put \(H=\#\{l\}\). On the fixed packet
\[
 X_l\ \longmapsto\ b_l(p)=2\cos((p+2)\vartheta_l+\phi_l),
\]
where \(\vartheta_l\) is the argument of an Eisenstein integer generating a prime above \(l\), and \(\phi_l\) is determined by the finite old character. The formula follows from \(\Theta(\psi\Omega_p)\), including the weight normalization. Indeed \(\psi_\text{un}(\mathfrak l)\) is a fixed finite phase times the phase of the generator and the two conjugate terms are inverse at \(l\equiv1\bmod N\). The unit ambiguity in the generator is compensated by that finite phase, since \(6\mid p+1\). Systems agreeing on the restricted algebra give the same values. Each \(b_l(p)\) is real and bounded by two.

For all but \(O_N(P/H)\) integers in the dyadic interval, \(\sum_l b_l(p)^2\ge H\), in particular for a relative-density-one set of inert primes. To see this, fix one generator in an angular sector of width at most \(\pi/3\) for every \(l\) and an orientation of the prime above it. The angles \(\vartheta_l/\pi\bmod1\) for different rational primes have spacing \(\gg 1/L\): the imaginary part of the product of one generator with the conjugate of another is a nonzero multiple of \(\sqrt3/2\), and the generator lengths are at most \(\sqrt{2L}\). Collinearity would make the quotient rational, impossible for norms at distinct rational primes. Now
\[
   \sum_l b_l(t)^2=2H+2\Re\sum_l
             \exp(2i(t+2)\vartheta_l+2i\phi_l).
\]
The classical additive large sieve, in its dual form for separated frequencies, bounds the sum over all integers \(P<t\le2P\) of the square of the last exponential sum by \(O((P+L)H)\). This gives the exceptional count. Since \(H\gg_N P^{1/2}/\log P\), it is \(o(P/\log P)\); the same holds simultaneously for any fixed finite set of old packets, phases and coefficient conjugates.

At one of the remaining study primes apply \(\sum_l b_l(p)X_l\) to \(u\). Its eigenvalue on \(E\) is at least \(H\). For distinct primes the product is \(X_{ls}\); the diagonal is \(X_{l^2}+A_1\). From (5) and \(|b_l|\le2\) one obtains
\[
 \|Eu\|^2\ll_\varepsilon
        H^{-1}(1+L^{1+\varepsilon}/r)+L^{-1+\varepsilon}+L^{1+\varepsilon}/r .
\]
The chosen \(L\) gives \(O_\varepsilon(p^{-1/2+\varepsilon})\); use (4) on both sides of \(A_n\) to prove (2). The auxiliary primes estimate a classical orthogonal projection preserving the original marked numerator and its factor \(1/p\).

## A consequence for the actual denominators

For a Galois-stable union of the native packets the projector is defined over \(\mathbf Q\): Galois permutes its complete set of normalized classical eigensystems and all their old translates. The coefficients of the marked harmonic input lie in \(\delta\mathbf Q\), \(\delta^2=-3\), because the weights are integers and simultaneous field conjugation of the *values* of each divided harmonic difference negates it. Hence \(x_{n,c,p}/\delta\in\mathbf Q\). For sufficiently large \(p\) this number is \(p\)-integral; if the complete original first-precision test vanishes, its numerator in lowest terms is divisible by \(p\). For a nonzero such number its denominator is therefore \(\gg_{n,\varepsilon}p^{7/3-\varepsilon}\), or \(\gg_{n,\varepsilon}p^{5/2-\varepsilon}\) on the density-one set of (2). These denominators are prime to \(p\); the normalization at a nonunit \(n\) may introduce powers of primes dividing that fixed \(n\). If the number is zero there is no size inference. For individual coefficient fields the same product-formula statement uses the archimedean product and the actual places at which the numerator is divisible.

There is also a uniform choice of a finite list of indices on which to apply these estimates. At the fixed cusp the order of a nonzero member of the fixed \(W\) is bounded by the canonical degree of the curve, in its geometric cusp parameter. For sufficiently large \(p\) the first nonzero exponent remains nonzero on applying \(\theta\). Thus finitely many coefficient rows, independent of \(p\), have full column rank on \(\theta W\) over \(k\). Some corresponding maximal minor is a unit on the saturated classical CM lattice, by the equality of its reduction with \(\theta W\). In particular the same rows detect nonzero members of the classical space even when all the actual coordinates are divisible by \(p\). In a width-\(N\) parameter one can include all the finitely many fractional-index positions in that bound; for the particular projected \(M\) only integer indices survive. Indeed \(M\) is supported on \(n\equiv c^2\bmod180\), and every \(T_l,\ l\equiv1\bmod N\), preserves that Fourier support. Consequently if the classical projected form is nonzero and the first-precision marked test vanishes, some ordinary integer \(1\le n\le B_N,\ (n,30)=1\) has the denominator lower bound above.

No upper bound of smaller order for these full denominators is used here. A nonzero projection in characteristic zero alone would therefore not give the required nonzero reduction at the study prime.