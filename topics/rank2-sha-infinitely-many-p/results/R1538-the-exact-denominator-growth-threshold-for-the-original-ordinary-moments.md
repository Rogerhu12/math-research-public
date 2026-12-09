# R1538 — 原普通矩内容的准确公分母增长阈值

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-09-the-exact-common-denominator-exponent-of-the-original-ordinary-moments-after-removing-the-horizontal-factors.md)。以下保留全部证明正文。

# The exact common-denominator exponent of the original ordinary moments after removing the horizontal factors

Let $E:y^2=x^3+225$, $K=\mathbf Q(\delta)$, $\delta^2=-3$, and use the original 648-element orbit $\mathcal A$ of the conductor-90 point. Put
$$
 G(P)=\sum_{A\in\mathcal A}\left(Z_A-
      \frac{x(A)^2 y(A)}{x(P)^3-x(A)^3}\right),\qquad
 G(\exp_E z)=\sum_{n\ge1}a_n z^n
$$
in the additive parameter for $dx/(2y)$. The marked completed torsion zeta values satisfy $\sum_A Z_A=0$. Only $6\mid n$ occur. For these indices $a_n/\delta$ is a nonzero rational number, with
$$
              a_n=(90/\Omega)^{n+1}L(\bar\psi^{\,n+1},n+1).
$$
Use a fixed positive model denominator $D$ such that
$$
                  A_n=D^{n+1}\,\frac{n!a_n}{\delta}\in\mathbf Z.     \tag{1}
$$
The fixed-model argument for this choice acts with the invariant derivation on the affine Weierstrass neighborhood of $O$ on which $G$ is regular; see [the denominator proof after (1)](../notes/2026-12-09-the-horizontal-cost-and-the-actual-new-denominator-primes-of-a-fixed-specialization-of-the-elliptic-difference-equation.md). Thus these are original invariant derivatives, with their factorials retained. The germ and the lattice sum use the mark with purely imaginary $\Omega$; simultaneous negation has no effect on any denominator below.

Fix a prime cutoff so that the marked ordinary comparison holds at all larger split primes prime to $D$. Throughout let $\mathscr P$ be **all** rational primes above this cutoff with $p\equiv1\bmod3$ and $p\nmid D$. Changing finitely many primes in this convention cannot change the infinitude question. For each $6\mid n$, $n>0$, form the positive integer and the rational number
$$
       d_n=\prod_{\substack{p\in\mathscr P\\p-1\mid n}}
                     p^{1+v_p n},\qquad b_n=\frac{A_n}{d_n^4}.       \tag{2}
$$
Both depend only on the one index $n$ and the fixed initial data. The finite product is explicit: test the numbers $d+1$ for divisors $d$ of $n$. In [the universal difference equation, (2)](../notes/2026-12-09-two-fixed-integrality-tests-at-all-ordinary-primes-and-the-inert-radii-of-the-marked-elliptic-function.md) the indicated factors with fourth powers are the **exact split vertical contents** of its eigenvalue $\tau_n$. There is no evaluation of any horizontal numerator in (2).

Let $Q_p=p-1$, $\gamma_p=1+p$ and let $C_p(X)$ be the multiplicative Iwasawa series of the trivial tame part of the **restricted** elliptic measure, with $[\gamma_p]=1+X$. The complete comparison with the usual primary group gives
$$
 h_p:=\operatorname{ord}_{X=0} C_p(X)\ \ge\
                 2+\operatorname{corank}_{\mathbf Z_p}
                                  \Sha(E/\mathbf Q)[p^\infty].
