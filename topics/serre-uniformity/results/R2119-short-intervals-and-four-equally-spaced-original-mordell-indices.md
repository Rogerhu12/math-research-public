# Short intervals and four equally spaced indices at the same coefficient prime

Use one of the four original curves $M=M_d:y^2=x^3+(3d)^3$, $d=19,43,67,163$, its fixed integral generator $G$, and the denominators $B_m$ of $x(mG)$. Take an actual coefficient prime $p>37$, inert in $\mathbf Q(\sqrt{-d})$, so $p\nmid6d$, and put $t=\operatorname{ord}_{M(\mathbf F_p)}\bar G$. Use $D_m$ and the exact division-function normalization of the [signed denominator theorem](R2119-signed-denominator-residues-at-the-coefficient-prime-of-an-original-mordell-power.md). In particular every original $r$ at the specified coefficient $p>37$ must satisfy $D_r=1$ in $\mathbf F_p$. Call a signed nonzero integer $n$ *admitted* if $(n,6)=1$ and $D_n\equiv1\bmod p$.

For every interval of $H\ge1$ consecutive integers the number of admitted indices, including any that are composite, is bounded by

$$
                          O\!\left(H\min(H,t)^{-1/4}\right) .                  \tag{1}

$$
The implied constant is absolute. Moreover if $m,m+h,m+2h,m+3h$ are all admitted for a positive $h$ divisible by six, then

$$
                                 \log p\ll_d h^2.                              \tag{2}

$$
In fact (2) gives a finite computable list of possible primes for each fixed $h$, independent of $m$. The bounds concern actual prime indices without assumptions on the size of $r/p$ or on the order of a multiplier in $\mathbf F_p^\times$.

## Three translated values

Take three distinct nonnegative multiples of six $a_1<a_2<a_3$, with $a_3-a_1<t$. Set

$$
 (w_1,w_2,w_3)=(a_3-a_2,-(a_3-a_1),a_2-a_1)/
                     \gcd(a_3-a_2,a_2-a_1).

$$
Thus $\sum w_i=\sum a_i w_i=0$. There is a rational function $f$ on $M$ with divisor $\sum w_i ([-a_i]G)$, because this degree-zero divisor of rational points has zero group sum. It has degree $-w_2\le a_3-a_1$.

