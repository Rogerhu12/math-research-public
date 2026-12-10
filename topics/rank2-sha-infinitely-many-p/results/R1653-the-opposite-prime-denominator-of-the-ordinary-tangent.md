# R1653 — The opposite-prime denominator of the original ordinary tangent

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-the-exact-opposite-prime-denominator-of-the-single-original-ordinary-tangent-approximation.md)。以下保留全部证明正文。

# The exact opposite-prime denominator of the single original ordinary tangent approximation

Use the actual coefficient-225 numerator $C$, the split prime $q=\pi a,\ a=\bar\pi$, and the two connected Igusa markings on $E:y^2=x^3+1$. Write $g=1+q$, $D=q^{s-1}$, $N=q^s$, $s\ge2$. Enlarge the fixed exceptional set for the old field and the integral models. Write $m_\pi,m_a$ for the two tame-trivial first logarithmic moments on the units. We use the finite *single-numerator* approximation
$$
          A_s=\sum_{j\bmod N}L_s(j)\,\mu_{\pi,C}(j+N\mathbf Z_q).
$$
Here $L_s(j)$ is the ordinary logarithmic index modulo $D$, represented in $[0,D-1]$, and is zero at nonunits. Then $A_s\equiv m_\pi\bmod q^{s-1}$ in the first completion. Its exterior denominators at places away from $q$ are bounded by one fixed old scaling, by the [algebraic formula for each marked cylinder](../notes/2026-12-10-the-exact-opposite-ray-fourier-transform-of-every-ordinary-cylinder-of-the-original-section.md). All valuations below at the opposite completion satisfy $v_a(q)=1$.

Let $F(Y)=\int_{\mathbf Z_q^\times}(1+Y)^{\ell(x)}\,d\mu_{a,C}(x)$, $\ell(x)=\log\langle x\rangle/\log g$, using the *other* original measure. It has $F(0)=0,\ F'(0)=m_a$. When $F\ne0$, let $\mu$ be its coefficient content valuation and $\lambda$ the initial order of $q^{-\mu}F\bmod q$. In particular $\lambda\ge1$. Put
$$
                        w(n)=n+\lceil n/(q-1)\rceil .
$$
If $\lambda\ge2$, the same algebraic number that approximates $m_\pi$ satisfies
$$
       v_a(A_s)=\mu-1+\frac{w(\lambda-1)}{q^{s-1}}
                   \qquad\text{whenever }q^{s-1}>w(\lambda-1).        \tag{1}
$$
In all cases $v_a(A_s)\ge-1$. For $\lambda=1$, $v_a(A_s)=\mu-1$ whenever
$\sum_{e=0}^{s-2}\kappa_a^e\not\equiv0\bmod q$, with $\kappa_a=\eta_{a,C}/\pi$ from the actual connected Euler identity. This occurs at infinitely many depths, including $s=2$. The estimate $v_a(A_s)\ge-1$ holds at all opposite places for the corresponding old conjugates. These statements leave the two markings distinct. In particular, for $\mu=0,\lambda\ge2$, a negative opposite valuation in (1) is compatible with $m_a=0$.

## The exact integral transform

On integral power series in $T$ over the unramified study ring, set
$$
 \Theta(T)=\sum_{\epsilon\in\mu_{q-1}}(1+T)^\epsilon,\qquad
 \sigma f(T)=f((1+T)^g-1),\quad \Delta=\sigma-1,\qquad
 \mathcal H(T)=(F(Y)/Y)(\Delta)\,\Theta(T).                           \tag{2}
$$
The series of operators converges in the $(q,T)$-adic topology. Indeed $\sigma(T)-T\in(q,T)^2$, and subtraction after substitution raises the $(q,T)$-adic filtration on series with zero constant. The operator $\Delta$ kills constants.

Fix compatible generators of the opposite connected line and primitive Fourier roots $\xi_k$ of orders $q^k$ in that marking. At $k\ge2$, define
$$
 H_k(\xi)=q^{1-k}\sum_{v\bmod q^k} L_k(v)\xi^v.
$$
At a primitive root the finite Fourier multiplier satisfies the exact identity
$$
 H_k(\xi^g)-H_k(\xi)=\sum_{\epsilon\in\mu_{q-1}}\xi^\epsilon
                       =\Theta(\xi-1).                               \tag{3}
$$
Indeed when replacing $v$ by $g^{-1}v$ the logarithmic index decreases by one with a wrap at the zero index. The constant decrease sums to zero over units at a primitive character of conductor $q^k,\ k\ge2$. The wrap has exactly the Teichmüller lifts as its support. At fixed $k$ the operator on the finite orbit is power-bounded and topologically nilpotent after subtracting the identity: its order is a power of $q$. Therefore the definition of the Mellin transform by integrating $g^{\ell(u)}$-translations, or integral approximation by locally constant functions, gives
$$
          \int_{\mathbf Z_q^\times}H_k(\xi^u)\,d\mu_{a,C}(u)
                   =\mathcal H(\xi-1).                                \tag{4}
$$
Here $H_k$ is invariant under the Teichmüller factor of $u$. Every value in (4) is algebraic, since it uses a finite sum of the actual algebraic cylinder masses. At a primitive $q$th root $\Theta(\xi_1-1)=-1$ and $\sigma$ fixes the argument, so $\mathcal H(\xi_1-1)=-m_a$ exactly. At the origin, $\mathcal H(0)=(q-1)m_a$.

