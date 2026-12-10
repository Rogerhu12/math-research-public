# One sequence of CM forms for both curves: exact recovery by the middle value over critical twists

R57 Supplement 345. This result is for the two original curves simultaneously. In particular the sequence of untwisted modular forms below can be fixed without knowing the two-variable class groups. An interior critical twist on either quadratic twist of the same form gives an actual finite integral cohomology group.

Use R333, R342 and R344. Let \(p>3\) be inert in \(K=\mathbf Q(i)\), away from the old exceptions. For \(d=137,219\), use the full class module \(C_d\), its ideals \(J_{di}\), and its orders
\[
 G_{di}(t)=\min_{f\in J_{di},\,\nu}\{v_p([Z^\nu]f)+t|\nu|\},
 \qquad W_{di}=G_{di}(1),\qquad t=1,2,\ldots.
\]
Here \(Z_j=\psi_d(\gamma_j)^{-1}\gamma_j-1\) at the actual Tate point. Define \(B_{di}\) by the right side of R344 (2), zero for \(i\ge b_d\); one may always replace it by the larger angular integer \(w_d\). Thus \(W_{di}\le B_{di}\). Outside \(O_\epsilon(X^\epsilon)\) inert primes up to \(X\), simultaneously \(w_d\le (1/8+o(1))p\), since \(p+1\) is even. Take \(p\) large in this set; all the assertions with specific cardinal bounds work whenever their displayed size conditions hold.

## The same form, with only the Tate twist varying

