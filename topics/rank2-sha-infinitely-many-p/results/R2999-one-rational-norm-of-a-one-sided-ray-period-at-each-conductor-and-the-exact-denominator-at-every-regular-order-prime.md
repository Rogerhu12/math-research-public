# R2999 — One rational norm of a one-sided ray period at each conductor and the exact denominator at every regular order prime

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-one-rational-norm-of-a-one-sided-ray-period-at-each-conductor-and-the-exact-denominator-at-every-regular-order-prime.md)。以下保留全部证明正文。

# One rational norm of a one-sided ray period at each conductor and the exact denominator at every regular order prime

Let $K=\mathbf Q(\sqrt{-3})$, $A:y^2=x^3+225$, and use the fixed rational-sign old Artin CM test on $g=\theta(\Omega)$ of [the Artin–Eisenstein comparison](../notes/2026-12-13-one-eisenstein-cm-denominator-identifies-the-genuine-wild-table-with-the-actual-heegner-point-quotient-up-to-its-original-augmentation.md). Take a good rational conductor $q$ split in $K$, and let $n$ be the largest divisor of $q-1$ prime to $6$. Suppose $n>1$. There are two degree-$n$ ray subfields $J_+,J_-$ over $K$, ramified at opposite primes over $q$. We construct explicit numbers $P_q^+\in J_+$ and $P_q^-\in J_-$, and put
$$
                  D_q^\pm=\operatorname{den}\bigl(
                        N_{J_\pm/\mathbf Q} P_q^\pm\bigr).
$$
The denominator is the positive denominator in lowest terms, including $\operatorname{den}(0)=1$. The entire construction uses $q$ before choosing any study prime. It uses the same original Artin CM values in the two fields.

For each sufficiently large $p\mid n$ put $a=v_p(n)$ and require that $p$ divide none of $\#A(\mathbf F_q),\#B(\mathbf F_q),\#C(\mathbf F_q)$ for $B,C$ with coefficients $2025,25$. Let $M(q,a)$ be the [one-label additive trace](../notes/2026-12-13-one-integral-additive-trace-of-a-single-old-cm-artin-value-detects-the-entire-usual-primary-at-arbitrary-angular-depth.md) of the original Artin CM value in the order-$p^a$ ring class subfield. With $v_p^{(a)}(0)=a$, both rational norms satisfy
$$
                  v_p(D_q^+)=v_p(D_q^-)
                          =2n\bigl(a-v_p^{(a)}(M(q,a))\bigr).            \tag{1}
$$
The formula applies at ordinary and inert $p$, with any decomposition group at $p$ in the moving ray fields. For each such study prime the full usual $\Sha(A/\mathbf Q)[p^\infty]$ is finite if and only if $p$ divides $D_q^+$ for some regular conductor. The same equivalence holds for $D_q^-$. If it is finite of order $p^t$, then for each prescribed $b>t/2$ there is a positive-density set of regular conductors with $p^b\mid q-1$ at which $v_p(D_q^\pm)/(2n)=v_p(q-1)-t/2$. Indeed attainment at the quotient of depth $b$ already fixes the valuation at every deeper quotient of that conductor by (4) below.

## Two cyclic fields and an exact additive primitive

Choose an additive log $\ell:\mathbf F_q^\times\to\mathbf Z/n$ and a primitive $q$th root of unity $\zeta$. Let $F/K$ be the degree-$n$ anticyclotomic ring class field at $q$, and let $C_0/K$ be the degree-$n$ subextension of $K(\zeta)/K$. The product has group $C_n^2$. Indeed their reciprocity maps at the two split primes, with compatible residue-field coordinates $(x,y)$, are the difference and sum of $\ell(x),\ell(y)$ up to simultaneous choices of signs. Both maps are trivial on the global units, and their coefficient matrix has determinant $2$ up to sign, a unit modulo $n$. The diagonal and antidiagonal quotients of these two directions are the individual ray quotients, unramified on one side and totally ramified of order $n$ on the other. This describes $J_+,J_-$.

In $F$ write $b_i=\sigma^i b_0$ for the actual identity-label Artin first-stratum coefficient and its conjugates, $0\le i<n$, with the weight-one Hecke normalization before any study-prime deletion. Summing labels is projection to a smaller quotient. In particular $\sum b_i=0$ since the original CM period has zero augmentation. The definition and Galois descent are unchanged at composite $n$ prime to six: the first-edge action by the projective CM character has quotient the indicated ring class character, and the fixed old weighted divisor is defined over $K$. After fixed old exclusions only $q$ can occur in the denominators of the $b_i$, by prime-to-residue-characteristic isogeny evaluation on the good old models. The real edge and old conjugation sign give $\overline{b_i}=\varepsilon b_{-i}$ with fixed $\varepsilon=\pm1$. A simultaneous index translation is harmless below by trace zero.

Let
$$
          \Pi_i=\sum_{\ell(x)=i}\zeta^x,\qquad
          G=\sum_{i=0}^{n-1}i\Pi_i .
$$
These Gauss periods belong to $C_0$, with $\sum\Pi_i=-1$. Choose $\tau\Pi_i=\Pi_{i+1}$, so
$$
                         (\tau-1)G=1+n\Pi_0.                            \tag{2}
