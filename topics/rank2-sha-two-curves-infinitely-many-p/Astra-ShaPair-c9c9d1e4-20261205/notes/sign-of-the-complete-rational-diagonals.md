# Sign of every nonzero-index rational coefficient of the three-variable diagonal

**Proved intermediate analytic input.** The exact original arithmetic comparison and all definitions are in [R41](../results/R41-a-hasse-translation-square-for-the-complete-original-ordinary-test.md), commit 78f8cb54322b2fdd4932f4b03abb328f2584fdbc. This note does not claim prime-index nonvanishing modulo the prime.

Use the rational function $g_d=(f_d+f_d\circ[i])/(2\bar\lambda\sqrt d)$ and the three-variable sequence $a_{d,n}$ in the rational diagonal formula. For $d=137,219$ and every $n=4h+1\ge5$ one has
$$
 (-1)^{h+1}a_{d,n}\ \ge\
 4(64d^2)^{3h}c_{3n-2}(d)\frac{(3n-3)!}{n!^2(n-3)!}>0.                 \tag{1}
$$
This inequality concerns the complete rational coefficients in the ordinary real ordering. For the other indices $n\not\equiv1\bmod4$ the coefficient is zero by symmetry, and at $n=1$ linear deletion gives zero.

Let $\rho=e^{\pi i/4}$ and put $s(u)=z(\rho u)/\rho$. Then
$$
 s(u)=uA(u^4),\qquad A(T)=\sum_{j\ge0}\binom{2j}{j}\frac{T^j}{4j+1}.
$$
All coefficients are nonnegative, and $B(\rho u)=us'(u)/s(u)=1+4T(\log A)'(T)$ at $T=u^4$ has nonnegative coefficients too. Indeed $a_j=[T^j]A$ has increasing ratios for $j\ge1$ since $\binom{2j}{j}$ and $1/(4j+1)$ separately do: their ratios are $4-2/j$ and $(4j-3)/(4j+1)$ respectively. For $b_j=[T^j](1-1/A)$ use induction from $b_1=a_1$. If $n>1$ then $b_n=a_n-\sum_{j=1}^{n-1}b_j a_{n-j}\ge0$ since the sum is at most $(a_n/a_{n-1})\sum_{j=1}^{n-1}b_j a_{n-1-j}=a_n$. Consequently $\log A=\sum_{\ell\ge1}(1-1/A)^\ell/\ell$ has nonnegative coefficients. Also $(\rho u)C(\rho u)=\rho^3u s(u)^2s'(u)$ with nonnegative coefficients after division by $\rho^3$.

Write $P(w)$ for the point with invariant parameter $w$ at $O$. The complete critical-value identity [053b R6 (1)](../../Astra-ShaPair-053b0974-20261205/results/R6-first-division-moment-formula.md) and $\bar\lambda^4=-64$ give
$$
 g_d(P(\rho w))=-4\sum_{j\ge1}(64d^2)^j c_{4j+1}(d)\, w^{4j}.
$$
The constant is zero by the exact central identity. Each $c_{4j+1}(d)$ is positive: at an unramified conjugate pair of ideals the two factors of $L(\bar\psi_d^{\,4j+1},4j+1)$ give a positive modulus square in the denominator. At a conjugation-fixed prime ideal the Hecke value is real and has absolute value $N\mathfrak q^{(4j+1)/2}$, strictly below $N\mathfrak q^{4j+1}$. Ramified factors are omitted in the primitive Hecke series; its Euler product converges absolutely in these weights, and the real period is positive.

Scale all three algebraic parameters by $\rho$. The invariant parameter of their sum becomes $\rho(s(X)+s(Y)+s(V))$. Before $\mathcal R_X,\mathcal R_Y$ the last display thus has nonpositive coefficients, a property preserved by deleting the linear slice in either variable. Multiplication by the three nonnegative factors above shows that $\rho^{3n-3}a_{d,n}\le0$. To see strictness take the coefficient in original weight $3n-2=4(3h)+1$, the three linear terms of $s$ in the expansion of $(s(X)+s(Y)+s(V))^{3n-3}$, the two constant terms of $B$, and the term $V^3$ of $V s(V)^2s'(V)$. The multinomial coefficient for exponents $(n,n,n-3)$ survives both linear deletions when $n\ge5$. All remaining contributions have the same sign. Finally $\rho^{3n-3}=(-1)^h$, proving (1).

In particular the first digits for both curves would have to vanish modulo $p$ through divisibility of nonzero rational coefficients of known sign if the asserted infinitude failed. The real bound in (1) does not exclude this possibility.
