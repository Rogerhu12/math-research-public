# R3216 — Every integral lift of the fixed-curve Stickelberger division has large Fourier mass on each genuinely occupied conductor shell

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-every-integral-lift-of-the-fixed-curve-stickelberger-division-has-large-fourier-mass-on-each-genuinely-occupied-conductor-shell.md)。以下保留全部证明正文。

# Every integral lift of the fixed-curve Stickelberger division has large Fourier mass on each genuinely occupied conductor shell

Use the actual $A=E_{225}$ points given by the fixed old map on the indefinite quaternionic curve for $(-3,10)$ in the [direct ordinary point theorem](../notes/2026-12-13-direct-points-on-the-fixed-coefficient-225-curve-generate-the-specified-global-heegner-orbit-at-every-wild-depth.md). Let $X_b$ denote the old-projected point before the tame projection, clearing its fixed old denominators. Work over the fixed old splitting field and use the full ratio labels $G=(\mathbf Z/N)^\times$, $N=p^b$, on its translates. If the old torsion labels are retained in a larger field, take the quotient action after the old trace. Let $K=\mathbf Q(\sqrt{-3})$, with the specified CM action on points. Write
$$
       \Theta_N=\sum_{\substack{1\le a\le N\\(a,p)=1}}
                            (a/N)[a^{-1}],\qquad
       D=\Theta_N+U,\quad U\in\mathcal O_K[G].
$$
The height problem is whether a global division furnished by the original Selmer specialization can force a small nontorsion point. Altering a lift by $U$ is allowed here, with arbitrary integral CM coefficients.

Fix the archimedean coefficient embedding corresponding to the point CM type. The specified faithful tame character and its conjugates **over $K$** constitute one half of all faithful tame characters, since $K\subset\mathbf Q(\mu_{p-1})$. Let $S_j$ consist of precisely this half paired with every wild character of exact conductor $p^j$, including the trivial wild character for $j=1$. Choose the embedding and labels through the original marked $\pi$. Then every $\chi\in S_j$ gives a nonzero component $e_\chi X_b$ for $1\le j\le b$. With $\omega_0$ the number of distinct prime factors of $p-1$, there are absolute positive constants such that
$$
    \sum_{\chi\in S_j}|D(\chi)|^2
                  \ \ge\ c\,\frac{\varphi(p^j)^2}{4^{\omega_0}}
                  \qquad(1\le j\le b).                                \tag{1}
$$
In particular the entire part of the tame spectrum complementary to the specified Galois orbit, and every imprimitive wild character at the top, can all be removed before the lower bound at $j=b$ is taken. For the canonical choice $U=0$ at least
$$
          \frac{cN}{4^{\omega_0}(1+\log N)^2}                          \tag{2}
$$
characters in $S_b$ have $|\Theta_N(\chi)|\ge c\sqrt N/2^{\omega_0}$. Thus changing the integral lift or using the actual vanishing of different toric characters cannot alone give a small operator on the surviving Fourier components.

The occupation of $S_j$ at its own conductor follows from the direct point theorem: the true stabilized marked orbit is free of full rank, and its parent has zero component at an exact-order character. Taking coefficient conjugates fixing $K$ gives the asserted half of the faithful tame characters. All wild conjugates are independently available since their order is a power of $p$. At a higher depth apply the point Hecke trace. The unnormalized Fourier sum at depth $j+l$ is the sum at $j$ multiplied by $c_l$, where $c_0=1$, $c_1=a_p(A)$ and $c_{l+1}=a_p(A)c_l-pc_{l-1}$: the missing parent at the initial primitive projection vanishes, and each successive inflation has $p$ identical lifts. These are $p$-units since $A$ is ordinary. This proves occupation throughout.

## An integral filter with small complex norm

For every prime $q\mid p-1$ choose a tame element $u_q$ of order $q$. The product $\prod_{q\mid p-1}(1-[u_q])$ vanishes on exactly the nonfaithful tame characters. Let $\eta\in\mu_3\subset\mathcal O_K$ be the value at $u_3$ of the half **opposite** to the specified half. Multiply the product by $[u_3]-\eta$. The resulting $H$ has support exactly on the required tame orbit and has absolute eigenvalues at most $2^{1+\omega_0}$. Under the map $\mathcal O_K[G]\to\mathcal O_K/\pi^b$ which takes $[v]$ to $v$, its value is a unit. Indeed each $u_q-1$ is a unit modulo $p$, and the opposite cube-root choice differs at the marked prime. The inverse operator convention gives the same statements after inverting all labels.