$$
For $s=1,-1$ take $G_s=sG$ and define
$$
           H_s=\sum_{i=0}^{n-1}(\tau^{s i}G_s)b_i,\qquad P_q^s=H_s/n .
                                                                            \tag{3}
$$
Each $H_s$ is fixed by $(\sigma,\tau^s)$. The two fixed fields are the ray fields above; interchange their names if the initial reciprocity convention is inverted. Also $\operatorname{Tr}_{J_s/K}(H_s)=0$ by $\sum b_i=0$. Formula (2) gives $\tau^{si}G_s\equiv G_s+i\bmod n$. At every prime-to-$q$ good place over a divisor $p^a\mid n$ it follows that
$$
                         H_s\equiv \sum_{i=0}^{n-1} i b_i\pmod {p^a}.     \tag{4}
$$
This relation puts an element of the anticyclotomic field and an element of the one-sided field in the same full-order residue class in their compositum.

## Simultaneous prime-by-prime comparison and the rational norm

Fix $p^a\Vert n$ and put $N=p^a$. Aggregate $b'_j=\sum_{i\equiv j\bmod N}b_i$, the actual Artin coefficient array for $C_N$. Modulo $N$ the right side of (4) equals $\sum_{j=0}^{N-1}j b'_j$. In the unramified local algebra at any $\mathfrak p\mid p$, the trace construction supplies $u$ with $\sigma u-u=1$. From $\sum b'_j=0$ one gets
$$
         \sum_{j=0}^{N-1}j b'_j
            =\sum_j \sigma^j(u b'_0)-u\sum_j b'_j
            = M(q,a)\pmod N .                                           \tag{5}
$$
Thus (4) has the same scalar reduction modulo $p^a$ at every component above $\mathfrak p$. Either orientation of the compatible generator gives the same valuation. If $p$ splits, the valuations at its two primes of $K$ coincide: complex conjugation sends $\sum i b_i$ to $-\varepsilon\sum i b_i$ modulo $n$ by index inversion, and its remaining possible translation gives zero by augmentation. This last comparison prevents cancellation of poles in the rational norm.

When (5) has valuation $h<a$, every local conjugate of $P_q^s$ has valuation exactly $h-a$, since $v_p(n)=a$. In the zero-residue case all conjugates are integral. The degree of $J_s/\mathbf Q$ is $2n$. Taking the rational norm gives (1), including the case where the global number is zero. At good primes outside $nq$ integrality follows directly from (3). For the finiteness equivalence, if the successful trace from the additive-trace theorem first occurs on a quotient of order $p^b$ with $b\le a$, then (4) itself modulo $p^b$ projects to precisely that quotient. A nonzero residue there remains nonzero modulo $p^a$. Conversely (1) directly supplies a successful trace from a denominator prime.

## The exact Gaussian change of basis and its conductor cost

Put $V_s=\sum_i \tau^{si}\Pi_0\,b_i\in J_s$. Acting on $J_s$ by the image of $(1,\tau)$ gives
$$
                         (\tau-1)P_q^s=s V_s.                            \tag{6}
$$
Indeed applying $\tau-1$ to $G_s$ gives $s(1+n\Pi_0)$, and the constant part disappears in the sum. Thus $P_q^s$ is the unique trace-zero additive primitive in the one-sided field for this actual Gaussian transform, with the sign in (6). Its common denominator bound at good places away from $q$ is the single integer $n$.

For clarity the integral and archimedean cost of the change of basis is explicit. The circulant period matrix with entries $\Pi_{j-i}$ has eigenvalues $-1$ at the trivial character and the usual Gauss sums $\sum_{x\ne0}\chi(\ell(x))\zeta^x$ at the others, up to reversing the indices of characters. The nontrivial absolute values are $\sqrt q$ by additive orthogonality, and the periods are real since $n$ is odd. Thus on the trace-zero hyperplane the matrix followed by its transpose is exactly $q$ times the identity. In particular it changes neither the integral lattice nor any of its congruence indices away from $q$, after taking the common field containing the periods. For scalar arrays at a complex embedding one has
$$
                \sum_{j}|\tau^j V_s|^2
                      =q\sum_i |b_i|^2.
$$
Here $\tau$ fixes the $b_i$ in the compositum. At $q$, normalize $v_q(q)=1$ and extend by $\mu_n$, whose order divides $q-1$. The multiset of eigenvalue valuations is exactly $0,1/n,\ldots,(n-1)/n$. Indeed put $T=\zeta-1$ and reduce $\sum_{x=1}^{q-1}\chi(\ell(x))(1+T)^x$. If the residual character is $x^r$, $0<r<q-1$, the first nonzero coefficient modulo $q$ occurs at $k=q-1-r$: coefficients before that degree sum powers with no exponent divisible by $q-1$, and the top term at $k$ has nonzero coefficient $1/k!$. Earlier coefficients divisible by $q$ have higher valuation, so the Gauss sum has valuation $k/(q-1)$. As characters vary these are the nonzero fractions $j/n$. The Fourier change of basis is integral and invertible at $q$. This proves the precise local cost without any estimate for a moving central value.

The equivalence above reduces infinitude of successful study primes to infinitude among the regular prime divisors of this explicit sequence of rational denominators. Neither the Gaussian change of basis nor its conductor valuation by itself proves that these denominators have infinite regular prime support.
