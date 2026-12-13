# The sharp factorial exponent of the native jet quotient and actual geometric comparisons with two vanishing moments

Keep $A:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, the original elliptic function $G$, and the ordinary-supported native Néron jet quotient $C_H$ of the [exact local image theorem](2026-12-13-a-sharp-square-root-set-of-actual-endomorphisms-and-the-exact-exponential-growth-of-the-global-original-jet-class.md). Write $o_H(F)$ for the additive order of the class of a centered integral elliptic germ $F$, and $\partial$ for invariant differentiation in $dz=dx/(2y)$. Define
$$
       U=\partial^6G-(\partial^6G)(O),\qquad
       F_\ell=(\sigma_\ell-1)^2 U
$$
for rational inert primes $\ell$. All these functions are genuine old-curve functions. The parameter set $S$ of discarded primes remains fixed and may contain the finitely many prime divisors of the nonzero old value below.

We obtain two comparisons on exactly the integral quotient containing the original class of $G$:
$$
 \log\exp C_H=\tfrac12 H\log H+O(H),\qquad
 \log o_H(U)=\tfrac12 H\log H+O(H).                                 \tag{1}
$$
For any fixed $A_0>2$ we also have
$$
 \log\operatorname{lcm}_{\substack{\ell\ {\rm inert}\\
                         \ell\le(\log H)^{A_0}}}o_H(F_\ell)
                   =\tfrac12 H\log H+O_{A_0}(H).                     \tag{2}
$$
Each $F_\ell$ has both its zero-th and first logarithmic moments vanishing at **every** sufficiently large ordinary prime. Thus the full factorial coefficient in (2) is already attained in the same two-moment baseline as the original rank-two source. Even with a fixed list of any $r\ge1$ distinct inert primes one has
$$
 \log\operatorname{lcm}_{i=1}^r o_H(F_{\ell_i})
       \ge\frac{r}{2(r+1)}H\log H-O_{\ell_1,\ldots,\ell_r}(H).       \tag{3}
$$
The comparisons have their own arithmetic classes. The finiteness question requires a lower bound on the order of $[G_H]$ itself.

## A geometric unit on the original pole set

Put $c=(\partial^6G)(O)$. The old primitive simple-pole expansion gives $c\ne0$. Indeed differentiating six times gives, up to a common nonzero scalar coming from $6!$, the period and $f=90$, the absolutely convergent sum $\sum_{a\in\mathcal O_K,\,(a,f)=1}t_f(a)a^{-7}$. This follows by adding the translated seventh lattice sums over the primitive pole residue classes. Since $t_f(u)=u$ on sixth roots of unity, the summand is unit-invariant, and class number one identifies it with six times the Hecke Euler product at absolute exponent $7/2>1$. In particular $c$ is a fixed nonzero algebraic number.

For a good ordinary $p$, let $\pi$ denote the connected generator, $v_p(\pi)=1$. Differentiating the original CM distribution six times gives the exact unit mass in the ordinary additive Amice measure of $U$:
$$
      \mu_U(\mathbf Z_p^\times)
       =c\left(1-\frac{\pi^7}{p\,t_f(\pi)}\right).                   \tag{4}
$$
The factor involving $\pi$ follows by averaging the translations by $A[\pi]$. Centering does not change the restriction of the measure to the units. Equation (4) is a unit at both markings outside fixed exclusions. At a split prime where $\ell$ is a unit, $\sigma_\ell$ multiplies the multiplicative Mellin transform by the value of the character at $\ell$. Thus $F_\ell$ has zero mass and zero first logarithmic moment, and
$$
 \int_{\mathbf Z_p^\times}
     \left(\frac{\log_p\langle x\rangle}{\log_p(1+p)}\right)^2
           d\mu_{F_\ell}
       =2\left(\frac{\log_p\ell}{\log_p(1+p)}\right)^2
                           \mu_U(\mathbf Z_p^\times).                 \tag{5}
$$
Inertness makes $\ell$ a unit at every retained study prime.

## Uniform estimates for the actual dual tests

Write $e=p-1$, and let $g$ be a rational integer primitive modulo $p^2$. For every local integral jet $V$, choose its integral extension in the ordinary coordinate and solve $(\sigma_g-1)^4Y=V$ on positive degrees. The Stirling formula in the exact order theorem gives, uniformly for all $p\le H+1$ and all $V$,
$$
    v_p(o_H(V))\le H/e+4(1+\log_p(H+1)).                              \tag{6}
$$
Here the left side denotes the local clearing exponent. Full support is absent above $H+1$ and at inert primes. The same bound holds for the exponent of the entire local group.

For $j=0,2$ put $f_j=\mathbf1_{\mathbf Z_p^\times}(\log_p\langle x\rangle/\log_p(1+p))^j$. Its Mahler truncation through degree $H$ has error of sup norm at most
$$
           p^{-H/e+C(1+\log_p(H+1))}                                 \tag{7}
