# Large prime divisors of the moving sign field from iterated character differences

**Theorem (proved).** Put $L=\log X$, $0<\delta<1$, $\kappa=\delta/10^5$. Outside a set of $O_{\epsilon,\delta}(X^\epsilon)$ primes $p\in[X,2X]$, every actual exceptional non-CM pair satisfying
$$
        \log\mathcal R(E)\le L^2/(\log L)^3,\qquad
        D=|\operatorname{disc}K|\le X^{\kappa\log L}
$$
has
$$
 D>X^{8\sqrt{\mathrm e}-\delta},\qquad
 \begin{cases}
     \text{some prime divisor of }D\text{ exceeds }X^{4\sqrt{\mathrm e}-\delta},
                 \quad\text{or}\\
     \text{at least two distinct primes dividing }D
                         \text{ exceed }X^{2\sqrt{\mathrm e}-\delta}.
 \end{cases}                                                       \tag{1}
$$
Here $\epsilon>0$ is arbitrary and $\mathcal R$ is the [original positive-contact and pole radical](R2119-an-unconditional-sparse-set-of-levels-for-moving-curves-of-superpolynomial-radical.md). All the large primes in (1) have **odd positive** valuation on $J-1728$, by the sign conductor containment $D\mid24 R$ of the [short Sturm theorem](R2119-short-sturm-bounds-for-all-original-cartan-levels-and-distinct-fields.md). The growing exponent on $D$ in particular covers every fixed polynomial range for that discriminant.

## 1. A shifted character estimate with a growing number of factors

The first inequality of (1) is the [eight-root-e theorem](R2119-subpower-exceptional-level-count-through-the-eight-root-e-discriminant-range.md). Suppose it holds but neither prime-factor alternative does. We prove for the primitive quadratic character $\chi$ of this discriminant the uniform bound
$$
        \left|\sum_{n\le H}\chi(n)\right|\ll_\delta H\exp(-L^{1/2}),
        \qquad X^{2\sqrt{\mathrm e}-5\delta/32}\le H
                                    \le X^{2\sqrt{\mathrm e}} .     \tag{2}
$$

Factor $D=q_0q_1\cdots q_k$ into pairwise coprime integers with
$$
 X^{1/2}\le q_0\le X^{4\sqrt{\mathrm e}-\delta},
 \quad q_0\text{ odd squarefree},\qquad
 q_i\le X^{2\sqrt{\mathrm e}-\delta}\quad(i\ge1),\qquad
 k\le 2\kappa\log L.
$$
If the largest prime is at least $X^{1/2}$, use it as $q_0$. Otherwise accumulate odd primes to reach $X^{1/2}$, with product at most $X$. For the remaining prime powers including the single dyadic block, group greedily under the given ceiling. Each consecutive pair of completed groups has product above the ceiling, giving the bound for $k$ for large $X$. Write $\chi=\prod_i\chi_i$ accordingly.

At stage $i$ difference by $h_iq_i$ with $1\le h_i\le U_i=\lfloor H/q_i\rfloor\gg X^{\delta/2}$, removing the $i$-th periodic factor. With expectations over independent uniform choices of the $h_i$, this gives
$$
 \left|H^{-1}\sum_{n\le H}\chi(n)\right|^{2^k}
   \le C^{2^k}\left(\sum_{i=1}^k U_i^{-1}+
       \mathbf E_{\mathbf h} H^{-1}
        \left|\sum_{n\in I_{\mathbf h}}\chi_0
               \left(\prod_{\nu\in\{0,1\}^k}(n+t_\nu)\right)\right|\right),
       \qquad t_\nu=\sum_i\nu_i h_iq_i .                            \tag{3}