Let $B_j$ be the kernel of $G\to(\mathbf Z/p^j)^\times$, with ordinary norm $N_j=\sum_{v\in B_j}[v]$. For $j>1$ put
$$
     H_j=H N_j(1-[1+p^{j-1}]),\qquad H_1=H N_1 .
$$
Its support is exactly $S_j$ and $\max |H_j(\chi)|\le 2^{2+\omega_0}p^{b-j}$. For an integral group-ring element $P=\sum d_v[v]$, the coefficient of $P\Theta_N$ at $[a^{-1}]$ is congruent to $a\,C(P)/N$ modulo $\mathcal O_K$, where $C(P)=\sum_v d_v\widetilde v$ and $\widetilde v$ is any integer representative of $v$. This follows by shifting the summation index, and $C$ is multiplicative modulo $N\mathcal O_K$. For $N_j$, choose the representatives $1+p^j t$, $0\le t<p^{b-j}$, to obtain $C(N_j)\equiv p^{b-j}\pmod {p^b}$ since $p$ is odd. Thus $C(H_j)$ modulo $N$ is $p^{b-1}$ times an element $c_j\in\mathcal O_K$ nonzero modulo $\pi$. Here one uses the exact factor $-p^{j-1}$ for $j>1$. The case $j=1$ uses the norm alone.

Consequently the coefficients at $[a^{-1}]$ of $H_jD$ are congruent to $ac_j/p$ modulo $\mathcal O_K$. In the fixed integral basis $1,\zeta_3$ at least one coordinate of $c_j$ is a unit modulo $p$. As $a$ ranges over $G$, this coordinate takes every nonzero numerator modulo $p$ equally often. The mean square distance of these fractions to the nearest integer is $(p+1)/(12p)$. Each real basis coordinate has norm bounded by an absolute constant times the complex modulus. It follows that the sum of squared complex absolute values of the coefficients of $H_jD$ is at least $c|G|$. Parseval with unnormalized Fourier transforms gives $\sum_\chi|H_j(\chi)D(\chi)|^2\ge c |G|^2$. Divide by the upper bound for the filter squared and use $|G|/p^{b-j}=\varphi(p^j)$ to get (1).

For (2), a primitive character $\chi$ of conductor $N$ has all its additive Fourier sums bounded by $\sqrt N$, by the classical primitive Gauss sum formula. The sawtooth $a\mapsto a/N$ on $0,\ldots,N-1$ has normalized additive Fourier coefficients of modulus $1/(N|1-e^{2\pi it/N}|)$ for $t\ne0$. Their sum is $O(1+\log N)$, and the constant coefficient pairs trivially with the nontrivial primitive character. Therefore $|\Theta_N(\chi)|\ll\sqrt N(1+\log N)$. Split the sum in (1) at $c_1\sqrt N/2^{\omega_0}$ with $c_1$ sufficiently small. Since $|G|\ge 4N/5$ for these primes, the small terms contribute at most half the lower bound. The large terms and the uniform upper bound give (2).

## The actual heights needed by a small-point argument

Use the positive Hermitian form on the holomorphic CM realization of $A(\overline K)$ modulo torsion, normalized to agree with the canonical height on actual points. The finite group acts unitarily. Put $h_\chi=\|e_\chi X_b\|^2$. The orthogonal decomposition of $D X_b$ gives exactly $\widehat h(D X_b)=\sum_\chi |D(\chi)|^2 h_\chi$, with the usual quadratic extension of height to rational combinations. Thus for any $D$ above and every $j\le b$, there is a **nonzero** actual character component with
$$
           0<h_\chi\ \le\
              C\,\frac{4^{\omega_0}}{\varphi(p^j)^2}
                       \widehat h(D X_b).                               \tag{3}
$$
At the top this is a scale $N^{-2+o(1)}$ times the height as $N$ grows. It is a necessary condition for producing a uniformly small point by integral correction of this division. The identity does not provide an upper bound for $\widehat h(D X_b)$ in the bad case, or a lower bound on every $h_\chi$ stronger than (3). The remaining height issue concerns the actual distribution of these nonzero Heegner components, beyond the support of the angular spectrum.
