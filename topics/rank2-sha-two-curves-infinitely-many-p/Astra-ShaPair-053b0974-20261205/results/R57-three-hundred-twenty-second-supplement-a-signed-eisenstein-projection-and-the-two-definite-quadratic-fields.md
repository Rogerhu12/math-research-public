# A signed Eisenstein projection and the two definite quadratic fields

R57 Supplement 322. Use the weight, period and unaveraged trace of [R320](R57-three-hundred-twentieth-supplement-two-integral-eisenstein-projections-for-the-original-angular-and-central-positions.md). In particular \(g=\mathrm{AI}(\psi_1^{2p+3})\), \(w=2p+2\), \(k=w+2\), \(M=32(2\cdot3\cdot73\cdot137)^4\). The two tests are \((e,r)=(2,2p-1),(p+1,1)\), with \(m=w-e,\ t=m+1\). The even primitive \(\chi_s\) have \(s=1,3,137,219\) in that order. For each \(s\), let \(\eta_s\) be the primitive character inducing \(\xi\chi_s\), where \(\xi=\chi_{-4}\). Its field is \(F_s=\mathbf Q(\sqrt{-s})\). Its conductor \(Q_s\) is respectively \(4,3,548,219\). For the standard positive exponential in the primitive quadratic Gauss sum,
\[
 \tau(\eta_s)=i\sqrt{Q_s},\qquad \tau(\chi_s)=\sqrt{q_s},\qquad
 \tau(\eta_s)\tau(\chi_s)=2is .
 \tag{1}
\]

Define \(G_{h,s}=L(1-h,\eta_s)/2+
\sum_{n\ge1}(\sum_{d\mid n}\eta_s(d)d^{h-1})q^n\) for positive odd \(h\). Put
\[
 H_s=\prod_{\ell\mid M}(1-V_\ell U_\ell)G_{1,s},\qquad
 E_{r,s}=\sum_{\substack{a\mid\operatorname{rad}M\\(a,Q_s)=1}}
 \mu(a)\eta_s(a)(M/(Q_sa))^r G_{r,s}((M/(Q_sa))z).
 \tag{2}
\]
Use the distinct prime factors in the product. In particular \(2\) occurs in the sum over \(a\) when \(Q_s\) is odd. Both factors have character \(\eta_s\). Their levels divide \(M\) by the tame degeneracy construction. Their coefficients at positive indices are integral. To check the constant even when the weight varies, put \(P(T)=\sum_{a=1}^{Q_s}\eta_s(a)T^a\). Since \(P(1)=0\), \(P(T)/(1-T^{Q_s})\) is regular over \(\mathbf Z[1/Q_s]\) at \(T=1\). Applying \((T\,d/dT)^j\) and evaluating at \(1\) gives \(L(-j,\eta_s)\), by the generalized Bernoulli generating function. Hence these constants are integral away from \(2Q_s\).

Form the same integral Rankin–Cohen bracket and full trace to level 32, and define its scalar by
\[
 e_g\operatorname{Tr}_{M/32}[H_s,E_{r,s}]_e=\Lambda_{s,e}g.
\]
All residue classes in this construction can be seen in the primitive Eisenstein sum. Complete the primitive lower rows by \(2L^{(M)}(r+2v,\eta_s)\), where \(v\) is the analytic convergence variable. This gives precisely \(M\mid c,\ (d,M)=1\), with coefficient \(\eta_s(d)\), and the factor \(y^v(cz+d)^{-r}|cz+d|^{-2v}\). For primes dividing \(Q_s\), \(\eta_s(d)\) is already zero on all excluded classes of \(d\). At the other primes ordinary inclusion–exclusion produces exactly the sum in (2). Fourier inversion of the residues of \(d\) modulo \(Q_s\) uses \(\tau(\eta_s)\). Thus at \(v=0\) the completed holomorphic factor is \(b_{r,M,s}E^*_{r,M,\eta_s}\), with
\[
 b_{r,M,s}=(r-1)!\,M^r L^{(M)}(r,\eta_s)/
                      ((-2\pi i)^r\tau(\eta_s)).
\]
For \(r=1\) the periodic \(d\)-coefficient has zero mean, since \(\eta_s\) is a nontrivial primitive odd character and the additional excluded moduli are coprime to \(Q_s\). The Poisson continuation, its cusp growth bound and the seed unfolding of the preceding note therefore apply verbatim, with all differentiated \(y^v\) terms retained until specialization. The denominator \(L^{(M)}(1,\eta_s)\) is nonzero by the imaginary quadratic class number formula. Equivalently it equals \(2\pi h_s/(w_s\sqrt{Q_s})\) times the deleted unit factors, where \(w_s=|\mathcal O_{F_s}^{\times}|\).

