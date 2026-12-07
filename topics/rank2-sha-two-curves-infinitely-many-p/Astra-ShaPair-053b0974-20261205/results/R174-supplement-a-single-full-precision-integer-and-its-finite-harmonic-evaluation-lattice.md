# A single full-precision integer and the finite evaluation lattice of the original signed harmonics

Use all sufficiently large irregular Gaussian-split study primes for the chosen source as in R174; equivalently its two local tame Satake characters agree. The two sources can use their common such set. Keep all R174 fixed data, including the nonzero calibration \(Z_*,q_0\) and the denominator \(D_0\). For each original source, for every integer \(a\ge1\) and window \([X,2X]\) there is a nonzero algebraic integer \(A_i(X,a)\) in the same fixed field, with
\[
 \log\max_\sigma\max(1,|\sigma A_i(X,a)|)\ll aX,\qquad
 {A_i(X,a)\over p}\equiv
 -b_0 {(p-1)\log_p(1+p)\over p}\,{M'_i(0)\over b}\pmod {p^a}                 \tag{1}
\]
at every designated study place in this window. The implied constant is independent of \(a\) and \(X\). The fixed calibration prime is excluded. We prove the full-depth formula using a logarithm with zero constant on the unit disks, so the scale \(D_0\) adds no factor in (1).

## Integral truncated logarithms

For \(h_p=(p-1)/4\) and \(u=z^4\), the local lattice of R174 in all degrees is precisely
\[
        \mathbf Z_p[u,v],\qquad v=u(u^{h_p}-1)/p .
\]
More precisely its part of usual polynomial degree at most \(s\) in \(u\) is (3) of R174. The relation \(u^{h_p+1}=u+pv\) puts any product into \(\mathbf Z_p\)-span of \(u^d v^j\), \(0\le d\le h_p\), and these monomials have distinct ordinary degrees \(d+(h_p+1)j\). This proves the filtered statement and permits polynomials with nonintegral monomial coefficients.

Set \(n=a+\lfloor\log_p(2a+2)\rfloor,\ B=\lfloor\log_p n\rfloor\). Choose
\[
 k=\max\{1,\lceil(a+1+B)/(p-1)\rceil,\lceil (B+1)/h_p\rceil\},\qquad
 U_{p,a}(T)=T^k[T^{-k}\log T]_{\deg(T-1)\le n}.
\]
As in R170 its coefficient of \((T-1)^l\) before multiplication by \(T^k\) has valuation at least \(-\lfloor\log_p l\rfloor\) for \(1\le l\le n\); the constant vanishes. Thus \(U_{p,a}(u^{h_p})\) belongs to the true local lattice without a factor \(p^B\). Indeed for \(d=\lfloor\log_p l\rfloor\le\min(l,h_pk)\) one has
\[
 p^{-d} u^{h_pk}(u^{h_p}-1)^l
            =u^{h_pk-d}(u^{h_p}-1)^{l-d}v^d .
\]
Its degree in \(u\) is \(h_p(n+k)=O(aX)\). On \(T\in1+p\mathbf Z_p\) its value equals \(\log T\bmod p^{a+1}\) by the tail estimate \(l-\lfloor\log_p l\rfloor\ge a+1\) for \(l>n\). On \(T\in p^{p-1}\mathbf Z_p\) its value is zero modulo \(p^{a+1}\).

Take \(s\) at least 1 and the maximum of these degrees in the window. Prescribe \(F(u)\) modulo \(p^{a+1}\) in the R174 degree-\(s\) lattice to be \(U_{p,a}(u^{h_p})\) at each study prime. Also prescribe \(F=u\bmod q_0\). The completed global lattice is (3) of R174, so its reduced integral basis and coefficientwise CRT give coordinates at most \(\exp(O(aX))\). The constant in this bound is uniform even for \(a>p\).

For each \(p\) take R170's fixed integer lift \(H_p(Y)\) of the squarefree polynomial of supersingular \(y\)-values, and the pole bound \(N_{p,a}=O(a)\) for its actual representative \(R_{p,a}\). With \(l_p=N_{p,a}+a-1\) choose a common degree \(d>l_p\deg H_p\) for all the study primes, of order \(O(aX+1)\). In place of the R174 multiplier prescribe
\[
  C(Y)=H_p(Y)^{l_p}\big(Y^{d-l_p\deg H_p}+H_p(0)^{-l_p}\big)
                    \pmod {p^a},\qquad C=1\bmod q_0 .
\]
The constant is 1 in each residue ring; choose it exactly 1. The other coefficients have centered CRT representatives, so \(\log\|C\|_1=O(aX)\). Use \(C=1,F=u\) if the list is empty.

Evaluate (7) of R174 with precisely these two polynomials. The same \(b_0\) gives integrality, and the fixed nonzero \(q_0\) calibration gives nonvanishing. Only Gaussian arguments of norm \(O(aX)\) occur. The reduced coefficients of \(P_j\) satisfy the same factorial bound \(\log d_j=2j\log j+O(j)\); on \(|u|\le C'(aX)^2\) the maximum of \(2j\log(aX/j)+O(j)\) for \(j\le s\) is \(O(aX)\). This and the fixed cusp-circle Cauchy estimate prove the house bound.

At every tame cusp the weighted indicators of the two unit disks agree exactly. One can prove this without transporting either ordinary degeneracy individually. Let \(m_j=(p-1)p^j\). At the primitive infinity cusp the integral weight-\((m_j+1)\) section \(H_{-,m_j}-H_{+,m_j}\) has all coefficients divisible by \(p^{j+1}\): on the two unit endpoints \(x^{m_j}=1\bmod p^{j+1}\), the other terms are zero modulo that power, and the two finite coefficients agree by irregularity. The single-weight integral \(q\)-expansion principle on the smooth primitive tame curve gives this same divisibility on the whole curve, and hence at all cusps after pullback. For each Fourier index in the R171 finite Weil expansion, take the limit as \(j\to\infty\). The coefficients \(c_\gamma(z)\) in these Tate frames are identical for all the harmonic exponents divisible by four, and the number of contributing lattice points at each index is finite. The limit proves the claimed equality of the two weighted unit indicators, coefficientwise in all cusp frames.

To identify the *logarithms* there, use (4) of R170 with the present permissible \(k\) and clear the common power of its Hasse lift \(E=E_{p-1}\) in the integral comparison. Its cusp expansion uses \(U_{p,a}(x^{p-1}/E(q))\) for each side. Here \(E(q)\in1+p\mathcal O[[q_c]]\). On the unit disk the term is \((p-1)\log_p x-\log_p E(q)\bmod p^{a+1}\); on the nonunit disk it is zero. The two equal indicator series just proved cancel the full \(\log_p E(q)\) term. Restoring \(D_0\) in the argument adds the same \((p-1)\log_p D_0\) on each unit side, which likewise cancels. Thus the inner sum in (7) equals \((p-1)\log_p(1+p)D_i\) modulo \(p^{a+1}\) to every required Fourier index throughout the irregular locus. Divide by \(p\) and compute the original cusp residue by the meromorphic representative \(R_{p,a}\) of R170. In a disk at a lifted supersingular point the multiplier \(H_p(y)\) lies in \((p,\tau)\); its \(l_p\)-th power vanishes in the quotient by \((p^a,\tau^{N_{p,a}})\). Hence every supersingular disk contributes zero modulo \(p^a\). The ordinary poles are simple and have multiplier \(C(0)Z_*|_{y=0}=1\). Their sum gives exactly (1) with the residue-theorem sign.

There is also an integral normalization without the initial \(p\) in the left side of (1). In the local lattice the polynomial \(U_{p,a}(u^{h_p})/p\) is integral: in the displayed factorization use \(d=\lfloor\log_p l\rfloor+1\), so \(d\le l\) and \(d\le h_pk\). Impose this polynomial in the degree-\(s\) lattice modulo \(p^a\) instead, with the same calibration modulo \(q_0\). The resulting separately chosen nonzero scalar \(A_i^*(X,a)\) obeys \(A_i^*(X,a)\equiv-b_0((p-1)\log_p(1+p)/p)M'_i(0)/b\bmod p^a\) throughout the window and satisfies the same \(O(aX)\) logarithmic house. No global division by the product of the study primes is involved.

## The finite evaluation lattice at a study prime

For clarity about taking arbitrarily high *polynomial degree*, let \(\mathcal U\) be any finite Galois-stable set of distinct fourth powers of Gaussian integers, containing all arguments \((D_0z)^4\) in the first-digit sum and their conjugates if desired. At a fixed Gaussian-split \(p\) embed them in \(\mathbf Z_p\). The closure of the union of the degree-\(s\) local evaluation lattices as \(s\) increases is the actual image of \(\mathbf Z_p[u,v]\) in \(\mathbf Z_p^{\mathcal U}\); as a submodule of a finite free \(\mathbf Z_p\)-module the image is closed, and finite degree already suffices. Its index has valuation
\[
 \sum_{\{x,x'\}\subset\mathcal U,\ x\equiv x'\, (p)}
                                    (v_p(x-x')-1).                             \tag{2}
\]
To prove this, polynomials \(\prod_{x\equiv r}(u-x)\) from distinct residue classes have unit resultants, so polynomial CRT splits the image into the individual classes. Inside one class \(r\), \(f(u)=u(u^{h_p}-1)\) has derivative a unit at \(r\): at a nonzero fourth power it is \(h_p\bmod p\), and at zero it is \(-1\bmod p\). A Hensel solution to \(f(U)=pv\), with \(U\equiv r\bmod p\), exists in \(\mathbf Z_p\langle v\rangle\), the ring of restricted power series. For example start from an integral lift of \(r\) and use \(p\)-adic Newton iteration, since the derivative is an invertible element in this Tate algebra. Evaluating it recovers \(x\) from \(v_x=f(x)/p\) at every node of the class. As \(\mathbf Z_p[v]\) evaluated on finitely many distinct \(v_x\) is the closed lattice generated by the first as many monomials as nodes, adjoining \(u\) does not enlarge this lattice. The Vandermonde formula gives its index. Within one class \(v_p(v_x-v_{x'})=v_p(x-x')-1\), which proves (2).

In particular suppose the representatives \(x=z^4\) in \(\mathcal U\) have \(Nz\le C X\), as in R174 at precision one, and \(p\in[X,2X]\) is sufficiently large in terms of \(C\). In a nonzero residue class, equal residues for distinct nodes mean exactly one of the four factors \(z-i^aw\) of \(z^4-w^4\) is divisible by the chosen \(\pi\mid p\). Since each nonzero such factor has norm at most \(4CX<p^2\), its valuation is precisely one. All these node coordinates are freely prescribed. In the zero class write \(z=\pi t\) with \(Nt\le C\); for distinct nodes \(t^4-w^4\) has \(p\)-adic valuation zero for sufficiently large \(p\), since the possible nonzero differences form a fixed finite set. If the zero class contains \(m_0\) nodes its contribution to (2) is exactly \(3\binom{m_0}{2}\).

After dropping real nodes, the actual signed evaluation sends each conjugate pair to \(P(\bar x)-P(x)\), interpreted in the chosen Gaussian completion. Every such pair has at least one unit coordinate: a nonzero Gaussian representative divisible by both factors of \(p\) would have norm at least \(p^2\). Choosing one unit coordinate per pair and independently setting the other to zero proves that the signed evaluation of the full degree union surjects onto \(\mathbf Z_p^{\,e}\), where \(e\) is the number of distinct nonreal pairs. Consequently preserving separately the signed value on *each* pair modulo \(p^2\) imposes index exactly \(p^{2e}\) on this finite local image. The original constant term is a prescribed weighted sum of these coordinates and can impose fewer conditions. Formula (2) distinguishes these two lattices. Neither the full-depth bound in (1) nor degree enlargement alone supplies a strict cross-prime height inequality.
