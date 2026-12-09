# The two actual supersingular Jacobi recurrences and the local denominator lattice of the five fixed columns

Use the fixed data of R195, R201 and R204. In particular \(K=\mathbf Q(i)\), the two original old characters are \(a=\chi_{137}\circ N\) and \(c=\chi_{73}\circ N\), and both use the same rational old vector \(v\) on the algebra of discriminant three for \(y^2=x^3+3x\). Write
\[
 H_\lambda(z)=\sum H_{\lambda,n}z^n,\qquad
 H_{\lambda,n}=h_{\lambda,n}/n!,\qquad \lambda=a,c .
\]
Both constant terms vanish, and \(h_{\lambda,n}=0\) unless \(4\mid n\). Use the actual \(\kappa_*\)-normalized rational sequences in R204, before the change of variable by the native logarithm \(\mathfrak l\). The old constants lie in one fixed number field \(L\) containing \(K\). All statements about sufficiently large primes exclude the fixed bad denominators, the discriminant of \(L\), and the bad reduction of the old data. Valuations at \(\mathfrak P\mid p\) have \(v(p)=1\).

**1. The genuine two-slot recursion.** The undivided coefficients in R204 are finite linear combinations of
\[
 d_\lambda'{}^n(D_1^nD_2^n T)(O,O)
\]
with fixed coefficients; the fourth-root projection restricts \(n\) to multiples of four. Here \(D\) is the invariant derivation dual to \(dx/(2y)\) on \(E_1:y^2=x^3-x\) and \(T\) is a section of an external tensor product. For coherence label \(d'=1,3\), the two degrees \((e_1,e_2)\) and multiplier \(d_\lambda'\) are
\[
 a:\quad (3H_0^2/d',\,3H_0^2/d'),\ d';
 \qquad c:\quad (3H_0^2/d',\,H_0^2/d'),\ d'/i.
\]
The integer \(H_0\) is the fixed even level used to make the Gaussian theta coordinates in R201. In particular all degrees are even. Bilinearity permits expansion in products of actual one-axis sections. No modification of the old coefficient vector is made.

Let \(p=4w+3\) be inert. In the reduced-theta frame of the fixed even line of degree \(e\) use as a baseline the \(e\)-th power \(s_0\) of the reduced theta at a fixed nonzero two-torsion point \(P\), normalized to have \(s_0(O)=1\). Its divisor is \(e[P]\); \(eP=0\). Its factor of automorphy in the even theta structure is that of this degree line: the two-torsion character to the even power is trivial, as is the remaining standard sign to the even power. In particular \(s/s_0\) is an elliptic rational function regular at \(O\). The symmetric reduced frame at a two-torsion point is even about the origin, up to the constant chosen there. In the complex uniformization, \(F=D\log s_0\) has \(F(O)=0\) and
\[
       DF=-e x(z+P)+c_e
\]
for a fixed algebraic constant. This follows from the reduced theta and Weierstrass sigma logarithmic derivative identity; on the square lattice the weight-two almost-holomorphic lattice constant is zero. All translations, differential normalizations and constant rescalings used here are algebraic over a fixed extension. These identities may equivalently be used in the differential algebra obtained by adjoining \(F,s_0,s_0^{-1}\) to the elliptic rational functions, with \(Ds_0=Fs_0\). To verify reduction, take the localization of an integral Weierstrass model at functions regular and invertible at \(O\), enlarging the coefficient integers at finitely many fixed primes. All rational functions used and their derivatives belong to that localization and the derivation is integral there. Adjoin the two formal differential-algebra variables with the displayed derivative rules; evaluation at the origin on these integral iterates is defined by \(F(O)=0,\ s_0(O)=1\). This argument concerns undivided jets. It does not presuppose integrality of the Taylor series \(s\) in the additive logarithm coordinate.