$$
A positive corank is at least two for this curve. We allow $h_p=\infty$. The scalar normalizations and the parity are in [the ordinary marked comparison, (2)–(3)](../notes/2026-12-09-the-ordinary-teichmuller-average-of-the-original-marked-elliptic-function-and-its-rank-in-fixed-cm-jet-matrices.md) and [Coates–Liang–Sujatha, §2](https://arxiv.org/pdf/0901.3832#page=6).

For each $p\in\mathscr P$ one has the exact equivalence
$$
      b_n\in\mathbf Z_p\text{ for all }6\mid n
                 \quad\Longleftrightarrow\quad h_p\ge4.              \tag{3}
$$
All $b_n$ are integral at **every** prime outside $\mathscr P$. Unconditionally $d_n^2$ divides $A_n$.

Indeed if $p-1\mid n$, then in the ordinary Néron normalization
$$
 C_p(\gamma_p^n-1)=
           \Omega_p^n(1-\pi^{n+1}/p)\,n!a_n,                       \tag{4}
$$
where $\pi=\psi(\mathfrak p)$ has valuation one and $\Omega_p$ is a unit. Since $n>0$, the full factor $1-\pi^{n+1}/p$ is a unit. Equation (4) follows by taking the $n$-th moment of $G^\circ=(1-(\pi/p)\rho_\pi)G$ and using $z=\Omega_p\log(1+u)$. The factor $D^{n+1}/\delta$ is a unit at the same prime. It follows that
$$
       v_p(b_n)=v_p C_p(\gamma_p^n-1)-4(1+v_p n)
                                           \quad(p-1\mid n).        \tag{5}
$$
For $p-1\nmid n$ integrality follows from (1). The lower bound $h_p\ge2$ in (4) proves $d_n^2\mid A_n$. If $h_p\ge4$, (5) is nonnegative. If $h_p<4$, let $s_p=v_p([X^{h_p}] C_p)\ge0$. For $v_p x>s_p$ the leading term of $C_p(x)$ strictly dominates its entire tail, because all Iwasawa coefficients are integral. Along $n=Q_p p^j$ we have $6\mid n$ and $v_p(\gamma_p^n-1)=j+1$. Thus for $j+1>s_p$,
$$
              v_p(b_{Q_p p^j})=s_p-(4-h_p)(j+1).                  \tag{6}
$$
This proves (3) without needing a uniform first detection level.

## A polynomial threshold with an integer exponent

For $N\ge6$ let
$$
 \mathcal D(N)=\operatorname{lcm}_{1\le n\le N,\;6\mid n}
                    \operatorname{den}(b_n),
$$
where each denominator is positive and in lowest terms. Every contributing prime is a true ordinary prime with $h_p<4$. For a fixed such prime put $k_p=4-h_p$, so $k_p=1$ or $2$. Eventually, as $N\to\infty$ with this prime fixed,
$$
 v_p\mathcal D(N)=
   k_p\left(1+\left\lfloor\log_p\left(\frac{N}{p-1}\right)
                       \right\rfloor\right)-s_p .                  \tag{7}
$$
Indeed if $1+v_p n>s_p$ the same dominance proof as for (6) applies to **every** $n$ with $Q_p\mid n$. For the other such $n$ the denominator exponent is bounded above by $k_p(1+v_p n)\le k_p s_p$ by $C_p\in X^{h_p}I[[X]]$. For large $N$ the maximum from the first range exceeds this bound, and is attained at $Q_p p^{\lfloor\log_p(N/Q_p)\rfloor}$. Primes outside (3) cannot enter as accidental divisors of another eigenvalue or of the model denominator.

Write $\mathscr P_{<4}=\{p\in\mathscr P:h_p<4\}$. The exact alternative is
$$
 \begin{array}{ll}
  \mathscr P_{<4}\text{ finite}:&
       \displaystyle\log\mathcal D(N)=
           \left(\sum_{p\in\mathscr P_{<4}}(4-h_p)\right)\log N+O(1),\\[4pt]
  \mathscr P_{<4}\text{ infinite}:&
       \displaystyle\lim_{N\to\infty}\frac{\log\mathcal D(N)}{\log N}
                       =+\infty .
 \end{array}                                                       \tag{8}
$$
For a finite set sum (7), with the empty product giving $\mathcal D(N)=1$. For an infinite set, choose any finite subset, take $N$ sufficiently large for all of its formulas (7), and then increase the size of the fixed subset. Thus there are infinitely many ordinary primes with $h_p<4$ precisely when this one concrete LCM exceeds every polynomial bound. Each such prime has finite usual primary group. This argument does not assert the converse implication from usual finiteness to $h_p<4$.

There is also a direct connection with the scalar specialization at $Z=1/2,W=0$. For $p\in\mathscr P$, $p>5$, $Q_p\mid n$, equation (6) of the universal difference equation gives
$$
             v_p\big(\tau_n(1/2,0)\big)=4(1+v_p n).
$$
The reduced rational function there is nonzero at $1/2$: its quadratic factor is $1+10/2+1/4=25/4$, and all other numerator and denominator factors are units for $p>5$. Hence on the genuine tame indices the valuation of $A_n/\tau_n(1/2,0)$ equals (5) exactly. At the other indices (2) discards the moving roots altogether. In particular the proof producing unlimited new denominator primes of that scalar specialization yields an original certificate only when the prime and its index pass this actual tame test.

For scale, $\log d_n\le \tau(n)\log(n+1)+\log n$, where $\tau(n)$ here denotes the divisor-counting function. Indeed there is at most one candidate $p$ per divisor of $n$, and $\sum_{p\mid n} v_p(n)\log p=\log n$. This bound is $n^{o(1)}$. The underlying Archimedean numerator still has factorial size: $\log|A_n|=n\log n+O(n)$ on $6\mid n$. Dividing out the content has removed the moving horizontal height and the inert primes. The remaining unresolved arithmetic statement is a superpolynomial lower bound for the LCM in (8), or another infinitude of primes for the original usual primary criterion.
