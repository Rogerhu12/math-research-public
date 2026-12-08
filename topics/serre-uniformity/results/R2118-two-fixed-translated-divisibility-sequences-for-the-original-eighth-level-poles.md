# R2118 — Two fixed translated elliptic divisibility sequences for every genuine eighth-level pole

Use the corrected [eighth-level Eisenstein comparison](R2118-a-fixed-rank-one-curve-for-all-eisenstein-eighth-order-comparisons.md). Let \(P=P_A>1\) be its full product of the original exceptional powers assigned to one actual Eisenstein companion, with a true eighth-level marking. Choose pairing power one as there. Write \(J=j(E)\). The following description applies to every non-CM point of this branch; neither the positive cubic support nor the poles are fixed. We use a fixed totally real field \(K=\mathbf Q(\sqrt2,\sqrt3)\) and
\[
 D:\quad Y^2=x(x^2+36x+36),\qquad G=(-2,8),\quad Z=(0,0).
\]
The four conjugates of the point
\[
 C=\big(-6+6\sqrt2+6\sqrt6,\ -36-36\sqrt3-12\sqrt6\big)
\]
are the entire pole support on \(D\). Their differences are torsion, but \(C\) has infinite order and \(4C=2G\). The marked point yields \(R_0=k(2G)+T\in D(\mathbf Q)\) with \(k\in\mathbf Z\) and \(T\in\{O,Z\}\). Put \(I=|4k-1|\), \(H_T=C+T\). Define the denominator ideal \(\mathfrak B_d(H_T)\) at each prime \(\mathfrak q\nmid6\) by
\[
 v_{\mathfrak q}\mathfrak B_d=\max\{0,-v_{\mathfrak q}x([d]H_T)/2\}.
\]
All these points have infinite order; the short integral model has good reduction there and the negative valuation is even. The ideal is defined with no factors at two or three.

