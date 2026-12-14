# R3947 — Exact finite-place cancellation against the genuine rank-zero reference in the truncated determinantal content of the original elliptic moment matrix

**已证明（本文明确陈述的中间结论），主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-exact-finite-place-cancellation-against-the-genuine-rank-zero-reference-in-the-truncated-determinantal-content-of-the-original-elliptic-moment-matrix.md)。以下保留全部证明正文。

# Exact finite-place cancellation against the genuine rank-zero reference in the truncated determinantal content of the original elliptic moment matrix

Use the original old source $A=G_{225}^{[90]}$ and the rank-zero reference $C=G_{5625}^{[90]}$ on the same CM lattice. Their primitive conductor is $90$. The [old source calculation](../notes/2026-12-14-two-rank-zero-cm-functions-project-exactly-to-the-original-rank-two-source-with-a-nonzero-jacobi-factor-and-a-quadratic-height-trace-determinant.md) identifies both genuine residue weights, and the [full ordinary square](../notes/2026-12-12-the-exact-global-weight-scale-and-the-full-ordinary-angular-convolution-square.md) gives unit reference mass at every sufficiently large split prime. Keep a fixed finite exclusion $S$.

For either row $V$, take rationally normalized positive derivatives $a_{V,k}=c_V D^{6k}G_V^{(6k)}(0)/(6k)!$ with integral Hurwitz numerators. One can use the rational Néron curves for the two sextic twists, transporting the differential with their fixed sixth roots. In a common rational Néron model, rational normalization of the positive jets also follows directly from the residues. Indeed a Galois automorphism sends a primitive old generator to $[u]$ times that generator, and acts on its CM endomorphisms either identically or by conjugation. The primitive character of each rational CM curve satisfies $\eta(\bar t)=\overline{\eta(t)}$, by conjugation of its Hecke character. Thus the transformed residues differ from the original residues by one common sixth root. The two functions then differ, after this scaling, by a constant. Every positive derivative transforms by the same scalar, so division by any fixed nonzero positive derivative makes the sequence rational. Fixed changes of differential between the rational twists on the sixfold weights only insert powers of a fixed rational number. These normalizations do not change any unit assertion outside $S$. Clearing denominators of the source, integral local coordinate and invariant derivation gives the stated $c_V,D$.

Form the two matrices $Y_{V,n}$ by exactly the [original Cauchy-block construction](../notes/2026-12-14-the-exact-cauchy-block-rank-of-one-original-elliptic-moment-matrix-at-all-macroscopic-ordinary-primes-and-a-divisibility-constant-of-twenty-four-log-two.md), with entries $y_{V,i+j+1}$, the same selector $S(w)$ and split factorial rounding grid $b(w)$. Both retain every original complex polar part. Write $\mathcal P,\mathcal I$ for the allowed split and inert primes. Define
$$
 \begin{split}
 U_i={}&\prod_{p\in\mathcal P}p^{\lfloor 6i/(p-1)\rfloor}
     \prod_{\ell\in\mathcal I}\ell^{\lfloor6i/(\ell^2-1)\rfloor}
     \prod_{\ell\in S}\ell^{\lfloor6i/(\ell-1)\rfloor},\\
 P_n={}&\prod_{p\in\mathcal P,\ p\le12n+1}p,\qquad
 U=\operatorname{diag}(U_i)_{0\le i<n}.
 \end{split}
$$
There is a common positive integer $c_n$ supported away from $\mathcal P$, with $\log c_n=O(\sqrt n)$, such that
$$
       M_A=c_n P_n^3 UY_{A,n}U,\qquad M_C=c_n P_n^5 UY_{C,n}U
$$
are integral. For an independent $n$-by-$n$ matrix of variables $Z$, let
$$
    L_V(n)=\operatorname{content}_{\mathbf Z[Z]}\det(M_V+P_n^2Z)>0,
              \qquad B_n=L_A(n)/L_C(n).
$$
Content denotes the positive gcd of all coefficients. The complete finite-place comparison is as follows.

* At each prime outside $P_n$, $v_p B_n=0$ exactly.
* If $n/(\log n)^{1/3}<p\le12n$ is an allowed split prime, put $l=(p-1)/6$, $r=n\bmod l$, $R=n-\min(r,l-r)$. Then
$$
             v_p B_n=2R\,\mathbf1_{\{[X^2]C_{A,p}\equiv0\bmod p\}} .   \tag{1}
$$
In particular the reference cancels all common truncated vertical factors at these primes, irrespective of any leading-minor cofactors.
* At all other primes of $P_n$, $|v_p B_n|\le2n$. The possible endpoint $p=12n+1$ contributes $O(n\log n)$; the logarithmic sum of all such residual errors is $o(n^2)$.

Consequently
$$
 \log B_n=
 \sum_{n/(\log n)^{1/3}<p\le12n}
    2R\,\log p\,\mathbf1_{\{p\in\mathcal P,\ [X^2]C_{A,p}\equiv0\bmod p\}}
       +o(n^2).
