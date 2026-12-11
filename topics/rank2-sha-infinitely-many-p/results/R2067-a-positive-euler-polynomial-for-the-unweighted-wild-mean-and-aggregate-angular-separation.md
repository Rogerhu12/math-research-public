# R2067 — A positive Euler polynomial for the unweighted wild mean and aggregate angular separation

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-a-positive-euler-polynomial-for-the-unweighted-wild-mean-and-aggregate-angular-separation.md)。以下保留全部证明正文。

# A positive Euler polynomial for the unweighted wild mean and aggregate angular separation

Use the actual primitive orbit $\mathcal X_{p,n}$ at the inert prime $p$ and the three CM curves $A=E_{225}$, $C=E_{25}$, $R=E_{5625}$ of [the folded primitive formula](../notes/2026-12-11-primitive-wild-central-values-at-logarithmic-depth-and-separation-at-every-positive-power-of-the-study-prime.md). Let
$$
 L=\log p,\quad B=\log L,\quad X=\exp(\sqrt L\,B),\quad Z=p^{1000}.
$$
For all sufficiently large $p$ and every odd $n\ge10000B$, the **unweighted** counting means $m_D$ of $L_K(\psi_D\chi,1)$ satisfy
$$
            \exp(-10\sqrt L)\le m_D\le\exp(10\sqrt L).                     \tag{1}
$$
Every member of the orbit is positive. For each pair of curves the Hellinger overlap of the true probabilities $\nu_D$ proportional to these central values is $O(B^{-1/2})$. The argument replaces the small-height rank bound by two polynomials on a finite torus. The quantitative size of the unweighted mean is used in the separation argument.

## Direction counts

Take the same free abelian group $J$ of oriented split primes, $H(g)=\prod\ell^{|e_\ell|/2}$, $b(g)=b_D(g)$ of modulus $1/H(g)$, $k=n+1$ and $K_j=K_{p,j}$ for $j=k,k-1$. In particular the values of $b$ in the negative orientation are complex conjugates of those in the positive one. On each fixed orthant $b$ is multiplicative. Let $N(T)$ count directions in any one coset of $K_j$ of height at most $T$. Uniformly in the coset, for large $p$ we have
$$
 \begin{array}{ll}
 N(T)\le T\exp(5\sqrt L), & 1\le T\le X,\\
 N(T)\le T^{1-300/B}, & X\le T\le Z^2 .
 \end{array}                                                               \tag{2}
$$
We give the details in order to specify the range of product lengths. In [the oriented product argument](../notes/2026-12-11-oriented-products-and-primitive-cm-values-below-logarithmic-depth.md) choose signs independently on the prime coordinates. A vector of height $\le T$ lies in the retained orthant with probability at least $2^{-\omega(H(g)^2)}$. Up to $X$ the cost of restricting to one orthant is at most $\exp(4\sqrt L)$ by $d!\le X^2$ for the number $d$ of supporting primes. Above $X$ the cost is at most $T^{4/B}$ by the same argument. With $h$ factors in a single orthant, there are at most $p+1$ possible product directions whenever $2T^{2h}<p^j$, by the determinant bound on two representatives of the same projective line. For a product of norm $m$ there are at most $\tau_h(m)$ representations since its ordered norms determine the factors. For $1/3\le\lambda\le1/2$ the uniform divisor bound (3) of that proof is
$$
             \log\tau_h(m)\le\lambda\log m+O(h^{1/\lambda}/\log h).
$$
For $T\le X$ take $h=\lceil4\sqrt L\rceil$, $\lambda=1/2$. Taking the $h$th root costs $\log(p+1)/h+O(h/\log h)<\sqrt L$ beyond $\log T$, proving the first bound after restoring signs. For $T\ge X$ take $h=\lceil4LB/\log T\rceil$, $\lambda=1/2-200/B$. Now $h^{1/\lambda}\ll h^2$, $h\to\infty$ uniformly and $h\le4\sqrt L+1$. The root costs at most
$$
 (1-400/B)\log T+\log(p+1)/h+O(h/\log h)
$$
before restoring signs, giving the second bound. In both cases the product constraint holds since $2h\log T\le8LB+4000L+2\log X$ and $j\ge10000B$.

Consequently the sum of $1/H$ below $X$ on each such coset is at most $\exp(6\sqrt L)$, and from $X$ to $Z^2$ it is $O(\exp(-290\sqrt L))$, by dyadic intervals. In the latter sum one may include a factor $\tau_2(H^2)$ and still obtain $O(\exp(-250\sqrt L))$: for $T\ge X$ its logarithm is $\le 10\log T/B$ at $H\le T$ for large $p$. For example apply the prime-power argument of (3) of the oriented product proof at exponent $4/B$ with two factors. The primes below $2^{B/4}$ cost $O(2^{B/4}\log B)$ in the logarithm by bounding each local geometric factor, and every larger prime costs at most its norm to that exponent.

## A positive approximation with a controlled inverse

Let $I$ consist of the split primes of $J$ up to $X^2$. On their free subgroup $J_I$, write $z^g$ for a character of the dual torus. Write $E_j$ for Haar integration over the annihilator of $K_j\cap J_I$. Hence $E_j z^g=1_{K_j}(g)$. For $v\ge0$ in this group (all exponents nonnegative), put $N_v=H(v)^2$. Form
$$
     F(z)=\sum_{\substack{v\ge0\\ H(v)\le Z}} b(v)z^v,\qquad
     R(z)=\sum_{\substack{v\ge0\\ H(v)\le Z}}\mu(N_v)b(v)z^v.                \tag{3}
