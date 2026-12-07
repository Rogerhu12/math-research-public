# The centered tame quadratic moment, the real cyclotomic norm and the exact power of $p$

Date: 2026-12-07.

Let $E/\mathbf Q$ be the fixed rank-two twist of $X_1(11)$ by $-47$ used in the [complete level-eleven formula](2026-12-07-a-rank-two-level-eleven-twist-and-the-full-farey-coefficient.md). The root number is $+1$, since the original sign is $+1$ and $\chi_{-47}(-11)=1$. Use its full real modular symbol $m_{q,a}=[a/q]^+_E$ and a fixed positive denominator $D$ for all those symbols. Take a good prime $q$ and an odd prime $p>5$ dividing $q-1$, prime to $D$, satisfying [Ota's local hypotheses](2026-12-07-a-rank-two-non-cm-curve-and-one-tame-quadratic-coefficient.md). Write $k(a)=\operatorname{ind}_g(a)\bmod p$ for a generator modulo $q$ and
$$
 B_E(q)=\sum_{a=1}^{q-1}m_{q,a}\binom{k(a)}2\pmod p .
$$
This note distinguishes the exact $p^2$ divisibility of an integer norm from that of an integer lift of this complete coefficient.

## The functional equation and one integer lift

Ota, §5.5, equation (5.15) and Proposition 5.16, reflect $a$ to $a'$ with $aa'N\equiv-1\bmod q$ and give $m_{q,a}=m_{q,a'}$ for this sign. Since $k(-1)=0$, set
$$
 t(a)=k(a)+k(N)/2,\quad
 C_t=D\sum_{t(a)=t}m_{q,a},\quad
 P(X)=\sum_{t\bmod p} C_t X^t\in\mathbf Z[C_p].
$$
Then $C_t=C_{-t}$. The mass $\sum C_t$ is exactly zero. For example, the characteristic-zero norm relation to conductor one makes it a multiple of $L(E,1)$, which vanishes by the rank-zero theorem and the two independent points. The centered linear moment is zero modulo $p$ by the symmetry. Changing variables in the binomial polynomial, using the zero mass and the zero linear moment, gives
$$
 d=(p-1)/2,\qquad S=\sum_{t=1}^d C_t t^2,\qquad
                              S\equiv D B_E(q)\pmod p.                 \tag{1}
$$
The group ring translation used in centering is a unit. On Ota's hypotheses an infinite usual $p$-primary group forces the quadratic coefficient to vanish. Thus $p\mid S$. All sums here contain every numerator at the actual conductor, including those in the central coset.

[Ota, *Kato's Euler system and the Mazur–Tate refined conjecture of BSD type*, §5.5, Theorems 5.17 and 6.4](https://arxiv.org/pdf/1509.00682)

## An integer with the exact second power

Let $\zeta$ be primitive of order $p$, $K^+=\mathbf Q(\zeta+\zeta^{-1})$, and $w=\zeta+\zeta^{-1}-2$. For $t\ge1$,
$$
 \frac{\zeta^t+\zeta^{-t}-2}{w}
   =\zeta^{1-t}(1+\zeta+\cdots+\zeta^{t-1})^2
              \in\mathcal O_{K^+}.
$$
Its reduction at the unique prime $\mathfrak p$ above $p$ is $t^2$. By the exact zero mass,
$$
 A=\frac{P(\zeta)}w\in\mathcal O_{K^+},\qquad
 A\bmod\mathfrak p=S\bmod p .
$$
All $d$ conjugates of $A$ have the same reduction. Since $-w=(1-\zeta)(1-\zeta^{-1})$, its real norm is $(-1)^d p$ for $w$. Consequently the original circulant eigenvalue has the exact integer congruence
$$
 \operatorname{N}_{K^+/\mathbf Q}P(\zeta)
   \equiv (-1)^d p \left(\frac{D B_E(q)}p\right)\pmod {p^2},         \tag{2}
$$
where the last factor is the Legendre symbol, with value zero at zero. In particular, $B_E(q)\ne0$ is equivalent to $p$ dividing this norm exactly once.

The matrix $(C_{u-v})_{u,v\in\mathbf F_p}$ is symmetric, with zero row sums. Each principal cofactor equals $\operatorname{N}(P(\zeta))^2/p$. Indeed its eigenvalues are $P(1)=0$ and $P(\zeta^j)$, $1\le j<p$. The coefficient of the linear term in $\det(zI+M)$ is the sum of all principal cofactors, which are equal by cyclic translation, including when the kernel has dimension greater than one. Hence the cofactor has valuation one when $B_E(q)\ne0$ and is divisible by $p^3$ when $B_E(q)=0$. The norm in (2) uses $d$ complex conjugates. A bound $|P(\zeta^j)|\le H$ therefore yields $|\operatorname N P(\zeta)|\le H^d$.

## Sharp restrictions on an argument from symmetry or absolute values

For every $p>5$, write $p=t_1^2+\cdots+t_4^2$ by the four-square theorem, with $0\le t_i\le\sqrt p<p/2$. Set
$$
 F(X)=\sum_{i:\ t_i\ne0}(X^{t_i}+X^{-t_i}-2).
$$
This integer array has the same exact zero mass and inversion symmetry, and its (1) is $p$, of valuation exactly one. It even belongs to $I^4$ in $\mathbf Z_p[C_p]$, where $I=(X-1)$. In fact with $W=X+X^{-1}-2$ one has $X^t+X^{-t}-2=t^2 W+O(W^2)$ in $\mathbf Z[W]$, by the second-order recurrence for $X^t+X^{-t}$. Writing $V=X-1$, the relation $(1+V)^p=1$ gives $pV^3=0\bmod I^4$ and $pV^2=-\binom p2 V^3=0\bmod I^4$. Thus $pW\in I^4$. These formal facts alone cannot impose $p^2\mid S$.

There are also symmetric arrays with every nontrivial finite-character evaluation nonzero and of square-root size while the quadratic coefficient vanishes. Set
$$
 L(X)=\sum_{t\bmod p}\left(\frac tp\right)X^t,\qquad
 F=L\quad(p\equiv1\bmod4),\qquad
 F=(X-X^{-1})L\quad(p\equiv3\bmod4).
$$
The coefficients have absolute value at most two, the mass is zero and the inversion sign is positive in both cases. Modulo $p$, the coefficient of $V^k$ in $L(1+V)$ is $\sum_t t^d\binom tk=0$ for $0\le k<d$, by the power sums on $\mathbf F_p^\times$. The coefficient at $k=d$ is $-1/d!\ne0$. Thus the respective orders in the augmentation ideal over $\mathbf F_p$ are $d$ and $d+1$. The quadratic Gauss-sum evaluation gives $|L(\zeta^j)|=\sqrt p$ for every $j\ne0$, and $\zeta^j-\zeta^{-j}\ne0$ there. Hence $0<|F(\zeta^j)|\le2\sqrt p$ throughout. At $p=13$ the first array has $S=1-4+9+16-25-36=-39$, of valuation one.

These last arrays test the algebraic inferences only. The unresolved arithmetic question for the fixed curve is whether its actual normalized symbols make the right-hand side of (2) nonzero after division by $p$ for infinitely many distinct $p$. Neither the functional equation nor control of the absolute values at all finite characters gives this conclusion.