On the reduced elliptic function field \(D^p=0\), since \(D^p\) is the Hasse multiple of the invariant derivation and \(p\) is supersingular. On the extended differential ring in characteristic \(p\), \(D^p\) is itself a derivation. For every section \(s\) in the same line,
\[
 D^p s=B s,\qquad B=D^ps_0/s_0,\qquad B(O)=0,\qquad
 DB=D^pF=e C_p.
\]
The last identity follows by differentiating \(B\), using Leibniz for \(D^p\) on \(Fs_0\). The vanishing at the origin uses the parity of \(s_0\) and odd \(p\), an identity already in characteristic zero. For the constant, \(C_p=-D^{p-1}x\) is unchanged by the translation by \(P\). Indeed the Hasse-zero invariant form \(\omega\) is an exact differential in the function field over the perfect residue field; choose \(dz=\omega\). The Cartier formula is \(\mathcal C(f\,dz)=(-D^{p-1}f)^{1/p}dz\). Direct calculation of \(\mathcal C(x\,dx/(2y))\) gives the coefficient of \(x^{p-1}\) in \(x(x^3-x)^{(p-1)/2}\) times \(\omega\). The polynomial has degree less than \(2p-1\). Thus
\[
 C_p=(-1)^{w+1}{2w+1\choose w}\in\mathbf F_p^\times.
\]
It follows for all \(k\ge1\) that \(D^{p+k}s(O)=keC_pD^{k-1}s(O)\pmod{\mathfrak P}\); for \(k=0\) the left side is zero. Multiply the two recursions before summing the complete old coefficient vector. Since \(p+1\) is a multiple of four, \((d_\lambda')^{p+1} e_1 e_2\) has the same residue for both coherent labels at fixed \(\lambda\), namely \(9H_0^4\) for \(a\) and \(3H_0^4\) for \(c\). The old coefficients are carried unchanged. With \(C_{\lambda,p}=C_p^2 H_0^4(9\ \text{or}\ 3)\) according as \(\lambda=a,c\), this proves
\[
 h_{\lambda,p+k}\equiv k^2 C_{\lambda,p}h_{\lambda,k-1}\pmod{\mathfrak P}.
                                                               \tag{1}
\]
The case \(k=0\) means zero. Iterating (1) and using \((mp+k)!/p^m\equiv(-1)^m m!k!\pmod p\) gives, for \(0\le m,k<p\),
\[
 p^m H_{\lambda,mp+k}\equiv (-C_{\lambda,p})^m {k\choose m}
                                      H_{\lambda,k-m}\pmod{\mathfrak P},
                                                               \tag{2}
\]
with the right side zero when \(k<m\). For instance if \(n_\lambda\) is the first nonzero coefficient of this fixed series, then for all sufficiently large inert primes its first nonintegral Taylor coefficient is precisely \(n=p+n_\lambda+1\), of valuation \(-1\). More generally at \(n=n_\lambda+m(p+1)\), \(0\le m<p-n_\lambda\), it has valuation \(-m\). Here \(n_\lambda<\infty\) follows for the two actual rows from the simultaneous nonvanishing in R204; only the fixed prime divisors of this coefficient were additionally excluded. The vanishing statements include every missing fourth-root mode. Replacing \(H(z)\) by \(H(uz)\), \(u\in\mathbf Z[i]\) a local unit, inserts the multiplier \(Nu\) in \(C_{\lambda,p}\) and \(u^{k-m}\) on the low coefficient. This uses the actual residue Frobenius \(u^p=\bar u\); it is not valid for an arbitrary old coefficient in \(L\).

There is also a bound at all depths. On the rational elliptic subring described above \(D^p\) carries integral elements into \(p\) times that subring. Consequently \(D^n f(O)\) for an integral rational function there is divisible by \(p^{\lfloor n/p\rfloor}\). For \(n\ge2\), the coefficient of \(z^n\) in \(\log s_0\) has valuation at least \(\lfloor(n-2)/p\rfloor-v_p(n!)\), and odd coefficients vanish. For even \(n\ge2\),
\[
 v_p(n!)-\lfloor(n-2)/p\rfloor+1/(p-1)\le pn/(p^2-1).
\]
For \(n<p^2\), the difference of the first two terms before \(1/(p-1)\) is at most zero unless \(n\equiv0,1\bmod p\); the smallest positive even \(n\) with a difference of one is \(p+1\), giving equality. For \(n\ge p^2\) the difference is at most \(1+n/[p(p-1)]\), which gives the inequality directly for \(p\ge7\). Expand the exponential: each positive logarithm factor of degree \(n\) pays at most \(pn/(p^2-1)-1/(p-1)\); its multiplicity denominator \(k!\) costs at most \(k/(p-1)\). The corresponding bound on \(s/s_0\) follows from \(v_p(n!)-\lfloor n/p\rfloor\le n/[p(p-1)]\). Multiplying these two series gives
\[
 v_\mathfrak P(D^ns(O))\ge v_p(n!)-pn/(p^2-1),\qquad
 v_\mathfrak P(h_{\lambda,n})\ge
 \max(0,\,\lceil 2v_p(n!)-2pn/(p^2-1)\rceil).                 \tag{3}
\]
In particular the coefficient denominator of \(H_{\lambda,n}\) has valuation at most \(n/(p+1)+O(1+\log_p n)\), by Legendre's factorial formula. Relative to \(n/(p-1)\), the saving \(2n/(p^2-1)\) has a convergent prime-weighted sum after division by \(n\). Formula (2) documents the actual first obstruction to treating the two-slot series as integral in the supersingular additive coordinate.

**2. Every first normalized row of the native shifted matrix.** Keep the five columns of R204, each with shifts \(X^s,\ 0\le s\le L_0\). Denote their number by \(N=5(L_0+1)\), the upper row cutoff by \(J\). The four series in addition to 1 are
\[
 Y_{\lambda,j}(X)=\sum_{n>0,\;4\mid n}
 \frac{H_{\lambda,n}u^n}{(b^n-1)^j}\mathfrak l(X)^n,\qquad
 \lambda=a,c,\quad j=1,2 .
\]
The dilation \(b\ge2\) is an integer and \(u\in\mathbf Z[i]\). The normalized entries at row \(i\) and shift \(s\) are \((i!/s!)[X^{i-s}]Y_{\lambda,j}\) when \(i\ge s\), zero otherwise. Each exact square normalized minor uses \(\prod i!/\prod s!\) only once. Outside the fixed bad set the logarithm \(\mathfrak l(X)=\sum B_nX^n/n\) is strict integral at all inert primes. Indeed \(B_{p^{2j}}=p^{2j},B_{p^{2j+1}}=0\), and coprime multiplicativity supplies the assertion at every index. We first analyze the ordinary coefficient matrix at such an inert prime before reinstating the factorial row normalization.

Suppose \(J<p^2\). Let \(E=\max_{0<n\le J,\,4\mid n}v_p(b^n-1)\), using zero for the empty set. Define integral scalars \(w_{j,n}=p^{jE}/(b^n-1)^j\) on these positive indices, and define their residue to be zero on other indices. Write \(i=Ip+i_0,\ s=Sp+s_0\), \(0\le i_0,s_0<p\). To find the residue of the normalized entry multiply its column by \(p^{jE}\). If \(i_0<s_0\) its residue is zero: the \(n!\) in the denominator has valuation at most \(I-S-1\). Otherwise put \(m=I-S,\ k=i_0-s_0\). For \(i\ge s\) the result is the following finite expression, with all quantities reduced at the chosen place:
\[
 \frac{(-1)^m I!i_0!}{S!s_0!}
 (-C_{\lambda,p}Nu)^m
 [X^k]\sum_{q=m}^k w_{j,mp+q}\binom qm
             H_{\lambda,q-m}u^{q-m}\mathfrak l(X)^q .             \tag{4}
\]
The convention on \(w_{j,n}\) deletes the \(n=0\) term including when \(m=k=0\). To prove (4), in the coefficient of \(X^{mp+k}\) only \(n=mp+q,\ 0\le q\le k\), can meet the largest allowed factorial valuation \(m\). Use \(\mathfrak l(X)^{mp}=X^{mp}(1+O(X^p))\bmod p\), then (2) and the unit \((i!/s!)p^{-m}\) from Wilson's theorem. The congruence with a factor \(Nu\) is valid also when \(p\mid u\), by polynomial identity, including the usual \(0^0=1\) convention. There is no power \(p^{-m}\) missing from the denominator table: the \((i!/s!)\) already supplies it with the opposite sign in its valuation. Formula (4) gives every row, including all resonant frequencies and old vanishing directions, from fixed low coefficients. In particular for a given set of rows the residue rank of the column-cleared matrix can be computed by finite linear algebra; deciding an entire Smith vector from that one rank would require the higher digits. The constant block has its original unit pivots.

**3. Exact negative part at the large resonance primes.** For any matrix \(A\) over the fraction field of the local valuation ring \(\mathcal O\), let its denominator module be
\[
             (\mathcal O^{J+1}+A\mathcal O^N)/\mathcal O^{J+1}.
\]
This measures all the negative invariant factors of the full matrix. Restricting to prescribed rows gives the corresponding reduced module and can lose length. Consider now *any* sufficiently large good rational \(p>J\), split or inert, and a place of \(L\) above it. Then all factorials involved and the denominators of all the native logarithm coefficients through \(J\) are units, independent of its formal-group height. The undivided \(h_{\lambda,n}\) are integral. Thus the factorial row and column normalizations do not affect any of the local invariant factors. If \(p\mid b\), there are no poles. Otherwise write \(d=\operatorname{ord}_p(b)\), \(r=\operatorname{lcm}(d,4)\). If \(r>J\) all columns are integral. If \(r\le J\), put \(e=v_p(b^r-1)>0\). The only possible singular terms have \(n=hr,\ 1\le h\le J/r\) and \(v_p(b^{hr}-1)=e\), since \(h<p\). Thus modulo the integral lattice it suffices to retain for every \(s,\lambda,j\)
\[
 \sum_{1\le h\le (J-s)/r}
 (b^r-1)^{-j}[h]_{b^r}^{-j}H_{\lambda,hr}u^{hr}
                         X^s\mathfrak l^{hr},\quad
 [h]_q=1+q+\cdots+q^{h-1}.                                    \tag{5}
\]
In particular this is a finite exact Smith algorithm requiring only the actual resonant coefficients: reduce \((b^r-1)^2\) times these vectors modulo \(p^{2e}\). Diagonalize this matrix over \(\mathcal O/p^{2e}\). A diagonal pivot of valuation \(d'<2e\) contributes a negative invariant factor \(-(2e-d')\). A zero pivot contributes none. Column terms regular at the place disappear already in (5). For an individual row minor use its own rows in this procedure; the module length bounds the negative valuation of its determinant but does not generally equal it.

On the entire single-resonance interval \(J/2<r\le J\) the negative part has the closed form
\[
 \begin{gathered}
 M_p=\max\{0,\,2e-\min_\lambda v_\mathfrak P(h_{\lambda,r})
                         -r v_\mathfrak P(u)\},\\
       -M_p\ \text{with multiplicity }\ 
            q_r=\min(L_0+1,J-r+1)\quad\text{if }M_p>0.          \tag{6}
 \end{gathered}
\]
Take valuations of vanishing coefficients to be infinite and \(M_p=0\) when both vanish. For each shift all four columns are scalars times the same \(X^s\mathfrak l^r\) modulo the integral lattice. Their scalar denominators generate the single fractional ideal specified by their minimum valuation. The minimum over \(j\) is attained at \(j=2\). The \(q_r\) vectors have distinct leading orders \(r,\ldots,r+q_r-1\), with coefficient one. Their matrix in those rows is triangular with unit diagonal and they are a primitive summand. This proves (6) even with absent old labels or with \(p\mid Nu\). Replacing four singular columns by one column per shift is legitimate here because the complete old coefficients were summed before taking the minimum. At a smaller rank of projection to the rows of a selected nonzero minor the loss must be recomputed by (5).

There is a uniform global sharpening of the *available* clearing number. The exact index restriction gives
\[
 Q^*_{b,J}=\mathrm{lcm}_{1\le h\le\lfloor J/4\rfloor}(b^{4h}-1),
 \qquad
 \log Q^*_{b,J}=\frac{3}{4\pi^2}J^2\log b+O(J\log(2J)\log b).
                                                               \tag{7}
\]
This is a valid common clearing integer, without any assertion that every old coefficient on a resonant label is nonzero. To verify (7), for \(B=b^4,\ M=\lfloor J/4\rfloor\) the lcm equals \(\prod_{d\le M}\Phi_d(B)\). For an odd prime dividing \(B^k-1\), its contributions start at its order \(f\) and then accumulate at \(f p^j\), by lifting the exponent; the analogous 2-adic calculation starts at \(1,2,4,\ldots\). Their sum is the largest valuation attained up to \(M\). Also \(\log\Phi_d(B)=\phi(d)\log B+O(1)\) by Möbius inversion and the convergent sum of \(|\log(1-B^{-k})|\); the ordinary totient summatory formula gives (7). Possible improvements dependent on the individual labels are exactly those accounted for locally by (5). The contribution of all \(p\le J\) to \(\log Q^*\) is \(O(J^2\log b/\log(2J)+J)\): for odd \(p\nmid b\), the valuation of this lcm times \(\log p\) is at most \((p-1)\log b+\log J\), using the order of \(b\bmod p\) before imposing the fourth-root restriction. The prime 2 has bound \(O(\log b+\log J)\) by the 2-adic lifting formula. Summing uses \(\#\{p\le J\}\ll J/\log(2J)\). Thus the large incompatible places \(p>J\), where factorials give no local gain, account for the whole leading quadratic logarithm of this common number.

There is a matching lower-order warning for the actual full lattice, independent of a chosen nonzero minor. Suppose \(J\ge 5(L_0+1)-1,\ J\asymp L_0+1,\ |u|\le C(J+1)\) with \(u\ne0\), and \(b\ge J^{C_1}\) for a sufficiently large fixed \(C_1\). Take \(d\) divisible by the fixed \(8(p_0-1)\) of the simultaneous high-weight result in R204, with \(J/2<d\le3J/4\). Then \(h_{\lambda,d}\ne0\) and \(q_d=L_0+1\) except possibly for bounded \(J\). In the product of the \(\Phi_d(b)\) over these \(d\), every prime \(p>J\) has \(\operatorname{ord}_p(b)=d\), with no overlap across distinct \(d\). Its valuation is exactly the \(e\) of (6) because \(4\mid d\). The contribution of the small primes to this product is at most their contribution to \(\log Q^*_{b,J}\): indeed each \(\Phi_d(b)\) used is a divisor factor of some \(b^{4h}-1\) with \(4h=d\), and the cyclotomic product over these \(d\) divides the full lcm, as is also clear prime by prime from the exponent calculation for (7). Meanwhile \(\sum_d\phi(d)\gg J^2\) on that fixed progression, by \(\phi(Mk)\ge\phi(M)\phi(k)\) and the totient summatory estimate. Therefore these genuinely single-resonant primes have total \(\sum e\log p\gg J^2\log b\).

For each fixed \(d\), positive valuations of either one nonzero original \(h_{\lambda,d}\), summed over all such places with the normalized number-field weights, cost at most \(O(d\log(2d))\). Indeed the undivided jets are integral off a fixed set, have fixed-denominator exponential cost there and Archimedean norm \(O(C^d d!)\) at every embedding by R204. For the \(u\)-term the prime supports indexed by these distinct \(d\)'s are disjoint, so their total contribution before the shift multiplicity is at most \(J\log |N_{K/\mathbf Q}u|=O(J\log J)\). Summing (6), then choosing the fixed \(C_1\) large enough to dominate the coefficient costs, gives a lower bound \(\gg(L_0+1)J^2\log b\) for the logarithmic size of the denominator module at this subset of places of the full shifted matrix. It does not furnish a lower bound for every prescribed scalar minor. Nor does it apply to the slowly growing small bases in the weighted prime selection of R32. It distinguishes a genuine cyclotomic cost from the characteristic-\(p\) recurrence at \(p<J\). There is no deduction of horizontal nonvanishing from either (2) or (6).

The usual-group results R57.15 and R57.79 at an inert study prime use two separate tame auxiliary primes \(s,\ell\equiv-1\bmod1244\), \(p^a\mid(s+1,\ell+1)\). Their two-angle logarithmic derivative is the original *positive Robert function* on those two tame torsion grids. The study prime is distinct from both grid primes. Formula (1) above derives instead from the actual two Jacobi slots of R201 at the study characteristic; it is unconditional. No comparison identifying those mixed auxiliary derivatives with a change in valuation of (1) has been used.


## Root review

The root read all 18,696 bytes at actual blob 7f2f62aa6d20dc7e9776ec3341b4423448066e83 and checked the Cartier exponent, even theta frame, Wilson signs and original shifts. The global reviewer independently derived the two-slot first-layer recurrence. The large-b lower bound concerns the full matrix denominator module; restriction to a selected minor can lose length. No usual-group vanishing hypothesis is imported into the unconditional Jacobi recurrence.
