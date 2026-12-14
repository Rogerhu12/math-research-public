# R3935 — One positive integer from the original elliptic Hankel matrix and the exact moving-prime factor of its shifted last row

**已证明（本文明确陈述的中间结论），主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-one-positive-integer-from-the-original-elliptic-hankel-matrix-and-the-exact-moving-prime-factor-of-its-shifted-last-row.md)。以下保留全部证明正文。

# One positive integer from the original elliptic Hankel matrix and the exact moving-prime factor of its shifted last row

Keep the unchanged rational elliptic function $G$ on $y^2=x^3+225$, the additive Néron coordinate $z$, and the integral normalization $K_w=cD^wG^{(w)}(0)$ of the [original ordinary central windows](../notes/2026-12-14-a-positive-common-integer-for-all-ordinary-central-windows-with-the-exact-half-factorial-cost-left-after-inert-division.md). Write $a_k=K_{6k}/(6k)!$. Fix $s\ge1$. For $n\ge2$ and $0\le i,j<n$ put
$$
 A_{ij}=a_{i+j+s},\qquad
 \widetilde A_{ij}=
 \begin{cases}a_{i+j+s},&i<n-1,\\
 a_{i+j+s-1}/(6(i+j+s-1)+1)^4,&i=n-1 .
 \end{cases}
$$
Write $H_n=\det A$, $B_n=\det\widetilde A$, with $H_0=1$. The fixed last-row operation is made before choosing a study prime. The shift by one leaves the entire original principal minor after removing the distinguished entry.

Let $p=6t+1$ be a sufficiently large ordinary prime,
$$
                  m=t+2-s-n,\qquad d=n-m,\qquad 1\le m<n.
$$
There is an explicit unit $u_{p,n}$ such that
$$
             p^{d+1}B_n\equiv
             u_{p,n}\,\frac{a_t}{p^2}\,H_m\pmod p .                 \tag{1}
$$
All three factors on the right are integral at $p$. In particular the left side is a unit precisely when $H_m$ is a unit and the original coefficient $[X^2]C_p(X)$ is a unit. This tests the specified unshifted central coefficient. Primes where the coefficient is nonzero but $p$-divisible also give a zero in this reduction.

There is a positive rationally constructed integer $I_n$ for every $n$, with $\log I_n=O_s(n^2)$, which is a unit at exactly the places in this interval where the right side of (1) is a unit. At each other such place $p^2\mid I_n$. There are arbitrarily large $m$ with $H_m\ne0$. For $X\le n\le2X$, $m\le L=o(\sqrt X)$ and $H_m\ne0$, the proportion of pairs with $p=6(n+m+s-2)+1$ prime where the low cofactor fails to be a unit is $O_s(L^2/X)$. The quadratic height and the divisibility from this single border at every prime in the interval have different orders of magnitude.

## The original local coefficient and the exposed corner

By the [native branch and nearest pole calculation](../notes/2026-12-13-one-rational-window-converges-to-the-actual-quadratic-central-coefficient-at-every-ordinary-prime-and-has-an-explicit-real-harmonic-limit.md), the actual mass and first logarithmic moment vanish. At weight $p-1$, interpolation recovers $K_{p-1}$ up to units and an Euler error of valuation at least $p-1$. The trivial tame parameter has valuation one at this weight. Thus $a_t\in p^2\mathbf Z_p$, with $a_t/p^2$ a unit exactly when $[X^2]C_p$ is a unit. At weight $p+5$ the reduction of the ordinary derivation satisfies $\partial^p=A_p\partial$ with $A_p\ne0$. Hence $G^{(p+5)}(0)$ reduces to $A_p G^{(6)}(0)$, which is nonzero outside the fixed exceptional set. Equivalently this is the six-weight ordinary Frobenius congruence. Consequently
$$
                            v=p\,a_{t+1}
$$
is a unit. Every upper entry with $i+j+s\le t$ is integral. Every upper entry beyond that boundary has valuation at least $-1$, since $6(2n-2+s)<2p$. In the bottom row the same bounds work with the original boundary as upper bound on pole order, except when $j=m$. Indeed the extra fourth power can contain $p$ only at $6(n-1+j+s-1)+1=p$. At $j=m$ the entry is $a_t/p^4$.

Positions with $i+j+s\ge t+1$ require $i,j\ge m$. Any determinant term avoiding the distinguished entry thus has pole order at most $d$. Remove row $n-1$ and column $m$. To attain $d-1$ poles in the cofactor one must use rows $m,\ldots,n-2$ and columns $m+1,\ldots,n-1$. Their only matching in the polar triangle pairs $i+j=t+1-s$. This follows by starting at its shortest row. Every paired entry gives the same $v$ after multiplication by $p$. The surviving rows and columns are both $0,\ldots,m-1$, with the original entries, all integral. Cofactor expansion proves (1), with $u_{p,n}$ equal to the permutation sign times $v^{d-1}$. The argument also gives $v_p(H_n)\ge-d$.

## The common global scale

Let $\mathcal P$ be the allowed split primes and put
$$
     b_i=\prod_{q\in\mathcal P}q^{v_q((6i)!)},
       \qquad T_n=\prod_{i=0}^{n-1}b_i^2 .
