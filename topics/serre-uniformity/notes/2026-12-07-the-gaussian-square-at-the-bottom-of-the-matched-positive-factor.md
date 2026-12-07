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

## The other matched choice on the same square

Suppose again that \(p\equiv11\bmod24\), \((a^2+b^2)/2=c^2\) and \((3/ab)=-1\), but now \(W=V\). Write
\[
                  s=|\operatorname{Re}\gamma|,\qquad
                  t=|\operatorname{Im}\gamma|.
\]
Then \(s\) is odd, \(t\) is even and both are positive. In fact \(\alpha\bmod P\) is \(\pm i\), so the real part of \(\gamma^2\) is zero modulo \(P\). Equation (2) gives
\[
             s^2\equiv t^2\equiv-\tfrac12\pmod P .
\]
Neither coordinate vanishes, even modulo \(p\). The identity \(a+ib=\epsilon(1+i)\gamma^2\) for a Gaussian unit \(\epsilon\) gives the exact factorization
\[
                 |a^2-b^2|=8st\,|s-t|\,(s+t).
\]
The odd parts of \(s,t,|s-t|,s+t\) are pairwise coprime. This follows from \((s,t)=1\), itself a consequence of \((\gamma,\bar\gamma)=1\).

In each of the following rows there must be a prime \(q\ge5,\ q\ne p\) in the indicated positive odd integer \(L\), with \(v_qL\equiv3\bmod6\) and \((q/p)=-1\). The number of such primes in \(L\) is odd.

| Condition | \(L\) |
| --- | --- |
| \(s\equiv t\bmod p\) | \(s(s+t)\) |
| \(s\equiv-t\bmod p,\ s>t\) | \(s(s-t)\) |
| \(s\equiv-t\bmod p,\ t>s,\ v_2t\) even | \((t/2^{v_2t})(t-s)\) |

For the first two rows, \(L\equiv2s^2\equiv-1\bmod p\). In the third row \(2^{v_2t}L\equiv2t^2\equiv-1\bmod p\), with \(2^{v_2t}\) a square. Hence \((L/p)=-1\) in all three rows. The prime 3 is a square modulo \(p\). At every \(q\ge5\) dividing \(L\), the pairwise coprimality and lifting the exponent give \(v_qL=v_q(a^2-b^2)=v_q V\), since \(p\nmid L\). Once again, the choice \(W=V\) makes a valuation not divisible by three a reversed contact. Its Legendre symbol is positive. The asserted parity follows.

In particular the union of the two matched choices is excluded if \(s>t\) and none of the five odd parts of \(c,s,t,|s-t|,s+t\) has a prime of valuation \(3\bmod6\). Without the ordering assumption, the same valuation condition leaves only \(W=V,\ t>s,\ v_2t\) odd, \(p\mid s+t\). Here \(p\mid s+t\) strengthens to \(P\mid s+t\) since \(s^2-t^2\equiv0\bmod P\) and \(p\nmid st\). Also \(w=4+v_2t\), and \(W=V\) requires \(w\equiv2\bmod3\). Thus the remaining case has \(v_2t\equiv1\bmod6\). This statement preserves the positive absolute values in the three rows, which matter because \(-1\) is a nonsquare modulo \(p\).

## The complete cubic class at a nonresidue divisor

For this statement return to arbitrary coprime positive endpoints \(u=x^P,\ v=y^P\), still prime to six, and to either matched choice \(W=u+\epsilon v\), \(\epsilon\in\{1,-1\}\). Keep the nontrivial cubic field and the other original hypotheses of the matched-field note. This section does not assume that the endpoints or a Gaussian norm are squares. Let \(p\equiv2\bmod3\).

For every \(q\ge5\) dividing \(W\) with \((q/p)=-1\), one has
\[
 q\mid x+\epsilon y,\qquad
                     4P\,\frac{x+\epsilon y}{y}\in\mathbf Q_q^{\times3}. \tag{3}
\]
In particular at a split prime \(q\equiv1\bmod3\) both the valuation and the residue of the normalized unit must pass the cube test, however large \(q\) is. In the Gaussian-square setting of (1), the same \(q\), if split, must satisfy
\[
     [P]_q=[(c/q^{v_qc})/b]_q\quad\text{in }\mathbf F_q^\times/\mathbf F_q^{\times3}.
\]
Here \(x=a^2\) and \(y=b^2\). This gives a further exclusion if every candidate for (1) is split and fails this equality.

To prove (3), put \(W'=u-\epsilon v\) and choose \(r_q=\sqrt{2D}\equiv2v\bmod q\), where \(D=u^2+v^2\). Put \(d'_q=S r_q\). The same good-reduction comparison as in section 2 of the matched-field note gives \(C[P]\simeq A_{(d'_q)^2}[P]\) at \(q\) whether or not \(v_qW\) is a multiple of three. Here \(A_t\) denotes \(Y^2=X^3+t\). The reduction after the common scaling by \((d'_q)^{1/3}\) has linear coefficient of positive valuation \(2v_qS/3\). The globally chosen cube class of \(d\) gives
\[
              [d\,d'_q]_q=[(W')^2r_q]_q=[8v^3]_q=1 ,
\]
because \(W'\equiv-2\epsilon v\bmod q\) and principal units at \(q\) are cubes.

If \(q\) splits in \(M\), the two local curves are therefore inverse cubic twists of \(A_1\). On the first CM line let their characters be \(\psi\vartheta\) and \(\psi\vartheta^{-1}\). For any arithmetic Frobenius lift, equality of the original two traces modulo \(P\) gives
\[
               (\pi-\bar\pi)(\vartheta-\vartheta^{-1})=0\bmod P ,
\]
where \(\pi\) is the actual Frobenius of \(A_1\) at the chosen prime above \(q\). Its norm is \(q\). If the cubic character is nontrivial, one can take a Frobenius lift with \(\vartheta\ne1\): this holds for the unramified nontrivial character and follows by changing the lift by inertia in the ramified case. The difference of the nontrivial cube roots is a \(p\)-unit. Hence \(\pi\equiv\bar\pi\bmod P\), which would make \(q\) a square modulo \(p\). Thus \(\vartheta\) is trivial and \(d'_q\) is an actual local cube. This trace identity also gives the alternative \(\pi\equiv\bar\pi\bmod P\) or \(4W/v\in\mathbf Q_q^{\times3}\) at every split \(q\mid W\), without imposing a Legendre symbol. At an inert \(q\) with \((q/p)=-1\), the matched-field result forces \(3\mid v_qW\); every rational \(q\)-adic unit is a cube. Again \(d'_q\) is a cube.

The residue of \(W'r_q\) is \(-4\epsilon v^2\). Since signs are cubes, the preceding assertion is equivalent to \(4W/v\in\mathbf Q_q^{\times3}\). Finally the order of \(x/y\) modulo \(q\) divides \(2P\) and cannot be divisible by \(p\), since \(q\equiv1\bmod p\) would contradict \((q/p)=-1\). Thus \(q\mid x+\epsilon y\), and
\[
 \frac{x^P+\epsilon y^P}{x+\epsilon y}\equiv P y^{P-1}\pmod q .
\]
The quotient is a \(q\)-adic unit with the indicated residue, which proves (3). In the Gaussian-square setting, \(4P(x+y)/y=8P(c/b)^2\); removing its cube valuation gives the stated residue test.
