# The exact Smith factors of the normalized wild trace and the complete primitive weight

Use the actual period-zero tower of [the degree-p parent trace](2026-12-09-the-degree-p-trace-at-each-parent-of-the-original-period-zeros-and-its-integral-native-moment-pairing.md). Thus
\[
 p=3h-1,\quad M=ph,\quad
 L_1=\mathbf Q_p(b_1)\subset L_2=\mathbf Q_p(b),\qquad
 [L_1:\mathbf Q_p]=h,\quad[L_2:L_1]=p,
\]
and \(b_1,b\) are uniformizers. Both residue fields are \(\mathbf F_p\). Put \(O_i=\mathcal O_{L_i}\), and normalize \(v_1(b_1)=v_2(b)=1\). Then \(v_1(p)=h\), \(v_2(p)=M\). The relative different exponent already computed on this actual tower is
\[
                 d_{2/1}=M+2h-2.
\]
All statements omit the fixed finite exceptions of the cited construction.

The normalized trace has a particularly simple full integral structure. On the basis \(1,b,\ldots,b^{p-1}\) of \(O_2/O_1\), let
\[
 G_{ij}=\frac1p\operatorname{Tr}_{L_2/L_1}(b^{i+j})
                      \qquad(0\le i,j<p).
\]
Then \(G\) is an integral matrix over the discrete valuation ring \(O_1\), with Smith factors
\[
             \underbrace{1,\ldots,1}_{h+1},
             \quad
             \underbrace{b_1,\ldots,b_1}_{2h-2},                 \tag{1}
\]
where each displayed factor is understood up to a unit.

There is an equally exact statement with the complete original marked primitive. Keep
\[
 H=\frac{1}{(1-v)B^2},\quad U=A/B,\quad
 T=(3v\partial_v+5)^{-1}\!\left(\frac{f_2A}{(1-v)B^2}\right),
 \qquad \mathfrak P=HT/U .
\]
Set \(n=h-2\) and
\[
           Q_p(v)=v^2[T/U]_{\le n}.
\]
For the same full basis put
\[
 G^Q_{ij}=\frac1p\operatorname{Tr}_{L_2/L_1}
                        (b^{i+j}Q_p(b)).
\]
Its exact Smith factors are
\[
             \underbrace{1,\ldots,1}_{h-1},
             \quad
             \underbrace{b_1,\ldots,b_1}_{2h}.                   \tag{2}
\]
In particular the one entry reading the native endpoint can vanish without adding any elementary divisor to this complete integral trace lattice. These formulas give the cost of this particular trace operation, rather than a bound on a different Hankel determinant.

## The normalized trace on the whole residue algebra

Write \(c=pA_h\bmod p=-H_h\bmod p\), a unit. The actual modular-polynomial calculation in [the first correction and its fixed moments](2026-12-09-the-first-correction-to-the-parent-isogeny-and-the-fixed-moments-of-the-complete-marked-primitive.md) gives
\[
 b_1=b^p+pL(b),\qquad
 L(V)=\sum_{s=0}^{p-1}V^sL_s(V^p),
\]
with coefficients integral and with the equality interpreted in the integral power basis of \(L_2/\mathbf Q_p\). The monic relative polynomial of \(b\) is, coefficient by coefficient, congruent modulo \(p^2O_1\) to
\[
       X^p-b_1+p\sum_{s=0}^{p-1}X^sL_s(b_1).
\]
Newton's identities already give
\[
 \frac1p\operatorname{Tr}_{2/1}(b^s)
       \equiv-sL_{p-s}(b_1)\pmod {pO_1}\qquad(1\le s<p).       \tag{3}
\]
Together with \(\operatorname{Tr}(1)=p\), this proves \(\operatorname{Tr}(O_2)\subset pO_1\), because the displayed powers are an integral basis over \(O_1\). Thus
\[
                  \lambda=\frac1p\operatorname{Tr}_{2/1}
                          :O_2\longrightarrow O_1
\]
is integral on the whole lattice. It is \(O_1\)-linear and sends \(pO_2\) into \(pO_1\).

For every \(a\ge0\), \(0\le s<p\), the exact relation \(b^p-b_1\in pO_2\) now implies
\[
         \lambda(b^{ap+s})
                \equiv b_1^a\lambda(b^s)\pmod {pO_1}.          \tag{4}
\]
There is no division of a congruence by \(p\) without a trace estimate here: the error in the argument is in \(pO_2\), and \(\lambda\) sends that error into \(pO_1\) by its just-proved integrality.

