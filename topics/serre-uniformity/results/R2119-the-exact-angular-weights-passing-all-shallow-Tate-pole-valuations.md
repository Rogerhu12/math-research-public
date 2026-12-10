# The exact list of marked angular weights passing every shallow-pole valuation

Under the full signed nonsplit-normalizer marking at $p>37$ let $N=p^2-1$, $k=\mathbf F_{p^2}$, and take $g$ of norm one as in the marked cross-ratio test. Write $V_{\mathbf x}=gU_{\mathbf x}/U_{\mathbf x}$ for all four distinct signed labels. Use the convention $e_j=N^{-1}\sum_{r\in k^\times}[r]^{-j}r$, with $j$ even modulo $N$. Consider only angles nontrivial on $g$. In particular $j=0,p+1$ never occur. Let $u$ be the representative of $-j\bmod N$ in $[1,N-1]$; write

$$
                   u=a+bp,\qquad 0\le a,b<p,\qquad
                   d=(a+b)\bmod(p-1),\quad 0\le d<p-1.

$$
When at least one original pole has $p^2\nmid m_q=-v_q(j(E))$, the **entire marked input line** at $j$ has $p$-divisible valuations at all true poles exactly when

$$
       a+b\le p-5,\qquad\text{or}\qquad
       d\le p-5\ \text{ and }\ p\mid\operatorname{num}(B_{d+2}).

$$
Here $B_n$ are the ordinary Bernoulli numbers. If neither condition holds there is a marked input with non-$p$-divisible valuation at a place above any fixed shallow pole. If all original poles have $p^2\mid m_q$, all angular inputs pass the pole condition. These statements concern the valuation condition; the own-prime power condition is the additional test in [the exact low-jet theorem](R2119-the-exact-low-order-jets-of-every-ordinary-marked-cross-ratio-weight.md).

### The signed tuple factor

Write $\Xi_j=\sum_\delta [z]^j$ with both sum and difference in each of the four pairs defining $U$ and signs $+,+,-,-$. For every even $0< j<N$ other than $2,p+1,2p$, at least one true tuple has $\Xi_j\ne0\bmod p$. Indeed if all were zero, put $H(x)=x^j$ on $k$ with $H(0)=0$. The symmetric pair values $H(x+y)+H(x-y)$ on nonzero, distinct signed labels would equal $s_x+s_y$ for uniquely determined $s_x$; this is the four-distinct-label identity, obtained by fixing one base index and dividing the resulting additive constant by two. By uniqueness and $H(rx)=r^jH(x)$, $s_x=cH(x)$. Consequently

$$
               (1+z)^j+(1-z)^j=c(1+z^j)\qquad (z\ne0,\pm1).

$$
For $j<p^2-3$ its $p^2-3$ roots force a polynomial identity and the constant term gives $c=2$. The number of base-$p$ digits counted with multiplicity in $j$ is even. If it is at least four, choose two occurrences among these digits, giving a proper positive even exponent $h$ (equal to $2,p+1$, or $2p$); Lucas' formula gives $\binom jh\ne0\bmod p$. This contradicts the identity. Total digit count two gives exactly the three exceptions. For the remaining maximum $j=p^2-3=N-2$ the same identity uses inverse squares on the indicated domain. Clearing $z^2(1-z^2)^2$ gives a polynomial of degree at most six vanishing at all $p^2-3$ arguments, which is impossible on substituting $z=1$ in the cleared identity. This proves the assertion without any assumption about the actual elliptic curve.

### The two universal cusp factors

Choose the cusp functional $B(v)=\operatorname{Tr}_{k/\mathbf F_p}(v)$. The signed Tate formula gives the coordinate of $\operatorname{div}(e_jU)$ as

$$
          \frac{\Xi_j}{2pN}\,A(u)S(d),\quad
       A(u)=\sum_{B(v)=1}[v]^u,\quad S(d)=\sum_{s=1}^{p-1}[s]^d s(s-p).

$$
The other cusps are Cartan translates and the factor for $V$ is the unit $g^j-1$. Actual rationally normalized valuations are these width-$p$ orders times $m_q/p$, and all the relevant ramification indices are prime to $p$.

The reciprocal polynomial of the trace-one elements is $P(Z)=1+Z^{p-1}-Z^p$. Their positive power sums in $k$ have generating series