* If \(s=m/n\) is the rational cusp parameter of the preceding note, \((m,n)=1\), then
\[
 \mathrm N_{K/\mathbf Q}\mathfrak B_I(H_T)=|m^2-3n^2|_{(6)'},
 \qquad e_q=-v_q J=8v_{\mathfrak q}\mathfrak B_I
 \quad(q\text{ a pole}).
                                                               \tag{1}
\]
For each rational \(q\ge5\) appearing, exactly one prime \(\mathfrak q\mid q\) appears and it has residue degree one. In particular \(\mathfrak B_I\) itself is a \(P\)-th power of ideals, since all original exceptional primes exceed \(37\) and therefore \((P,8)=1\). For every \(d\mid I\) all primes in \(\mathfrak B_d\) already lie above true original poles satisfying \(P\mid q-\chi_{-3}(q)\).
* One necessarily has \((I,35)=1\) and \(9\nmid I\). For \(T=O\) also \(3\nmid I\). These exclusions do not impose a bound on the unremoved prime divisors of \(I\).
* There are an absolute \(c>0\) and fixed finite sets \(\mathcal I_T\subset\mathbf Z_{>0}\) such that the following dichotomy holds once \(P\) exceeds an absolute constant. Either some actual pole \(q\ge P-1\) has \(q^{\lfloor P/2\rfloor}\mid I\), or **every** positive divisor \(d\mid I\) with \(d\le c\sqrt{P\log P}\) belongs to \(\mathcal I_T\). In the first alternative \(I\ge(P-1)^{\lfloor P/2\rfloor}\). As a consequence the upper natural density in the integer parameter \(k\), for either \(T\), of marked points admitting \(P\ge Y\) is \(O(1/\log Y)\) for \(Y\ge3\). The dichotomy holds pointwise; its density corollary is in this fixed Mordell–Weil parametrization.

## 1. Passage to four explicit geometric points

On the quartic \(W^2=9X^4+36X^2+4\) isomorphic to the rank-one curve \(V^2=U^3-36U\), put
\[
 x=9X^2,\qquad Y=9XW,\qquad
 h=-\frac{(4x+Y)^3}{4x(x^2+54x+9Y)}.
\]
Substitution gives the indicated curve \(D\) and \(h\) is precisely the coordinate called \(R\) in the preceding note: substitute \(y=(4X+W)/(X^2+2)\) in \(-y^3(X^2+2)^2/(4(X+y))\). The finite degree-two map to \(D\) extends between smooth projective curves. The poles of \(J\) occur at \(h^2-40h-32=0\).

Here are degree and reduction checks. The divisor of \(4x+Y\) has simple zeros at \(Z,G,A=(-18,72)\) and a triple pole at \(O\); intersect the line \(Y=-4x\) with the cubic. The factor \(x^2+54x+9Y\) has a simple zero at \(Z\), a double zero at \(A\), a simple zero at \(L=(9,-63)\), and a pole of order four at \(O\). Substitution of its quadratic graph gives \(x(x+18)^2(x-9)=0\). Consequently
\[
                  \mathrm{div}(h)=3(G)+(A)-(L)-3(O).
\]
All these calculations persist in characteristic \(q\ge5\). The five sections remain distinct: in the only positive prime at least five where \(x(G)=x(L)\) one has \(q=11\) and the two \(Y\)-values differ modulo it. The leading coefficients of both displayed polynomials are units away from six. Thus \(h\) specializes to a morphism of degree four on each good fiber. Equivalently use the sections \(1,h\) of the line bundle with pole divisor \((L)+3(O)\); there is no common vanishing on a fiber by these divisor calculations.

For reproducibility one may verify the four cusp coordinates by direct substitution of \(C\) and its conjugates. On writing \(x=6u\), their distinct \(u\)-values are the roots of
\[
 u^4+4u^3-10u^2-28u+1=(u^2+2u-7)^2-48,
 \quad u=-1\pm\sqrt2\pm\sqrt6 .
\]
All four are conjugate, and substituting \(x(C),Y(C)\) in \(h\) gives exactly \(20+12\sqrt3\). Both signs occur by conjugation. At each point the derivative of \(h\) vanishes; this follows by differentiating the displayed \(h\) with \(2Y\,dY=(3x^2+72x+36)\,dx\). An alternative polynomial check encodes both the roots and the multiplicities: write \(h=N/M\) using the numerator and denominator above. The norm under \(Y\mapsto-Y\) of \(N^2-40NM-32M^2\), as a polynomial in \(x\), is
\[
              x^6(x+18)^4(x^4+24x^3-360x^2-6048x+1296)^2.       \tag{2}
\]
The line divisor cancellations account for \(x=0,-18\). The four \(x\)-values in the last factor are distinct away from the primes over six, since the norms of their pairwise differences are powers of two times powers of three. For example the three difference norms from \(C\) are \(331776,746496,82944\). Likewise \(x(C),Y(C),4x(C)+Y(C),x(C)^2+54x(C)+9Y(C)\) are units there: the absolute norms are \(1296,1492992,165888,13436928\). Thus the characteristic-zero order at every \(C_i\) is at least two, as follows either by differentiation or by (2) and evaluating \(N^2-40NM-32M^2\) on the other sign of \(Y\). The local expansions specialize with order at least two at every such good prime, since the same denominators are units and \(x-x(C_i)\) is a local parameter. The degree-four morphism \(h\) has exactly eight zeros of \(h^2-40h-32\) with multiplicity, and it takes the two distinct root values at the \(C_i\) also on these fibers. This forces the order at each \(C_i\) to be exactly two on every fiber, with no other zeros. The formula for \(J\) has fourth-order poles at the two \(h\)-values on the \(h\)-line: there \(h\) and \(h^2+14h-32=54h\) are units modulo \(q\). It follows that on \(D\) the pole divisor is \(8\sum_{i=1}^4(C_i)\) over \(\mathbf Z[1/6]\), interpreted after adjoining \(K\). In particular in a neighborhood of each section its reciprocal is a local parameter to the eighth power times a unit.

Since the four reduced sections are distinct and form a regular orbit of \(\mathrm{Gal}(K/\mathbf Q)\), a rational point reduces to one of them at \(q\ge5\) only if \(q\) splits completely in \(K\). Indeed Frobenius at \(q\) must fix that section and \(K\) is unramified outside six. If \(R_0\) reduces to a pole, transitivity of this orbit gives exactly one prime \(\mathfrak q\mid q\) at which \(R_0\) reduces specifically to \(C\). Conversely this local incidence already gives an original pole. Translation by \(-C\) is an isomorphism on the good group scheme; the order of approach to the section \(C\) is the valuation of the formal parameter at \(R_0-C\), namely \(-v_{\mathfrak q}(x(R_0-C))/2\). This establishes the local exponent in (1).

## 2. The two fixed sequences and explicit index congruences

The integral short model obtained by \(x'=x+12\) is \(Y^2=x'^3-396x'+3024\). We prove the full Mordell–Weil basis directly, including saturation at every odd prime. For coprime \(a,b\) with \(b>0\), put \(H=\max(|a|,b)\) and \(h=\log H\). The homogeneous duplication formula at \(x=a/b\) is the ratio
\[
 N=(a^2-36b^2)^2,\qquad M=4ab(a^2+36ab+36b^2).
\]
With \(x=\infty\) use \((a,b)=(1,0)\). The common divisor is at most \(2^8 3^4\). Indeed at a prime at least five dividing \(N\), one has \(a/b=\pm6\) in the residue field. Substituting these values in the last factor of \(M\) gives \(288,-144\), units there. At two an odd \(a\) gives zero valuation in \(N\); if \(4\mid a\), \(v_2(N)=4\). If \(a=2a'\) with \(a'\) odd, then \(v_2(M)=5+v_2((a'+9b)^2-72b^2)\le8\), since the two valuations inside the difference are distinct. At three the only possibilities requiring a bound are \(9\mid a\), giving \(v_3(N)=4\), and \(3\Vert a\), giving \(v_3(M)=3\) by reduction of \(a'^2+12a'b+4b^2\) with \(a'=a/3\). For \(a=0\), take the formula directly. At infinity \(N=1\).

At the real place
\[
              H^4/32\ \le\ \max(|N|,|M|)\ \le\ 1369H^4.
\]
For the lower bound split \(|a|/b\) at \(3,9\). Outside this interval use \(N\), while inside it use \(M\): at positive \(a/b\) the last quadratic is at least \(36b^2\), and at negative \(a/b\) its absolute value is at least \(63b^2\). The upper bound follows termwise. With \(\widehat h_x(Q)=\lim 4^{-j}h(x(2^jQ))\), telescoping gives
\[
 h(x(Q))-\tfrac13\log(32\cdot20736)
 \ \le\ \widehat h_x(Q)\
 \le h(x(Q))+\tfrac13\log1369 .
\]
If \(Q\) is torsion, or if \([\ell]Q=G+T'\) for some torsion \(T'\) and prime \(\ell\ge2\), then \(\widehat h_x(Q)\le(\log 2+\tfrac13\log1369)/4\). Hence \(H(x(Q))<190\). In a monic integral elliptic equation the reduced denominator of \(x(Q)\) is a square, so write \(x=a/d^2\), \(Y=b'/d^3\). Besides infinity the entire search is the following integer calculation.
```python
from math import gcd, isqrt
small = []
for d in range(1, isqrt(190) + 1):
    for a in range(-190, 191):
        if gcd(a, d) != 1:
            continue
        v = a * (a*a + 36*a*d*d + 36*d**4)
        if v >= 0 and isqrt(v)**2 == v:
            small.append((a, d, isqrt(v)))
```
It returns \((-18,1,72),(-2,1,8),(0,1,0),(4,1,28),(9,1,63),(-162,11,4968)\). The corresponding points up to sign are \(G+Z,G,Z,2G,2G+Z,3G+Z\), by the group law. As \(x(4G)=25/196\), Nagell–Lutz on the integral short equation shows that \(G\) has infinite order. The list therefore proves that the full torsion is \(\{O,Z\}\), and it contains no division of \(G\) modulo torsion by any prime. The rank is one since the degree-two nonconstant map from the preceding rank-one genus-one curve becomes an isogeny after translating its image of the origin. Consequently \(D(\mathbf Q)=\mathbf ZG\oplus\langle Z\rangle\), proving the indexed basis without requiring a database saturation assumption. The standard degree-two descent homomorphism at \(Z\) takes a nonzero \(x\) to its square class and takes \(Z\) to \([36]=1\). Since \(x(G)=-2\), every rational point with square \(x=9X^2\), including the boundary by the values at \(O,Z\), is \(k(2G)+T\) as claimed. Conversely only the necessity is used. For a direct check of the algebraic point, the chord and tangent law gives
\[
 2C=(18-12\sqrt2,\ 144-108\sqrt2),\qquad
 4C=(4,28)=2G .
\]
In particular \(C\) is not torsion. For each of its conjugates the same quadruple is rational, so their differences have order dividing four. The difference of the marked rational point and this **specific** cusp has the exact expression
\[
 R_0-C=[4k-1](C+T)
\]
because \(T\) has order dividing two. This separates the actual cusp from the other preimages of \(2G\) under multiplication by four. The first note already gives the rational pole denominator \(|m^2-3n^2|_{(6)'}\). Combining the preceding local exponent and prime uniqueness proves (1), including equality of ideals' norms rather than just an upper bound.

At a good prime \(q\ge5\) the formal subgroup is closed under integer multiplication. Thus \(\mathfrak B_d\mid\mathfrak B_I\) for \(d\mid I\), and each such prime yields an actual pole. We use the existing original relation \(P\mid q-\chi_{-3}(q)\) there, not an auxiliary-field congruence. Here is a small exact certificate for the index exclusions. In each row the rational \(q\) displayed divides the denominator of \(\mathrm N_{K/\mathbf Q}(x([d]H_T))\) in lowest terms and therefore occurs in \(\mathfrak B_d\).
\[
\begin{array}{c|c|r|r}
T & d & q & q-\chi_{-3}(q)\\ \hline
O&3&23&24\\
O&5&73&72\\
Z&5&719&720\\
O&7&7057&7056\\
Z&7&62497&62496\\
Z&9&71&72
\end{array}
\]
The largest prime divisors of \(7056=2^4\cdot3^2\cdot7^2\) and \(62496=2^5\cdot3^2\cdot7\cdot31\) are at most \(31\); the other rows have the same required small-factor property. The table can be checked in the basis \(1,\sqrt2,\sqrt3,\sqrt6\) by the chord and tangent law, taking the product of four conjugates at the end. More explicitly the reduced norms in the order displayed are
\[
 {1296\over529},\
 {669981456\over5329},\
 {6906384\over516961},\
 {5062014011664\over49801249},\
 {64542418704\over3905875009},\
 {15252953276836690704\over1092912886548289}.
\]
For the sixth denominator, its square root is \(33059233=71\cdot359\cdot1297\). If \(d\mid I\) the row would imply \(P\mid q-\chi_{-3}(q)\), incompatible with an original prime \(>37\).

## 3. The pointwise constraint on all small divisors of the marked index

Let \(\mathcal I_T\) be the positive \(d\) for which \(\mathfrak B_d(H_T)\) is the unit ideal after the fixed deletion at six. It is finite by Siegel's theorem on \(S\)-integral points of the one fixed curve over \(K\): all \([d]H_T\) are distinct. This use of Siegel only supplies two fixed lists of exceptional indices. It does not assert that the actual support of \(\mathfrak B_I\) is fixed. The standard height comparison \(h(x([d]H_T))=2d^2\widehat h(H_T)+O_D(1)\) implies
\[
                   \log\mathrm N\mathfrak B_d(H_T)\le C_0 d^2
\]
for one absolute \(C_0\), taking the maximum for \(T=O,Z\) and using the degree four of \(K\). Take \(d\mid I\) outside \(\mathcal I_T\) and an actual prime \(\mathfrak q\mid\mathfrak B_d\). Its rational prime \(q\) is a true pole, so \(q\ge P-1\); its ramification index and residue degree are one. Put \(a=v_{\mathfrak q}\mathfrak B_d\). For a sufficiently small absolute \(c>0\), \(d\le c\sqrt{P\log P}\) implies
\[
                 0<a\le C_0 d^2/\log q<P/2 .
\]
Apply the formal logarithm at \([d]H_T\) over \(K_{\mathfrak q}=\mathbf Q_q\). At positive integral valuation and \(q\ge5\), the formal logarithm preserves valuation and multiplication by an integer increases it by its \(q\)-adic valuation. Consequently
\[
        v_{\mathfrak q}\mathfrak B_I(H_T)=a+v_q(I/d)\equiv0\pmod P .
\]
It follows that \(q^{\lfloor P/2\rfloor}\mid I\). This proves the announced dichotomy for every divisor simultaneously.

For the density consequence fix \(Y\) sufficiently large. If \(P\ge Y\), all primes \(\ell\le c\sqrt{Y\log Y}\) outside a single fixed finite set are forbidden from dividing \(|4k-1|\), unless some prime \(q\ge Y-1\) has its \(\lfloor Y/2\rfloor\)-th power dividing \(|4k-1|\). For the first alternative the Chinese remainder theorem and Mertens' product bound give upper density \(O(1/\log Y)\); the factor at \(2\) may be omitted. For the second alternative the upper density is at most \(\sum_{q\ge Y-1}q^{-\lfloor Y/2\rfloor}\). To justify the infinite union, count for \(|k|\le L\) and use the finite cutoff \(q\le(4L+1)^{1/\lfloor Y/2\rfloor}\); the total error from endpoints is \(o(L)\). Both statements concern the integer parameter of the fixed group and make no claim about densities for all rational elliptic curves.

Earlier elliptic-divisibility estimates in [R32](R32-prime-denominator-rank-one-window.md) concern a different Mordell curve and denominator window. Here the fixed biquadratic translates, the full equalities between local depths and powers of the original product, and the divisor condition on \(4k-1\) are essential. No general finiteness theorem for perfect powers in sequences starting at integral points is used.


## Independent exact verification and the remaining quantified problem

The complete [source note at its immutable commit](https://github.com/Rogerhu12/math-research-public/blob/007a031aea8d5d15788c8a3744fb9f701feaf2ec/topics/serre-uniformity/notes/2026-12-08-two-fixed-translated-elliptic-divisibility-sequences-for-the-eighth-level-poles.md) has been read in full. Independent arithmetic in the basis \(1,\sqrt2,\sqrt3,\sqrt6\), using reduced rational coefficients, verifies \(C\in D(K)\), \(2C\), \(4C=2G\), \(h(C)=20+12\sqrt3\), all four displayed absolute norms, all three difference norms, and all six rational norms in the index table. The polynomial identity (2) has been evaluated coefficient by coefficient over \(\mathbf Z\). The complete height-bounded rational-point enumeration and its six group-law identifications have also been executed; the primes in the index table and the factorizations of \(q-\chi_{-3}(q)\) have been checked exactly.

Thus this theorem identifies fixed sequences and imposes a pointwise condition on every small divisor of the actual index. It supplies neither a uniform bound on \(I\) nor a bound on the original product \(P\). The alternatives allowing a large prime-power divisor of \(I\), or an index with no nonexceptional small divisors, remain part of the original problem. The density estimate is not used as a substitute for excluding those individual indices.
