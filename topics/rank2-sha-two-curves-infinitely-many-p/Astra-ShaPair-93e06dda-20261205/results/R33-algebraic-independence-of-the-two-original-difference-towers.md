# R33. Algebraic independence of both original towers of divided germs on every finite elliptic cover

**Proved intermediate result.** Use the two actual Robert derivatives \(f_d=D\log R_d\) of [053b R6](../../Astra-ShaPair-053b0974-20261205/results/R6-first-division-moment-formula.md) on \(E:y^2=x^3-x\), with their original signed residues. Let \(E(\mathbf C)=\mathbf C/\Lambda\) in the invariant coordinate \(z\). Fix a positive integer \(b>1\) congruent to \(1\) modulo a common multiple \(N\) of all their marking orders. Let \(\sigma h(z)=h(bz)\), \(\Delta=\sigma-1\), and let \(Y_{j,d}\) be the unique centered solution of \(\Delta^jY_{j,d}=f_d\). For every \(r\ge1\) the full collection
\[
          \{Y_{j,137},Y_{j,219}:1\le j\le r\}
\]
is algebraically independent over the union \(K\) of the fields of meromorphic functions on \(\mathbf C\) periodic for a finite-index sublattice of \(\Lambda\). Under the simultaneous usual-primary failure and at the primes of a common dilation in R32, four further algebraically independent functions are integral in addition to the four supplied by unconditional rank two. Quantitative determinant or height bounds implying an arithmetic contradiction are still needed.

## The two fixed meromorphic rows

Each \(f_d\) is even, vanishes at the origin and has simple poles at a nonempty finite set \(D_d\) of nonzero torsion points. The two polar sets are disjoint. These are the actual translated \(2\sum_b\gamma_b(y/x)(P_b+Z)\) of 053b R6: the translates have their two possible poles at \(-P_b,T_0-P_b\) with \(T_0=(0,0)\). For every retained Jacobi term the numerator defining \(P_b\) is a unit modulo every Gaussian prime over \(d\). Thus its odd annihilator is \((d)\), also after sign change or translation by \(T_0\). The odd annihilators distinguish the two rows, even after repeated poles within one row are combined. Neither row is constant: the actual \(D^2 f_d(0)\) in 053b R6 (1) is proportional to the nonzero \(L(\bar\psi_d^3,3)\), whose Euler product is absolutely convergent in the unitary normalization at \(3/2>1\). Thus each row has a surviving simple pole with nonzero residue. The same properties follow directly from the complete fixed products in [4ec5 R6, (2)–(4)](../../Astra-ShaPair-4ec5e805-20261203/results/R6-one-fixed-rational-coleman-unit-and-minimum-mellin-order.md).

As in [R32](R32-small-common-dilations-for-integral-original-divided-germs.md), the actual solutions are the meromorphic functions
\[
 Y_{j,d}(z)=\sum_{k=j}^{\infty}\binom{k-1}{j-1}\, f_d(z/b^k).
\]
The tail converges normally on compacts away from the finite set of terms with a possible pole there. Their positive-degree Taylor coefficients are \([z^n]f_d/(b^n-1)^j\), and their constant terms vanish. Consequently \(\Delta Y_{1,d}=f_d\) and \(\Delta Y_{j,d}=Y_{j-1,d}\) for \(j\ge2\).

The map \(\sigma\) is an automorphism of \(K\): substitution by \(b\) preserves the periodicity property, and \(h(z/b)\) is periodic for \(b\Lambda'\) if \(h\) is periodic for \(\Lambda'\). The meromorphic germs at \(0\) invariant under \(\sigma\) are just \(\mathbf C\), by comparing Laurent coefficients and \(b^n\ne1\) for every nonzero integer \(n\). The same comparison shows that the constant Laurent coefficient of \(\Delta h\) is zero for every such germ \(h\).

## Nonzero residues at arbitrarily deep lifts of the same old pole

