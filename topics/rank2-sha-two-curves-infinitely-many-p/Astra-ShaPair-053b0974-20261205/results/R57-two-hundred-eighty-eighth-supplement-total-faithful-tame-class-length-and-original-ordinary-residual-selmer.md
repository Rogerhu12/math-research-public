# The combined length of all faithful tame class-group components of the two original division fields

Let \(K=\mathbf Q(i)\), let \(d=137,219\), and put \(E=E_d:y^2=x^3-d^2x\). For each sufficiently large split \(p\) fix \(\mathfrak p\mid p\). Write \(H=K(E[\mathfrak p])\), \(\Delta=\operatorname{Gal}(H/K)\), \(n=p-1\), \(D=\varphi(n)\), and let \(\chi\) be the Teichmüller lift of the action on \(E[\mathfrak p]\). Use the original \(p\)-adic character idempotent and put
\[
 A=e_\chi(\mathrm{Cl}(H)\otimes\mathbf Z_p),\qquad
 \ell_d(p)=\operatorname{length}_{\mathbf Z_p}A,\qquad
 s_d(p)=\dim_{\mathbf F_p}\operatorname{Sel}_p(E_d/\mathbf Q).
\]
Let \(e\) denote the *rational* idempotent for the primitive cyclotomic factor of \(\mathbf Q[\Delta]\), and put \(L_d(p)=\operatorname{length}_{\mathbf Z_p}e(\mathrm{Cl}(H)\otimes\mathbf Z_p)\). The group order is prime to \(p\), so \(e\) acts integrally here. This length is the **sum** of the lengths at all \(D\) faithful Teichmüller characters of this same half-division field. For both curves, all sufficiently large split primes and either choice of \(\mathfrak p\), one has
\[
 \ell_d(p)\le L_d(p)\le {D\over2\log p}\left(\log n+
             \sum_{l\mid n}{\log l\over l-1}+O(1)\right),               \tag{1}
\]
where \(l\) runs through the rational prime divisors and the constant is uniform. Consequently
\[
 s_d(p)\le2\lceil\ell_d(p)/2\rceil,\qquad
 \dim_{\mathbf F_p}\Sha(E_d/\mathbf Q)[p]\le2\lceil\ell_d(p)/2\rceil-2. \tag{2}
\]
In particular this controls the number of generators of the full residual group including its finite part. Formula (1) controls every invariant factor through their *total* length in the indicated class-group component. The comparison (2) is at residual level and gives no bound on the orders of higher finite invariant factors of the usual \(\Sha\). A common sequence of ordinary split primes, which may additionally split completely in any given fixed normal old field, satisfies
\[
 \limsup {\log\log p\over p}\max_{d}L_d(p)\le e^{-\gamma}/2.         \tag{3}
\]
The same inequality holds for the maximum of the two full residual Selmer dimensions. Moreover for each fixed integer \(j\ge1\), at most \((1/(2j)+O(\log\log p/\log p))D\) faithful positions in each field can have class length at least \(j\). Indexing the positions for each \(d\) by the same exponents \(k\in(\mathbf Z/n)^\times\) in \(\chi_d^k\), at least \((2/3-O(\log\log p/\log p))D\) exponents have both lengths at most 2. Only the exponent \(k=1\) is linked by (2) to the two specified usual groups. There is no exceptional nonvanishing condition in (1).

## The actual global unit

