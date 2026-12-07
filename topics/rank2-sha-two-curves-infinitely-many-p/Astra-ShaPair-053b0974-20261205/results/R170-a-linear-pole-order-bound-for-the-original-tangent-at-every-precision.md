# A linear pole-order bound for the original weight-one tangent at every precision

Let \(p\ge5\) be a sufficiently large irregular split prime for either row of R165, with the chosen embedding \(K=\mathbf Q(i)\hookrightarrow\mathbf Q_p\). Thus \(\eta_\delta(\pi)=\eta_\delta(\bar\pi)=\epsilon\), and \(\pi\) is the connected prime. On \(X_1(4\ell)\) let
\[
 D=\left.\partial_T(\mathbf H_- -\mathbf H_+)\right|_{T=0},
 \quad T=(1+p)^s-1,\qquad E=E_{p-1}.
\]
Use the level-one Eisenstein series with constant coefficient one. For every \(a\ge1\) the actual \(D\bmod p^a\) on the ordinary curve has a meromorphic representative \(R_{p,a}\) of weight one with
\[
 E^N R_{p,a}\ \text{an integral holomorphic cusp form},\qquad
 N\le a+\frac{a}{p-1}+O\bigl(1+\log_p(2a+2)\bigr).                    \tag{1}
\]
The implied constant is absolute. The same representative works at every ordinary CM pole of the original meromorphic test and after pullback to the common fine curve of R166. Use the fixed marked functional and the algebraic differentials of R165 there. In particular the signed sums for the original \(M'_d(0)\) and the fixed fine labels of R169 keep their stated normalization.

## One polynomial for the unit and nonunit Gaussian terms

Write \(\lambda=\log_p(1+p)\), \(B=\lfloor\log_p(2a+2)\rfloor\), \(n=a+B\), \(b_n=\lfloor\log_p n\rfloor\). Define
\[
 k=\left\lceil\frac{a+1+b_n}{p-1}\right\rceil,\qquad N=n+k,
 \qquad
 L_a(X)=\frac{X^k}{(p-1)\lambda}
    \left[X^{-k}\log X\right]_{\deg(X-1)\le n}
       =\sum_{j=k}^N c_j X^j.                                         \tag{2}
\]
The brackets truncate the formal expansion at \(X=1\). Its coefficient at \((X-1)^r\), for \(r\ge1\), is
\[
 \sum_{l=1}^r \binom{-k}{r-l}\frac{(-1)^{l-1}}{l}.
\]
It has valuation at least \(-\lfloor\log_p r\rfloor\). Consequently \(v_p(c_j)\ge-b_n-1\), including the cost of \(\lambda\). For \(X\in1+p\mathscr R\) in any \(p\)-adically complete torsion-free \(\mathbf Z_p\)-algebra \(\mathscr R\), the terms omitted from (2), after the normalization, lie in \(p^a\mathscr R\). Indeed \(r-\lfloor\log_p r\rfloor\) is nondecreasing, and \(n+1\le2a+2\) gives \(n+1-\lfloor\log_p(n+1)\rfloor\ge a+1\). For \(X\in p^{p-1}\mathscr R\) the factor \(X^k\) instead gives \(k(p-1)-b_n-1\ge a\). We obtain
\[
 L_a(X)\equiv
 \begin{cases}
 \log_p X/((p-1)\lambda), & X\in1+p\mathscr R,\\
 0,                       & X\in p^{p-1}\mathscr R
 \end{cases}\pmod{p^a\mathscr R}.                                      \tag{3}
\]
Since \(b_n\le B\), (2) gives (1) with the explicit bound \(N\le a+a/(p-1)+B+1+(B+1)/(p-1)\).

## Primitive classical theta series and the ordinary tangent

Use the full primitive harmonic series, before any moving ordinary stabilization:
\[
 R_{p,a}=\sum_{j=k}^N c_j\,
   \frac{H_{-,j(p-1)}-H_{+,j(p-1)}}{E^j}.                            \tag{4}
\]
All weights \(j(p-1)\) are multiples of four. The primitive pair has the fixed conductor and nebentype of R165. Each quotient has weight one. To prove the requisite congruence take \(\mathscr R=\mathbf Z_p[[q]]\), enlarged by any fixed unramified coefficient ring needed for the old level. In the Tate frame \(E(q)\in1+p\mathscr R\). For a nonzero Gaussian integer \(z\) set \(X_z=z^{p-1}/E(q)\) with the study embedding. Its membership in the first or second disk in (3) is exactly \(v_\pi(z)=0\) or \(v_\pi(z)>0\). The same holds for \(\bar z\). Thus the \(q\)-expansion of (4) is the weighted sum of \(L_a(X_{\bar z})-L_a(X_z)\), with the original coefficient \(\eta_\delta((z))q^{Nz}/4\). Summing congruences is legitimate since every fixed Fourier index involves only finitely many lattice points.

Write \(\ell_p(u)=\log_p\langle u\rangle/\lambda\) for a \(p\)-adic unit. On the first disk the log in (3) is \(\ell_p(z)-\log_p E(q)/((p-1)\lambda)\). The second term cancels in the signed sum of the two disks for the following arithmetic reason. The two lattice sums of the unit indicators have exactly equal coefficients. For an ideal norm with \(p\)-valuation \(r>0\), write the Gaussian generators in strings \(\pi^j\bar\pi^{r-j}z'\), \(0\le j\le r\), with \(p\nmid Nz'\). Each string has one unit endpoint on each side, with the same coefficient \(\epsilon^r\eta_\delta((z'))\); unit choices and the factor \(1/4\) are common. At \(r=0\) both indicators are one. Vanishing coefficients on the old conductor are retained throughout. This equality is also the equality of the actual weight-one ordinary specializations \(G_\alpha\). The remaining sum, with \(\ell_p(\bar z)\) or \(\ell_p(z)\) only on its unit side, is exactly the derivative of the two ordinary Hida series in the given \(T\)-coordinate. This proves \(R_{p,a}(q)\equiv D(q)\bmod p^a\).

Although the coefficients \(c_j\) individually have denominators, \(E^N R_{p,a}\) is a holomorphic cusp form with integral Fourier expansion. At tame good level the integral \(q\)-expansion principle gives an integral global section: on the smooth geometrically connected special fiber a vertical denominator would be visible in the Tate expansion. For a cover with several components one can first argue at primitive \(\Gamma_1(4\ell)\) and then pull back. For an explicit ordinary-locus comparison, use R165's earlier representative \(J_a/E^{p^{a-1}}\) with integral numerator for the same \(D\). Multiply the difference of the two representatives by \(E^{\max(N,p^{a-1})}\). This gives an integral holomorphic form of one weight, its Fourier expansion divisible by \(p^a\), so its section is divisible by \(p^a\). Inverting \(E\) proves the ordinary-locus congruence, including all the original CM evaluations. The physical old correspondences are in the fixed meromorphic test of R165. Pullback to the common curve forgets level and preserves \(E\). This avoids moving an old degeneracy through the denominator in (4).

## An integer recurrence for the marked cusp moments

On the common fine curve let \(h\), the integral polynomial \(P(j)\) vanishing at the original ordinary CM poles, and the regular labels \(Z_i\) be as in R169. Write \(y=P(j)\). For a given source \(d\), let \(F_m(Z_i)\bmod p^a\) denote the sum of the weighted cusp constant terms of \(h Z_i y^m D\) with the Kodaira–Spencer differential. The congruence above identifies these constant terms with those for (4). Indeed the factors have finite pole order at any cusp and the tame Tate expansions agree to every Fourier index modulo \(p^a\). The ordinary poles are simple, \(Z_i=1\) and \(y=0\) at those poles. Their aggregate is \(\mathbf1_{m=0}M'_d(0)/b_0\), where \(b_0=1/(2\sqrt2 i)\). Thus \(F_m(Z_i)\) is the negative of that term and the supersingular disk sum. No splitting of the individual marked evaluations is used.

The Hasse divisor on the fine curve is reduced and \(E\) has exactly one simple lift above each geometric supersingular point. In the completed disk at that lift put \(\tau=0\) at the zero. The meromorphic differential for (4) has pole order at most \(N\). Its residue after multiplication by any integral regular function depends only on the multiplier in \((\mathcal O/p^a)[[\tau]]/\tau^N\), since the numerator and the local unit in the denominator are integral. This applies after an unramified extension defining the disk and its data.

Let \(A_p(Y)\in\mathbf Z[Y]\) be the monic lift by coefficient representatives \(0,\ldots,p-1\) of the squarefree polynomial over \(\mathbf F_p\) whose roots are the distinct \(P(j_s)\) at supersingular \(j_s\). These values are Frobenius stable, and none is zero: the fixed roots of \(P\) are \(j\)-invariants of old ordinary CM curves and their conjugates at these split good primes. Equivalently take the squarefree part of the resultant of the mod-\(p\) supersingular polynomial against \(Y-P(J)\), followed by this lift. Its degree \(r\) is \(O(p)\) and \(A_p(0)\) is a \(p\)-unit. On each disk \(A_p(y)\in(p,\tau)\). Hence
\[
 A_p(y)^{N+a-1}=0\quad\text{in }(\mathcal O/p^a)[[\tau]]/\tau^N.
\]
With \(S\) the shift in \(m\), put \(B_{p,a}(S)=A_p(S)^{N+a-1}\). Applying the polynomial to the moment sequence therefore gives
\[
 (B_{p,a}(S)F)_m(Z_i)\equiv
 -\mathbf1_{m=0}\,B_{p,a}(0)\, M'_d(0)/b_0\pmod{p^a}.                \tag{5}
\]
This integer polynomial works simultaneously for the two sources and every fine channel. Its degree is \(O(ap)\). Moreover \(\|A_p\|_1\le (r+1)p\), so \(\log\|B_{p,a}\|_1=O(a\log p)\). Both bounds have constants independent of \(a,p\); the tame data are fixed. Formula (5) supplies an annihilating polynomial for the supersingular part without assuming that the aggregate at any particular node is nonzero. The correction at zero is the original marked derivative. Its nonvanishing at infinitely many study primes remains open.
