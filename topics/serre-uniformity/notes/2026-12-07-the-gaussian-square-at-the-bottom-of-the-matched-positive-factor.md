# A Gaussian square at the bottom of the matched positive factor

Let \(P=p^h\), where \(p>37\) and \(h\ge1\) is an attained exceptional depth. Work on the negative-square-pole locus with \(K=k=M=\mathbf Q(\sqrt{-3})\). Suppose that the coprime positive integers \(u,v\) are squares, \(u\ne v\), \((uv,6)=1\), and \(w=v_2(u^2-v^2)\ge5\). The actual pole conditions imply
\[
  u=a^{2P},\qquad v=b^{2P},\qquad
  q\equiv\chi_{-3}(q)\pmod P\quad(q\mid ab),
\]
for uniquely specified positive coprime \(a,b\). Put \(U=u+v,\ V=u-v,\ S=UV\). Assume the two genuine two-division fields of the original curve \(C:y^2=x^3-3S^2x+2(u^2+v^2)S^2\) and its full-depth CM comparison \(A:y^2=x^3+d^2\) are equal, with \([M(C[2]):M]=3\). Use the choice \(W\in\{U,V\}\) for which \([d/S]=[W]\) in \(\mathbf Q^\times/\mathbf Q^{\times3}\). These assumptions and the local symplectic signs are proved in [the matched-field note, sections 1–4](2026-12-07-the-symplectic-type-and-the-matched-two-division-field-at-negative-square-poles.md).

**Proposition.** Suppose \(p\equiv11\bmod24\), \(W=U\), and
\[
                     (a^2+b^2)/2=c^2,\qquad c>0.
\]
If \(\left(\frac3{ab}\right)=-1\), the set of primes \(q\mid c\) satisfying both
\[
              v_q(c)\equiv3\pmod6,\qquad \left(\frac qp\right)=-1
                                                               \tag{1}
\]
has odd cardinality. In particular, when \(c\) has no prime of valuation \(3\bmod6\), the matched choice \(W=U\) is excluded. There is no upper bound on the support of \(uv\), \(U\), or \(V\) in this test.

For square \(u,v\), the earlier local conditions already force \(W=U\) whenever \(w\not\equiv2\bmod3\), \(3\nmid v_3V\), or \(3\nmid v_pV\). Indeed \(v_2U=1,\ v_2V=w-1\), and \(3\mid v_3W,\ 3\mid v_pW\). Thus any of these alternatives gives an exclusion for the whole matched branch under the other hypotheses of the proposition.

## The norm at the attained depth

In \(\mathbf Z[i]\) take the primary associate \(\alpha\) of \(\alpha_0=(a+ib)/(1+i)\). Here primary means congruent to \(1\bmod (1+i)^3\). Its coordinates before choosing the unit are \((a+b)/2\) and \((b-a)/2\). They have opposite parity. The power of \(i\) needed to make the real coordinate odd is even for \(a\equiv b\bmod4\) and odd otherwise. Choosing the remaining sign to make the associate primary leaves that parity unchanged.

The conjugate ideals \((\alpha),(\bar\alpha)\) are coprime. They lie over odd primes, and any common Gaussian prime would divide both \(2a\) and \(2ib\). Because the norm is \(c^2\), every prime valuation of \((\alpha)\) is even. Choose the primary generator \(\gamma\) of its square-root ideal. Both \(\alpha\) and \(\gamma^2\) are primary generators of the same ideal, hence
\[
                        \gamma^2=\alpha,\qquad \gamma\bar\gamma=c .
\]
The positive integer \(c\) in the second equality is fixed by the complex norm. This factor also comes from the original upper layer. The ideal \((a+ib)\) divides \((a^P+i^P b^P)\), which is \((a^P+ib^P)\) or its conjugate. Thus the two choices interchange the Gaussian factors of the same \(U\).

Write \(\epsilon_a=\chi_{-3}(a)\) and \(\epsilon_b=\chi_{-3}(b)\). Multiplying the true pole congruences gives \(a\equiv\epsilon_a,\ b\equiv\epsilon_b\bmod P\). If \(\epsilon_a=\epsilon_b\), then \(\alpha_0\equiv\epsilon_a\bmod P\). Otherwise \(\alpha_0\equiv-i\epsilon_a\bmod P\). Combining this dichotomy with the parity of the primary unit just calculated gives
\[
 \alpha\bmod P\in
 \begin{cases}
     \{1,-1\},&\chi_{-4}(ab)\chi_{-3}(ab)=+1,\\
     \{i,-i\},&\chi_{-4}(ab)\chi_{-3}(ab)=-1 .
 \end{cases}
\]
The product of characters here is \(\left(\frac3{ab}\right)\), since \(ab\) is odd and prime to 3.

As \(p\equiv3\bmod8\), the completion \(\mathbf Q_p(i)\) is unramified quadratic. The image of \(\gamma\) modulo \(P\) satisfies \(\gamma^8=1\). Hensel lifting identifies it with a unique eighth root of unity in this completion. On these roots conjugation acts by the \(p\)-power map. Consequently
\[
       c\equiv\gamma^{p+1}=\gamma^4=\alpha^2
                    \equiv \left(\frac3{ab}\right)\pmod P .              \tag{2}
\]
This norm computation uses the \(p\)-power map only on roots of unity.

## Prime factors of the positive bottom

Every \(q\mid c\) is \(1\bmod4\), since it divides \(a^2+b^2\) and \((a,b)=1\). In particular \(q\notin\{2,3,p\}\). The lifting-the-exponent identity on the original positive factor gives
\[
                     v_q(U)=v_q(a^2+b^2)=2v_q(c).
\]
For \(3\nmid v_q(c)\), the choice \(W=U\) gives \(v_q(d)\equiv-v_q(S)\bmod3\). The matched-field theorem, section 2, gives \((q/p)=+1\) from the same globally symplectic comparison. Taking the Legendre symbol of (2), and using \((-1/p)=-1\), gives
\[
 \left(\frac3{ab}\right)=\left(\frac cp\right)
     =\prod_{\substack{q\mid c\\v_q(c)\equiv3\bmod6}}\left(\frac qp\right).
\]
This proves the claimed parity. The test on \(c\) retains information lost upon taking the symbol of \(c^2\). The earlier symbol \((3/uv)\) is identically \(+1\) for these square endpoints.

For \(p\equiv5\bmod24\) the same primary square can be reduced in either split Gaussian completion. There \(i,-i\) are nonsquares, so the negative value of \((3/ab)\) is already excluded by the pole congruences alone. For \(p\equiv23\bmod24\), the inert calculation instead gives \(\gamma^{p+1}=1\), and \(c\equiv1\bmod P\) for either value of \((3/ab)\). Neither row gives the exclusion (1) in that prime class.
