# R2557 — The two cyclic factors of the integral orbit modulo squared rotations and the exact untwisted remainder

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-the-two-cyclic-factors-of-the-integral-orbit-modulo-squared-rotations-and-the-exact-untwisted-remainder.md)。以下保留全部证明正文。

# The two cyclic factors of the integral orbit modulo squared rotations and the exact untwisted remainder

Use $E:y^2=x^3+225$, $K=\mathbf Q(\delta)$, $\delta^2=-3$, and the [first lattice](../notes/2026-12-10-one-rational-polynomial-and-the-two-local-jet-lattices-with-an-exact-factorial-quotient.md) $M_N=\mathcal M_N\otimes\mathcal O_K[1/S]$ in positive six-divisible degrees through $N$. Here $S$ contains the fixed exceptions, and can be enlarged finitely. Let $C$ be the fixed physical section in this lattice, clearing one fixed denominator. As usual $\rho(\xi)A(z)=A(\xi z)$ in the additive variable.

For integers $x$ put $c_x=x^2+3$, $\xi_x=(x+\delta)/(x-\delta)$ and form
$$
 D_{x,N}=c_x^{4N}(1-\rho(\xi_x^2)),\qquad V_{x,N}=c_x^{4N}\rho(\xi_x)C.
$$
Define
$$
 L_N=\sum_{x=0}^{8N}D_{x,N} M_N,\qquad
 H_N=\left(L_N+\sum_{x=0}^{8N}\mathcal O_K[1/S] V_{x,N}\right)/L_N.
$$
These are integral images and $H_N$ is finite. At a retained split prime $p$, take either place and put
$$
  r=p-1,\quad s=r/2,\quad e=\lfloor N/r\rfloor+v_p(\lfloor N/r\rfloor!),\qquad
  e^-=\sum_{\substack{j\ge1\ {\rm odd}\\js\le N}}(1+v_p j).
$$
Write $t_p$ for the valuation of the actual normalized ordinary first derivative of $C$, infinite exactly when the entire usual $p$-primary group of $E$ is infinite. Set
$$
     b_p=\mathbf 1_{\{p\equiv1\bmod12,\ h_s(C)\not\equiv0\bmod p\}}.
$$
Then the localized orbit has the exact description
$$
                 H_{N,\mathfrak p}\simeq
                \mathbf Z/p^{(e-t_p)_+}\oplus\mathbf Z/p^{b_p e^-}.                \tag{1}
$$
Exponents zero denote the trivial group. In particular at $p\equiv1\bmod12$ with nonzero quadratic twist central value, the second slot fills the entire quadratic quotient at **every** length. No order of vanishing or size of an auxiliary primary group is needed in this slot.

## The square subgroup at each place

All $x\in\mathbf Z$ give the same spans as the displayed interval, since the coefficients become polynomials of degree at most $8N$ in $x$ in every fixed basis. Indeed $c_x^{4N}\xi_x^{a n}$ has nonnegative exponents on $x+\delta,x-\delta$ for $a=0,1,2$ and $n\le N$. Forward differences use integral binomial coefficients. For any retained prime where $c_x$ is a unit the rotation preserves $M_N$ and the scaling is a local unit. At inert primes $c_x$ is always a unit. At a split nonunit prime the multipliers in every additive degree are divisible by $p^{2N}$. In the Euler moment coordinates the same divisibility holds, with zeroth coordinate zero. Every integral tuple times $p^e$ belongs to the first lattice by the unit interpolation bound of [the small rotation construction](../notes/2026-12-11-generating-the-second-jet-lattice-by-small-prime-rotations-with-subexponential-loss.md). Since $e\le N$, these images lie in $p^N M_N$.

Take a topological generator $u$ of the local norm-one unit group, using a projection to $\mathbf Z_p^\times$ at split primes. The local span of the unit columns in $L_N$ is precisely $(1-\rho(u^2))M_N$. This follows by telescoping and approximation, since the Cayley parameter $x$ covers the local group up to the sign acting trivially, as in [the fixed rotation index](../notes/2026-12-12-one-fixed-rotation-and-exact-index-jumps-without-primitive-root-conditions.md). Likewise the unit vector columns span the full rotation orbit of $C$. For the split case the determinant of $1-\rho(u^2)$ has valuation
$$
        \sum_{\substack{6\mid n,\ 0<n\le N\\r\mid 2n}}(1+v_p n)\le N .
