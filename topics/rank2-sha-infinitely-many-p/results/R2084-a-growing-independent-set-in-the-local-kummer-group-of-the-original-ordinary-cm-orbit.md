# R2084 — A growing independent set in the local Kummer group of the original ordinary CM orbit

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-a-growing-independent-set-in-the-local-kummer-group-of-the-original-ordinary-cm-orbit.md)。以下保留全部证明正文。

# A growing independent set in the local Kummer group of the original ordinary CM orbit

Keep the fixed fine curve $X$, marked point $P_0$, original $C$ differential, and maps $f_i:X\to E_1$ of [the fixed elliptic power](../notes/2026-12-11-full-kummer-rank-of-the-individual-quasi-canonical-cm-points-in-one-fixed-elliptic-power.md), where
$$
                  \omega_C=\sum_i c_i f_i^*\omega_E,\qquad f_i(P_0)=0.     \tag{1}
$$
Take all sufficiently large strongly split ordinary study primes, splitting in the fixed field $F$ of the $c_i$, maps and old data. Choose its place over $p$, with completion $\mathbf Q_p$, and let $\pi$ be the connected CM factor of $p$. Write $P_j=P_{\xi^j}$ for the actual marked conductor-$p$ points in the Serre–Tate coordinate with $\xi$ primitive. In the finite local field $B=F_v(P_j:j\in\mathbf F_p^\times)$ form
$$
                 W_j=\sum_i[\widetilde c_i]f_i(P_j)\in E_1(B),            \tag{2}
$$
where the rational integers $\widetilde c_i$ lift the reductions at the specified place. Their classes modulo $[\pi]E_1(B)$ are independent of the lifts.

Use auxiliary primes $\ell$ splitting in a fixed ray class field and its Galois closure, with an oriented CM generator $\alpha_\ell$ of norm $\ell$ acting trivially on the complete old markings. They have fixed positive density. Put $s_\ell=\alpha_\ell/\bar\alpha_\ell$ or its inverse according to the common Serre–Tate convention below. For squarefree $L$ supported on these primes, $p\nmid L$, let $s_d=\prod_{\ell\mid d}s_\ell$, $d\mid L$, and use its reduction modulo $p$ in the labels. On the old fine component with an additional cyclic subgroup of order $L$ write $Y_L$ for the compactified curve. If
$$
                              2g(Y_L)-2<p-1,                            \tag{3}
$$
then $\{W_{s_d}:d\mid L\}$ is linearly independent in $E_1(B)/[\pi]E_1(B)$. Their classes over the global field of definition of the full marked orbit are therefore also independent modulo $\pi$. For every sufficiently large strongly split $p$, the number of indicated independent translates, and the number of nonzero positive-exponent moment residues of the original $C$ row, are at least
$$
       \exp\!\left((\log2-o(1))\frac{\log p}{\log\log p}\right).          \tag{4}
$$

## One source curve for all the translates

At the canonical CM lift attach the cyclic $L$-subgroup that is the direct sum of the selected prime CM kernels. This subgroup and the prime-to-$p$ marks lift uniquely on the whole ordinary formal branch. The divisor degeneracy $\delta_d:Y_L\to X$ quotients by the unique subgroup of order $d$ and transports the old data. At the center the oriented CM isogeny identifies its target, with its markings, with $P_0$. On the disk it sends $t$ exactly to $t^{s_d}$. Indeed Serre–Tate's isogeny lifting criterion on the two CM generators equates $t_{\rm out}^a$ with $t_{\rm in}^{\bar a}$ when the two actions are $a,\bar a$. Use the oriented kernel giving $s_\ell$ in this convention and compose. The exponents act by the integral binomial series. In particular
$$
            \delta_d^*\omega_C=s_d\,g(t^{s_d})\,dt/t,\qquad
                      g(t)=g_C(P_t,\omega_{\rm Ig}).                    \tag{5}
$$
Its based Abel primitive equals $J_C(t^{s_d})$ in [the shifted ordinary comparison](../notes/2026-12-11-the-shifted-ordinary-quotient-as-abel-logarithms-of-one-actual-family-of-cm-divisors-on-a-fixed-jacobian.md). All point labels in (2) are therefore the actual translates of this single marked source. Inertia acts as the whole group of multiplications $j\mapsto aj$ and fixes the unramified Serre–Tate frame. The absolute ramification index of $B$ is $p-1$: over the completed maximal unramified extension all these points are defined over its compositum with $\mathbf Q_p(\xi)$, and inertia has faithful image of order $p-1$ on the primitive labels. Unramified base change for computing coefficients preserves this index.

## A full-column-rank matrix of original unit moments

Set $\Delta=t\,d/dt$ and $m_r=\Delta^r g(1)=\int x^r\,d\mu_C(x)$ for the bounded integral Serre–Tate measure of $g$. The actual order six gives $g(1)=m_0=0$. Over the residue field take
$$
                    {\cal H}_{r,d}=\bar s_d^{\,r+1}\bar m_r,
                       \qquad 1\le r\le p-2,\quad d\mid L .              \tag{6}
