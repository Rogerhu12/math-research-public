# Exact contact at every true pole for individual colors and the recovery of a common parameter

Let $J=A/N$ in lowest terms be nonintegral, $N>1$, with a sufficiently large actual nonsplit-normalizer prime $p$. Use the products $V_i$, field $F$, orders $v_i$, primes $\mathfrak q$, ideals $\mathfrak A_h$ and labels $a_q$ of [the simultaneous depth theorem](R2119-a-logarithmic-range-of-simultaneous-ray-congruences-for-one-nonintegral-invariant.md). Write
$$
      G_i=\prod_{[y^2]=i}(1-\zeta_p^y)^{12},\qquad
      l_i=\min\{j\ge1:\ i=[z^2-\lambda_0 j^2]\text{ for some }z\},\qquad
      D_i=-24\sum_{[z^2-\lambda_0 l_i^2]=i}\zeta_p^z .
$$
Here $\lambda_0$ is the fixed reference nonsquare and $i\in\mathcal C=\mathbf F_p^\times/\{\pm1\}$. Let $\mathfrak p$ be the prime of $F$ over $p$ and $g_i=v_{\mathfrak p}(G_i)$.

**Theorem.** All $l_i$ lie between $1$ and $(p-1)/2$, and $D_i/24$ is an ordinary unit of $F$. For every integer $t$ define
$$
           X_i(a,t)=(J-t)^{v_i}(V_i/\sigma_aG_i)^p .
$$
At every true pole $q$, with $m_q=v_q(N)/p$, we have the exact equality
$$
                v_{\mathfrak q}\big(X_i(a_q,t)-1\big)=l_i m_q         \tag{1}
$$
for **every** $i,t$, with no omitted primes. In fact set
$$
               Y_i(t)=\frac{X_i(a_q,t)-1}{p\,\sigma_{a_q}D_i}
$$
in this local calculation. For any index $i_0$ with $l_{i_0}=1$ and any integers $t,t_0$,
$$
          \frac{Y_i(t)}{Y_{i_0}(t_0)^{l_i}}\equiv1,\qquad
                    (J-t)^{l_i}Y_i(t)^p\equiv1
                         \pmod{\mathfrak q^{m_q}} .                  \tag{2}
$$
These expressions are local units. Thus even the unit parts at these different depths recover powers of a common first-order parameter.

Globally,
$$
 (X_i(a,t))=(A-tN)^{v_i}\mathfrak p^{p(12-g_i)}
                    \prod_{h\ne1}\mathfrak A_h^{p(v_{hi}-v_i)} .     \tag{3}
$$
The integer factor denotes its principal fractional ideal. In particular, whenever $l_i<l_j$, the quotient of (3) for $i$ by (3) for $j$ is trivial in the finite ray class group modulo
$$
                 \left(\prod_{a_q=a}\mathfrak q^{m_q}\right)^{l_i},
$$
with a generator whose difference from one has **exactly** that depth at every prime of the modulus. For $p\equiv1\bmod4$ and $i,j$ both nonsquare, this works with the single full modulus $\mathfrak A^{l_i}$ without the factor over $p$ displayed separately in (3). The levels in the simultaneous depth theorem supply many such pairs with consecutive depths. In this last assertion $A-tN$ itself can of course be divisible by $p$.

## 1. A unit in the first occupied row

Each of the two norm fibers for a sign color has $p+1$ elements. At most four elements of their union have $x=0$, so there is an occupied nonzero row, and one of an opposite pair has representative at most $(p-1)/2$.

For the first row $j=l_i$, the possible $z$ are obtained from two distinct equations $z^2=\lambda_0 j^2\pm b$, with $b$ a representative of $i$. If just zero occurs the sum in $D_i/(-24)$ is one. If a single nonzero opposite pair occurs, the sum is $\zeta_p^{-z}(1+\zeta_p^{2z})$. If zero and one pair occur, it is
$$
                \zeta_p^{-z}(1-\zeta_p^{3z})/(1-\zeta_p^z).
$$
For two different nonzero pairs $\pm z,\pm y$ the sum is
$$
                   (\zeta_p^z+\zeta_p^y)(1+\zeta_p^{-z-y}).