$$
Indeed it is at most $\lfloor N/6\rfloor+v_p(N!)$. Thus the nonunit columns already lie in the span for $L_N$, and do not alter either localized module. The image has full rank, also clear from any one nontorsion rational rotation.

## Two components and their exact generators

Work after unramified scalar extension in the ordinary measure coordinates, as in the fixed rotation index. The quotient by $1-\rho(u^2)$ is the quotient on which the square subgroup acts trivially. Only the trivial and quadratic characters of the tame group can contribute. Their projectors are integral and both components are separated by the full orbit, since the unsquared rotations contain a nonsquare. All remaining tame components have an invertible difference. The quadratic component occurs in the sixfold invariant lattice only when $6\mid s$.

In the trivial component use $\mathscr R=\mathcal O[[T]]$ for the principal-unit algebra with a principal generator $w=1+p$, where $\mathcal O$ is the coefficient ring. Replacing the principal generator by a unit power does not change its difference ideal. The full measure has mass zero. Hence the first lattice on this component is
$$
          (T)/(T Q_0(T)),\qquad Q_0(T)=\prod_{1\le i\le N/r}(T-(w^{ri}-1)).
$$
The formula follows by interpolation at zero and the indicated nodes, or successive division by the linear factors in the power series ring. Quotient by the square subgroup sets the principal parameter to zero **in the generator $T$ of that ideal**. The resulting cyclic module has length $v_p Q_0(0)=e$. Its coordinate for $C$ is the first derivative times a unit, giving the first exponent of (1).

The quadratic component has no mass-zero restriction after identifying it with its principal-unit coordinate: the original total mass already vanishes on this component by tame averaging. Its lattice is
$$
                \mathscr R/(Q_-(T)),\qquad
             Q_-(T)=\prod_{\substack{j\ge1\ {\rm odd}\\js\le N}}(T-(w^{sj}-1)).
$$
Indeed these are exactly the interpolation degrees in this tame class. The square-subgroup quotient again sets $T$ to zero. The resulting length is $v_p Q_-(0)=e^-$, and the input coordinate is now the quadratic integral itself. By the [half-index unit theorem](../notes/2026-12-12-one-half-index-hermite-unit-is-equivalent-to-the-nonzero-quadratic-twist-central-value.md) it is either zero or a unit according to the displayed $b_p$. This proves (1) by descent. The projected cyclic groups are defined over the rational local ring since the two tame idempotents are rational there.

## An unconditional contribution of factorial size

Put
$$
  I_N=\prod_{p\ {\rm split},\,p\notin S}p^{\ell_{\mathfrak p} H_{N,\mathfrak p}},
             \qquad D_N=\prod_{p\ {\rm split},\,p\notin S}p^{b_p e^-}.
$$
Both are rational integers, using just one place above each split prime. For any fixed finite deletion
$$
                  \log I_N\ge \log D_N\ge
                         (1/32+o(1))N\log N.                                      \tag{2}
$$
Indeed on the positive genus set $\mathcal P_+$ one has $b_p=1$, and $e^-\ge N/(p-1)-1$ for $p\le N$. Apply partial summation to the fixed Chebotarev prime number theorem there. The floor error costs $O(N)$. Thus even a lower bound of this scale for the full orbit order can arise entirely from the quadratic components.

On removing them the exact limit is
$$
      \lim_{N\to\infty}\frac1N\log(I_N/D_N)
       =\sum_{\substack{p\notin S\ {\rm split}\\|\Sha(E/\mathbf Q)[p^\infty]|<\infty}}
                                  \frac{p\log p}{(p-1)^2}.                        \tag{3}
$$
For each fixed finite $t_p$ the limit of $(e-t_p)_+/N$ is $p/(p-1)^2$, and the terms are bounded above by those same limiting values by Legendre's formula. This proves (3) by finite partial sums and dominated convergence when appropriate. Likewise, noncyclicity at one split place for some $N$ is equivalent to both $b_p=1$ and finiteness of the original primary there. In that test the exterior square has length $\min((e-t_p)_+, b_p e^-)$ at the place. Its limiting length divided by $N$ is $p/(p-1)^2$ when both conditions hold, since the odd indices have the same limiting weighted density as the even ones. This last fact follows by counting odd multiples of each $p^j$ up to $N/s$ and summing the floors. A positive limit in (3) after every finite deletion, or noncyclicity at infinitely many different split primes, would suffice for the fixed-curve goal. The unconditional estimate (2) alone leaves precisely this issue.
