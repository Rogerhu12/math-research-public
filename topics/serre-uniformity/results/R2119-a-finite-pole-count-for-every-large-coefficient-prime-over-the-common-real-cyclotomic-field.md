# A finite-pole count for every large coefficient prime over the common real cyclotomic field

Fix a sufficiently large prime $p$ in any congruence class. For $N>1$ put $k=\omega(N)$, the number of distinct prime divisors, and $s=(p-1)/2$.

**Theorem.** Among all non-CM curves over $\mathbf Q$ with nonsplit-normalizer image at $p$ the number of distinct invariants $J$ with
$$
 \operatorname{den}J=N,\qquad
       \log N\ \ge\ C p^{9/2}\big(\log^+|J|+(\log p)^2\big)            \tag{1}
$$
is at most $(2s-1)s^{k-1}$. Here $C$ is an absolute effective constant. For one prime in the denominator this gives at most $p-2$ invariants. Neither the quadratic rotation field nor the real sign is prescribed.

We extend the idea of [the finite count with three labels](R2119-a-uniform-count-at-a-fixed-denominator-when-the-finite-poles-dominate.md). Two ingredients for varying $p$ are a relation with at most eight signed terms among the cusp orders and an archimedean estimate for each orbit product. The latter uses only classical exponential sums on a conic.

## 1. The common field

Take $\mathcal C=\mathbf F_p^\times/\{\pm1\}$, written multiplicatively. Fix the real field $F=\mathbf Q(\zeta_p)^+$ of degree $s$ and identify its Galois group with $\mathcal C$. For the actual Cartan norm $Q$ and $i\in\mathcal C$ define
$$
             U_i=\prod_{(x,y):\, [Q(x,y)]=i}g_{(x/p,y/p)}^{12p}.
