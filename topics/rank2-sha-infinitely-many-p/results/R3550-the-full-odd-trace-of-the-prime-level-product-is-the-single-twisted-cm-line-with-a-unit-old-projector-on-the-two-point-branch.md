# R3550 — The full odd trace of the prime-level product is the single twisted CM line with a unit old projector on the two-point branch

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-the-full-odd-trace-of-the-prime-level-product-is-the-single-twisted-cm-line-with-a-unit-old-projector-on-the-two-point-branch.md)。以下保留全部证明正文。

# The full odd trace of the prime-level product is the single twisted CM line with a unit old projector on the two-point branch

Let $k$ be the normalized cusp form of $X_0(32)$, $\eta=\chi_{-8}$, $\chi=(\cdot/41)$ and $\delta=\eta\chi$. Put $h=k\otimes\eta$ at level $64$. Take a prime $q>41$ with $\delta(q)=1$, a surjection $j:\mathbf F_q^\times\to\mathbf Z/M$, $M=p^a\mid q-1$, and $p>3$, $p\ne41$. Assume $j(2)=j(41)=0$. Write $\Psi$ for the group-ring character. Let $C_2$ be the quadratic coefficient of $C=D/(2K)$ for the original complete elliptic intersection of $k\otimes\chi$, where $K=\eta(q)$ under these two markings. This is the scalar of the [two global traces](../notes/2026-12-14-the-two-old-traces-of-the-complete-bernoulli-and-eisenstein-intersection-and-its-single-fricke-sign-at-every-angular-depth.md).

For $(\alpha,\beta)=(1,\delta),(\eta,\chi)$ denote by $K_0,K_\gamma$ the respective weight-one forms modulo $M$ obtained as the first angular coefficients of $(E_{\alpha,\beta\Psi}-E_{\alpha\Psi,\beta})/2$. Their full constants and integral modularity at level $328q$ are as in the [prime-level construction](../notes/2026-12-14-finite-recurrences-for-the-whole-inert-pair-and-a-prime-level-weight-one-realization-of-the-entire-original-quadratic-sum.md). That construction of the forms and their Fricke signs uses only the two markings just stated. Define
$$
 Lf(z)=f(4z+1/2),\qquad S=\operatorname{Tr}_{41}(K_0\,LK_0),
 \qquad Y=S^{\rm odd}=\tfrac12(S(z)-S(z+1/2)).
$$
Here traces are unnormalized. On the whole modular-form lattice over $\mathbf Z/M$ one has
$$
             \operatorname{Tr}_{q}Y=(1+U_q)Y=-\tfrac12 C_2 h.       \tag{1}
$$
The equality uses every odd Fourier coefficient, even if its index is divisible by $q$ or $41$. In particular $C_2=-2(a_1(S)+a_q(S))$. This formula allows nonzero small-prime angles away from $2,41$. With the original small-prime marking through $41$ the first term vanishes.

On the branch $q=5\bmod8$, $\chi(q)=-1$, $\operatorname{Fr}_q=1$ on $(k\otimes\chi)[p]$, put $d_h=q+1+a_q(h)$. Then $d_h\equiv4\bmod p$. In the actual level-$64q$ lattice there is the decomposition
$$
 Y=-\frac{C_2}{2d_h}\big(h(z)+qh(qz)\big)+N,\qquad
 W_qN=N,\qquad (1+U_q)N=0.                                        \tag{2}
$$
The operator $d_h^{-1}(1+W_q)(1+U_q)$ is the integral projector onto this displayed old line on the $W_q=+$ submodule whose trace belongs to $(\mathbf Z/M)h$. The trace-zero term in (2) belongs to the common kernel of both degeneracy traces. This formulation includes possible residual old classes in that kernel. The two different integral source products here and in the two-global-traces note have different output levels and local signs.

## The paired small and large coefficients

Write $t$ for an arbitrary odd positive integer. We use the two characteristic-zero products $F_2,F'_b$ and their four slash expansions from the [mixed-inert formula](../notes/2026-12-14-a-second-weight-one-product-removes-the-bernoulli-term-and-all-but-two-distinct-inert-primes-from-the-original-quadratic-symbol.md). In that calculation $\operatorname{Tr}_{41q}F_2=Ck$, while every odd coefficient of $2\operatorname{Tr}_{41q}F'_3-\operatorname{Tr}_{41q}F'_2$ vanishes. Subtract $\eta(t)$ times this last coefficient from the first. If $T\subseteq\{41,q\}$, $d_T=\prod_{\ell\in T}\ell$, a contributing term has indices $n+4m=td_T$, with $n$ odd. Put $x^\flat=x/(2^{v_2(x)}41^{v_{41}(x)}q^{v_q(x)})$ for $x>0$. The ratio of the comparison summand to the original one, before multiplication by $\eta(t)$, is
$$
 \chi(q)^{[q\in T]}(-1)^m\chi(n/41^{v_{41}(n)})
                         =\eta(t)\delta(n^\flat).
