# R1812 — A single rational heat germ with disjoint native and nonnative inert Frobenius spectra

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-a-single-rational-heat-germ-with-disjoint-native-and-nonnative-inert-frobenius-spectra.md)。以下保留全部证明正文。

# A single rational heat germ with disjoint native and nonnative inert Frobenius spectra

Use the original Néron derivatives $h_n=D^n C(0)$ for the degree-ninety marking on $E_1$ and the fixed heat series
$$
             H(T)=\sum_{k\ge0}\frac{h_{2k}}{k!}\,T^k.
$$
Only $3\mid k$ occurs. At a sufficiently large inert prime put $r=p+1$, take $s^r=p$, and let $I=(T\,d/dT)^{-1}$ with zero constant. Define over $\mathbf Q$
$$
    Vf(T)=f(T^{p^2}/p^{p-1}),\qquad
             E_p=(1+p^{-3}V)(1+p^{-1}V).
$$
At the closed disk $|T|_p\le p^{-1/r}$ the following equivalence holds:
$$
 p^6 E_p I^2 H\ \hbox{has integral coefficients after }T=sX
        \quad\Longleftrightarrow\quad
                  \Sha(E_{225}/\mathbf Q)[p^\infty]\ \hbox{is infinite}.     \tag{1}
$$
In the finite case the denominators on this same closed disk are unbounded. The operator in (1) acts on the entire fixed series. Its two roots remove all insufficiently divisible nonnative coefficients, without selecting a tame character or inserting a character sum. It preserves the first native derivative. Multiplication of the variable by a fixed positive rational integer $d$ prime to $p$ gives the same conclusions.

## Signed factorial return

For $2k=rm+b$, $0\le b<r$, use $h_{2k}=(2k)!\gamma^m M_{p,b}(m)/m!$ from [the original angular interpolation](../notes/2026-12-10-the-exact-inert-factorial-content-of-the-original-theta-jets-and-the-collective-cost-of-the-six-step-reference.md). Set
$$
        C_b(k)=s^k\gamma^m\frac{(2k)!}{k!\,m!}.
$$
It is integral: its square is the factorial factor $J_b(2k)$ in [the squared two-step return](../notes/2026-12-10-the-even-and-odd-slopes-of-the-two-step-inert-frobenius-on-the-full-squared-hermite-series.md) times $\binom{2k}{k}$. The integral valuation bound for $J_b$ follows also from (4) of [the critical Cartier profile](../notes/2026-12-10-the-common-rational-cartier-profile-at-both-types-of-prime-of-the-fixed-squared-hermite-series.md) with the angular scalar removed.

Write $\ell(t)=G(pt)/G(t)$ for the interpolated signed unit factorial, $U=p^2\gamma^2$, and put $m=(2t-b)/r$. On $b>0$ take $y=pm+b-1$ and
$$
 S_b(t)=
 \frac{(U^{p-1})^t\ell(2t)\ell(2pt)}
 {\ell(t)\ell(pt)\ell(m)\ell(y)
       \prod_{i=1}^{b-1}(pm+i)\prod_{i=1}^{p-b}(py+i)} .
$$
On $b=0$ omit both products and replace $\ell(y)$ by $\ell(pm)$. These are integral analytic units. For $b>0$, $m+y=2k-1$ is odd at $t=k$, whereas for $b=0$ the corresponding exponent $m+pm=2k$ is even. Removing the multiples of $p$ twice from each of the three factorials therefore gives
$$
   C_b(p^2k)=\lambda_b S_b(k)C_b(k),\qquad
                 \lambda_0=1,\qquad\lambda_b=-p\quad (b>0).           \tag{2}
$$
For example when $b>0$ the explicit powers in the numerator and denominator factorial quotients are $(p+1)2k$, $(p+1)k$ and $2k-1$, respectively. The additional signed scale contribution is $p^{-(p-1)k}(U^{p-1})^k$. This yields the one factor of $p$ in (2). The sign in (2) is required before applying either linear factor in (1).

Each $S_b(0)=1$ exactly. For $b=0$ this follows from $\ell(0)=1$. For $b>0$, $m_*=-b/r$ gives $y_*=-1-m_*$. By the factorial reflection identity,
$$
 \ell(m_*)\ell(-1-m_*)=-1/\prod_{i=1}^{p-1}(pm_*+i).
$$
At the same point the product of the two finite products equals
$(-1)^{p-b}\prod_{i=1}^{p-1}(pm_*+i)$. Here $p-b$ is odd since every occupied $b$ is divisible by six. Their product is exactly one. The reduction of $S_b(t)$ is constant in $t$, as seen from the displayed factors, and $(U^{p-1})^t$ is a principal analytic unit by rationality of the Teichmüller factor in the squared return.

Hence $K_b(t)=\prod_{a\ge0}S_b(p^{2a}t)$ is an integral analytic unit, $K_b(0)=1$. Fix $p^2\nmid u$, $3\mid u$, and put $k=p^{2h}u$. All indices on this ray have the same $b$. If $g_k=s^k h_{2k}/k!$, then
$$
          g_k=\lambda_b^h C_b(u)K_b(u)\,R_b(p^{2h}u),\qquad
       R_b(t)=M_{p,b}((2t-b)/r)/K_b(t)\in\mathcal O\langle t\rangle.   \tag{3}
$$
On the native component the exponents of the terms in (3) are $+p^{2j}$, $j\ge e_p$, where $e_p=\operatorname{ord}_0 M_{p,0}$. On every other component all terms have exponents $-p^{2j+1}$, $j\ge0$. These two lists are disjoint in characteristic zero. Replacing $H(T)$ by $H(dT)$ multiplies (3) by $d^k$. The Teichmüller part is constant on the ray; the principal unit gives an analytic factor of constant one.

## The two cancellations on the unprojected series

After $T=sX$ the operator $V$ is substitution $X\mapsto X^{p^2}$. For $h\ge2$ and $j$ fixed, a monomial $[t^j]R_b\, t^j$ in (3), after $I^2$, changes between consecutive $h$ by the factor $\mu=\lambda_b p^{2j-4}$. Its coefficient after $E_p$ is multiplied by $(1+p^{-3}/\mu)(1+p^{-1}/\mu)$. For $b>0$ and $j=0,1$ this vanishes. For $b>0$ and $j\ge2$ a lower bound for the remaining coefficient valuation, dropping the integral factor $C_b(u)K_b(u)[t^j]R_b$, is
$$
             h(2j-3)+2-4j+(j-2)v_p(u)\ \ge\ -4.
$$
For $h=0,1$ the stored coefficients $g_k$ are integral, $v_p(u)\le1$, and the existing terms of the operator have valuation at least $-6$. This pays all nonnative residues simultaneously.

For $b=0$ the original comparison of the signed or ordinary physical line with the usual group gives $e_p\ge1$, with $e_p=1$ exactly in the finite case. If $e_p\ge2$, $R_0(t)/t^2$ is integral; thus $I^2 H(sX)$ is already integral at the native indices and applying $E_p$ loses at most four powers of $p$. If $e_p=1$, the $j=1$ term of (3) on any nonzero native ray gives $\mu=p^{-2}$, and its multiplier $(1+p^{-1})(1+p)$ is nonzero. Its valuation is $-2h+O_{p,u}(1)$. All remaining terms are bounded in the same sequence of coefficients. For example one may use $u=(p+1)/2$, which is an occupied index and is prime to $p$. This proves (1). Its conclusion concerns the same full heat germ at every inert prime. Infinitude of good primes is not implied by disjointness of the two spectra.