$$
Its ordinary rational denominator has logarithm $o(n^2)$. Under the cofinite order-four hypothesis the logarithm is $(12\log2+o(1))n^2$. That is also the unconditional upper coefficient supplied by (1). This is an exact finite-place cancellation for the truncated determinantal contents. The scalar determinant quotient of the two fixed CM evaluations can retain divisors from higher Smith factors and has not been given the same upper bound.

## A common basis at the finite places

Write $w=6(i+j+1)$. At a split prime put $a=\lfloor6i/(p-1)\rfloor$, $b=\lfloor6j/(p-1)\rfloor$. Then $v_p(w!)\le a+b+1$. In fact after writing $i=al+u,j=bl+v$ one has $6(u+v+1)<2(p-1)$. If $p-1\mid w$, then $w=(p-1)(a+b+1)$, whence $v_p(w!)\le a+b$ by the digit formula, since the base-$p$ digit sum of a positive multiple of $p-1$ is at least $p-1$. On this central ray the original $A$ numerator has valuation at least two by its genuine vanishing mass and first moment; the bounded reference numerator is integral. The $p^{-5}$ selector, the integral reference rounding divided by $b(w)$, and the original Taylor coefficient therefore give exactly the asserted uniform denominator bounds $p^3$ and $p^5$. Off the central ray only one factor $p$ can be needed. If $p>12n+1$, every term is already integral.

For $\ell\in\mathcal I$ the inverse formal-coordinate bound gives $v_\ell(a_{V,k})\ge-\lfloor 6k/(\ell^2-1)\rfloor$, since both tame-old rational functions are integral physical germs after fixed scaling at the good primes. The proof uses the same formal parameter and is independent of the old residues. The discrepancy of the two row floors with this entry floor is at most two, and vanishes if $\ell^2-1>12n+6$. At the finitely many excluded primes the factorial bound leaves only a bounded discrepancy with the two row floors. Thus a fixed $S$-integer factor with bounded positive exponents times $\prod_{\ell\in\mathcal I,\ell^2\le12n+7}\ell^2$ suffices for $c_n$. Chebyshev bounds its logarithm. For context the split part of $U_i$ divided by $b(6i)$ has logarithm $O(\sqrt i\log(2i))$. Below $\sqrt{6i}$ this follows by the digit formula. Above it the two floors can differ only at one prime per possible quotient $j\ll\sqrt i$, apart from the bounded transition at the square root.

## Truncating the common vertical factors

For any integral matrix $M$ with local Smith exponents $s_1,\ldots,s_n$ (allowing $+\infty$), the content of $\det(M+P_n^2 Z)$ has valuation $\sum_i\min(s_i,2)$ at $p\mid P_n$. Each coefficient involving exactly $n-j$ different variable entries on a partial matching is, up to sign, $P_n^{2(n-j)}$ times its complementary $j$-minor. Every minor occurs this way. Taking the minimum over all such coefficients proves the formula, including for singular matrices. Outside $P_n$ a top-degree coefficient is a unit.

At a prime in the macroscopic range the actual row scales differ from the local $D_p$ in the Cauchy-block calculation only by diagonal units. Apart from those units and units constant on the whole matrix, the residue block with $v=l-1-u$ is proportional to
$$
 \left(\frac{\beta^{a+b}}{(a+b+1)^3}\right)_{a,b}\quad\text{for a unit original quadratic coefficient},\qquad
 \left(\frac{\beta_C^{a+b}}{(a+b+1)^5}\right)_{a,b}\quad\text{for the reference}.
$$
For the latter use the unit constant Mellin term in place of the quadratic term: its positive-ray values are all the same nonzero value modulo $p$ after removing the period to the power $a+b$. Wilson's factorial calculation and the selector supply exactly power $-5$. Full rectangular rank of each nonempty reference block follows from the positive Gram measure $(\log x)^4dx/24$ on $(0,1)$ and the same size estimate for its nonzero rational minors as for power $-3$. The sum of the rectangular ranks is $R$ for both rows.

All off-block entries vanish modulo $p^2$ in each scaled matrix. Hence modulo $p^2$ the matrices are direct sums of the displayed rectangular blocks with their integral lifts; a unit maximal minor in each block makes its row or column span a direct summand. Each contributing block therefore has precisely its smaller dimension of unit Smith slots and no nonzero residual complement modulo $p^2$. The total truncated length is $2(n-R)$ in both unit cases. If the original quadratic coefficient is divisible by $p$, the full ordinary physical square gives $M_A\equiv0\bmod p^2$, hence length $2n$. This proves (1). The top-degree coefficient bounds every remaining truncated valuation between zero and $2n$. The macroscopic main constant follows from the integral of the matching ranks in the Cauchy-block calculation.

For every $n$ with $\det Y_{A,n}\ne0$ the content divides its unpadded scalar evaluation $\det M_A$. Such indices are unbounded because the original poles survive. A useful strict upper bound would have to shrink a genuine coefficient, for example $|\det M_A|/L_C(n)$ along these indices. The unrestricted top coefficient has the necessary vertical factors built into it; its magnitude cannot provide that strict estimate.