$$
Indeed $\eta(n)=(-1)^m\eta(td_T)$ and $\eta(41)=\delta(q)=1$. These are the same actual Fricke multipliers and the same change in the second divisor series as at $t=1$. This leaves the original summands with $\delta(n^\flat)=-1$, counted twice, and removes the others.

Use the parameter $\Psi(x)=\exp(j(x)u)$ modulo $(M,u^3)$. The linear coefficient of the assembled $C$ is zero by its inversion relation and vanishing augmentation, so its second exponential coefficient is the native $C_2$. For $x^\flat$ let
$$
 P_x(u)=\prod_{\ell^e\parallel x^\flat}
      \sum_{i=0}^e\delta(\ell)^i
                         \exp\big((i-e/2)j(\ell)u\big).
$$
Then $P_x(-u)=\delta(x^\flat)P_x(u)$. Define $D_0(x)=P_x'(0)$ for positive $x$. With $u_\gamma=\chi(q)=\eta(q)$ put $D_\gamma(x)=\chi(x^\flat)u_\gamma^{v_q(x)}P_x'(0)$. The divisor formula for $K_0$ gives $a_x(K_0)=D_0(x)$. For the genus row we have $a_x(K_\gamma)=-D_\gamma(x)$: at a prime to $2,41,q$ moving $\eta$ and $\chi$ to the opposite divisor variable reverses the first derivative after extracting $\chi(x^\flat)$, while the unramified $2,41$-values are $1$. At $q$ the recurrence is $a_{qv}(K_i)=u_i a_v(K_i)$ with $u_0=1$. These formulas hold also when the derivative is zero. A paired product of two derivatives has the same sign for the two choices of rows.

Partition the four trace indices into pairs. Write $e=0,1$, $d=41^e$, and associate the index $td$ to $tqd$. Every positive solution $(n,m)$ at $td$ has the companion $(qn,qm)$ at $tqd$. The remaining large solutions have both variables prime to $q$. The small-to-large pairing is a bijection onto those large solutions with both variables divisible by $q$, regardless of $v_q(t)$.

For an unpaired large solution the centered angular factors are $P_m(u)P_n(-u)$. The phase outside these factors is $\exp((j(n^\flat)-j(m^\flat))u/2)=1$ by $n=-4m\bmod q$ and the two markings. Its real multiplier, including the slash, is
$$
                    \eta(t)(-1)^m\chi(n^\flat m^\flat)^e .
$$
This is the same computation as at index one with $\eta(t)$ retained. As the filter forces $P_n$ to be odd, the order-two coefficient is $-P_m'(0)P_n'(0)$. Thus the retained, doubled contribution at this index equals $-2\eta(t)(-1)^m a_n(K_i)a_m(K_i)$ with $i=0$ for $e=0$ and $i=\gamma$ for $e=1$.

For a small solution write the two centered phases as $\exp(\pm(j(m^\flat)-j(n^\flat))u/2)$. To verify them, let $S_0$ be empty or $\{41\}$ according to $e$. At $T=S_0$ the angular variable is $\Psi(b)$ in the first divisor sum $ab=m$, and $\Psi(b)^{-1}$ in the second sum $ab=n$. At $T=S_0\cup\{q\}$ these are replaced by $\Psi(a)^{-1}$ and $\Psi(a)$, respectively. Extracting the phases gives the same two centered polynomials in the same directions. All powers of $2,41$ have trivial angles. A $q$-power is placed exclusively on the unramified variable. At $q$ the unramified values for the first and second factors in the low row are $\chi(q)^e$ and $\eta(q)\chi(q)^e$. In the high row they are $\eta(q)\chi(q)^{1-e}$ and $\chi(q)^{1-e}$, equal to their low-row counterparts since $\delta(q)=1$. The extra $q$ in each companion variable therefore contributes $\eta(q)$ to their product, canceling the ratio $\eta(q)$ of the slash scalars. Also $(-1)^{qm}=(-1)^m$. After extraction of $\eta(t)(-1)^m$, the real multiplier in the pair is exactly
$$
            \big(\chi(n^\flat m^\flat)u_\gamma^{v_q(nm)}\big)^e .
$$