$$
Every expression is a unit: $1+\zeta_p^u$ has norm one for $p\nmid u$, and the numerator and denominator in the quotient generate the same ideal. The sums are real, so they are units already in $F$. All poles satisfy $q\equiv\pm1\bmod p$ by the Tate argument, hence $q\nmid24p$ here.

## 2. Removing the order without a linear relation

In the common normalized diagonal frame at $q$, the product formula with $T$ the chosen $p$-th root of the Tate parameter gives
$$
         V_i=\sigma_{a_q}G_i\,T^{v_i}
                     \left(1+\sigma_{a_q}D_i\,T^{l_i}
                                    +O(T^{l_i+1})\right).
$$
This is the individual-color expansion underlying §2 of the simultaneous depth theorem. For the larger range of $l_i$ used here, all exponents below $p$ still come from the corresponding positive rows and their opposites. At the first occupied exponent only the linear terms of these factors enter. All series after removing the leading monomial and constant have integral coefficients.

Since $J=T^{-p}+744+O(T^p)$ with integral coefficients, $(J-t)T^p=1+O(T^p)$ for every integer $t$. Therefore
$$
            X_i(a_q,t)=1+p\sigma_{a_q}D_i\,T^{l_i}+O(T^{l_i+1}).
$$
All coefficients in the error are integral even for negative $v_i$. The displayed coefficient is a unit by §1. Since $v_q(T)=m_q$ this proves (1). Division by the leading coefficient gives $Y_i(t)=T^{l_i}(1+O(T))$ with integral error, proving both parts of (2). Calculating in an extension containing the Tate coordinates is harmless since the expressions on the left of (2) belong to the base completion.

## 3. Global ideal and recovery of the orientation

One has $\prod_i V_i=p^{12}$. In a diagonal product expansion the orders sum to zero and the leading factors together are $\prod_{y\ne0}(1-\zeta_p^y)^{12}=p^{12}$. In the remaining product each positive exponent $n$ in the $T$-variable with $p\nmid n$ contributes $\prod_{y}(1-\zeta_p^yT^n)^{24}=(1-T^{pn})^{24}$. If $p\mid n$ the same expression is divided by $(1-T^n)^{24}$ since the origin was omitted. The infinite product therefore cancels. This proves the identity on the modular curve and at the given invariant. The $V_i$ are conjugate and $\mathfrak p$ is totally ramified of index $s$, so each $V_i$ has valuation twelve there. From the order calculation in [the simultaneous oriented ideal theorem](R2119-a-common-order-bound-for-groups-of-oriented-pole-classes-in-real-cyclotomic-ray-fields.md),
$$
             (V_i)=\mathfrak p^{12}\prod_h\mathfrak A_h^{v_{hi}},
                  \qquad (N)=\prod_h\mathfrak A_h^p .
$$
This proves (3), since $(G_i)=\mathfrak p^{g_i}$. The ray assertions follow by division in (1) with unequal depths. When $p\equiv1\bmod4$ and both colors are nonsquares, both leading products are one independently of $a$.

In fact the oriented prime product can be recovered without any local label by a single ideal formula. For a fractional element $z\ne0$ write $\operatorname{num}(z)$ for the integral numerator ideal, and put $\operatorname{num}(0)=(0)$. Then
$$
        \boxed{\displaystyle
         \mathfrak A=(N^{1/p})+
             \bigcap_{a\in\mathcal C}\left(
                 \sum_{i\in\mathcal C}\operatorname{num}(X_i(a,t)-1)
                                      \right).}                       \tag{4}
$$
Indeed at the chosen prime over each $q$ use $a=a_q$ and (1), then truncate by the exponent of $(N^{1/p})$. At $\sigma_h^{-1}\mathfrak q$ with $h\ne1$, some $v_{hi}\ne v_i$ by the nonvanishing of every nonconstant Fourier coefficient of the order list in the cited theorem. Thus the corresponding $X_i(a,t)$ has nonzero valuation there for every $a$ by (3), and the numerator of its difference from one has valuation zero. This removes all the other primes over the poles. Away from the poles the first summand in (4) is already the unit ideal. This proves the formula.
