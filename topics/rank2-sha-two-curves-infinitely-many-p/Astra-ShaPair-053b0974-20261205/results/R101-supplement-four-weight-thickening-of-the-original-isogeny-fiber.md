# The four ordinary weight evaluations forced by the thickened isogeny fiber

Fix a sufficiently large good ordinary split prime $p>5$ in the [signed Jacobi measure construction](R43-supplement-the-original-integral-sigma-measures-and-signed-moments.md). Use $W=W(\overline{\mathbb F}_p)$, $\kappa=1+p$, and the formal multiplicative parameter $X$. For the fixed source of the preceding result use $H(z)=U((1+100i)z)-U((1-100i)z)$. For a bounded measure $\mu_F$ write
$$
 M_F(T)=\int_{\mathbb Z_p^\times}(1+T)^{\ell(x)}d\mu_F(x),
 \qquad \ell(x)=\log\langle x\rangle/\log\kappa .
$$
In particular $M_H'(0)\ne0$. The original principal transforms are $M_d=M_{P_d}$, $d=137,219$, and $M_d(0)=0$.

Let $k\ge1$, $Q=p^k$, $N=p^{k-1}$ and $X_k=(1+X)^Q-1$. We consider the fourth infinitesimal neighborhood defined by $X_k^4=0$ in the original ordinary disk. The connected Gaussian isogeny $\pi^k$ has the same ideal as $X_k$, since $\pi^k/Q=\bar\pi^{-k}\in\mathbb Z_p^\times$. Let $[u]$ act by $1+X\mapsto(1+X)^u$. Suppose there is an identity on this thickening
$$
 H \equiv \sum_a c_a[\alpha_a]P_{d(a)}\pmod {X_k^4},
 \qquad \alpha_a\in\mathbb Z_p^\times,\quad d(a)\in\{137,219\},\quad p^e c_a\in W.
 \tag{1}
$$
Here the congruence is in $W[[X]][1/p]$, with the series of each section in the true ordinary Amice frame. The sum is finite. Every full supported-coefficient identity of the preceding result yields (1) with $c_a=A_{a,k}(0)$. Indeed invariance under $[i]$ forces the first three positive Taylor coefficients of each $A_{a,k}$ and $B_k$ to vanish, including in the multiplicative parameter by the invertible logarithm at zero in characteristic zero. Consequently after the connected isogeny they agree with their constants modulo $X_k^4$; division by $X_k^4$ stays in the bounded series ring since the quotient series in the target variable was bounded. The left coefficient has $B_k(0)=1$.

**Proposition.** If $M_{137}'(0)=M_{219}'(0)=0$, then every (1) satisfies
$$
 e\ \ge\ 4k-1-v_p\!\left(M_H'(0)\right).
 \tag{2}
$$
Thus the full lower threshold at the principal augmentation is already present at finite order in the actual base. In particular testing only the reduced characteristic-zero fiber loses information.

**Cell tests.** Put $\Theta=(1+X)\,d/dX$. For $m=0,1,2,3$ and every $Q$-th root $\xi$, (1) implies that $\Theta^m$ of the difference vanishes at $\xi-1$. These evaluations are the integrals of $x^m\xi^x$ against the measure difference. Finite additive Fourier inversion gives the identity for $x^m$ on every individual residue class modulo $Q$, in particular on every unit cell. Equivalently, write any bounded Amice series uniquely as $\sum_{a=0}^{Q-1}(1+X)^a F_a(X_k)$. Vanishing of all these four cell moments is exactly $F_a^{(j)}(0)=0$ for $0\le j<4$; indeed the local coordinate on that cell is $(x-a)/Q$ and its first four binomial polynomials are an invertible triangular change from $1,x,x^2,x^3$ over the fraction field. This explains the algebraic size of the tested neighborhood while retaining all original unit cells.

For each $N$-th root $\zeta$, let $\psi_\zeta(x)=\zeta^{\ell(x)}$, well defined on units modulo $Q$. For each $m$ multiply the corresponding cell equations by the genuine finite character $\chi_{m,\zeta}(x)=\omega(x)^{-m}\psi_\zeta(x)$, where $\omega$ is the Teichmüller character. Since
$$
 \chi_{m,\zeta}(x)x^m=(\kappa^m\zeta)^{\ell(x)}
$$
on units, they give the *same* analytic series
$$
 G(T)=M_H(T)-\sum_{d=137,219} C_d(T)M_d(T),\qquad
 C_d(T)=\sum_{a:d(a)=d}c_a(1+T)^{\ell(\alpha_a)}
$$
evaluated to zero at $T=\kappa^m\zeta-1$ for all four $m$. In particular $p^e C_d$, $p^e G$ are bounded integral series. We have used the full $\mathbb Z_p$ exponents of the actual unit substitutions, including their effect on the algebraic weight $m$.

All these points are distinct. The polynomial
$$
 F_k(T)=\prod_{m=0}^{3}\big((1+T)^N-\kappa^{mN}\big)
$$
is monic distinguished over $W$: its reduction is $T^{4N}$. Monic Weierstrass division of $p^eG$ by $F_k$ has integral quotient. Its remainder vanishes at $4N$ distinct roots and is zero. At the origin the derivative of $G$ equals $M_H'(0)$ under the hypotheses. The derivative of $F_k$ there is $N\prod_{m=1}^3(1-\kappa^{mN})$, of valuation $k-1+3k=4k-1$, by the elementary lifting-the-exponent identity for odd $p>3$. Differentiation proves (2). If only $X_k=0$ had been tested, the corresponding polynomial would have been $(1+T)^N-1$ and its derivative valuation would have been $k-1$.

The same proof at thickness $b$, $1\le b<p$, gives the principal lower bound $bk-1-v_p(M_H'(0))$ for a congruence with constant dilation coefficients modulo $X_k^b$. The original supported-coefficient geometric identities imply the congruence at $b=4$ by their actual Gaussian symmetry. This calculation yields no strict upper estimate for their coefficients and no nonvanishing supply for the original derivative.