For **any** \(c\in\{1,\ldots,p-1\}\), take \(0\le u<p\) and put
\[
 v=2p+c-u,\quad k=1+p^{t-1}(u+p v),\quad
 \ell=p^{t-1}(pu+v),\quad M_t=1+p^{t-1}(p+1)(2p+c).
\]
Then
\[
 k+\ell=M_t,\qquad k-p\ell=1-(p^2-1)p^{t-1}u,\qquad
 k-\ell=1+(p-1)p^{t-1}(v-u)>2.                                  \tag{1}
\]
The last inequality uses \(v-u\ge c+2\). Let
\[
 \eta_d=\psi_d^k\bar\psi_d^{-\ell},\qquad
 H_d(t,c,u)=H^2(G_{K,S_d},O(\chi_{\rm cyc}\eta_d^{-1})),
 \qquad L_{di}(t,c,u)=v_p\operatorname{Fitt}_{O,i}H_d(t,c,u)
\]
with \(O=\mathbf Z_{p^2}\) and the minimal set of places of R344. **These are finite modules**, with
\[
 H_d(t,c,u)\simeq(C_d)_{\eta_d}.
\]
Indeed \(\bar\psi_d\bmod p\) is the \(p\)-th power of the reduction of \(\psi_d\). Thus (1) keeps the *exact* tame character. It is unnecessary for \(k,\ell\) to be separately \(1,0\) modulo \(p^2-1\). At old inertia the wild principal characters are trivial, so the same old-place vanishing applies as in R342. The mod \(p^n\) character factors through the original \(p^n\)-division field, and the global and study non-invariants needed for R344's strict class group and Poitou–Tate identification hold by the tame character. Now
\[
  \chi_{\rm cyc}/\eta_d=\psi_d^{-M_t}\chi_{\rm cyc}^{1+\ell}.
\]
The cohomological convention and Shapiro in R342 apply at \(1+\ell<(M_t+1)/2\), the complementary argument \(k\) being in the region of absolute convergence by (1). Apply [Kato, *Astérisque* 295, Theorem 14.5(1)](https://archive.numdam.org/item/AST_2004__295__117_0.pdf#page=121), only its finiteness statement, to this induced lattice. Rational vanishing suffices by finite generation. Since \(M_t\) is odd and \(\psi_d=\psi_1\chi_d|_{G_K}\), the modular forms here are the two fixed quadratic twists by \(\chi_{137},\chi_{219}\) of
\[
                f_t=\operatorname{AI}_{K}^{\mathbf Q}(\psi_1^{M_t}),
\]
where \(\psi_1\) belongs to \(y^2=x^3-x\). For fixed \(c,t\), the untwisted form is independent of \(u,d\).

## Exact sampling with a bounded total number of exceptions

For each \(d,i\) there is a set \(E_{di}\) of pairs \((t,c)\) with
\[
 |E_{di}|\le W_{di}-D_{di},\qquad
 D_{di}=\min_{f\in J_{di},\,[Z^\nu]f\ne0}|\nu|,                  \tag{2}
\]
such that
\[
 \begin{split}
 L_{di}(t,c,u)&\ge G_{di}(t) \quad\text{always},\\
 \#\{u:L_{di}(t,c,u)=G_{di}(t)\}
       &\ge p-W_{di}\quad\text{if }(t,c)\notin E_{di}.            \tag{3}
 \end{split}
\]
The simultaneous count in (2) is over the entire infinite sequence of levels and all \(p-1\) choices of \(c\) together.

Fix \(d,i\), suppress them, and at each \(t\) select one \(f\in J_i\) attaining the minimum. Write \([d_-(t),d_+(t)]\) for the span of the minimizing degrees across the ideal. Monotonicity of the minimizing degrees (compare the same affine functions at two arguments) gives
\[
         \sum_{t\ge1}(d_+(t)-d_-(t))\le W-D.
\]
For \(\alpha_j=p^{-1}\log\psi_d(\gamma_j)\bmod p\), the coordinates are
\[
 Z_j(\eta_d)/p^t\equiv u\alpha_j-v\sigma\alpha_j\pmod p.
\]
The \(\alpha_j\) form an \(\mathbf F_p\)-basis of \(\mathbf F_{p^2}\) by the full principal image. Hence the two linear forms in \(u,v\) give an invertible change over the residue field: the ratio of two basis elements is not fixed by \(\sigma\). After division by \(p^{G(t)}\) the evaluation of \(f\) reduces to a nonzero polynomial \(P_t(U,V)\) with total degrees in \([d_-(t),d_+(t)]\). Indeed the weighted initial polynomial of \(f\) has distinct monomials, and the substitution is invertible. Fitting base change gives the lower bound in (3) and equality wherever this polynomial does not vanish.

Let \(m_t(c)\) be the multiplicity of \(U+V-c\) in \(P_t\). Because \(c\ne0\), this linear polynomial has largest minus smallest total degree one. This difference is additive on products, by multiplying the highest and the lowest homogeneous parts separately. Consequently
\[
  \sum_{c=1}^{p-1}m_t(c)\le d_+(t)-d_-(t),\qquad
  \sum_{t,c} m_t(c)\le W-D.                                     \tag{4}
\]
Take \(E=\{(t,c):m_t(c)>0\}\). Off \(E\), \(P_t(U,c-U)\) is nonzero of degree at most \(W\). It has at most \(W\) roots in the prime field. This proves (2)–(3).

For both curves and both \(i=0,1\), put \(B=\sum_{d,i} W_{di}\le (1/2+o(1))p\). At least \(p-1-B\) choices of **one** \(c\) work for all \(t\) and all four tests: at each \(t\) at least \(p-B\) common \(u\)'s realize the four exact orders. A common \(u\) need not stay the same between levels. For each individual test the median of the \(p\) values is the exact order since \(2W_{di}<p\). Taking the minimum over just the first \(B_{di}+1\) choices of \(u\) also suffices off its exceptional pairs.

## A single common lift controlling the total excess, even on exceptional lines

Now allow \(c\) in (1) to be replaced by \(c+pz\), \(0\le z<p\). The same finiteness and identifications hold. Let \(H_{di}(t,c,z)\) denote the median over the \(p\) values of \(u\) of \(L_{di}(t,c+pz,u)\). At least \(p-B\) choices of a **single** \(z\) satisfy, simultaneously for both curves and \(i=0,1\),
\[
  0\le H_{di}(t,c,z)-G_{di}(t)\le m_{di,t}(c)
   \quad\text{for every }t\ge1,\ 1\le c<p.                        \tag{5}
\]
In particular the sum of all these excesses, over the four tests, all the nonzero lines and all levels, is at most \(B\). This controls a physically different weight sequence for each lift. It does not assert such an excess bound on a prescribed unlifted exceptional line.

To prove (5), again suppress \(d,i\) and use the selected series \(f\). Substitute the actual parameters \(u=U,v=2p+C-U\), using principal exponentials on the wild group, and divide by \(p^{G(t)}\). This gives an integral restricted series \(F(U,C)\), reducing to \(P_t(U,C-U)\). In detail, each \(Z_j\) is \(\exp(p^t A_j(U,C))-1\) with \(A_j\) integral affine linear. In the term indexed by \(\nu\) of \(f\), the exponential terms of total order \(n\ge|\nu|\) are polynomials of degree at most \(n\), of valuation before division at least
\[
                 v_p(f_\nu)+tn-v_p(n!).
\]
This follows from the integral multinomial coefficients. Integrality also follows directly from \(Z_j\in p^tO\langle U,C\rangle\) and the weighted minimum. The bound tends to infinity for fixed \(t\).

Put \(m=m_t(c)\). The minimum coefficient valuation \(r\) of \(F(U,c+pZ)\) is at most \(m\): the coefficient series of \((C-c)^m\) in \(F\) has nonzero reduction. After division by \(p^r\), the resulting nonzero reduction has degree at most \(r\) in \(Z\), because every \(Z^j\) carries \(p^j\). Its degree in \(U\) is at most \(W+r\). Indeed \(G(t)\le tW\) by R333, and for \(n\ge W+r+1\),
\[
            tn-v_p(n!)>tW+r
\]
since \(W+r\le 2W<p-2\): up to \(p-1\) use the zero factorial valuation, and for \(n\ge p\) use \(v_p(n!)\le n/(p-1)\). Thus all higher terms disappear. Specializing \(Z=z\) can kill this entire polynomial in \(U\) for at most \(r\) residues. Otherwise all but at most \(W+r\) choices of \(u\) give valuation \(G(t)+r\) for the chosen \(f\). More than half remain since \(W+r\le 2W<p/2\) for the indicated primes. The true Fitting value is bounded above by the value for that member. Now exclude the bad \(z\)'s for all \(d,i,t,c\) using (4), proving (5).

## A certificate on an entirely prescribed sequence

Use \(c=1,z=0\) throughout, and put \(H_d(t)=H_{d1}(t,1,0)\). No search over forms is needed. The following are equivalent for each original curve:

1. Its usual \(\mathrm{Sha}(E_d/\mathbf Q)[p^\infty]\) is finite.
2. There are more than \(B_{d1}\) distinct \(t\ge1\) with \(H_d(t+1)-H_d(t)\le1\).
3. \(H_d(t)\) is eventually constant.
4. For some \(t\ge1\), \(H_d(t)<2t\).

Indeed in the finite case R333 gives eventual constancy of \(G_{d1}\); (2)–(3) give eventual equality with the prescribed medians. In the infinite case the actual corank is even and positive by R325. Thus \(G_{d1}(t)\ge2t\) and \(G_{d1}(t+1)-G_{d1}(t)\ge2\) by the rank argument in R333. An observed difference at most one requires an exceptional pair at the **left** endpoint, since the next median can only be too large. There are at most \(W_{d1}\le B_{d1}\) such endpoints. In fact the lower bound \(2t\) applies to every individual twist in case of failure. In item 4 one can equivalently test just one individual value \(L_{d1}(t,1,u)<2t\) for some \(t,u\).

This gives a family of genuine finite groups, with the same modular weight on the two sides and certified allowances for cancellations. It still requires an upper estimate at one of the two original twists for infinitely many different \(p\). The angular bound grows with \(p\); it does not provide this missing strict inequality.