$$
If $\mathbf b$ is in the kernel even over the algebraic closure of this field, then by (5) the coefficient of $dt/t$ of the reduced regular differential $\sum_d b_d\delta_d^*\omega_C$ has all its $\Delta$-derivatives through order $p-2$ zero at the center, including order zero. The triangular conversion to ordinary Taylor coefficients has diagonal $r!$, units in this range. The differential has order at least $p-1$ there and hence vanishes identically by (3).

At the old cusp with the standard cyclic subgroup, the degeneracy pullbacks have expansions $d\,g_C(Q^d)dQ/Q$ in the old parameter $Q$: this follows on the Tate curve, equivalently from $\tau\mapsto d\tau$, since $d$ is congruent to one on the old level. The positive order of the first surviving fixed Fourier term is multiplied by $d$, and these orders are pairwise distinct. Its coefficient is a unit outside fixed exclusions, and $p\nmid d$. The cusp is on the same geometric component: the old congruence group maps onto $\mathrm{SL}_2(\mathbf Z/L)$ by strong approximation here in its elementary integer-matrix form (Chinese remaindering modulo the old level times $L$ and reduction-surjectivity of $\mathrm{SL}_2(\mathbf Z)$). It acts transitively on cyclic $L$-subgroups. The compactified tame model has smooth good reduction and retains this geometric component. The expansions force $\mathbf b=0$, proving the asserted rank. Thus at least $\tau(L)$ of the positive $\bar m_r$ are nonzero. Since $r>0$, nonunits contribute zero to these reductions.

## Local divisibility would annihilate these same columns

Suppose $b_d\in\mathbf F_p$ give a relation on (2) in the indicated local quotient. Lift the $b_d$ to integers. By applying inertia,
$$
                       \sum_{d\mid L} b_d W_{s_d j}\in[\pi]E_1(B)
                              \qquad (j\in\mathbf F_p^\times).          \tag{7}
$$
All these combinations reduce to the identity since the $P_j$ reduce to $P_0$. The reduction of the connected CM isogeny $[\pi]$ has trivial geometric kernel on points. Any division point in $B$ in (7) therefore belongs to the formal group, independently of the residue degree of $B$.

The invariant differential of $E_1$ is integral; its based formal logarithm has degree-$a$ coefficient of valuation at least $-v_p(a)$. At a point in the formal group over $B$ its value therefore has valuation at least $1/(p-1)$, by $a-1\ge(p-1)v_p(a)$. The logarithm of $[\pi]$ times such a point has valuation at least $1+1/(p-1)$. Also $f_i(P_j)$ is formal, so changing $\widetilde c_i$ to $c_i$ in its differential reading makes an error of at least this same valuation. Consequently (7) gives
$$
       v_p(J_{\mathbf b}(\xi^j))\ge1+1/(p-1),\qquad
       J_{\mathbf b}(t)=\sum_{d\mid L}b_d J_C(t^{s_d}),\qquad J_{\mathbf b}(1)=0.
$$
This bound pays the full $p$ in the following Fourier inversion. Let $\mu_{\mathbf b}$ be the measure of $\sum_d b_ds_dg(t^{s_d})$, integral by pushforward of the original bounded measure under multiplication by $s_d$. For every unit $a\bmod p$,
$$
       \int_{a+p\mathbf Z_p} x^{-1}\,d\mu_{\mathbf b}(x)
                      =\frac1p\sum_{j\bmod p}\xi^{-aj}J_{\mathbf b}(\xi^j).
                                                                         \tag{8}
$$
Indeed the primitive's Amice kernel is $(t^x-1)/x$ and at $x=0$ is $\log t$. It converges uniformly in $x$ at each of the finitely many torsion points, and Fourier inversion selects the indicated residue. Thus the right side has strictly positive valuation. Since $x^{-1}\equiv a^{-1}\bmod p$ on that class, each unit residue class has zero reduced mass. For $r=1,\ldots,p-2$ every $\int x^r\,d\mu_{\mathbf b}$ has zero residue, the nonunits contributing zero as well. By (5) these are the equations $\mathcal H\mathbf b=0$. The full rank of (6) proves local independence in (2). This argument uses divisibility over the actual finite local field and does not pass to an arbitrarily ramified splitting field of further division points.

## Size of the explicit orbit subset

The congruence index and the modular-curve genus formula give $2g(Y_L)-2\le C_X\prod_{\ell\mid L}(\ell+1)$ for a fixed $C_X$. Enumerate the auxiliary primes in increasing order. The Chebotarev prime number theorem gives $\ell_i\sim\delta^{-1}i\log i$ for their fixed positive density $\delta$. Use the initial segment of maximal length $a$ satisfying $C_X\prod_{i\le a}(\ell_i+1)<p-1$. Then $a=(1+o(1))\log p/\log\log p$, all auxiliary primes are less than $p$, and $\tau(L)=2^a$. This establishes (4) at every sufficiently large strongly split study prime.

The local rank and (6) retain the original $C$ coordinates. Exponent zero on this whole system has $m_0=0$ identically. The central logarithmic derivative is a next digit in this particular tame component, distinct from the positive exponents supplying (4).