$$
                  -ZP'(Z)/P(Z)=Z^{p-1}/(1+Z^{p-1}-Z^p).

$$
For $u<N$ a nonzero coefficient requires $u=(h+1)(p-1)+l$ with $0\le l\le h\le p-1$, when it equals $\pm\binom hl\ne0$. In this range no two such intervals overlap: the last interval can meet the next starting point only at $u=N$, which is excluded. Since $u=b(p-1)+(a+b)$, this condition is equivalent to $a+b\ge p-1$. In that case $h=b,\ l=a+b-(p-1)$. If $a+b<p-1$, the tentative $h=b-1,\ l=a+b$ fails. Thus $A(u)$ is a unit precisely in the former case.

When $a+b<p-1$, $d=a+b$ is positive and $[r]^u$ restricts nontrivially to $\mathbf F_p^\times$. Then $v_p(A(u))=1$ exactly. For a complex embedding write $\chi(v)=[v]^u$, $\eta=\chi|_{\mathbf F_p^\times}$; both are nontrivial. Additive-character orthogonality gives $A(u)$ as a product of the quadratic-residue-field Gauss sum of $\chi$ (over $k$) and a prime-field Gauss sum of $\eta^{-1}$, divided by $p$, up to a nonzero root of unity. The respective absolute values are $p,\sqrt p$, by the finite Gauss sum identity, so $A(u)\overline{A(u)}=p$. Both factors are algebraic integers. Since $A(u)$ already has positive valuation, its valuation equals one. If $d=0$ one has $a+b=p-1$ for the nontrivial exponents here, so the unit case above already settles it.

For $d=p-3$, $S(d)\equiv-1\bmod p$. Otherwise $0\le d\le p-5$, and

$$
                        S(d)\equiv\frac{2p}{d+2}B_{d+2}\pmod{p^2}.

$$
Indeed expand $[s]/s\equiv1\bmod p$ to obtain
$[s]^d s^2\equiv 2s^{d+2}/(d+2)+d[s]^{d+2}/(d+2)\bmod p^2$. The root-of-unity powers of exponent $d+2$ sum to zero and $\sum_s[s]^d s\equiv0\bmod p$. Finally the power-sum formula gives $\sum_s s^{d+2}\equiv p B_{d+2}\bmod p^2$; its denominators up to index $d+3<p$ are prime to $p$.

For the nonexceptional angles the tuple factor can be a unit, so divisibility of every projected divisor coordinate is equivalent to $v_p(A(u)S(d))\ge2$. The preceding evaluations give exactly the two stated conditions. The only remaining angles that can be nontrivial on $g$ are $2,2p$; their $u$ has total digit count $2p-4$, with $d=p-3$. Both fail the conditions, and each indeed has a primitive cusp coordinate by the signed parallelogram and integer-difference argument in [the canonical second-layer theorem](R2119-the-canonical-marked-cross-ratio-weights-give-exactly-the-original-second-layer-plane.md). This finishes the classification. In particular it is independent of both the number of shallow poles and their individual Tate markings.

## The good-prime consequence of the missing scalar character

If a shallow true pole is present, no surviving angular line has $j\equiv2\pmod {p-1}$. In fact its $d$ is $p-3$ and its digit total is either $p-3$ or $2p-4$; both fail the displayed criterion. This includes the noncanonical angles with that same scalar character.

At an actual good or quadratically good inert prime $\ell$, the residual Frobenius $A$ satisfies $A^2=-\ell I$. Suppose the class of $-\ell$ generates the signed scalar group $\mathbf F_p^\times/\{\pm1\}$. On the marked residue-power functional, application of $A^2$ multiplies the value by $\ell^2$ in $\mathbf F_p$; on the $j$-angular input it multiplies by $(-\ell)^j$. A nonzero value would therefore require $(-\ell)^{j-2}=1$. Since $j$ is even and $-\ell$ generates the signed scalar group, this is exactly $j\equiv2\pmod {p-1}$. Every ordinary marked input has already lost those lines at the shallow pole. Its residue functional at this good prime is consequently identically zero, independently of the own-prime test.

This is a limitation of this specified modular-unit source and auxiliary-prime choice. It neither proves that the whole ordinary class group vanishes nor excludes the original curve. In particular the fixed primes 523 and 787 in the 131 certificate have signed scalar square equal to the identity, so this forced-vanishing condition does not apply there.