Consequently the reduction of \(\lambda\) is a linear functional over
\[
 \bar O_1=\mathbf F_p[b_1]/(b_1^h)
 \quad\hbox{on}\quad
 \bar O_2=\mathbf F_p[b]/(b^M),\qquad b_1=b^p.
\]
Its full column over \(\bar O_1\) is (3) and its value at 1 is 1. On reducing further modulo \(b_1\), the fixed-moment calculation gives
\[
 \lambda(b^s)\equiv
 \begin{cases}
       -c^{-1}H_{h-s},&0\le s\le h,\\
       0,&h<s<p .
 \end{cases}                                                   \tag{5}
\]
The case \(s=0\) uses \(H_h=-c\); the last nonzero value is
\(\lambda(b^h)=-c^{-1}\). Formula (4) makes all moments with exponent at least \(p\) zero modulo \(b_1\). Thus, for an arbitrary polynomial representative in \(O_2\), not merely a polynomial of degree less than \(p\),
\[
        \lambda(F(b))\equiv
                 -c^{-1}[v^h]F(v)H(v)\pmod {b_1}.             \tag{6}
\]
Only its coefficients through degree \(h\) occur on the right. This is compatible with replacing \(F\) by its remainder modulo the minimal polynomial, since modulo \(b_1\) the relation is \(b^p=0\).

## Discriminant and exact elementary divisors

By (5) and (4), \(G\bmod b_1\) is supported on entries \(i+j\le h\). Its leading block of size \(h+1\) is reverse triangular with reverse diagonal \(-c^{-1}\). All other rows and columns vanish. Its residual rank is therefore exactly \(h+1\), and the dimension of its radical is \(p-h-1=2h-2\).

The power basis is integral and hence its usual trace discriminant has \(b_1\)-valuation \(d_{2/1}\). For completeness, in a monogenic separable extension the different is generated by the derivative of the minimal polynomial. Its norm is, up to a sign, the discriminant of the power basis. The norm of the prime ideal of \(L_2\) is the prime ideal of \(L_1\), because their residue degree is one. This gives the asserted exponent without a further ramification multiplier. Dividing each of the \(p\) rows of the trace matrix by \(p\) yields
\[
                 v_1(\det G)=d_{2/1}-p\,v_1(p)=2h-2.
\]
There are exactly \(2h-2\) nonunit Smith factors, by the residual rank, and their valuation sum is \(2h-2\). Each consequently has valuation one. This proves (1).

The complete primitive truncation \(Q_p\) is integral, as proved in the fixed-moment source. It starts with \(v^2\mathfrak P_0\), where \(\mathfrak P_0=f_2(0)/5\) is a unit at the retained primes. Since all later coefficients are integral, their terms at \(b\) have strictly greater \(v_2\)-valuation. Hence
\[
                         v_2(Q_p(b))=2.                       \tag{7}
\]
In particular \(Q_p(b)\ne0\). Let \(M_Q\) be its integral multiplication matrix on \(O_2\) in the same basis. We have \(G^Q=GM_Q\); the entries follow from the associativity of multiplication inside the trace. Its determinant is the relative norm of \(Q_p(b)\). Because the residue degree is one, (7) gives \(v_1(\det M_Q)=2\). Thus
\[
                         v_1(\det G^Q)=2h.                    \tag{8}
\]

Apply (6) to \(F(v)=v^{i+j}Q_p(v)\) for all \(0\le i,j<p\). The truncation of \(Q_p\) agrees with the fixed germ \(v^2T/U\) through degree \(h\), so
\[
             G^Q_{ij}\equiv
                -c^{-1}\mathfrak P_{h-2-i-j}\pmod {b_1},       \tag{9}
\]
with negative indices zero. Its leading block of size \(h-1\) is reverse triangular, with reverse diagonal
\(-c^{-1}\mathfrak P_0\); all other rows and columns vanish. The exact residual rank is \(h-1\). There are \(p-(h-1)=2h\) nonunit Smith factors. Equation (8) makes each of their valuations exactly one, proving (2).

## The native corner and the separate physical trace

The corner of (9) is
\[
                 G^Q_{00}\equiv
                   -c^{-1}\mathfrak P_n
                   =-c^{-1}\tau_pN_p(0)^2\pmod {b_1}.
\]
This is the original marked coefficient, with all six old terms. Its vanishing affects this entry but neither reverse diagonal in the two Smith calculations. No assumption on \(N_p(0)\) was used in (1) or (2).

The physical heat residue \(s_{p+1}\) in the parent-trace source has the different exact relative trace
\(\operatorname{Tr}_{2/1}s_{p+1}=-y_{p+1}\). Its codifferent pairing on the parent lattice is a scalar multiple of a unimodular matrix, and the scalar is a unit times \(N_p(1)^2\). This is additional physical information. Multiplication by \(Q_p(b)\) has the exact norm in (7); it cannot be replaced with that physical residue in arbitrary weighted traces on the strength of their one common endpoint alone. Equations (1)–(9) establish the full integral cost of the fixed-primitive trace construction and leave the further physical comparison as the required step.