$$
Then $\log T_n=3n^2\log n+O_s(n^2)$, by Legendre's formula and the prime number theorem in the two reduced classes modulo three. There is an explicit common integer scaler $E_n$ of logarithm $O_s(n)$ making each $E_n b_i b_j A_{ij}$ and $E_n b_i b_j\widetilde A_{ij}$ integral. For example put $N=12n+6s+6$ and take the product of the following factors.

* Include $\operatorname{lcm}(1,\ldots,N)^{6s+8}$. At a split prime the discrepancy between the factorial of $6i+6j$ and the two separate factorials is bounded by $\lfloor\log_q N\rfloor$ from the binomial coefficient. The bounded shift costs at most $6s$ further such contributions. The last-row fourth power costs at most four.
* For each allowed inert $\ell$ include $\ell^{\lfloor N/(\ell^2-1)\rfloor}$. The [height-two formal coordinate estimate](../notes/2026-12-14-the-linear-height-excess-of-the-original-top-weight-after-full-height-two-inert-division-and-the-largest-four-node-ordinary-budget.md) gives $v_\ell(a_k)\ge-\lfloor 6k/(\ell^2-1)\rfloor$. The sum of $\log\ell/(\ell^2-1)$ converges.
* At the finitely many excluded primes include their full parts of $N!$, since $K_w$ is integral.

The first factor costs $O_s(n)$ by the Chebyshev bound. Set $M_n=E_n^n T_n$. The integers $M_nH_n,M_nB_n$ both have absolute value at most $\exp(O_s(n^2))$. We include the complex estimate because a direct entrywise bound would retain an extra $n^2\log n$.

In the sixfold variable the old simple poles give $a_{k+s}=\sum_{\ell\ge1}c_\ell\lambda_\ell^k$ for $k\ge0$, with $\sum |c_\ell|<\infty$ and $|\lambda_\ell|\ll_s \ell^{-3}$ in decreasing order. Indeed a bounded-residue old pole at $z=\beta$ contributes a fixed multiple of $\beta^{-1}(D/\beta)^{6(k+s)}$, and the pole set has $O(R^2)$ points in $|\beta|\le R$. Combining the angular associates gives this expansion by the elliptic simple-pole partial fractions, whose constant corrections only affect degree zero. In Cauchy–Binet the two Vandermondes give
$$
  |\det(a_{i+j+s})_{0\le i,j<h}|
     \le \exp(O_s(h^2))\prod_{j=1}^{h} j^{-6(h-j)}
     \le \exp(-3h^2\log h+O_s(h^2)).
$$
For each increasing tuple use $|\lambda_{l_i}-\lambda_{l_j}|\le 2C i^{-3}$ for $i<j$, and sum the absolute coefficient products. For $B_n$, expand the last row, whose individual entries have size at most $\exp(O_s(n))$. Each size $h=n-1$ minor has one full Vandermonde and one with degrees $0,\ldots,h$ missing a single degree. The latter differs by an elementary symmetric polynomial, of absolute value at most $(1+\sup|\lambda_j|)^h$. This gives the same upper bound to within $\exp(O_s(n^2))$, proving the integer height estimates.

There are unbounded indices with $H_m\ne0$, since the sixfold series has infinitely many genuine poles and hence infinite Hankel rank. For clarity, from any invertible leading block of size $m$, form the monic degree-$m$ polynomial $Q$ orthogonal to $1,\ldots,x^{m-1}$ for the functional $x^j\mapsto a_{j+s}$. If all subsequent pairings vanish there is a recurrence and the series is rational. Otherwise let $k\ge m$ be the first nonzero pairing with $x^k$. In the basis completed by $Q,xQ,\ldots,x^{k-m}Q$ the next size $k+1$ determinant has an invertible anti-triangular trailing block and zero off-diagonal blocks. This also works from $m=0$.

## A positive integer and the cofactor average

Let $\mathcal J_n$ be the ordinary primes in (1), outside the fixed exceptions. They are all larger than $6(n-1)$, so $T_n$ is a unit there. Define
$$
 I_n=
 \frac{(M_n B_n)^2+(M_n/T_n)^2}
 {\displaystyle\prod_{p\in\mathcal J_n}p^{\,2(v_p M_n-d-1)}}.       \tag{2}
$$
The exponents are nonnegative by the chosen lcm factor. The numerator is positive even if $B_n=0$. Formula (1) makes the quotient integral, and the second square has, after stripping, strictly positive valuation at each tested place. Thus the residue after division is a unit exactly as asserted, and it vanishes to at least order two otherwise. Both numerator terms are bounded by $\exp(O_s(n^2))$.

For each $m\le L$ with $H_m\ne0$, any exceptional cofactor prime under consideration divides the nonzero integer $M_m H_m$, of logarithmic size $O_s(m^2+1)$. For $p\asymp X$ this gives $O_s((m^2+1)/\log X)$ possibilities, each determining one $n$. For the same $m$ there are $\gg X/\log X$ pairs in the prescribed prime class, uniformly when $m\le\sqrt X$, by the prime number theorem modulo six. Summing gives the fraction asserted whenever the set of indices is nonempty. No density for the nonzero normal indices is required in this average.

Under a cofinite order-at-least-four hypothesis, all primes in $\mathcal J_n$ contribute $p^2$ to (2) for all sufficiently large $n$. Their combined logarithmic cost is $O(n)$, while the proved upper bound is quadratic. The matrix identifies a native rank loss and its exact moving cofactor, without forcing a place of ordinary finiteness.