If $n+a_i,n'+a_i$ are all admitted, then reduction of $f(nG)/f(n'G)$ equals one. Here is the precise value comparison, also proving that the constant is independent of the center. Embed in $\mathbf C$, let $z_0$ represent $G$, and use the Weierstrass sigma function for the period lattice. The meromorphic product $\prod_i\sigma(z+a_i z_0)^{w_i}$ is elliptic by sigma quasi-periodicity and the two zero sums. Its divisor identifies it with a nonzero constant times $f$. [Silverman's division-function sigma formula, §2 Lemma 7](https://arxiv.org/pdf/math/0404412) therefore gives

$$
 \frac{f(nG)}{f(n'G)}
   =\prod_i\left(\frac{\psi_{n+a_i}(G)}{\psi_{n'+a_i}(G)}\right)^{w_i}
   =\prod_i\left(\frac{D_{n+a_i}}{D_{n'+a_i}}\right)^{w_i}.                 \tag{3}

$$
Indeed the weighted difference of the squares of the two sets of indices is zero. This cancels both the uniformizer-dependent sigma factor and all three bad scale factors $C_j$; the index signs cancel since $\sum_i w_i=0$. The formula holds for negative indices by oddness. None of the division values is zero in characteristic zero, and the asserted admitted values are units at $p$.

On the smooth proper elliptic model over $\mathbf Z_p$ the divisor of $f$ consists of the indicated horizontal sections and a multiple of the good fibre. Normalize by a power of $p$ to remove this vertical multiple. The sections have distinct special points by the span condition, so the resulting special-fibre function has the same nonzero divisor and degree $-w_2$. Every admissible center reduces away from its zeros and poles, since $t\nmid n+a_i$ by the signed numerator identity. Equation (3) puts all such $nG\bmod p$ in a single fibre. There are at most $a_3-a_1$ possible center classes modulo $t$.

For $1\le H\le t$, let $\mathcal A$ consist of the admitted integers of the interval and take $k=\lfloor H^{1/4}\rfloor$. The bounded cases can be covered by enlarging the absolute constant. For larger $H$ take shifts $0,6,\ldots,6(k-1)$; their span is strictly less than $H$. Write $b_n=\#\{0\le j<k:n+6j\in\mathcal A\}$, supported on at most $H+6k\le2t$ consecutive centers. The previous paragraph bounds the number of centers for every triple of shifts by $12k$, since each class modulo $t$ appears at most twice. It follows that

$$
              \sum b_n=k|\mathcal A|,\qquad
              \sum\binom{b_n}{3}\le12k\binom{k}{3}.

$$
Use $b\le2+(6\binom b3)^{1/3}$ and Hölder. This gives

$$
                  |\mathcal A|\ll H/k+H^{2/3}k^{1/3}\ll H^{3/4}.

$$
Partition a longer interval into pieces of length at most $t$ to get (1).

## A four-term progression forces a small list of primes

Write $a=3d$ and $x([h]G)=A_h/B_h^2$ in lowest terms. For any $6\mid h$, the bad-fibre computation in [R1553 §1](R1553-original-adjacent-denominator-ratio-and-two-CM-projective-Frobenius-readouts.md), applied to this multiple, gives the exact equality

$$
                \psi_h^M(G)^2
                   =B_h^2\,2^{2h^2/3}3^{3h^2/2} d^{h^2} .                  \tag{4}

$$
For clarity, the goodization scales at $2,3,d$ have valuations $1/3,3/4,1/2$; an integral $G$ has special orders $3,2,2$. The good formal depth $H_h$ at these places is at least the corresponding scale: at two and $d$ the goodization ramification indices are $3,2$ and $H_h>0$, while at three R1553 computes $H_2=v_3(\sqrt{x_0+1})-1/4\ge3/4$, and formal multiplication cannot decrease depth. Thus $v(\psi_h/B_h)=h^2\,v(\text{scale})$, as claimed. At other primes use the good morphism formula.

If $t\mid h$, then $p\mid B_h$; this directly puts $p$ in a finite fixed list and proves (2) by the height bound. Assume $t\nmid h$. For any three consecutive admitted terms centered at $j$ with step $h$ the exact division identity

$$
   x(hG)-x(jG)=
    \frac{\psi_{j+h}(G)\psi_{j-h}(G)}{\psi_j(G)^2\psi_h(G)^2}

$$
and the three congruences $D=1$, together with (4), give

$$
                            x(jG)\equiv X_h:=\frac{A_h-1}{B_h^2}\pmod p.     \tag{5}

$$
The index signs in the product cancel and $C_{j+h}C_{j-h}/C_j^2$ is exactly the fixed factor in (4). In a four-term progression the two centers give the same abscissa. Their reductions cannot coincide, since $t\nmid h$. They are therefore opposites, so either center has abscissa

$$
                       x([h/2]G+T)\bmod p

$$
for one of the four two-torsion points $T$ including zero. All four points lift over $\mathbf Q(\sqrt{-3})$, unramified at $p$, and none of the displayed translates reduces to the origin since $t\nmid h$.

For every $T$,

$$
                              X_h\ne x([h/2]G+T)                              \tag{6}

$$
in characteristic zero. For nonrational $T$, equality would make the abscissa rational; applying the conjugation interchanging $T,\bar T$ gives either $T=\bar T$ or that $hG$ is torsion. For rational $T$ put $Q=[h/2]G+T$ and $x(Q)=A/B^2,\ y(Q)=Y/B^3$ in lowest terms. Equality would mean $B_{2Q}^2(x(2Q)-x(Q))=1$, because $2Q=hG$. Duplication on $y^2=x^3+a^3$ gives

$$
 g:=\gcd\!\left(A(A^3-8a^3B^6),4Y^2 B^2\right)
                        =-3A(A^3+4a^3B^6).                                  \tag{7}

$$
Here the unreduced denominator is $4Y^2 B^2$. Since $Q$ is nontorsion, $Y\ne0$ and $A^3+4a^3B^6>3a^3B^6$, hence $A<0$.

If $A$ is even then $B,Y$ are odd, so $v_2g\le2$; the right-hand side of (7) has valuation $v_2(A)+2\ge3$. Thus $A$ is odd and $g$ is odd. The only possible odd prime factors of $g$ are $3,d$, since $\gcd(A,B)=1$ and the two cubic factors in (7)'s gcd differ by $9a^3B^6$. For $w=3,d$, a positive $v_w(g)$ requires $w\mid A$. Then $v_w(A)=1$: a higher valuation would give $v_w(Y^2)=3$. Write $v=v_w(Y^2)$, an even integer at least four. At $d$ the difference $9a^3B^6$ has valuation three, so $v_d g\le4$. At three that difference has valuation five: if $v=4$ the denominator bounds $v_3(g)\le4$; otherwise the first entry bounds it by six. Therefore $g\le 3^6d^4$. If $d\nmid A$, this improves to $g\le3^6$, while the absolute right side exceeds $9|A|a^3 B^6>3^6$. Also $3\mid g$ by (7), so $3\mid A$. Thus $3d\mid A$, and the same right side strictly exceeds $9(3d)(3d)^3B^6\ge3^6 d^4$, again a contradiction. This establishes (6) without an unverified list of rational points.

Consequently (5) puts $p$ among the divisors of $B_h$ or the numerator ideals of the four nonzero differences in (6). These ideals are effective fixed data for each $h$. The fixed canonical-height comparison bounds $h(X_h)$ and $h(x([h/2]G+T))$ by $O_d(h^2)$; applying the product formula in the at most quadratic field gives (2). Thus four true powers whose prime indices form such a progression have step at least a constant times $\sqrt{\log p}$, independently of their center. The result also applies to any four admitted composite or signed indices. It does not require the existence of prime quadruples.