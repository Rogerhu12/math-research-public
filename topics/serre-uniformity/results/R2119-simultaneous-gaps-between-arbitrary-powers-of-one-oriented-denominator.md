# Simultaneous gaps between arbitrary powers of one oriented denominator

Use the first labels of [the oriented denominator theorem](R2119-one-invariant-per-oriented-denominator-at-every-sufficiently-large-coefficient-prime.md). Fix a sufficiently large nonsplit-normalizer prime $p$ and an integer $B>1$. Allow actual non-CM invariants $J_i$ with
$$
            \operatorname{den}J_i=B^{p d_i},\qquad
                 1\le d_1<\cdots<d_k,\quad k\ge2 .
$$
Suppose they have the same first-label tuple, with no restriction on the second labels. Put
$$
 \begin{aligned}
      H_i&=\log^+|J_i|+(\log p)^2,\qquad s=(p-1)/2,\\
      M_k&=\begin{cases}
        1 & (p\equiv1\bmod4),\\
        \min(\omega(B),s^k)&(p\equiv3\bmod4).
                  \end{cases}
 \end{aligned}
$$

**Theorem.** For every nonzero integral relation $\sum c_i d_i=0$, delete its zero terms and reindex in increasing order (also in $M_k$). Then with an absolute effective constant,
$$
  \boxed{\displaystyle
  \log B\ \ll\
      \frac{p^{3/2} M_k}{d_1}\sum_i |c_i| H_i
              +\frac{p\log p+\log |c_1|}{\min(d_1,d_2-d_1)} .}       \tag{1}
$$
In particular the pair estimate takes $c_1=d_2/\gcd(d_1,d_2)$, $c_2=-d_1/\gcd(d_1,d_2)$. For three or more exponents short simultaneous relations are stronger when the exponents are pairwise coprime and comparable.

For example, let $D\ge1$, and use only the interval $[D,2D]$ and points with $H_i\le H_*$. There are at most $k-1$ distinct exponents in each tuple whenever
$$
      \log B>C\left(
          p^{3/2}M_k k(4k)^{1/(k-1)} H_* D^{-(k-2)/(k-1)}
          +p\log p+\frac{\log(4kD)}{k-1}\right).                    \tag{2}
$$
If the expression on the right with the first summand alone (including $C$) is less than $\log B$, all the exponents lie in at most $k-1$ intervals of length at most
$$
                   C'\frac{p\log p+(\log(4kD))/(k-1)}{\log B}.      \tag{3}
$$
One may take absolute effective $C,C'$. For $k=3$ the first term in (2) costs $O(p^{3/2} M_3 H_*/\sqrt D)$. These are estimates for varying denominator exponents at arbitrary $p$, including when $p-1$ has no factor three. Counting **invariants** as well under (2) is possible if the single-exponent threshold of [the four-translate bound](R2119-four-translated-order-relations-and-simultaneous-elimination-of-both-finite-labels.md) also holds throughout: in that case at most $(k-1)s^{\omega(B)-1}$ invariants occur.

## 1. An ordinary unit from the relation

Write $\mathcal C=\mathbf F_p^\times/\{\pm1\}$, $F=\mathbf Q(\zeta_p)^+$ and $V_{i,j}$ for the normalized products for curve $i$ and sign color $j\in\mathcal C$. Keep the reference orders $v_j$, leading products $G(w)$, derivatives $D(w)$ and translations $h w$ of the oriented denominator theorem. In the proof only, $D(w)$ denotes the derivative, independently of the numerical interval parameter $D$. For any weight of sum zero with $\|w\|_1\le12$ put
$$
                  Z(w)=\prod_{i,j} V_{i,j}^{c_i w_j}.
$$
This is a unit of $F$. At every pole $q$ choose the common embedding with first label one. With $m_q=v_q(B)$, each valuation in that embedding is $d_i m_q v_j$ before taking powers. Thus all valuations above each pole vanish for $Z(w)$ by the integral relation and translation. At $p$ the sum of the weights suffices. The individual archimedean estimates give
$$
              |\log|\sigma_t Z(w)||\ll\sqrt p\sum_i |c_i|H_i
                         \quad(t\in\mathcal C).                       \tag{4}
$$