We use the independent R159, “The exact tame elliptic-unit index and the original fourth local digit”, first commit 328d32269d169f533deff37791fa0137f76c5699, proof blob 2fe210f68d80f5bca299fd061c50f695631a1c3b. There \(\Delta\cong(\mathcal O_K/\mathfrak p)^\times\) acts simply transitively on the nonzero \(\mathfrak p\)-torsion of \(E_d\). One can fix a single rational \(a>1\), prime to 6 and congruent to 1 modulo both old conductors. In that theorem the actual smoothed function is
\[
    \Lambda_a(z)=\prod_{S'\in\mathcal P_d}\Theta_{E_d,(a)}(z+S').
\]
The packet \(\mathcal P_d\) is the whole prescribed old ray orbit. All its points have bounded torsion order independent of \(p\), and the divisor of the fixed factor \(\Theta_{E_d,(a)}\) is \(12(a^2[O]-[a]^*[O])\). The product descends to \(K\). All the finitely many old conjugates can equally be retained in the archimedean estimates. For any primitive \(t\in E_d[\mathfrak p]\) the value \(\eta=\Lambda_a(t)\) is a global ordinary unit of \(H\), by Rubin's CM lectures, Definition 8.1 and Proposition 8.2 as identified in R159. Put \(\mathcal U=\mathcal O_H^\times/\mu_H\) and write its operations additively. The single smoothing and finite-level Gras equality proved there give
\[
     \mathbf Z_p e_\chi\eta
        =p^{\ell_d(p)}e_\chi(\mathcal U\otimes\mathbf Z_p).             \tag{4}
\]
In the notation of R159 its comparison to the odd rational function is \(e_\chi\eta=6(a^2-\omega(a))e_\chi g_d(t)\); the multiplier is a unit outside a fixed finite set. We use \(\eta\) itself before projection, ensuring that all finite places contribute zero to its absolute logarithmic height. Dirichlet's theorem gives the regular representation less the trivial representation on \(\mathcal U\otimes\mathbf Q\). Indeed the embeddings extending a chosen complex embedding of \(K\) comprise exactly one from each pair of conjugate complex embeddings. Hence \(e_\chi(\mathcal U\otimes\mathbf Z_p)\) is free of rank one and \(e_\chi\eta\ne0\). This is where the exact index, including its nonvanishing content, enters.

## All faithful characters of the same unit

Write \(C_H\) for Rubin's full elliptic-unit group. For \((k,n)=1\) let \(e_k=e_{\chi^k}\), \(U_k=e_k(\mathcal U\otimes\mathbf Z_p)\), and \(\ell_k=\operatorname{length}_{\mathbf Z_p}e_k(\mathrm{Cl}(H)\otimes\mathbf Z_p)\). The following inclusion, which is sufficient for all \(k\), uses the very same \(\eta\):
\[
          e_k\eta\in p^{\ell_k}U_k,\qquad L_d(p)=\sum_{(k,n)=1}\ell_k. \tag{4a}
\]
Here are the hypotheses and the unit membership individually. The finite Gras formula in Rubin, *Inventiones* 103 (1991), Theorem 3.3, states the equality of orders of the class group and the full elliptic-unit quotient in **each** irreducible \(p\)-adic component; see the explicit formulation in Oukhaba, *Bull. Soc. Math. France* 135 (2007), pp.299–300. It applies because the base \(K\) is imaginary quadratic, its Hilbert class field is \(K\) itself, \(H/K\) is abelian and contains that Hilbert field, and \(p>3\) is prime to \(4[H:K]=4(p-1)\). There is no restriction depending on \(k\). Dirichlet's theorem gives multiplicity one in every nontrivial character, and \(p\nmid n\) with all character values already in \(\mathbf Z_p\). Thus \(U_k\) is free of rank one, and \(e_k(C_H\otimes\mathbf Z_p)=p^{\ell_k}U_k\).

To put \(\eta\) into these components, R159 identifies \(\eta\), up to roots of unity, as a Galois conjugate of the twelfth power of \(z_a=N_{K(\mathfrak f_0\mathfrak p)/H}\Psi(1;\mathfrak f_0\mathfrak p,(a)^{-1}\mathfrak f_0\mathfrak p)\), where \(\mathfrak f_0\) is the old conductor. The augmentation differences of such norm generators belong to Rubin's \(C_H\) by its definition as used in R159; powers and Galois translates preserve the group. With \(s=-1\in\Delta\), this gives \((s-1)\eta\in C_H\) modulo torsion. Every faithful exponent \(k\) is odd, so \(s-1\) evaluates to \(-2\) on \(e_k\), a unit in \(\mathbf Z_p\). This proves the first assertion of (4a). It neither cancels an imprimitive Euler factor nor requires \(a^2-\omega(a)^k\) to be a \(p\)-unit at the other exponents. The second assertion follows by integral splitting of the prime-to-\(p\) group ring. At \(k=1\) we retain the exact (4).