At \(\ell\nmid M\) the positive-index coefficients in the first slot are those of \(1\boxplus\eta_s\). The two numerator factors of the resulting series at \(t+v\) are \(L^{(M)}(g,t+v)\) and \(L^{(M)}(g\otimes\chi_s,t+v)\), since \(g\otimes\xi=g\) there. The denominator is \(L^{(M)}(r+2v,\eta_s)\). At \(\ell\mid M\) the series has factor one, by the complete depletion in the first slot. Inserting \(b_{r,M,s}\) cancels the denominator. Relative to the square formula, the remaining exact changes are the replacement of its two twisted periods by \(P_{1,m}P_{s,m}\) and the replacement of \(1/\tau(\chi_s)^2\) by \(2i/(\tau(\eta_s)\tau(\chi_s))=1/s\). In the notation \(D_{s,t}\) for the full product of deleted primitive inverse Euler factors this proves
\[
 \boxed{\ \Lambda_{s,e}=
 -\frac{(\Omega_g^+)^2}{\langle g,g\rangle_{32}}\,
 \frac{M^r}{2^k s\binom we}\,
 D_{1,t}D_{s,t}P_{1,m}P_{s,m},\qquad
 s\frac{\Lambda_{s,e}}{\Lambda_{1,e}}
 =\frac{D_{s,t}P_{s,m}}{D_{1,t}P_{1,m}}.\ }                 \tag{3}
\]
The reference, the binomial factors and all the displayed old Euler factors are units at every sufficiently large study prime by the preceding note and R308. Thus the signed projection reads the target integrally with its *original* valuation. This includes zeros without division by any target value. In particular the original failure would place both indicated coefficients of both target labels in \(p^4\mathbf Z_p\).

## The central kernel on the original two fields

The choice of the odd characters in (2) identifies the definite quadratic fields in the central computation. The exact weight-one identity at level \(Q_s\) is
\[
 G_{1,s}(z)=\frac1{w_s}\sum_{[I]\in{\rm Cl}(F_s)}
                  \sum_{x\in I} q^{N(x)/N(I)}.                         \tag{4}
\]
Here take one integral ideal in each ideal class. A nonzero \(x\) maps to the integral ideal \((x)/I\) in the inverse class, with exactly \(w_s\) preimages. Unique factorization of ideals gives \(\zeta_{F_s}(t)=\zeta(t)L(t,\eta_s)\), which proves the asserted positive-index terms. The constant is \(h_s/w_s=L(0,\eta_s)/2\). Thus (4) uses all ideal classes with a common unit weight, including for \(s=137,219\).