To apply (4) to the one number $A_s$, the marked opposite-ray formula gives the cylinder at $j$ as $(\eta_{\pi,C}/a)^s C_a(Q_j)$ with $Q_j$ linearly indexed. In the $a$-completion $C_a(Q_j)=\int \xi_s^{r j x}\,d\mu_{a,C}(x)$, for the actual unit index $r$ of that generator under the second Igusa marking. This is the same torsion frame in both formulas. After summing over $j$, let
$$
               J_s=\frac{a^s A_s}{\eta_{\pi,C}^s q^{s-1}} .
$$
For a root of order $q^k,\ k\ge2$, the Fourier transform of $L_s$ divided by $q^{s-1}$ is $H_k$: summing the lifts of each unit class gives $q^{s-k}L_k$ plus a constant on units, which contributes zero. On the roots of exact order $q$ it is constant, as it is on the root of order one. Both of these shell contributions integrate to zero. Indeed the full mass is zero, and on $q^e\mathbf Z_q$ the connected Euler identity is the pushforward by $(a/\pi)^e$ with unit multiplier $\kappa_a^e$. Thus each complete shell and the innermost disc have zero mass. Using $k=s-e$ gives
$$
              J_s=\sum_{e=0}^{s-2}\kappa_a^e
                    \mathcal H(\xi_{s-e}^{\,r_e}-1),\qquad
              r_e=r\big(a/(q\pi)\big)^e\in\mathbf Z_q^\times .       \tag{5}
$$
As usual $a,\pi$ in $r_e$ are taken in the $a$-completion. This formula gives $J_s$ integral and $v_a(A_s)=v_a(J_s)-1$. In particular at depth two the same native approximation reads the opposite digit via $J_2\equiv-m_a$ in the residue field. At all depths it gives
$$
                J_s\equiv -m_a\sum_{e=0}^{s-2}\kappa_a^e
                                      \pmod{\mathfrak m_a}.            \tag{6}
$$
Here reduction is in the residue field of the ramified torsion extension, not modulo its ideal generated by $q$.

## Exact order in the formal parameter

For every $n\ge0$ one has the purely integral-series identity of orders
$$
            \operatorname{ord}_T\big(\Delta^n\Theta\bmod q\big)
                  =qn+((-n)\bmod(q-1))=(q-1)w(n),                    \tag{7}
$$
where the residue in parentheses is taken between $0$ and $q-2$. In particular these orders are strictly increasing, including order zero for $n=0$.

To prove it, the coefficient of $T^m$ is the $n$th forward difference at $z=0$ of
$$
             \sum_{\epsilon\in\mu_{q-1}}\binom{\epsilon g^z}{m}.
$$
For each $\epsilon$, write $c=\epsilon\bmod q\ne0$, and use base-$q$ digits $z_i,x_i$ of $z$ and $x=\epsilon g^z$. We have $x_0=c$ and
$$
                     x_{i+1}=c z_i+
                    f_{\epsilon,i}(z_0,\ldots,z_{i-1})\pmod q .
$$
Indeed $g^{q^i}\equiv1+q^{i+1}\bmod q^{i+2}$, including $i=0$. Thus a change in $z_i$ has the displayed linear effect on $x_{i+1}$. For $m=q h+b,\ 0\le b<q$, Lucas's formula gives $\binom{x}{m}$ modulo $q$ as $\binom cb\prod_i\binom{x_{i+1}}{h_i}$. In the basis $\binom{z}{j}$ its largest possible index is $h$; the coefficient at $h$ is $\binom cb c^{\sum h_i}$. To check the index bound, expand first in the highest digit $z_i$ in the basis $\binom{z_i}{a}$: degree is at most $h_i$ and the coefficient at $h_i$ is $c^{h_i}$ times the product on lower digits. Terms with a smaller highest digit always have smaller total index, since any function of the lower digits has an expansion using each digit degree at most $q-1$. Induction and Lucas identify these product basis functions with $\binom{z}{j}\bmod q$. This argument applies at every nonnegative integer $z$, which suffices for the finite difference.

Terms with $m<qn$ therefore have zero $n$th difference. At $m=qn+b$, summing the top coefficient over $c$ gives
$\sum_{c\in\mathbf F_q^\times}\binom cb c^{\sum n_i}$.
For $b<(-n)\bmod(q-1)$ all power sums vanish. At the first allowed $b$ only the leading term survives; the result is $-1/b!\ne0$. This proves (7).

After removing $q^\mu$ in (2), the first nonzero coefficient of $F/Y\bmod q$ has index $\lambda-1$. By (7) this one index supplies the first nonzero $T$-term of $q^{-\mu}\mathcal H\bmod q$. Set $d=(q-1)w(\lambda-1)$. For $k\ge1$, specialization at any primitive argument therefore has valuation at least
$$
              \mu+\min\{1,d/\varphi(q^k)\},
$$
with equality whenever $d<\varphi(q^k)$. Indeed the first unit coefficient of the integral series dominates all others in that case. If $\lambda\ge2$ and $d<\varphi(q^s)$, every earlier summand of (5) has strictly greater valuation than the last-depth term $e=0$. This proves (1), without a bound on $\lambda$. If $\lambda=1$, use (6) after removing $q^\mu$, as justified directly by (2) and (5). Its geometric sum is nonzero infinitely often since $\kappa_a$ is an unramified unit of finite residual order. The zero threshold in the first completion is still determined by the original tangent; the opposite denominator law describes the very same numbers.