$$
Here brackets mean the image in $\mathcal C$. The values are evaluated on the marked elliptic curve. By [the transformation and integrality rules of Bilu–Parent, §4.1](https://arxiv.org/pdf/0907.3306), the Galois action is $\sigma_h U_i=U_{hi}$ on $F$ and the $U_i$ belong to $F$: the norm multiplier is the determinant up to sign for every element of a nonsplit normalizer, and the determinant is cyclotomic. The use of sign classes makes this the same field for all curves. Outside $p$ and the poles these elements are units. At $p$ their valuations are equal within a single curve by total ramification and conjugacy.

In a complex frame let $v_i$ be the cusp orders. They are
$$
                  v_i=6p\sum_{[Q(x,y)]=i} B_2(x/p),                   \tag{2}
$$
where $B_2(u)=u^2-u+1/6$ and representatives of $x$ are in $[0,p)$. In particular $p v_i\in\mathbf Z$ and $|p v_i|\ll p^3$ since each set has $2(p+1)$ elements. Fix reference values of (2) for $Q=y^2-\lambda_0 x^2$ with $\lambda_0$ a chosen nonsquare. The orders of any other frame are a multiplicative translate of this list. Indeed write
$$
                  Q=C_0((y+u x)^2-\lambda x^2).
$$
Translation and scaling of the second variable reduce the norm to the reference one multiplied by $C_0\lambda/\lambda_0$.

## 2. Size of the products at the real place

We claim the uniform estimate in every reduced period frame
$$
           \big|\log|U_i|\big|
                  \ll p^{3/2}\big(\log^+|J|+(\log p)^2\big).           \tag{3}
$$
Put $e_p(z)=\exp(2\pi i z/p)$. On one of the two conics $Q(x,y)=b$, $b\ne0$, every nontrivial additive Fourier coefficient is at most $2\sqrt p$ in absolute value. Indeed insert $p^{-1}\sum_a e_p(a(Q-b))$ and complete both squares for $a\ne0$. The product of the Gauss sums divided by $p$ is a constant of modulus one independent of $a$, and the remaining sum is a Kloosterman sum with first argument $-b$, bounded by Weil (the case of zero second argument gives absolute value one). The term at $a=0$ is zero. By the absolutely convergent Fourier series of $B_2$ this gives $|v_i|\ll p^{3/2}$ in (2), the frequencies divisible by $p$ contributing only $O(1)$. The cusp term satisfies (3), since for $q_\infty=e^{2\pi i\tau}$ one has $-\log|q_\infty|\ll1+\log^+|J|$. The leading factors with $x=0$ cost $O(p\log p)$ as there are at most four.

For the other factors the two progressions in the Siegel product have equal sums of log absolute values under $(x,y)\mapsto(-x,-y)$, taking positive exponents only. The $x=0$ positive exponents cost $O(p)$ separately. For $1\le x<p$, expand the log of $1-e_p(y)q_\infty^{j+x/p}$, $j\ge0$. Writing $L=-\log|q_\infty|\ge\pi\sqrt3$, the total before taking the $12p$ power is bounded up to an absolute factor by
$$
   \sum_{n\ge1}\frac1n
       \left|\sum_{[Q(x,y)]=i,\ 1\le x<p}
                      e_p(n y)e^{2\pi i n\tau x/p}\right| .
$$
Indeed summing $j$ gives a factor bounded by $(1-e^{-L})^{-1}$. For $p\nmid n$, the inner sum with $x$ in any initial interval and with the last exponential omitted is $O(\sqrt p\log p)$ by completing the interval in $x$ and using the conic bound. The sum of absolute normalized Fourier coefficients of an interval is $O(\log p)$ by the geometric sum formula. Partial summation therefore gives $O(\sqrt p\log p\,e^{-Ln/p})$ for the displayed inner sum: the variation of the exponential weight beyond $x=1$ is $O(e^{-Ln/p})$ since $|\Re\tau|\le1/2$. For $p\mid n$ use $O(p e^{-Ln/p})$ directly. Summation gives (3).

## 3. A short relation with a nonzero derivative

Take the reference $v_i$. Let $I$ consist of the colors $[z^2-\lambda_0]$ for $z\in\mathbf F_p$. This has size at least $(p+1)/4$. The sums of four distinct entries $p v_i$ in $I$ take $O(p^3)$ integer values, but there are $\gg p^4$ subsets. Subtracting two different subsets of equal sum gives weights $w_i\in\{0,\pm1\}$ supported on $I$, not all zero, with
$$
              \sum_i |w_i|\le8,\qquad \sum_i w_i=\sum_i w_i v_i=0.   \tag{4}
$$
The number
$$
                   D_0=-24p\sum_{z\in\mathbf F_p}
                                   w_{[z^2-\lambda_0]}\zeta_p^z
$$
is nonzero by the minimal polynomial of $\zeta_p$: the coefficients are not constant by the support and sum conditions. Its absolute cyclotomic norm is an integer with logarithm $O(p\log p)$ since all conjugates are of polynomial size.

## 4. Normalizing the poles

Fix an embedding of the cyclotomic field at each $q\mid N$. As in [the cubic ideal calculation, §1](R2119-a-linear-bound-in-the-primitive-logarithmic-denominator-from-one-cubic-fractional-ideal.md), $q\equiv\pm1\bmod p$, $m_q=v_q(N)/p$ is integral and $q$ splits in $F$. In the Tate frame with specified root of unity, adjust the $p$-th root $T$ of the Tate parameter by a root of unity to make the form diagonal $C_0(y^2-\lambda x^2)$. The parameter $\lambda$ is a nonsquare and $v_q(T)=m_q$. At this pole set the first label to $h_q=[C_0\lambda/\lambda_0]$ and the second label to the actual element $\lambda$, with $s$ options for each. Thus in the chosen embedding,
$$
                          v_q(U_{h_q i})=p m_q v_i .
$$
For the other embeddings translate the indices by the Galois action. Rescale the norm to make the first label the identity at the least pole. This leaves at most $s^{k-1}$ first-label tuples.

In this diagonal frame the leading phases of the products are one: the phase at power $12p$ is given by the sum of $xy$ modulo $p$, which vanishes by separate sign symmetries. The leading coefficients from $x=0$ depend only on $[C_0]$ and the fixed root of unity. Thus, by the same Tate products as in the finite pole count, one has
$$
               \prod_i U_{h_q i}^{w_i}
                         =G_\lambda\, P_\lambda(T),
            \qquad P_\lambda(T)=1+D_\lambda T+\cdots ,
$$
with $G_\lambda$ a $q$-unit and $P_\lambda$ integral over the cyclotomic integers in the sense of coefficientwise integrality. In fact $[C_0]/h_q=[\lambda_0/\lambda]$, so after shifting the labels the series and the constant depend only on $\lambda$. The monomial has canceled by (4). The two rows $x=1,p-1$ give
$$
        D_\lambda=-24p\sum_{z\in\mathbf F_p}
               w_{[(\lambda_0/\lambda)(z^2-\lambda)]}\zeta_p^z .
$$
This is a conjugate of $D_0$ by scaling $z$ by a square root of $\lambda/\lambda_0$.

## 5. Norm comparison and separation

If a first-label tuple contains $2s$ distinct invariants, choose that many. At each pole at least $s$ unordered pairs among them have the same second label, by distributing $2s$ objects among $s$ boxes. Averaging with weights $m_q\log q$ gives two invariants $J,J'$ with agreement set $S$ satisfying
$$
           \sum_{q\in S}m_q\log q\ge
                  \frac{\log N}{p(2s-1)} .                            \tag{5}
$$
The element
$$
                      V=\prod_i(U_i/U_i')^{w_i}
$$
is an ordinary unit of $F$. This uses the common first-label tuple at all primes above the poles, and the zero weight sum at $p$. At every $q\in S$ the chosen embedding of $\sigma_{h_q}V$ gives $P_\lambda(T)/P_\lambda(T')$, hence a congruence to one modulo valuation at least $m_q$. If $V\ne1$, the logarithm of the absolute norm of $V-1$ is at least (5). By (3) and (4) it is at most
$$
                O\big(p^{5/2}(\log^+|J|+\log^+|J'|+(\log p)^2)\big).
$$
This contradicts (1) for sufficiently large $C$.

Thus $V=1$, so $P_\lambda(T)=P_\lambda(T')$ at all the agreeing places. But $T\ne T'$ since the rational invariants differ. Factoring the difference by $T-T'$ gives $v_q(D_\lambda)\ge m_q$ by integrality of the higher coefficients. Therefore all the terms on the left of (5) together are bounded by the logarithm of the one absolute cyclotomic norm of $D_0$, namely $O(p\log p)$. This contradicts (5) and (1), proving the theorem.
