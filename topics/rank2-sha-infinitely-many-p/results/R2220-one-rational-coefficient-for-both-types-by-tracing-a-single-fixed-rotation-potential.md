# R2220 — One rational coefficient for both types by tracing a single fixed rotation potential

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-one-rational-coefficient-for-both-types-by-tracing-a-single-fixed-rotation-potential.md)。以下保留全部证明正文。

# One rational coefficient for both types by tracing a single fixed rotation potential

Use the same integral scaling and exclusions $S$ as in [the fixed-rotation orbit indices](../notes/2026-12-12-one-fixed-rotation-and-exact-index-jumps-without-primitive-root-conditions.md). Let $K=\mathbf Q(\delta)$ with $\delta^2=-3$, $X=w^6=x^{-3}$ on $E_1$, $U=(\sigma/w)^{90}$, $C=UP(X)$ the actual section for $E_{225}$, $u_j=C^{(j)}(0)$ in the additive Néron coordinate $z$. As before $P\in\mathbf Q[X]$, $P(0)=0$ and $u_j$ are rational. Fix
$$
          g=\frac{2+\delta}{2-\delta},\qquad
          B_g(z)=\sum_{6\mid j,\ j>0}\frac{u_j}{1-g^j}\frac{z^j}{j!}.
$$
The construction below uses only **one coefficient** of a sum of rotations of this fixed series, together with **one original derivative**. In particular it does not compute the first lattice, an orbit group order, or the tame or principal order of any rotation.

## A single rational number

Take $m\ge 6$, $M=(m!)^m$ and $N=M^m$. Let
$$
   \mathcal A_M=\{a+b\delta:0\le a,b<M,\ \gcd(a^2+3b^2,M)=1\}.
$$
The following sum is taken without weights, normalizing factors or choices of lifts. Put
$$
 \begin{aligned}
 W_m&=[X^{N/6}]\,\frac1{U(z)}
           \sum_{\alpha\in\mathcal A_M} B_g\big((\alpha/\bar\alpha)z\big),\\
 R_m&=\frac{W_m-\overline{W_m}}{2\delta}+\frac{u_N}{N^2}\quad\in\mathbf Q,\\
 D_m&=\gcd(N,\operatorname{den} R_m)_{S^c}.
 \end{aligned}                                                       \tag{1}
$$
Here the denominator is positive in lowest terms, with value one at zero. The subscript removes the factors in the fixed finite set $S$. Only $N^{2/m}$ summands at most are used. No division by a variable $1-(\alpha/\bar\alpha)^j$ occurs.