## A uniform mean square on the CM torsion grid

On the fixed complex torus \(\mathbf C/\mathcal L_d\) consider \(\log|\Lambda_a(z)|\). Away from the finite set of zeros and poles it is smooth. Near a point \(S\) of that set it equals \(\operatorname{ord}_S(\Lambda_a)\log\mathrm{dist}(z,S)+O(1)\) in the flat metric. One fixed integer \(m\) kills every such \(S\). The Gaussian class number is one, so \(\mathcal L_d\) is a complex multiple of \(\mathbf Z[i]\). A generator \(\pi\) of \(\mathfrak p\) has \(|\pi|=\sqrt p\), and the \(\mathfrak p\)-division grid is \(\pi^{-1}\mathcal L_d/\mathcal L_d\), of spacing comparable to \(p^{-1/2}\). A nonzero grid point \(t'\) does not equal \(S\) for \(p\nmid m\). The difference lies in the grid \((m\pi)^{-1}\mathcal L_d/\mathcal L_d\), so \(\mathrm{dist}(t',S)\ge c p^{-1/2}\). Disjoint disks of radius a fixed multiple of \(p^{-1/2}\) give \(O(1+pR^2)\) grid points in a disk of radius \(0<R\le1\), uniformly in its center, using finitely many fundamental-domain translates.

In the shell \(2^{-j-1}\le\mathrm{dist}<2^{-j}\), the square of the logarithm is \(O((j+1)^2)\). The occupied range ends at \(j\le(\log_2p)/2+O(1)\). Thus the contribution near each singularity to the average is bounded by
\[
 O\left(\sum_{0\le j\le(\log_2p)/2+O(1)}
                   (1+j)^2\bigl(p^{-1}+4^{-j}\bigr)\right)=O(1).
\]
The remainder contributes \(O(1)\) by compactness. As the orbit of \(t\) comprises all its nonzero grid, this proves
\[
       \|\lambda(\eta)\|_{2,\mathrm{av}}^2:=
       {1\over n}\sum_{\delta\in\Delta}\big|\log|\eta^\delta|\big|^2
            \le C_0.                                                     \tag{5}
\]
This uses every complex place of \(H\) up to conjugation. The other choice of Gaussian half or complex embedding gives the conjugate grid or models with the same uniform bound. All old factors occur in the one fixed function. In particular there is no unestimated change of period depending on \(p\).

## The correct integral lattice at all primes

Let \(F=\mathbf Q(\zeta_n)\), choose \(\delta\) generating \(\Delta\), and let \(e\) be the rational idempotent of the primitive simple factor \(F\) in \(\mathbf Q[\Delta]\), with evaluation \(\delta\mapsto\zeta_n\). The coefficient place \(w\mid p\) selected by \(\zeta_n\mapsto\chi(\delta)\) has norm \(p\); its coordinate on \(e\eta\) is that of (4). In particular \(e\eta\ne0\). The elements of \(\mathbf Z[\Delta]\) supported on this simple factor evaluate to the ideal
\[
             J=n\,\mathfrak D_{F/\mathbf Q}^{-1}.                        \tag{6}
\]
Indeed the integral polynomials of degree \(<n\) so supported are the multiples of the monic \(G(X)=(X^n-1)/\Phi_n(X)\), by monic division over \(\mathbf Z\). Their values generate exactly \(G(\zeta_n)\mathcal O_F\). Differentiation at \(\zeta_n\) and the monogenic different prove (6).