$$
Here $I_{\mathbf h}$ is an interval of length at most $H$. To verify this, at each step group by residues modulo $q_i$ and use Cauchy–Schwarz to remove the bounded periodic factor (a product of translates of $\chi_i$). Expanding the remaining squares gives diagonal contribution at most $q_i/H$, and positive and negative shifts with normalized total bounded by twice the average of the absolute normalized correlations. The intervals are intersected with translates. Quadratic characters are real. Squaring the resulting averages and using Jensen at each step yields (3) with absolute $C$, allowing the rounding of $U_i$. In particular there is no cost exponential in the moduli of the periodic factors removed.

## 2. Collisions of shifts

Let $G$ be the product of primes of $q_0$ where two offsets $t_\nu$ coincide. Put $a=\delta/100$. Then
$$
                         \Pr(G>X^a)\ll_\delta e^{-L^{3/4}}.         \tag{4}
$$
Indeed for every nonzero difference $D'=t_\nu-t_{\nu'}$ (nonzero as a linear form), fix a variable with nonzero coefficient and condition on the rest. Its coefficient is invertible modulo $q_0$. For $u\mid q_0$ we have $\Pr(u\mid D')\le1/u+1/\min_i U_i$. With $\gamma=\delta/100$ this gives
$$
 \begin{aligned}
 \mathbf E (q_0,D')^\gamma
   &\le \prod_{\ell\mid q_0}(1+\ell^{\gamma-1})
               +\tau(q_0)q_0^\gamma/(\min_i U_i)\\
   &\ll_\delta \exp(O_\delta(L^\gamma)).
 \end{aligned}
$$
For the first product sum over at most $O(L)$ different integers in increasing order. For the second use $\tau(q_0)=X^{o(1)}$ and $4\sqrt{\mathrm e}\,\gamma<\delta/2$. The product of these gcds over at most $4^k$ pairs is at least $G$, including for numerical differences equal to zero. If $G>X^a$ one gcd exceeds $X^{a/4^k}$. Markov and a union bound prove (4), as $4^k\le L^{1/100}$ for large $X$.

Off this bad set, complete the interval sum modulo $q_0$. The complete additive transforms at primes outside $G$ are bounded by $(2^k+1)\sqrt\ell$ by the Weil estimate for a quadratic character of a squarefree polynomial with an optional linear additive phase. Use the trivial bound at the other primes. The Chinese remainder theorem and the geometric sum bound for an interval then give, after division by $H$,
$$
          \ll (2^k+1)^{\omega(q_0)}
                 \sqrt{q_0 G}\left(q_0^{-1}
                               +\log(2q_0)/H\right).               \tag{5}
$$
This includes the complete periods when $H>q_0$. For large $X$, $\omega(q_0)\le 20L/\log L$ by comparison with the factorial, hence the first factor in (5) is at most $X^{\delta/100}$. The lower bound for $q_0$ and the gap
$$
       H/\sqrt{q_0}\ \ge\ X^{11\delta/32}
$$
make (5) at most $X^{-\delta/5}$ for sufficiently large $X$. Equations (3)–(4) now give (2) since $2^k\le L^{1/100}$. This also explains why the slowly growing number of differencing steps is permitted.

## 3. Applying the inert-prime test

Take $z=\exp(L/(\log L)^{3/2})$, $Y=X^2/8$, $x=X^{2\sqrt{\mathrm e}-\delta/8}$ as in the eight-root-e theorem. To erase the primes up to $z$ there, the convolution requires only lengths $x/d$ for $d\le X^{\delta/32}$, exactly in (2). Its saving dominates the polynomial logarithms in that proof. The contribution of primes dividing $D$ above $z$ to the zero proportion is still $o(1)$ since $\log D\le\kappa L\log L$. The resulting lower bound on the harmonic mass of inert primes between $z$ and $Y$ is unchanged. Section 2 of that theorem now forces either the symmetric square or its quadratic twist into the same small exceptional set. The two prime-count bounds combine by a union bound, proving (1).

The small exceptional set is allowed to depend on $\delta$ and $\epsilon$. In particular this does not preclude a sequence of individual exceptional levels.
