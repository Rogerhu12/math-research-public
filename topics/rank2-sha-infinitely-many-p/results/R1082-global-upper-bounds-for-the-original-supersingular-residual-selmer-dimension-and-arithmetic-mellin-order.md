# Global upper bounds for the original supersingular residual Selmer dimension and arithmetic Mellin order

**已证明。** 设 $d_p=\dim_{\mathbf F_p}\operatorname{Sel}_p(E_{137}/\mathbf Q)$，$e_p$ 是原完整 Robert 单位在真正权一算术点的 Mellin 零阶。对所有充分大的好惰素数，$d_p\le p/2+O_E(p/\log p)$，而 $e_p\le p^2+O_E(p^2/\log p)$。第一式同时界整个通常 $\Sha[p]$ 的维数。第二式给原特征零解析零阶一个真正的、与未知估价无关的上界。两式不推出无穷多个 $p$ 的有限性。

Put $d=137$, $E:y^2=x^3-d^2x$, and keep the full fixed Grossencharacter $\psi$ and real generator $\Omega_d^+$. For each odd $n>2$ coprime to the finite inertia orders, put
$$
 c_n=(\Omega_d^+)^{-n}L_{\mathfrak f}(\bar\psi^n,n),
 \qquad
 X_n=(n-1)!\,c_n .
$$
We use $n=p,p^2$ below. For those exponents the tame conductor is unchanged. The absolute Euler product is nonzero. We will use a fixed positive integer $C$ and fixed implicit constants throughout.

### Removing the content at the other supersingular primes

For every odd $n>2$ as above, $C^nX_n$ is a nonzero rational integer. One can verify the uniformity directly from the [fixed rational division-point formula](R1082-one-fixed-rational-torsion-divisor-and-one-elliptic-logarithm-read-the-supersingular-critical-quotient.md). In its notation $t'(z)^2=1+4t(z)^4$ and $t''(z)=8t(z)^3$ for the fixed curve $E_1$. Equation (3) there expresses $X_n$ by the full fixed finite trace of the $(n-1)$st invariant derivatives of $v=y/x$ at the fixed marks. Since $(v')^2=v^4+4$ and $v''=2v^3$, these derivatives are polynomials in $v,v'$ with integer coefficients and weighted degree $n$ (or at most $n$ on assigning weights $1,2$). Clear the denominators of the two coordinates of the finitely many marks and of the fixed factor $(\bar\lambda\sqrt d)^{-1}$ once. The result is integral after multiplication by $C^n$. Rationality follows from equation (5) of that formula.

In the complex embedding $|C^n X_n|\le (C_1)^n(n-1)!$ for a fixed $C_1$. Indeed the entire Hecke series at $n$ is bounded by the convergent sum of $(N\mathfrak a)^{-3/2}$ for $n\ge3$, and the remaining period and clearing factors are fixed exponentials.

For all but finitely many inert rational primes $\ell$, and for every such $n$, one has
$$
 v_\ell(C^nX_n)\ \ge\ \left\lfloor\frac{n-1}{\ell}\right\rfloor. \tag{1}
$$
On the smooth elliptic curve the invariant vector field $D$ has restricted power $D^\ell=0$ on its function field in supersingular characteristic $\ell$. In a smooth unramified model at a fixed mark, $D$ preserves the integral local ring. After removing the finitely many primes of denominators, bad reduction, ramification and collision with a pole, reduction of $D^\ell b$ is zero for every element $b$ of this ring. Its reduction embeds into the function field of the special fiber, so $D^\ell$ maps this ring into $\ell$ times itself. Iterate this inclusion, then apply the remaining derivatives of order less than $\ell$ and evaluate at the mark. The fixed torsion trace proves (1). This elementary bound suffices here. A sharper general estimate is [Coates--Liang--Sujatha II, Theorem 2.1](https://arxiv.org/pdf/1005.4206). Their Theorem 1.1 for Selmer coranks is stated at good **ordinary** study primes.

For a good inert study prime $p$ remove from $C^nX_n$ the integer
$$
 P^{(p)}_n=\prod_{\substack{\ell\le n-1,\,\ell\equiv3\bmod4\\
                  \ell\ne p,\,\ell\ \mathrm{outside\ the\ fixed\ exceptions}}}
                      \ell^{\lfloor(n-1)/\ell\rfloor}.
$$
The result is still a nonzero integer. For $n=p$ or $n=p^2$, the inert prime sum and Chebyshev estimate give
$$
 \log P_n^{(p)}\ge \tfrac12 n\log n-O_E(n).
$$
Indeed $\sum_{\ell\le x,\,\ell\equiv3(4)}(\log\ell)/\ell
=\tfrac12\log x+O(1)$ and $\sum_{\ell\le x}\log\ell=O(x)$, as used in Lemma 3.1 of the same paper. Omitting $p$ costs at most $n(\log p)/p=O(n)$. We conclude
$$
 v_p(X_n)\le \frac{n\log n}{2\log p}+O_E\!\left(\frac n{\log p}\right),
 \quad n=p,p^2.                                                 \tag{2}
$$

### The two original arithmetic invariants

First apply the [full supersingular residual determinant](R1082-one-highest-critical-value-bounds-the-whole-residual-selmer-group-at-a-supersingular-gaussian-prime.md) and $v_p((p-1)!)=0$. We get
$$
 2\le d_p\le v_p(c_p)\le \tfrac12p+O_E(p/\log p).              \tag{3}
$$
The full usual residual Kummer sequence gives $\dim_{\mathbf F_p}\Sha(E/\mathbf Q)[p]=d_p-2$ since the original curve has exact rank two and no rational $p$-torsion at these primes. This bounds finite and divisible contributions together and also bounds the usual Selmer corank.

Write $q=p^2$ and use the fixed unit and normalization of [the original primitive Mellin moment](R1082-the-primitive-supersingular-mellin-moment-and-the-finite-order-of-the-original-arithmetic-zero.md). Its Taylor series is $p M_g(U)=\sum_{j\ge e_p} c_j(g) U^j$. The distribution coefficient estimate in [the common-weight integral bound](R1082-a-single-fixed-hecke-weight-carries-the-whole-integral-selmer-bounds-at-all-of-its-supersingular-arithmetic-primes.md) gives $v_p(c_j(g))\ge j-v_p(j!)-1\ge (p-2)j/(p-1)-1$. At $U=1$, $v_p(pM_g(1))=v_p(h_q)$ by the exact Lubin--Tate period and the complete interpolation formula. Hence
$$
 e_p\le\frac{p-1}{p-2}(v_p(h_q)+1).
$$
The full complex expression is $h_q=24 f^q(n_0^2-n_0^q)c_q$ for the original conductor generator $f$ and smoothing $n_0$. For all sufficiently large inert $p$ the extra factor is a unit: modulo $p$, $n_0^q\equiv n_0$ and the finitely many divisors of $24 f n_0(n_0-1)$ have been excluded. Consequently (2) with $n=q$, and $v_p((q-1)!)=p-1$, give
$$
 e_p\le p^2+O_E(p^2/\log p).                                    \tag{4}
$$
This proves a global upper bound for the order on the actual arithmetic disk of this fixed unit. Neither estimate reaches the constant size needed for the stated infinite-prime problem.