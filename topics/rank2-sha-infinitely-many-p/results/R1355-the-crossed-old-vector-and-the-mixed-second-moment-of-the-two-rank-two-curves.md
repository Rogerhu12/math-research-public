# R1355 — 原交叉旧向量的完全消失与两条秩二曲线的混合二阶矩

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-08-the-crossed-old-vector-and-the-mixed-second-moment-of-the-two-rank-two-curves.md)。以下保留全部证明正文。

# The vanishing crossed old vector and the mixed second moment of the two rank-two curves

Put \(K=\mathbf Q(\sqrt{-3})\), \(\delta=\sqrt{-3}\), \(F=\mathbf Q(\sqrt{-2})\), \(q=\chi_{-8}\circ N_K\), and \(\lambda=\xi q\), where \(\xi\) is the cubic character of \(K(\sqrt[3]{15})/K\) with the convention of the [original signed quotient](../notes/2026-12-08-two-rank-two-curves-in-one-fourth-order-toric-quotient-of-a-fixed-rank-zero-newform.md). The curves are \(D:y^2=x^3-648,\ D':y^2=x^3-200\), both of rank two. The definite quaternionic representation \(\Pi\) is that of \(R:y^2=x^3-45000\), and the two reference curves are \(y^2=x^3+81,\ y^2=x^3+25\). Take sufficiently large \(p\equiv11,17\bmod24\). All old functions, their coefficient fields and the finite good Hecke projection below are independent of \(p\).

We prove that one complete crossed vector in this *same* representation is zero. This eliminates both pure second derivatives from the actual first-layer test. The surviving mixed derivative can be computed from a tame modular form of weight \(p^2+1\) after reduction modulo \(p\), with the original good Hecke coefficients. Neither operation proves its nonvanishing.

## Two old projections

Use the order \(\mathcal R=\mathcal O_K+\mathcal O_K\delta^{-1}(1+j)\), \(j^2=-5\), \(j x=\bar xj\), of class number one and unit group \(\mu_6\). Write \(G=\prod_{\ell=2,3,5}\mathcal R_\ell^\times\), \(T^0=\prod_{\ell=2,3,5}\mathcal O_{K,\ell}^\times\), and \(\mathcal S\) for the old shell with Smith factors \((1,4)\) at two and units at three and five. In the convention for a period against \(\psi\) the right eigencharacter is \(\psi^{-1}\). Use the actual old function \(c\) of the [complete old test](../notes/2026-12-08-both-cm-fields-in-the-actual-old-test-for-the-fourth-order-toric-quotient.md), equations (4)–(7). It is supported in \(\mathcal S\) and transforms by \(\lambda^{-1}\) on the left and \(\xi^{-1}\) on the right under \(T^0\). For any such function \(C\) define
\[
 {\cal E}C(x)=\frac16\sum_{\substack{y\in\mathcal R,\,{\rm Nrd}\,y=4\\y\ {\rm primitive\ at}\ 2}} C(yx).
\]
This is a vector in the class-number-one model. The original proof gives \(P_\xi e_R{\cal E}c=k f\) with \(k\ne0\), where \(f\) is the actual original test, \(e_R\) selects the entire \(\Pi\)-packet and \(P_\psi\) denotes the full right old torus projector. It also gives the nonzero basal \(\lambda\)-period of the reference vector and the zero basal \(\xi\)-period of \(f\), by the complete local tests and the two respective complex Rankin values.

Let \(s(x)=jx^\#j^{-1}\), where \(\#\) is the reduced adjugate. This rational anti-involution fixes \(K\) pointwise and acts by
\[
 s\bigl(\delta^{-1}(a+bj)\bigr)=\delta^{-1}(a+\bar b j).
\]
The sign from the adjugate cancels that from \(\bar\delta=-\delta\). Conjugation is the identity on \(\mathcal O_K/(\delta)\), so \(a\equiv b\bmod\delta\) is preserved in both directions. The map preserves \(\mathcal R\), reduced norm, and central divisibility. At every split prime it preserves elementary divisors: adjugation of an integral matrix with elementary divisors \((\ell^i,\ell^j)\) exchanges the two diagonal entries up to integral equivalence; the remaining inner conjugation by \(j\) normalizes the local maximal order. Indeed conjugation by \(j\) alone sends \((a,b)\) to \((-\bar a,-\bar b)\) in the displayed coordinates. At five \(s\) preserves the valuation. Put \(c^\star=c\circ s\). It has left character \(\xi^{-1}\) and right character \(\lambda^{-1}\) on \(T^0\).

Choose one sufficiently deep fixed old level for both returned vectors and the complete old torus translates used in projecting them. This is possible since the local field tori modulo scalars at the old places are compact. Choose \(e_R=\sum_d b_d T_d\) as a polynomial in the good Hecke algebra on that common level, expressed in integral Hecke operators with \((d,30)=1\); discard the finitely many primes dividing these \(d\)'s or fixed denominators. Within \(\Pi\), replacing an isolating projector by the one for this larger finite level does not change its action on the original smaller space: its eigenvalue is one on the entire packet and zero on the others. At the good places the factors are spherical. At each old place the full \(\xi^{-1}\) and \(\lambda^{-1}\) eigenspaces of the specified local representation have dimension one: at two and three use the complete torus, including the uniformizer class at three, and at five use the actual division-algebra type. These are the local toric multiplicity-one assertions and actual test lines of the original quotient. Global automorphic multiplicity one for the definite Jacquet–Langlands transfer then makes the simultaneous full right \(\lambda^{-1}\) eigenspace in \(e_R\) a single line. This does not make the old \(\Pi\)-isotypic space itself one dimensional.

For any old vector, its complete toric period against \(\psi\) is unchanged by first applying \(P_\psi\), including on a prescribed wild sphere since the wild translation is at \(p\). This follows by Haar change of variables, and holds for individual values of the finite toric polynomial by finite Fourier inversion. It applies to \({\cal E}c^\star\) on the \(\lambda\)-side even though compact-unit equivariance alone need not extend to the old uniformizer.

Evaluate the two periods of \(e_R{\cal E}c\) and \(e_R{\cal E}c^\star\) first at the basal vertex. In the class-number-one reindexing of the preceding note, the term for \(T_d\) is the full norm-\(4d\) sum of \(c\) or \(c^\star\), primitive at two, divided by six. The old compact-unit character is already absorbed by right equivariance in each case. The norm-\(4d\) indexing follows from the coprime norm-four and good integral ideals; all elementary divisors in \(T_d\) are included. There is no primitivity condition at \(p\) at this basal vertex. On the full sums \(s\) is a bijection, retaining the same multiplicity and without conjugating any external coefficient. One can sum over *all generators before dividing by six*; there is no need for \(s\) to descend to a bijection of left-unit orbits as left-unit orbits. Thus the basal periods of the two vectors with their respective characters are equal. The original one vanishes. The reference basal functional is nonzero on the unique full right \(\lambda^{-1}\) line, and hence is injective on it. We obtain the vector identity
\[
                           P_\lambda e_R{\cal E}c^\star=0 .          \tag{1}
\]
This uses equality of the completely reindexed sums for each \(T_d\). A claim that \(s\) commutes with all right translations would interchange left and right and would not prove (1).

## The full two-coordinate measure

In the study-prime frame of the original quotient write
\[
 u=u_p(a)=-\frac{\log_p(a/\bar a)}{2\log_p(\gamma/\bar\gamma)},
 \qquad v=u_p(b).
\]
These are in \(\mathbf Z_p\) for \(p\)-units \(a,b\). For radius \(m\ge1\), let \(\mu_m\) be the finite two-coordinate measure given by \(b_d c(\delta^{-1}(a+bj))/6\) at \((u,v)\bmod p^{m-1}\), summed over *all*
\[
  Na+5Nb=12d p^m,\quad a\equiv b\bmod\delta,\quad p\nmid ab,\quad
           \delta^{-1}(a+bj)\text{ primitive at }2.                 \tag{2}
\]
All old finite evaluations and good Hecke factors occur here. The exact normalization of its pushforward by \(u-v\) is \(k\) times the original \(\xi\)-sphere polynomial with the common fixed old volumes. The pushforward for \(c^\star\) by \(u-v\) equals that for \(c\) by \(u+v\): apply \(s\) on (2), noting \(u_p(\bar b)=-v\). Equation (1) and full toric integration therefore give
\[
                (u+v)_*\mu_m=0                                     \tag{3}
\]
as an equality of finite group-ring elements over the coefficient field, for each \(m\), including the imprimitive characters of that very sphere. Equivalently, with \(U,V\) the two group generators, \(\mu_m\) belongs to the integral ideal \((U-V)\) after clearing fixed denominators. Indeed \(U,V\mapsto T,T\) is the quotient by that ideal, with \(U^{p^{m-1}}=V^{p^{m-1}}=1\). No division by \(p^{m-1}\) is needed.

At \(m=2\) use \(u,v\) modulo \(p\) and write \(J_i=\int(u-v)^i\,d\mu_2\). Since all moments along \(u+v\) vanish, subtraction gives
\[
          J_2=-4\int uv\,d\mu_2,\qquad
          J_3=-2\int(3u^2v+v^3)\,d\mu_2\pmod p.                    \tag{4}
\]
The constant vanishes exactly; the original first moment vanishes modulo \(p\). Thus \(J_2\ne0\) is the original second binomial test up to the nonzero factor \(2k\) and implies finiteness of both usual primary groups. When \(J_2=0\), \(J_3\) is the original third binomial test up to \(6k\) and its nonvanishing implies finiteness for at least one. This uses the first-layer unit of the reference and signed usual control for the actual two curves from the original quotient.

## Conjugating the individual unary slots

Expand (2) using the finite Fourier expansion on the independent old units, extending by zero, as in the preceding note. Every surviving term has ideal characters \(A=(\nu\xi)^{-1}\kappa^{-1}, B=\nu^{-1}\kappa\), where \(\nu^2=q,\ \nu^c=\nu^{-1}\), and \(\kappa^c=\kappa\). In particular \(A^c/A=q\xi^2,\ B^c/B=q\). For the following termwise conjugation argument, refine each valuation stratum by the *exact* valuations at the old primes, including a zero residue if necessary. For fixed norm only finitely many can occur. Take out \(a_0,b_0\) products of \(2,\delta,5\) to those powers, so \(a'=a/a_0,\ b'=b/b_0\) are coprime to all old primes. Evaluate \(\xi\) only on these prime-to-conductor ideals. The old Fourier term is a fixed scalar times \(A((a'))B((b'))\). The ratios of the removed generators to their conjugates are roots of unity; they affect neither angular logarithm. This is an independent reindexing on each normalized unary sum. The original coupled congruence modulo \(\delta\) is already included in its zero-extended Fourier expansion.

In (2) both \(a,b\) are units at two: reduction of the norm equation mod two shows that one being nonunit implies the other is nonunit, contradicting primitivity. Since \(Na+5Nb\equiv4\bmod8\), \(Na\equiv-Nb\bmod8\) for odd \(Nb\). Thus \(\chi_{-8}(Na)=-\chi_{-8}(Nb)\); removing \(3\) and \(25\) norm factors changes neither sign. For a term \(u^i v^j\), average separately over \(a'\leftrightarrow\bar a'\) and \(b'\leftrightarrow\bar b'\). Its multiplier is
\[
 \frac{(1+(-1)^i\chi_{-8}(Na)\xi((a'))^2)
              (1+(-1)^j\chi_{-8}(Nb))}{4}.                         \tag{5}
\]
In the actual mixed second moment this leaves only \(\chi_{-8}(Nb)=-1,\ \chi_{-8}(Na)=1,\ \xi((a'))\ne1\). The two cubic terms in (4) retain the same two quadratic norm signs, with the cubic factor \(1+\xi((a'))^2\) in place of \(1-\xi((a'))^2\). In the isolated primitive norm-four return \(Na=7,Nb=1\), the log of \(b/\bar b\) vanishes. At the split primes of norm seven also \(\xi((3+\omega))=1\), since \(15\equiv1\bmod7\). In particular the separate nonzero angular coefficient of the normalized \(B\)-unary form at seven in the previous note does not prove (4) nonzero.

For clarity the normalized first \(B\)-derivative itself has a simple support description away from the old primes. For a split prime \(\ell=\mathfrak l\bar{\mathfrak l}\), put \(b=B(\mathfrak l)\), \(\epsilon=\chi_{-8}(\ell)\), \(u_\ell=u_p(\mathfrak l)\), well defined since \(K\) has class number one and units have zero logarithm. The coefficient at \(\ell^e\) of the angular deformation, formally in a characteristic-zero variable \(z\), is
\[
 b^e\sum_{h=0}^e \epsilon^{e-h}\exp((2h-e)u_\ell z).
\]
If \(\epsilon=-1\) and \(e\) is odd its constant is zero and its first derivative is \((e+1)b^eu_\ell\). For even \(e\), or for \(\epsilon=1\), its first derivative is zero. At an inert \(K\)-prime there are only even ideal-norm exponents with zero angular derivative. Multiplicativity therefore forces the mixed term's \(B\)-norm \(Nb'\) to have exactly one split-in-\(K\), inert-in-\(F\) prime to odd exponent, with all other such exponents even. In characteristic zero the corresponding derivative is that one displayed logarithm times the remaining unvaried factors. Reduction can introduce further zeros. The prime and its cofactor depend on the norm equation (2).

## A tame modular input of weight \(p^2+1\) in the mixed test

There is a finite form version of the second moment, without exact-valuation refinement. Use the original finite old strata: below the modulus exponents remove the fixed powers and impose the remaining unit condition; on a zero old residue remove the modulus power and leave the unrestricted tail. The character there is trivial on the stabilizing local units, so the latter slot has the corresponding unramified Euler factor, with its value determined by the other old components. This is the usual fixed dilation and Euler depletion of the ray theta series, precisely as for (7) in the preceding note. Denote the two positive integer norm shifts by \(r_a=N a_0,\ r_b=5N b_0\). The Fourier coefficient to extract is still \(12dp^2\) and the unshifted norms \(n,m'\) satisfy \(r_a n+r_bm'=12dp^2\). All old scalar coefficients, including any factor six for passing between element sums and ideals, remain those of the original finite expansion.

For a normalized unary ideal character \(C\) in either slot, write \(\Theta_{C,p+1}\) for its CM theta series with summand \(C(\mathfrak a)\alpha^{p+1}\) at \(\mathfrak a=(\alpha)\). The power is well defined because \(6\mid p+1\). Apply the same specified old Euler depletions to both series below. Define
\[
        P_{C,p}=(\Theta_{C,p+1}-\Theta_{C^c,p+1})/p .
\]
This is a characteristic-zero tame modular form of weight \(p+2\) with integral \(q\)-expansion at \(p\). The two holomorphic CM inductions have the same finite nebentype, since conjugation is trivial on rational ideals. Reindexing the second sum by conjugation gives exactly \(C(\mathfrak a)(\alpha^{p+1}-\bar\alpha^{p+1})/p\), including the old restrictions, which are stable under conjugation. Integrality follows termwise since the residue Frobenius at \(p\) is conjugation and \(\alpha^{p+1}\equiv N\alpha\bmod p\). On a good tame \(\Gamma_1\)-model the \(q\)-expansion principle gives its integral modular reduction. One can equally retain its two integral coefficient arrays throughout.

Write \(k_p=-p/(2\log_p(\gamma/\bar\gamma))\), a unit of \(K_p\). For \(\alpha\) a \(p\)-unit,
\[
       u_p(\alpha)\equiv k_p\,
              \frac{\alpha^{p+1}-\bar\alpha^{p+1}}{p\,N\alpha}
                     \pmod p .
\]
Indeed \((\alpha/\bar\alpha)^{p+1}\) annihilates its Teichmüller part and \(\bar\alpha^{p+1}\equiv N\alpha\bmod p\). Let \(\vartheta=q_0\,d/dq_0\) for the Fourier variable \(q_0\). On the desired coefficient we have \(1/(nm')=-(r_b/r_a)n^{-2}\bmod p\). Consequently for *each normalized old term* the mixed reading \(\int uv\) is obtained using the coefficient at \(12dp^2\) of
\[
   -\,k_p^2\frac{r_b}{r_a}\,
   (\vartheta^{\,p-3}\bar P_{A,p})(q_0^{r_a})\,
                         \bar P_{B,p}(q_0^{r_b}) .                  \tag{6}
\]
Bars on \(P\) denote reduction here. If one unshifted norm is divisible by \(p\), both are and the derived first factor kills it, as required in (2). The sign and \(r_b/r_a\) in (6) use differentiation before dilation. The Katz theta operator at prime-to-\(p\) level raises weight by \(p+1\); hence the displayed product has weight
\[
                   2(p+2)+(p-3)(p+1)=p^2+1 .
\]
For the theta operator and \(q\)-expansion principle see [Katz, *p-adic properties of modular schemes and modular forms*](https://web.math.princeton.edu/~nmk/old/padicpropMFMS.pdf) and [Katz, *A result on modular forms in characteristic p*](https://web.math.princeton.edu/~nmk/old/modformcharp.pdf). The complete original test uses (6) summed with the fixed old Fourier coefficients, the \(b_d\)'s, the single orbit division, and the nonzero factor from (4). It is not the assertion that a nonzero modular form has a nonzero selected coefficient or that the original quaternionic weight-two projector is a projector on every one of these higher-weight forms. The required horizontal nonvanishing of the complete mixed or cubic reading remains open.