**Theorem.** Every prime dividing $D_m$ has finite whole usual $\Sha(E_{225}/\mathbf Q)[p^\infty]$. Conversely every retained prime with that property divides every sufficiently late $D_m$. In particular
$$
       \bigcup_{m\ge6}\operatorname{Supp}D_m
       =\{p\notin S:\#\Sha(E_{225}/\mathbf Q)[p^\infty]<\infty\}.    \tag{2}
$$
The test treats the two types by the same formula. The first summand of $R_m$ is integral at the retained split primes dividing $N$. At inert primes the potentially large first summand has a denominator that the second summand cannot cancel once $m$ is large at that fixed prime.

We give the exact trace calculation and prove these assertions. We use $v_p(p)=1$ in both types, at either place in the split case. In what follows $p\notin S$ divides $N$, equivalently $p\le m$ is retained.

## Tracing modulo the one difference

Let $T_p$ be the compact norm-one unit group of $K\otimes\mathbf Q_p$, identified with $\mathbf Z_p^\times$ by a projection at a split prime. Write $r=p-\chi_K(p)$, $a_p=v_p(g^r-1)-1$. The closure $H$ of the powers of $g$ is open in $T_p$ and its index $d_p$ has $p$-valuation $a_p$. Indeed $T_p$ is the product of the cyclic tame group of order $r$ and a principal $\mathbf Z_p$, and $g^r$ generates the principal subgroup of depth $1+a_p$ by the logarithm. As in the orbit calculation,
$$
            1+a_p\le\log_p(2\cdot7^{r/2})<m\le v_p M .
$$
Thus reduction modulo $p^{v_p M}$ already determines the coset in $T_p/H$.

As $\alpha$ runs through $\mathcal A_M$, the rotations $\alpha/\bar\alpha$ visit every coset of $H$ exactly $h_p=\#\mathcal A_M/d_p$ times. Indeed the box runs over the full unit group of $\mathbf Z[\delta]/M$, and CRT gives uniform projection to the local unit group. The local map $y\mapsto y/\bar y$ is onto the norm-one group at each finite level at odd $p$ prime to three. At split primes this follows from the two factors, and at inert primes its kernel is the scalar units and the sizes give surjectivity (equivalently the norm onto scalar units is onto by the residue norm and principal logarithm).

Write $\rho(v)$ for dilation on a section, transported to the integral coefficient frame $U$. This preserves the coefficient lattice for $v\in T_p$, by the inert integral rotation action and the split ordinary integral parameter and unit frame in [the two-type comparison](../notes/2026-12-10-one-rational-polynomial-and-the-two-local-jet-lattices-with-an-exact-factorial-quotient.md). We write $f_v=B_v/U$, where $B_v$ is defined as above with $v$ in place of $g$ whenever $v$ is nontorsion. All congruences in this section are taken on finite windows modulo the coefficient lattice, with coefficients extended to local integers. They hold on every window.

Choose any topological generator $k$ of $T_p$ for the proof only. Since $(1-\rho(g)) f_g=P$, the class of $f_g$ is fixed by $H$ by continuity. Consequently
$$
          \sum_{\alpha\in\mathcal A_M}\rho(\alpha/\bar\alpha) f_g
              \equiv h_p\sum_{i=0}^{d_p-1}\rho(k)^i f_g
              = h_p V f_k,                                         \tag{3}
$$
where $V=(1-\rho(k^{d_p}))/(1-\rho(g))$ on positive rational degrees. This is an **integral automorphism** on every coefficient window, preserving truncation. In fact $k^{d_p}$ generates $H$, and is a limit of positive powers of $g$. The ratio is then the limit of the corresponding geometric sums of integral operators. Conversely $g$ is a limit of powers of $k^{d_p}$, proving the same for the inverse. Both limits exist on the rational window by the nonvanishing of all its denominators, and the integral lattice is closed.

Conjugation of the global sum in (3) replaces each rotation by its inverse and $f_g$ by $P-f_g$. The inverse list has the same coset counts, and all rotations of $P$ here are integral. It follows that the imaginary part divided by $\delta$, in the normalization in (1), is congruent to $\delta^{-1}h_p V f_k$. This argument needs no exact conjugation symmetry of the selected integer representatives.

## One coefficient at the inert primes

The degree $N$ is a multiple of both $p-1$ and $p+1$ for $p\le m$ odd. For $p=m$ use $p+1=2((p+1)/2)$ with both factors available. Put $l=N/r$ and $e=l+v_p(l!)$. At an inert prime the exact coefficient denominator exponent of $f_k$ through this window is
$$
                 (e-t_p)_+,\qquad t_p=v_p(\delta^{-1}F_p'(0)),
$$
by [the cyclic rotation calculation](../notes/2026-12-12-a-logarithmic-family-of-rotation-denominators-with-the-exact-common-inert-defect-and-large-individual-growth.md). Here $F_p$ denotes the original inert ratio, and $t_p=+\infty$ at zero. It is finite exactly when the whole usual primary is finite. The exponent for $V f_k$ is identical since $V$ is an integral automorphism. At the preceding window $l$ is replaced by $l-1$, giving a strictly smaller exponent whenever the exponent at $N$ is positive. Thus the **last coefficient alone** realizes every positive exponent at $N$, even after multiplication by $h_p$ if the resulting exponent is still positive. By (3)
$$
   \max\left(0,-v_p\left(\frac{W_m-\overline{W_m}}{2\delta}\right)\right)
                          =(e-t_p-v_p h_p)_+.                       \tag{4}
$$

When $t_p=+\infty$, $u_N/N^2$ is integral too. Indeed, project $C$ to the trivial tame component in the full formal frame including the constant. Its cyclic coordinate in the generator given by the projection of $U$ has zero constant and zero first derivative, hence is $T^2 b(T)$ for an integral series $b$, where $T=\rho(u)-1$ and $u$ generates the principal group. The projection does not change the additive derivative of order $N$. Taking that derivative gives
$$
                    u_N=(u^N-1)^2 b(u^N-1)\,U^{(N)}(0).
$$
Here $U^{(N)}(0)$ is integral outside the fixed exclusions by the [Hurwitz integrality calculation](../notes/2026-12-10-coherent-rational-generators-with-small-coordinates-and-the-ordinary-hermite-character.md) for $U=(x\sigma^2)^{45}$. The factor $u^N-1$ has valuation $1+v_pN$, proving the assertion. This also explains why a mere constant-zero condition on the full section would not suffice for this step.

For fixed $p$ with $t_p<\infty$, the right side of (4) eventually exceeds $2v_pN$. In fact $v_p h_p\le 2\log_p M$, whereas $e\ge N/(p+1)$. Since $u_N$ is integral, the two summands of $R_m$ then have different valuations. In particular $v_p D_m=v_p N$ for all sufficiently large $m$.

## One derivative at the split primes

At a split prime $f_k$ is integral as a coefficient series for a topological generator. This is the ordinary first division in [the two inverse calculations](../notes/2026-12-11-two-rational-rotations-for-the-whole-factorial-defect-and-the-exact-second-inverse-on-the-ordinary-disk.md), or the split calculation of the cyclic rotation proof. Indeed the actual mass-zero unit measure is $(1-[k])\tau$ for an integral unit measure. Taking the Amice series of $\tau$ minus its constant and restoring the inner Euler balls gives $B_k$ in the ordinary chart. Both the change of coordinate and the frame unit preserve integrality. Thus (3) gives an integral first summand of (1).

Let $A(T)$ be the original zero-tame unit measure written in the generator $1+p$, and put $t_p=v_p(A'(0))$. It has $A(0)=0$ and the true split comparison identifies $t_p<\infty$ with finiteness of the whole usual primary, since the normalizing factor $p-1$ is a unit. By the ordinary moment identity
$$
            A((1+p)^N-1)=(1-\kappa q^N)\Omega_p^N u_N,
             \qquad v_p(q)=1,\quad v_p(\Omega_p)=0 .
$$
The multiplier is a unit. If $t_p=+\infty$, the left side is divisible by $((1+p)^N-1)^2$ and $R_m$ is integral. For finite $t_p$, once $1+v_pN>t_p$ the linear term has strictly lower valuation than all higher terms, so that
$$
                     v_p(u_N)=1+v_pN+t_p .
$$
It follows that $v_p D_m=v_pN-1-t_p$ for all sufficiently large $m$ at this fixed prime. This proves (2), including absence of false positives at the early windows.

The construction has eliminated the possibility that a prime is detected just because $g$ fails to generate the local group. It leaves the problem of forcing new factors in the ordinary integer gcd (1). The denominator of $R_m$ outside $N$ is not controlled by this argument and is not part of (1).