The sum of the two phases has constant $2$ and zero first derivative. The filtered centered product has zero constant since $P_n$ is odd. Thus the second coefficient of the pair is twice the centered second coefficient, with all first-derivative phase terms canceled. On the $S$ side the same two copies occur in its small coefficient and in the $q$-divisible part of its large coefficient since $u_i^2=1$. This proves the required identity for all positive-positive terms. In particular it does not require killing the angles of the divisors of $41t$. If the filter removes a term, its $K$ product is zero anyway since $P_n$ is even in that case.

## The two copies of the constant

For a nontrivial character of the chosen quotient the only first-factor constant surviving in the original trace has $T=\varnothing$, $m=0$, $n=t$. The other choice $n=0$ cannot occur at an odd total. Write $B(\Psi)$ for the full infinity constant of $E_{1,\delta\Psi}$. Its augmentation is zero because the singly depleted trivial specialization has multiplier $1-\delta(q)=0$. Denote its linear coefficient by $B_1$. The corresponding constant of $E_{\Psi,\delta}$ vanishes at all character evaluations, including the trivial one, and hence $a_0(K_0)=B_1/2$. The genus row has zero constant.

If $\delta(t^\flat)=1$ the original boundary is removed by the filter and $a_t(K_0)=0$. Otherwise the $t$-coefficient of $E_{\eta,(\chi\Psi)^{-1}}$ has zero constant in the angular variable and first coefficient $-\eta(t)a_t(K_0)$. At $q$ this uses the unramified $\eta(q)^{v_q(t)}$, already included in $\eta(t)$, and at $41$ the unramified value is $1$. The original doubled boundary contributes $-2\eta(t)B_1a_t(K_0)$. The two product boundary terms are $a_0(K_0)a_t(K_0)$ and $a_0(K_0)a_{qt}(K_0)$. Their sum multiplied by $-2\eta(t)$ agrees exactly, including for $q\mid t$. The usual group-ring discrepancy supported only at the trivial character is an integral multiple of the norm; its first three binomial coefficients are zero modulo $p^a$ for $p>3$. Thus the primitive-character comparison used for the boundary and the slash expansions gives the asserted integral quadratic coefficient.

Together the odd coefficients are
$$
      a_t(k)C_2=-2\eta(t)\{a_t(S)+a_{qt}(S)\}.
$$
Indeed the $41$-trace is $K_0LK_0+U_{41}(K_\gamma LK_\gamma)$, with the two $41$ Fricke factors multiplying to $1$, as in the prime-level construction. The $q$-Fricke sign of $S$ is $+$. The translation $z\mapsto z+1/2$ normalizes $\Gamma_0(64q)$ and commutes with $W_q$ on forms of trivial character. For example, conjugating the translation by an exact $q$-Fricke matrix gives a matrix in its same right translation coset modulo $\Gamma_0(64q)$: its lower-left entry is $-c^2/(2q)$ for $64q\mid c$ and its upper-right entry is $a^2/(2q)\equiv1/2\bmod\mathbf Z$ for $a/q$ odd. The diagonal corrections are integral, with diagonal entries odd. The same argument applies at level $64$ for the translation there. On Fourier expansions odd extraction commutes with $U_q$ since $q$ is odd. The weight-two trace identity $1+U_q W_q$ now proves (1), including the zero constant and even coefficients.

## Integral separation on the two-point branch

The curve attached to $k\otimes\chi$ has $a_q\equiv2\bmod p$ when its $p$-division Frobenius is the identity. Since $\chi(q)=\eta(q)=-1$, this gives $a_q(k)\equiv-2$ and $a_q(h)\equiv2$. The $W_q$-fixed lift $O_h=h+qh(qz)$ satisfies
$$
                      (1+U_q)O_h=d_hh .
$$
This follows from $U_q h=a_q(h)h-qh(qz)$ and $U_q(qh(qz))=qh$. Also $(1+W_q)h=O_h$. These identities give (2) and the projector over $\mathbf Z/M$ directly. The corresponding $W_q=+$ trace factor for $k$ would be $q+1+a_q(k)\equiv0$, which explains why distinguishing the two old lines matters at the integral level.

For any $b\le a$, $C_2=0\bmod p^b$ is equivalent to $(1+U_q)Y=0\bmod p^b$, by the coefficient $a_1(h)=1$. Thus bad reduction of the original scalar imposes the eigenvalue $-1$ on this entire specific weight-two product after odd extraction. For any fixed $B$ one may impose the additional finite marking $j(\ell)=0$ for primes $\ell\le41B$, with $q>41B$. Then $a_t(Y)=0$ for all $t\le B$. Formula (2) determines the entire initial segment of $N$ there, namely $a_t(N)=C_2a_t(h)/(2d_h)$. Its compatibility with a nonzero trace-zero form at the growing level is a remaining issue. The unit projector itself involves $U_q$, so the vanishing of those small coefficients of $Y$ does not imply their vanishing on its projected old part.