Insert (4) into both slots of (2) at \(e=p+1,r=1\). For each \(a,[I],[J]\), write \(b=M/(Q_sa)\), \(X=Nx/NI\), \(Y=bNy/NJ\). The first slot retains precisely the nonzero \(x\) with \((X,M)=1\). The full central coefficient is the unaveraged trace of the sum of the following theta kernels:
\[
 \frac{\mu(a)\eta_s(a)b}{w_s^2}
 \sum_{\substack{x\in I,\,y\in J\\ (X,M)=1}}
 \left(\sum_{j=0}^{p+1}(-1)^j\binom{p+1}{j}^2 X^jY^{p+1-j}\right)
 q^{X+Y}.                                                               \tag{5}
\]
The binary norm planes have real dimension two. In the metric for \(X+Y\) the two radial Laplacians take \(X^j\) and \(Y^j\) to \(4j^2X^{j-1}\) and \(4j^2Y^{j-1}\). The adjacent terms therefore cancel and the polynomial in (5) is harmonic. This is a weighted quaternary theta kernel. Its rational quadratic form is \(1/NI\) times the reduced norm of
\[
 D=F_s\oplus F_s\,\mathbf j,\qquad
 \mathbf j^2=-bNI/NJ,\qquad \mathbf j z=\bar z\mathbf j .
\]
Changing ideal representatives leaves their actual norm lattice unchanged under the scaling of both the ideal and its absolute norm.

There is an exact local deletion after projecting to \(g\). We take the Petersson functional on each individual kernel **at a common sufficiently small subgroup** before using linearity; the individual lattices need not separately have level \(M\) and trivial character. Indeed the finite lattice and residue test functions are locally constant of compact support. Their vectors in the Weil representation have open stabilizers, and there are only finitely many for each fixed \(p\). Intersect their stabilizers and the fixed level subgroup. Passing to this finite cover multiplies the integral of the full sum against the pullback of \(g\) by just the index. Equivalently average the vectors over the level subgroup first and then take the integral. For the classical integral this can be seen by the upper-unipotent and Fourier transformations of the theta sum (Poisson summation), or by the adelic theta realization: the finite right translates act on the Schwartz vector, and strong approximation for \({\rm SL}_2\) identifies the quotient by the common open compact with the corresponding congruence quotient of the upper half plane. All terms have the same archimedean weight. In particular one may average at a single odd prime before evaluating the linear functional. Suppose \(D\) is division at some odd prime \(\ell\). Since \(g\) is unramified at \(\ell\), its Petersson functional averages the Schwartz vector at \(\ell\) over \(\mathrm{SL}_2(\mathbf Z_\ell)\). That average is zero. Indeed, write the local division algebra as \(K\oplus K\mathbf j\) with \(K/\mathbf Q_\ell\) unramified quadratic, \(\mathbf j^2=\ell u\) and \(u\) a unit. Its reduced norm has valuations of opposite parity on the two summands. Reduced norm is onto \(\mathbf Q_\ell^\times\) since norms of the unramified extension contain all units and the valuation of \(N\mathbf j\) is one. Thus the extra rational scalar \(1/NI\) is removed by a local linear similitude. For the norm in these coordinates the set where it is integral is \(L=\mathcal O_K\oplus\mathcal O_K\mathbf j\). For the conductor-zero additive character its dual under the polar form is \(L^\#=\mathcal O_K\oplus\ell^{-1}\mathcal O_K\mathbf j\), a strict enlargement. If a Schwartz function were invariant under the stated compact group in the Weil representation, upper unipotents would force its support into \(L\). Fourier transform also preserves the invariant line of any such vector, up to the Weil scalar, hence its Fourier transform is supported in \(L\) as well. This forces invariance of the original function under translations by \(L^\#\), incompatible with nonempty support in \(L\). This argument applies to every finite old residue condition of (5), including depletion. Moving a compact element from the theta kernel to the spherical cusp form in its Petersson integral is the ordinary change of variables in the adelic theta integral. The Weil upper unipotent and Weyl-element formulas used here are respectively multiplication by the additive character of the norm and Fourier transform for the polar form.

The positive definite algebra is ramified at infinity. If it has no odd ramified prime, parity of its ramification set gives exactly the rational Hamilton algebra of discriminant \(2\). Thus (5) followed by projection keeps only possible Hamilton contributions of the two fields \(\mathbf Q(\sqrt{-137})\) and \(\mathbf Q(\sqrt{-219})\), retaining their complete ideal-class labels. The finite sums and the relative normalization between the two output labels in (3) are exact. The weighted sum on these remaining lattices may still vanish modulo \(p^4\). A lower bound on one labelled sum as \(p\) varies remains open.