$$
with an absolute $C$, outside the fixed small primes. For $j=0$ one may use $C(1+\log_p(H+1))=1$: the Fourier sum over $p$th roots of unity shows that the $n$th difference has valuation at least $n/e-1$ for $n>0$. We include the uniformity for $j=2$. On each unit class $a+p\mathbf Z_p$, $1\le a<p$, the normalized logarithm has integral constant and its positive Taylor coefficients in $x-a$ have valuation $\ge-1-v_p(k)$ in degree $k$. The square therefore has coefficients of valuation $\ge-2-2\log_p(k+1)$. For $k\le n$ apply the $n$th forward difference to $\mathbf 1_{x\equiv a}(x-a)^k$ at zero using the $p$-point Fourier sum. The operators $(Z\,d/dZ-a)^k$ applied to $(Z-1)^n$ give terms with a falling factorial $(n)_h$ and power $(Z-1)^{n-h}$, $h\le k$. The factorial has valuation $\ge h/e-1-\log_p(n+1)$ by digit sums. At any nontrivial root $Z$ the power contributes $(n-h)/e$, and at $Z=1$ only $h=n$ survives. The Fourier denominator costs one. For $k>n$ the values on the selected residue class already have valuation $\ge k$ before the Taylor coefficient. These bounds give $v_p(\Delta^n f_2(0))\ge n/e-O(1+\log_p(n+1))$ with an absolute constant. Taking the supremum of the tail gives (7); the displayed linear term dominates the logarithmic variation beyond $H$ up to an absolute constant.

If the valuation of the $f_j$ moment of an integral $V$ is $b<\infty$, pairing the inverse $Y$ with the fourth multiplicative difference of that polynomial truncation gives
$$
     v_p(o_H(V))\ge H/e-b-C(1+\log_p(H+1)).                           \tag{8}
$$
Indeed the fourth difference kills $f_j$ identically. Its action has norm at most one on bounded functions, and the resulting polynomial pairs with the finite inverse jet with norm at most $p^{v_p(o_H(V))}$. When the bound in (7) is strictly smaller than $p^{-b}$ the truncated moment has the same valuation $b$. In the other case the lower bound in (8) is automatic. For $U$, (4) and the $j=0$ bound allow error one. Summing (6) and (8) with weight $\log p$ proves (1), since $\sum_{p\le H,\ p\ {\rm split}}\log p/(p-1)=\tfrac12\log H+O(1)$ and $\sum_{p\le H}(1+\log_p(H+1))\log p=O(H)$.

## Small actual rotations at the original two-moment baseline

For every sufficiently large split $p$ some inert prime $\ell\le(\log p)^{A_0}$ satisfies $v_p(\log_p\ell)=1$. To prove this put $y=(\log p)^{A_0}$, and suppose that every inert prime below $y$ reduces to a Teichmüller unit modulo $p^2$. Take squarefree products of precisely $\lfloor\log(p^2/2)/\log y\rfloor$ such primes. Each product is at most $p^2/2$, and the products are pairwise distinct modulo $p^2$. By the prime number theorem in the progression $2\bmod3$, the logarithm of their count is at least $(2-2/A_0-o(1))\log p$ by the elementary binomial lower bound. This exceeds $\log p$. The Teichmüller subgroup has order $p-1$, a contradiction. Finitely many exceptions may be included in a fixed slightly larger list when $H$ grows. For $p\le H$ a rotation in (2) now has $b=0$ in (5). Equations (6) and (8) prove (2).

For a fixed list let $k=\min_i v_p(\ell_i^{p-1}-1)\ge1$. The group they generate modulo $p^k$ has order at most $p-1$, since their powers of order $p-1$ are one and the ambient odd-prime-power unit group is cyclic. Pigeonhole in an $r$-dimensional cube gives a nonzero vector $(v_i)$ with $|v_i|\ll_r p^{1/r}$ and $\prod_i\ell_i^{v_i}=1\bmod p^k$. After clearing denominators its nonzero integer difference has log size $O_{\ell_i}(p^{1/r})$. Hence $k\log p\ll_{\ell_i}p^{1/r}$. The least $b$ in (5) is $2(k-1)$ outside fixed exclusions. Sum (8) only over split primes $p\le H^{r/(r+1)}$. The total loss due to the $b$ term weighted by $\log p$ is $O_{\ell_i}(H)$ already from the sum over all integers in this range. The uniform logarithmic errors also cost $O(H)$, while the main term is $(r/(2(r+1)))H\log H+O(H)$. This proves (3).

This argument describes the cost of one or two lost moments using the old derivative source and rotations. In particular the two unconditional vanishing moments of $G$ do not themselves lower the factorial coefficient below the benchmark (2).