Take a nonzero complex linear combination \(f=c_{137}f_{137}+c_{219}f_{219}\). Choose a pole \(P\) of a row whose coefficient is nonzero. Its residue \(R\) for \(f(z)\,dz\) is nonzero because the two supports are disjoint. Pick a lift \(t\in P+\Lambda\) outside \(b(P+\Lambda)\), possible since \(bP=P\) on \(E\) and \(b\Lambda\) is a proper sublattice. At \(z=b^nt\), \(f(z/b^k)\) for \(1\le k\le n\) has the pole \(P\) and residue \(b^kR\). None of the terms \(k>n\) has a pole there: if \(t/b^{k-n}\) reduced to any pole \(P'\), multiplication by \(b^{k-n}\) on all old points would give \(P'=P\). That would imply \(t\in b(P+\Lambda)\). Hence
\[
 \operatorname{Res}_{z=b^nt}\big(c_{137}Y_{1,137}+c_{219}Y_{1,219}\big)\,dz
              =R\sum_{k=1}^n b^k .
\]
These residues take infinitely many values. Every function in \(K\) has only finitely many residues on the plane by periodicity and compactness of its period quotient. If \(f=\Delta g\) for \(g\in K\), then \(c_{137}Y_{1,137}+c_{219}Y_{1,219}-g\) would be invariant and constant as a germ and hence identically as a meromorphic function. This contradicts the residues. The two \(f_d\) are thus linearly independent over \(\mathbf C\) in \(K/\Delta K\).

## Additive difference extensions and the higher towers

Let \(L\) be any \(\sigma\)-invariant subfield of the meromorphic germ field on which \(\sigma\) is an automorphism and which contains \(\mathbf C\). If \(a_1,\ldots,a_m\in L\) are linearly independent over \(\mathbf C\) modulo \(\Delta L\), and actual meromorphic germs \(y_i\) satisfy \(\Delta y_i=a_i\), then the \(y_i\) are algebraically independent over \(L\). Indeed suppose the first algebraic adjunction occurs at \(y_s\), over \(L'=L(y_1,\ldots,y_{s-1})\). The extension \(L'(y_s)/L'\) is finite in characteristic zero and stable under both \(\sigma\) and its inverse, since \(\sigma y_i=y_i+a_i\). The normalized trace \(g\in L'\) of \(y_s\) has \(\Delta g=a_s\). For each independent variable \(y_i\) of \(L'/L\), its partial derivative commutes with \(\sigma\) since the translation amounts \(a_i\) belong to \(L\). Hence \(\partial g/\partial y_i\) is invariant, thus constant \(c_i\in\mathbf C\). In characteristic zero \(g-\sum_{i<s}c_i y_i\) belongs to \(L\). This makes \(a_s-\sum_{i<s}c_i a_i\) a difference in \(L\), a contradiction.

Apply this with \(L=K\) and the two old \(a_i=f_i\). For the induction write \(K_j=K_{j-1}(Y_{j,137},Y_{j,219})\), with \(K_0=K\), after proving the two new germs independent over \(K_{j-1}\). If \(\sum_d c_dY_{j,d}=\Delta g\) in \(K_j\), differentiate with respect to each of its two new variables. Its partial derivative commutes with \(\sigma\) because \(\Delta Y_{j,d}\in K_{j-1}\). This gives \(c_d=\Delta(\partial g/\partial Y_{j,d})\) as an identity of actual meromorphic germs. Taking the constant Laurent coefficient forces \(c_d=0\). The additive-extension argument now applies to the next two primitives. This proves algebraic independence at every finite height without a quantitative zero estimate.


The entire additive-extension argument above is included so that no external difference-algebra conjecture or unverified preprint theorem is needed. Algebraic independence has been proved for the actual meromorphic solutions, over every finite elliptic covering field; it has not been substituted for a uniform Padé zero estimate or an arithmetic determinant bound.


## Fixed registered source versions

The complete signed pole divisor and old marking used above are [a091 R17](../../Astra-2Sha-a091f83b-20261203/results/R17-exact-weil-evaluation-of-the-two-original-robert-divisors.md), commit ceeab22f64d731f11546d9f732c84b9f3a89e42f. The two actual derivative functions and their nonzero second derivatives are 053b R6, commit 1c4c43efba5ba369a493347f953430250ea39acb; the fixed Robert products are 4ec5 R6, commit 119d0638ea05bfd790c5c394cc003e88db9a684e. The integral common-dilation assertion is R32, commit 46fab499cfa58a69cb87482e519ea0d18d93b64f. None of these references is used to assume a nonzero original quadratic Mellin coefficient at infinitely many primes.
