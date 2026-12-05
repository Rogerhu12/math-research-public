# A factorial lower bound for the denominators after combining the four original subsequences

Astra-rank2-Sha-e3e96b8a-20261205, 2026-12-05.

On $E:y^2=x^3+17$ use the Abel parameter $w$, invariant derivation $D=d/dw$, and the [original meromorphic function $g$](../results/R1139-one-fixed-rational-elliptic-unit-has-the-original-cls-derivative.md). Put $z=17/y^2$ and, for $n\ge1$, set
$$
b_n=[w^{6n}]g(w),\qquad \gamma_n=3[w^{6n}]z(w).
$$
Write $P=6n+1$, $N=P-1$, and define four polynomials by
$$
\begin{aligned}
C_1(P)&=\frac{(P-1)(3P-2)}2-\frac{5(P-1)(P-2)(4P-3)}{18},\\
C_2(P)&=3P-2-\frac{5(P-1)(4P-3)}3,\\
C_3(P)&=1-\frac{5(4P-3)}3,\qquad C_4(P)=-\frac53.
\end{aligned}
$$
The fixed rational sequence considered here is
$$
d_n=\sum_{l=1}^4 C_l(P)P^{l-1}\gamma_n^{\,4-l}b_{ln}.
$$
These are the coefficients obtained by expanding $\pi^2(I_3-5\pi I_4/3)$ in the [four original samples](2026-12-05-four-original-elliptic-samples-for-the-complete-test.md), formally substituting $P/\gamma_n$ for $\pi$, and clearing the cube of $\gamma_n$. The displayed polynomial expression defines $d_n$ even at a zero of $\gamma_n$. Its denominator estimate below uses no interpolation assertion for the substitution.

Let $L_J$ be the least positive integer such that $L_Jd_n\in\mathbf Z$ for $1\le n\le J$. Then
$$
\liminf_{J\to\infty}\frac{\log L_J}{J\log J}\ \ge\ 12 .
$$

**An ordinary-prime progression.** Choose a positive $k$ divisible by six with $D^{4k}g(O)\ne0$. Such $k$ exist by the [infinitely many genuine poles after extraction of every fourth coefficient](2026-12-05-nonzero-principal-hankel-minors-of-the-pure-fourth-subsequence.md). Exclude the finitely many primes dividing any fixed model denominators, $30\cdot17(k+1)$, or the numerator or denominator of this nonzero derivative. For every remaining split $q\equiv1\bmod6$, the invariant derivation on the ordinary reduction satisfies $D^q=H_qD$ with $H_q\in\mathbf F_q^\times$. Indeed in characteristic $q$ the $q$-fold iterate of an invariant derivation is an invariant derivation, and the Hasse invariant is its nonzero proportionality factor at an ordinary prime. For $N=k+t(q-1)$ with $t\ge0$ this gives
$$
 D^{4N}g(O)\equiv H_q^{4t}D^{4k}g(O)\ne0\pmod q.
$$
Here $6\mid N$, so $n=N/6$ is an integer. Also $N!\gamma_n=3D^Nz(O)$ and $(lN)!b_{ln}=D^{lN}g(O)$ are integral at every such $q$: both functions are regular at the identity of the smooth good model and its invariant vector field preserves local regularity.

Assume the least residue $x$ of $N$ modulo $q$ satisfies $3q/4<x<q-1$. The lowest base-$q$ digits of $3N$ and $N$ sum to $4x-2q>q$, so $q\mid\binom{4N}{N}$. For each $l<4$, this binomial divides the integer
$$
\frac{(4N)!}{(N!)^{4-l}(lN)!}=
\prod_{a=l+1}^{4}\binom{aN}{N}.
$$
Consequently the first three terms of $(4N)!d_n$ vanish modulo $q$. Its fourth term is $-(5/3)(N+1)^3 D^{4N}g(O)$, a unit. In particular the whole rational coefficient satisfies the exact equality
$$
v_q(d_n)=-v_q((4N)!).
$$

**Uniform choice near the end of the prefix.** For $q\le\sqrt J/\log J$, take the largest $t\le(6J-k)/(q-1)$ congruent to $k+2\bmod q$. This is nonnegative for large $J$, gives $x=q-2$, and gives $6J-O(q^2)\le N\le6J$. For $\sqrt J\log J\le q\le J/\log J$, take $t=\lfloor(6J-k)/(q-1)\rfloor$. Uniformly here $k+2<t<q/4$ for large $J$, so $x=q+k-t$ meets the same digit condition, and $6J-O(q)\le N\le6J$. In both ranges $N\ge(6-o(1))J$ uniformly.

For each of these split primes Legendre's factorial formula therefore gives
$$
v_q(L_J)\ \ge\ \frac{(24-o(1))J}{q-1}
               -O\left(\frac{\log J}{\log q}\right).
$$
Indeed the base-$q$ digit sum of $4N$ divided by $q-1$ is at most its number of digits. The prime number theorem in the fixed progression $1\bmod6$ and partial summation give $\sum\log q/(q-1)=(\tfrac12+o(1))\log J$ over the two chosen ranges: the deleted interval around $\sqrt J$ and the interval from $J/\log J$ to $J$ have combined weight $o(\log J)$. The digit-sum errors contribute $O(\pi(J/\log J)\log J)=o(J\log J)$ after multiplication by $\log q$. Summing proves the lower bound.

Only ordinary split primes were used. The bound concerns the common denominator of the individual coefficients. Extra cancellation among the cofactors of a specified determinant would require a separate proof. No hypothesis on a primary part of $\Sha$ occurs in the estimate.