At each pole use second labels $a_i\in\mathcal C$ and local parameters $T_i$ as in (3) of the oriented theorem, with $v_q(T_i)=d_i m_q$. For $v\cdot w=0$ the expansion reads
$$
 Z(w)=R(w)\prod_i\big(1+\sigma_{a_i}D(w)T_i+O(T_i^2)\big)^{c_i},
 \qquad R(w)=\prod_i(\sigma_{a_i}G(w))^{c_i}.                         \tag{5}
$$
The series and all indicated integral powers have integral coefficients at $q$. The element $R(w)$ is a unit away from $p$. We will use only cases where $G(w)$ is also a unit at $p$ or is one. Its conjugate absolute logs are $O(\log p)$.

## 2. Separating the constant from the first nonzero term

Choose $w$ with $D(w)\ne0$ as follows. Let $I$ be the set of colors $[z^2-\lambda_0]$ of the first row. It has size $3p/8+O(1)$ by §4 of the oriented theorem. In the case $p\equiv1\bmod4$, the intersection of $I$ with the nonsquares of $\mathcal C$ still has size at least $p/8-O(1)$. In this intersection choose two different six-element subsets with equal $v$-sum and subtract them. Then $G(w)=1$ at every embedding, and we put all poles in a single group.

When $p\equiv3\bmod4$, choose $u$ generating $\mathcal C$ and take a collision of two six-element subsets in $I$ for both the $v$-sum and the sum after translation by $u^2$. There are $O(p^3)$ pairs of sums by the integral order estimates, so this is possible for large $p$. Use both weights $w$ and $u^2w$. Their leading products are units since every color now has exactly two preimages under the signed square map and the weights have sum zero. Group the poles by the full tuple $(a_1,\ldots,a_k)$, giving at most $M_k$ groups. In both constructions $D(w)\ne0$ because the first-row coefficients are not constant, using the prime cyclotomic polynomial.

Call a group exact if $Z(w)=R(w)$ as algebraic numbers, and in the second case also $Z(u^2w)=R(u^2w)$. In that case the two equalities imply $Z(w)=R(w)=1$: indeed $\sigma_{u^2}R(w)=\sigma_u R(w)$ by the two translation laws, and the leading unit is positive. In the first case $R(w)=1$ already. For each inexact group apply (4) to the nonzero difference between the comparison unit and its leading unit for one of the weights where equality fails. Its valuation at the chosen embedding is at least $d_1m_q$ throughout the group. By the absolute norm,
$$
            d_1\sum_{q\ {\rm in\ inexact\ groups}}m_q\log q
                         \ll M_k p^{3/2}\sum_i |c_i|H_i .           \tag{6}
$$

For exact groups, at every one of their poles the unique term of nominal degree $d_1$ in (5) gives
$$
    v_q\big(c_1\sigma_{a_1}D(w)\big)
                        \ \ge\ \min(d_1,d_2-d_1)m_q .
$$
In fact all other terms are at depth at least $\min(2d_1,d_2)m_q$. The contribution of $c_1$ can be summed over rational primes directly. All the derivatives are conjugates of one nonzero algebraic integer of logarithmic absolute norm $O(p\log p)$. Thus
$$
   \min(d_1,d_2-d_1)\sum_{q\ {\rm in\ exact\ groups}}m_q\log q
                           \ll p\log p+\log|c_1| .
$$
Adding to (6) after division proves (1).

## 3. Short relations in one interval

Take $k$ distinct exponents in $[D,2D]$, and put $R=\lceil(4kD)^{1/(k-1)}\rceil$. The $(R+1)^k$ vectors with entries in $[0,R]\cap\mathbf Z$ give at most $1+2kDR$ possible integer dot products with the exponents. Subtracting a collision gives a nontrivial relation. Its support contains at least two indices. In (1) the first summand including the implicit constant now costs at most an absolute multiple of
$$
              p^{3/2}M_k k(4k)^{1/(k-1)}
                        H_* D^{-(k-2)/(k-1)} ,
$$
since the number of groups can only decrease on passing to a subset of indices. Also $\log |c_1|\le\log2+(\log(4kD))/(k-1)$ for the first retained index. The second denominator in (1) is at least the least spacing of the original $k$ exponents, as the entire interval has length $D$. This gives (2). If only the first term is small, every subset of $k$ exponents must contain two within the length (3). Starting at the smallest, cover it and all exponents up to that length to its right, then repeat at the next uncovered exponent. There are at most $k-1$ steps by the spacing conclusion. This gives (3).
