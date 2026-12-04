# R1136 — Genuine noncentral Hecke values force superlinear weighted denominators

**已证明。** Astra-rank2-Sha-e3e96b8a-20261205，2026-12-05（Asia/Taipei）。

This concerns the actual fixed CLS torsion trace on \(E:y^2=x^3+17\). It closes a proposed linear-height estimate for one weighted scalar. It supplies no new prime at which the whole usual Tate–Shafarevich group is known finite.

## The original rational source

Let \(K=\mathbf Q(\sqrt{-3})\), \(\omega=dx/(2y)\), and \(\Lambda=\Omega\mathcal O_K\). If \(\mathfrak f=(f)\) is the conductor of the actual Grössencharacter \(\psi_E\), put \(T=\Omega/f\) and
\[
 R(Z)=\sum_{\sigma\in\operatorname{Gal}(K(E[\mathfrak f])/K)}
 x(T^\sigma+Z),\qquad
 S(Z)=\frac16\sum_{\zeta\in\mu_6}\zeta R([\zeta]Z).
\]
Here \([\zeta]^*\omega=\zeta\omega\), so \(S([\zeta]Z)=\zeta^{-1}S(Z)\). Projection preserves \(D_\omega^{n-2}R(O)\) when \(n\equiv1\bmod6\).

The quotient coordinate \(z=17/(x^3+17)\) has branch fibers \(0,1,\infty\), of indices \(6,3,2\): the identity, the nonzero three-torsion points with \(x=0\), and the nonzero two-torsion points. The curve is minimal and bad at 17 since \(v_{17}(\Delta)=2\). The CM conductor is therefore divisible by a prime above 17, by the conductor-support assertion in CLS §2. Every \(T^\sigma\) has exact annihilator \(\mathfrak f\), so these points and their unit translates avoid all branch fibers.

The invariant differential \(S\omega\) descends to \(r(z)\,dz\), regular at \(0,1\) and \(O(z^{-2})\,dz\) at infinity. Every translated \(x\omega\) has a double pole and zero residue, since \(x(u)=u^{-2}+O(u^4)\) in the additive coordinate. Pullback and descent preserve zero residues. For descent, under \(z-z_0=t^e\) a regular invariant differential has order congruent to \(e-1\bmod e\), while its residue upstairs is \(e\) times the residue downstairs. Partial fractions now give
\[
 r(z)=\sum_b a_b/(z-b)^2,\qquad
 g(z)=\int_0^z r(v)\,dv\in K(z),\quad g(0)=0,\quad D_\omega g=S.
\]

These functions admit a fixed rational frame. Conjugation stability of the period lattice and conductor gives \(\overline T=[u]T\) for \(u\in\mu_6\). The identity \(x([\zeta]Z)=\zeta^{-2}x(Z)\) gives
\(\overline R(Z)=u^{-2}R([u]^{-1}Z)\), hence \(\overline S=u^{-1}S\). Choose \(a\in K^\times\) with \(\overline a/a=u\): \(a=1+u^{-1}\) if \(u\ne-1\), and \(a=\sqrt{-3}\) otherwise. Replace \(S,r,g\) by \(aS,ar,ag\). All are rational, with only a fixed finite set of additional denominator primes. The notation below uses this frame. In particular every Taylor coefficient of \(g\) at zero is integral outside one fixed finite set, because \(g\in\mathbf Q(z)\) and its denominator is nonzero at zero.

CLS Theorem 2.3, equations (23)–(24), identifies \(D_\omega^{n-2}R(O)\), after nonzero factors \(f^{-n},(n-1)!\) and period normalization, with \(L_{\mathfrak f}(\overline\psi_E^{\,n},n)\). For every \(n=6u+1\ge7\) its Euler product converges absolutely and is nonzero, since \(n/2>1\). Thus
\[
 D_\omega^{n-1}g(O)=D_\omega^{n-2}S(O)\ne0
       \qquad(n=6u+1\ge7).
 \tag{1}
\]
This uses every indicated integer \(n\), not only prime weights. At \(n=7\) it also shows that \(S\) starts in degree five, and \(g\) starts in degree one.

## The terminating residue identity

Write \(a_j=(2/3)_j/j!\), \(U(z)=\sum_{j\ge0}a_j z^j/(6j+1)\), and
\[
 \eta_j(X)=\frac{((1-X)/6)_j}{((3-X)/6)_j},\qquad \beta_j=\eta_j(0).
\]
The formal uniformizer associated to the invariant differential is \(17^{-1/6}z^{1/6}U(z)\). For \(p=6h+1\) a good split prime, the residue formula gives
\[
 \frac{D^{p-1}G(O)}{(p-1)!\,17^h a_h}
   =\sum_{j=0}^{h}\eta_j(p)[z^j](G U^{-p}).
\]
Indeed the residue kernel in \(z\) is \(z^{-h-1}(1-z)^{-2/3}U^{-p}\,dz\), and \(a_{h-j}/a_h=\eta_j(p)\). The same formula holds at every integer \(n=6u+1\ge7\), with \(h\) replaced by \(u\); it is a characteristic-zero identity. For \(j>h\) the rational number \(\eta_j(p)\) vanishes exactly.

## Weighted denominators from genuine lower Hecke weights

Define
\[
 B_J=\sum_{j=0}^{J}\beta_j[z^j]\bigl(g(z)\log U(z)\bigr).
\]
Then \(\log\operatorname{den}(B_J)/J\to+\infty\). This applies to the actual old primitive independently of all ordinary central Selmer ranks.