Let \(w_k\) be the distinct coefficient primes defined by \(\zeta_n\mapsto\chi^k(\delta)\). They are all the \(D\) primes of \(F\) over \(p\), each of norm \(p\). Nonzero \(e\eta\) in the rational vector space has nonzero image in each character coordinate: the map \(F\to e(\mathcal U\otimes\mathbf Q)\), \(b\mapsto b(e\eta)\), is injective since \(F\) is a field and in fact an isomorphism by the rank count. Tensoring it at a place preserves this property. For each \(b\in J\prod_{(k,n)=1}w_k^{-\ell_k}\), the vector \((eb)\eta\) lies in the **actual integral lattice** \(\mathcal U\). Away from \(p\), (6) makes its operator integral locally. At \(p\) the group order is a unit and the order \(\mathbf Z_p[\Delta]\) is a product of copies of \(\mathbf Z_p\). Each \(w_k\)-component can have denominator up to \(p^{\ell_k}\), paid separately by (4a). Components outside this rational factor are zero. The intersection of all local lattices in \(\mathcal U\otimes\mathbf Q\) is exactly \(\mathcal U\). For \(b\ne0\) the vector is nonzero since \(F\) acts faithfully on \(e\eta\). It is therefore represented by an actual nontorsion unit \(v_b\in H^\times\), up to roots of unity. Every coefficient place is treated at its own class-group length. In particular, we do not identify the lengths at \(\chi\) and \(\chi^{-1}\), and the conjugate split half-division field can be distinct.

The logarithmic embedding \(\lambda\) intertwines \(\delta\) with a cyclic permutation, unitary in the normalized norm of (5). Diagonalizing gives
\[
      \|\lambda(v_b)\|_{2,\mathrm{av}}\le
      \|b\|_\infty\|\lambda(\eta)\|_{2,\mathrm{av}},\qquad
      \|b\|_\infty=\max_{\sigma:F\hookrightarrow\mathbf C}|\sigma b|.
\]
Since \(v_b\) is a unit, its absolute logarithmic height is one-half the normalized sum of the absolute archimedean logarithms. Cauchy–Schwarz gives \(h(v_b)\le C_0^{1/2}\|b\|_\infty/2\). The extension \(H/K\) is abelian. Amoroso–Zannier's relative Dobrowolski bound, Theorem 1.1, applied in relative degree one, gives \(h(v_b)\ge c(K)>0\) uniformly in \(p,b,d\). Only the fixed base \(K\) enters the constant; an assertion only about \(\mathbf Q^{\mathrm{ab}}\) would not justify this application. Thus every nonzero element of the indicated fractional ideal has house at least a fixed positive constant.

Minkowski's convex body theorem on the product of complex disks gives a nonzero \(b\) in that ideal with
\[
 \|b\|_\infty\le C_1
  \left(|\operatorname{disc}(F)|^{1/2}\,N(J)p^{-L_d(p)}\right)^{1/D}.
\]
The constant is absolute from the usual covolume \(2^{-D/2}|\operatorname{disc}(F)|^{1/2}\) and disk volumes. Now \(N(J)=n^D/|\operatorname{disc}(F)|\) and
\[
 |\operatorname{disc}(F)|^{1/D}
       =n\prod_{l\mid n}l^{-1/(l-1)}.
\]
The fixed positive lower bound for the house yields (1). Splitting the divisor sum at \(\log n\) and using Chebyshev's estimate below that cutoff gives \(O(\log\log n)\). Therefore \(L_d(p)\le(1/2+O(\log\log p/\log p))D\). Each position of length at least \(j\) consumes at least \(j\) of this sum. This proves the count for one field; applying the union bound at \(j=3\) gives the common count for the two fields. Finally, put \(r=\dim_{\mathbf F_p}A/pA\). Rubin's actual CM descent and the original parity statement as applied in R159 give \(r\le s_d(p)\le r+1\) and \(s_d(p)=2\lceil r/2\rceil\). Subtracting the two rational Mordell–Weil generators by Kummer proves (2).