$$
Because no signs cancel inside the positive cone, the coefficient of $FR$ at any positive height $1<H(v)\le Z$ is exactly zero by ordinary Möbius cancellation. The constant is one. Above $Z$ and up to $Z^2$ the absolute coefficient is at most $\tau_2(N_v)/H(v)$. Thus $E_j(FR)=1+O(\exp(-250\sqrt L))$.

For a signed direction $g=g_+-g_-$ with disjoint positive parts, the coefficient of $|F|^2$ is **exactly**
$$
         b(g)\sum_{\substack{v\ge0\\
                  H(v)\le Z/\max(H(g_+),H(g_-))}}\frac1{N_v}.                \tag{4}
$$
Indeed the two indices must be $g_++v,g_-+v$. The absolute coefficients for $|R|^2$ are bounded by the absolute version of (4). The full inner sum without cutoff is $P_I=\prod_{\ell\in I}(1-1/\ell)^{-1}\ll\log X$ by Mertens' bound. Consequently $E_j|R|^2\le\exp(7\sqrt L)$ by (2). Cauchy–Schwarz applied to $E_j(FR)$ now gives
$$
                         E_j|F|^2\ge\tfrac12\exp(-7\sqrt L).
$$

For $H(g)\le X$ the inner sum of (4) differs from $P_I$ by at most
$$
            (X/Z)^\sigma\prod_{\ell\in I}(1-\ell^{-1+\sigma/2})^{-1},
                    \qquad \sigma=B/(10\log X).
$$
This follows by multiplying each omitted term by $(H(v)X/Z)^\sigma\ge1$. The logarithm of the product is $O(L^{1/10}\log L)$, since $\ell^{\sigma/2}\le L^{1/10}$ on $I$ and $\sum_{\ell\le X^2}1/\ell\ll\log\log X$. The bound on the difference is thus at most $\exp(-95\sqrt L)$ for large $p$. Every direction of height at most $X$ is supported on $I$. On defining
$$
          D_j=\sum_{\substack{g\in K_j\\H(g)\le X}}b(g),
$$
we obtain $E_j|F|^2=P_I D_j+O(\exp(-85\sqrt L))$ by (2) and (4). This proves $\exp(-8\sqrt L)\le D_j\le\exp(6\sqrt L)$. In particular the signed sum is genuinely positive. The proof of (3)–(4) also works after deleting arbitrary primes of $I$, provided the direction sum is restricted to the remaining coordinates.

In the folded formula (3) of the first cited theorem one has $M_j(1)=S_p(0)D_j+O(\exp(-280\sqrt L))$. For $H\le X$ use $S_p(t)-S_p(0)=O(t^{1/3})$ with $t=c_D H^2/p^k$. From $X$ through $p^3$ use (2), and farther out use the smoothed lattice tail $O(p^{-2}+p^{1+k/2-j})$. Because $S_p(0)$ is bounded above and below by positive constants and the second projector has coefficient $-1/(p-1)$, (1) follows. The same nonnegativity and Galois argument as in the folded theorem gives positivity on every primitive character.

## Aggregating the angular tests

Use the split primes $X^2<\ell\le p^{1/20}$ on which a chosen pair has distinct cubic phases. Take the single signed prime directions and all ordered products of two such directions, allowing both signs and repetition. In the following error sum a test with prime list $\ell_1,\ldots,\ell_i$, $i=1,2$, has weight $w(a)=\prod\ell_j^{-1/2}$, including when the product direction cancels. Uniformly for $D$,
$$
          \sum_{\rm tests} w(a)
            \left|\mathbb E_{\nu_D}\chi(a)^{-1}-b_D(a)\right|=o(1).           \tag{5}
$$
To verify it, work before division by $m_D$ and write the coset direction as $g=av$ with $v\in K_j$. For $H(v)\le X$ the supports are disjoint, so $b(av)=b(a)b(v)$ exactly. The error of replacing the radial factor by its value at zero is negligible even after summing all tests: $H(a)\le p^{1/20}$, the sum of the weights is $O(p^{1/20})$ and (2) applies. The part with $H(g)>p^3$ has negligible weighted total by the uniform smoothed coset tail. For all remaining terms with $H(v)>X$ one has $H(v)\le p^{3+1/20}$. For fixed $v$, each occurrence of $\ell$ outside its support contributes a factor $1/\ell$ to $w(a)H(v)/H(av)$ if it occurs once. Each occurrence inside the support costs at most one. A repeated prime outside the support with opposite signs costs $1/\ell$ in total, and with equal signs it costs $1/\ell^2$. Therefore the sum of these relative weights for this $v$ is
$$
      O\left((1+\omega(H(v)^2)+\sum_{\ell\le p^{1/20}}1/\ell)^2\right)
                   =O(L^2).
$$
The remaining absolute contribution is $O(L^2\exp(-290\sqrt L))$ by (2). The empty-test error multiplied by the sums of $w(a)|b(a)|$ costs at most another polynomial in $L$, by the same calculation at $v=1$. Combining the two projectors and using (1) proves (5).

The sum of $1/\ell$ over the test primes is $\gg B$ by partial summation in the fixed Chebotarev class: $\log\log(p^{1/20})-\log\log(X^2)=B/2-\log B+O(1)$. As in the oriented product theorem use the real linear statistic with coefficients $\overline{b_D(\mathfrak l)-b_{D'}(\mathfrak l)}$. Its coefficients are bounded by $2/\sqrt\ell$. Estimate (5) compares the first and second moments with the independent Poisson model with errors exponentially small in $\sqrt L$ times a polynomial in $L$. Hence the two means differ by $\sum 3/\ell+o(1)$, and each variance is $O(\sum1/\ell)$. Chebyshev on each side of the midpoint followed by Cauchy–Schwarz yields the stated overlap. The unweighted lower bound and the angular separation are at positive conductor. Neither is a lower bound for the derivative at the trivial character.