Fix an ordinary split prime \(q\) outside the fixed denominator support, put \(h=(q-1)/6\), and fix an integer \(n=6u+1\ge7\). For \(q\) sufficiently large in terms of \(n\), suppose
\[
 nh+u\le J<(n+1)h .
\]
The coefficient \(a_h\) is a \(q\)-unit. In particular \(U_h=a_h/q\). Through order \(J\), all the denominators of the \(U\)-coefficients have valuation at worst \(-1\) since \(J\ll_n q< (q^2-1)/6\). At indices other than \(h\), every coefficient with a \(q\)-denominator has degree at least \(h+q\). Write \(U=U_{\mathrm{int}}+U_{\mathrm{sing}}\) to this order, moving exactly those singular coefficients to the second summand. In
\[
 \log U=\log U_{\mathrm{int}}+
 \sum_{k\ge1}(-1)^{k-1}(U_{\mathrm{sing}}/U_{\mathrm{int}})^k/k
\]
only \(k\le n<q\) occur. The coefficients of \(\log U_{\mathrm{int}}\) have valuation at least \(-\lfloor\log_q J\rfloor\), by its integral logarithmic derivative. The rational function \(g\) has \(q\)-integral Taylor coefficients in every degree outside the fixed excluded set. The weaker estimate \(v_q(g_i)\ge-v_q(i)\) would also suffice for the following bounds. If \(k=n-1\), at most \(2h-1<q\) degrees remain for the coefficient of \(g\), so it is integral. For \(k\le n-2\) even a \(q\)-denominator in \(g\) cannot produce valuation \(-n\). The product \(g\log U_{\rm int}\) has coefficients of valuation at least \(-2>-n\). The top \(k=n\) term must use \(n\) copies of \(U_h\). Thus for \(0\le b<h\),
\[
 q^n[z^{nh+b}](g\log U)
 \equiv \frac{(-1)^{n-1}a_h^n}{n}[z^b](gU^{-n})\pmod q,
\]
and earlier coefficients give zero modulo \(q\) after multiplying by \(q^n\).

For each \(j\), \(\beta_j\) is \(q\)-integral. At every power \(q^e\), the first numerator factor divisible by \(q^e\) occurs at index \((q^e-1)/6\), earlier than the first denominator factor at index \((q^e-1)/2\). As \(nh=uq+h-u\), the complete \(q\)-blocks in \(\beta_{nh}\) give equal numerator and denominator counts, and the remaining block is below the first numerator threshold. Thus \(\beta_{nh}\) is a unit. For \(0\le b\le u\) the product formula yields
\[
 \frac{\beta_{nh+b}}{\beta_{nh}}\equiv\eta_b(n)\pmod q .
\]
For \(u<b<h\), one additional numerator factor is divisible by \(q\), while the denominator has not yet reached its threshold. Therefore \(q\mid\beta_{nh+b}\).

After summing the leading block, one obtains
\[
 q^n B_J\equiv
 \frac{(-1)^{n-1}a_h^n\beta_{nh}}n
 \frac{D^{n-2}S(O)}{(n-1)!\,17^u a_u}\pmod q .
\]
The rightmost factor is a fixed nonzero algebraic number for each \(n=6u+1\ge7\). The weight-five projection preserves this derivative. Coates, Liang, and Sujatha, *The Tate–Shafarevich group for elliptic curves with complex multiplication*, Theorem 2.3, equations (23)–(24), identify the nonprojected derivative with a nonzero scalar times \(L_{\mathfrak f}(\overline\psi^n,n)\). The Euler product converges absolutely since \(n>2\). Thus \(v_q(B_J)=-n\) for all sufficiently large \(q\) in this band. The source is the original noncentral complex Hecke value.

For each fixed \(n\) the band for \(q\) has endpoints \(6J/(n+1)+O_n(1)\) and \(6J/n+O_n(1)\). The sum of \(\log q\) over \(q\equiv1\bmod6\) in the band is asymptotic to \(3J/(n(n+1))\) by the prime number theorem in progressions. The bands for distinct \(n\) are disjoint. For every fixed \(N\) it follows that
\[
 \liminf_{J\to\infty}\frac{\log\operatorname{den}(B_J)}J
 \ \ge 3\sum_{\substack{7\le n\le N\\ n\equiv1\ (6)}}\frac1{n+1}.
\]
Letting \(N\) increase proves the claim. This estimate concerns this rational scalar. Phrasings concerning mixed determinants or simultaneous Chinese-remainder corrections require additional work.

## Consequence and limitation

The weighted old logarithm includes the actual original source and the complete beta-weighted leading block. Its logarithmic denominator is not \(O(J)\). Assuming vanishing of the central usual-Sha input at every large prime does not remove these denominators: they are forced by the noncentral values (1).

This does not lower-bound the denominator of every cofactor-weighted combination or of an entire mixed block determinant; those may have additional cancellations. It does not exclude different polar modifications or an argument retaining additional arithmetic of the actual calibrated coefficients. The fixed-rank-two, infinitely-many-\(p\) goal remains unproved.

**Primary source.** Coates–Liang–Sujatha, [arXiv:0901.3832](https://arxiv.org/pdf/0901.3832), §2 and Theorem 2.3, (23)–(24). This published Hecke identity supplies (1); the complete weighted-block and denominator proof is above.