## One common sequence

Let \(L/\mathbf Q\) be a fixed normal field containing \(K\), and \(m_y=\prod_{l\le y}l\). One can choose a rational prime \(p\) split completely in \(L(\mu_{m_y})\), with \(m_y<p\ll_L m_y^{521[L:\mathbf Q]}\), by Thorner–Zaman, Theorem 1.1 and (1-6). Apply it with the identity conjugacy class and the abelian subgroup over \(L\). Characters of that subgroup extend to the cyclotomic group, and their conductors over \(L\) divide \(m_y\mathcal O_L\) by norm pullback. Thus \(\log\log p=\log y+O_L(1)\). Mertens gives \(\varphi(p-1)/(p-1)\le(e^{-\gamma}+o(1))/\log y\) and proves (3). There is no need to omit a fixed auxiliary prime from the primorial, since (4) is unconditional throughout the ordinary range. Alternatively (1) holds on R285's protected sequence itself.

R159 provides the exact index and usual descent, R282 an inert-prime bound for a residual group through different finite weights, and R285 an ordinary bound on paired positive elementary divisors of the Mordell–Weil excess using elliptic points. The present estimate covers all sufficiently large split primes and all faithful class-group lengths together. Neither (1) nor (2) supplies a prime with \(\ell_d(p)\le2\).

Primary sources. H. Oukhaba, *Indice des unités elliptiques dans les Zp-extensions*, pp.299–300, https://www.numdam.org/article/BSMF_2007__135_2_299_0.pdf . K. Rubin, “The ‘main conjectures’ of Iwasawa theory for imaginary quadratic fields”, Theorem 3.3, https://doi.org/10.1007/BF01239508 . K. Rubin, “Descents on elliptic curves with complex multiplication”, Theorem 1, https://page-one.springer.com/pdf/preview/10.1007/978-1-4757-4267-1_12 . F. Amoroso and U. Zannier, “A relative Dobrowolski lower bound over abelian extensions”, Theorem 1.1, Ann. Scuola Norm. Sup. Pisa 29 (2000), 711–727, https://www.numdam.org/item/ASNSP_2000_4_29_3_711_0.pdf . J. Thorner and A. Zaman, “An explicit bound for the least prime ideal in the Chebotarev density theorem”, Theorem 1.1, https://msp.org/ant/2017/11-5/ant-v11-n5-p04-s.pdf .

## Registration and precise dependencies

Session: Astra-ShaPair-053b0974-20261205. This is R57 Supplement 288. The exact original unit index and the usual Kummer comparison are the independent [R159](R159-the-exact-tame-unit-index-and-the-fourth-local-digit.md), first commit 328d32269d169f533deff37791fa0137f76c5699, proof blob 2fe210f68d80f5bca299fd061c50f695631a1c3b. The root read its complete text at public source ba1646f9aaa2dc3919bf3dd8f518fa721056a03c. This R159 is not R57 Supplement 159.

The faithful conductor ideal and the least-prime argument retain the prior work in [Supplement 285](R57-two-hundred-eighty-fifth-supplement-two-place-height-bound-for-the-original-paired-summands.md); the present proof derives the mean-square estimate for the actual fixed global unit and treats its finite class-group index at every faithful coefficient place. The root and independent global reviewer read the complete first version and all changes in the strengthened version. Both checked the exact finite Gras hypotheses and each-component statement at Oukhaba pp.299–300, and the fixed-base abelian-extension height bound in Amoroso–Zannier Theorem 1.1. No chosen-place valuation is transported by a coefficient automorphism. The simultaneous short-position count compares exponents in two separately specified fields and does not identify those fields.

The bound covers every sufficiently large ordinary split prime. It does not require geometric nonvanishing from Supplement 281 or omit an additional thin exceptional set. Its comparison with the usual original group only uses the specified exponent one. Neither many short auxiliary positions nor a bound tending to infinity proves either completion target.
