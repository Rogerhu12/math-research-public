# R1695 — Finite and singular localizations of the ring class Robert units

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-finite-singular-comparison-for-the-actual-robert-units-after-the-quadratic-ring-class-trace.md)。以下保留全部证明正文。

# Finite–singular comparison for the actual Robert units after the quadratic ring class trace

Put $K=\mathbf Q(\sqrt{-3})$, $E:y^2=x^3+225$, $R:y^2=x^3+5625$, and retain the original smoothing $(11)$. For an inert prime $q$ write $J_q$ for the fixed field of the involution in the ring class field of conductor $q$. Let $p$ be a sufficiently large inert study prime, $\mathcal O=\mathcal O_{K,p}$, $b\ge1$ and $s\ge1$. There are $s$ distinct inert primes $t_1,\ldots,t_s$ with $t_i\equiv-1\bmod 270p^b$ such that for every sufficiently large inert prime $q$ one has $s$ classes
$$
    k_{i,q}\in H^1(J_q,E[p^b]).
$$
Each is the descended first Kolyvagin operator at $t_i$ on the true $t_iq$ Robert units, after the rational-residue norm at $q$, the ring class involution trace there, and the full prime-to-$p$ norm at $t_i$. Their span is a direct summand isomorphic to $(\mathcal O/p^b)^s$. More precisely, at a place $w_i\mid t_i$ chosen for each $i$, the singular valuation of $k_{i,q}$ is a unit, and all the other $k_{j,q}$ have zero singular valuation at $w_i$. This statement uses the global cohomology group with the additional $t_i$ allowed. The singular local conditions specify exactly where the classes contribute.

## The fields and marks

Set $N=90p^b$. Include in the abelian marking field $k/K$ both curves' $3N$-division fields, their CM isomorphism, their Weil pairings and the old ray field. Take $k$ Galois over $\mathbf Q$ and unramified away from $p$ and a fixed finite set. The [rank-zero reference detection](../notes/2026-12-10-the-ring-class-norm-of-the-robert-class-from-a-full-level-rank-zero-return.md) continues to work modulo $p$ over this larger abelian field. In fact a central tame inertia scalar acting invertibly after subtraction of one kills the cohomology of $\operatorname{Gal}(k/K)$ with the residual module as coefficients. The nonzero residual reference class restricts nontrivially to $k$. The same reflection-square argument and Chebotarev give arbitrarily many primes $t$ with Frobenius on $k$ equal to complex conjugation and with nonzero residual evaluation of the reference on its square. In particular $t\equiv-1\bmod 3N$. The bottom residual test may be made at level $90p^b$, by the multiplication distribution for $[p]$; the values modulo $p$ are the ones used at level $90p$ in the [simultaneous estimate](../notes/2026-12-10-simultaneous-study-primes-in-the-quadratic-ring-class-trace-of-the-original-robert-system.md).

Fix $s$ such primes $t_i$. For each of them independently apply the [quadratic ring class trace](../notes/2026-12-10-the-quadratic-ring-class-trace-of-the-original-robert-value-at-the-rank-zero-return.md). For all sufficiently large inert $q$ there is a place over $t_i$ where the original bottom transfer at $J_q$ is nonzero modulo $p$. Taking the largest of the finitely many isogeny-return thresholds suffices. The places over different rational primes may be selected independently. In forming the old target to detect modulo $p$ one may fix the old level $270$ and the $p$-marking and lift the latter to $p^b$ with the required determinant. The subsequent singular class retains the original coefficients modulo $p^b$.

Write $F=kJ_q$. The two fields are disjoint over $K$ because $J_q/K$ is ramified only at $q$, $k/K$ is unramified there, and $K$ has class number one. At $t_i$, the completion of $F$ is the unramified quadratic extension of $\mathbf Q_{t_i}$: the rational ideal $(t_i)$ is trivial in the ring class group, and the rational Frobenius on $k$ has square one. All assertions about residue powers below are made in its residue field of size $t_i^2$.

## The multiplicative classes and the Hilbert 90 descent

Fix $t=t_i$, write $m=p^{v_p(t+1)}$ and $e=(t^2-1)/m$. In the cyclic group $(\mathcal O_K/t)^\times$ let $B_t$ be the subgroup of order $e$. It contains $\mathbf F_t^\times$ and $\mu_6$. Let $K_t/K$ be the unique degree-$m$ subfield of the ray field $K((t))$. It is totally ramified at $(t)$ and unramified elsewhere, since $h_K=1$. Put $L=FK_t$; then $L/F$ is cyclic of degree $m$, and totally ramified at every place over $t$. Choose a generator $\sigma$ of this extension and set $D_t=\sum_{j=0}^{m-1}j\sigma^j$.

For clarity, first write each of the two coordinates of the residual transfer as a multiplicative class. Let $P$ be an $\mathcal O_K/N$-generator of $E[N]$, $Z$ an $\mathcal O_K/q$-generator, and $S_t$ an $\mathcal O_K/t$-generator. For $r\in B=(\mathcal O_K/N)^\times$, choose integer lifts $a(r)$ of either coordinate of the true weight $\bar\psi_{E,p}^{-1}\bmod p^b$ in a fixed integral basis of $\mathcal O$. Choose them by the residue value, so they are constant on $\mu_6 r$. Write $\theta=\theta_{11,E}^{-1}$. With $\delta=\sqrt{-3}$, use the products
$$
\begin{aligned}
 U_0&=\prod_{r\in B}\prod_{u\in\mathbf F_q^\times}\prod_{d\in\{1,\delta\}}
                       \theta(rP+duZ)^{a(r)},\\
 U_t&=\prod_{r\in B}\prod_{u\in\mathbf F_q^\times}\prod_{d\in\{1,\delta\}}
                       \prod_{v\in B_t}\theta(rP+duZ+vS_t)^{a(r)} .
\end{aligned}
$$
Here $U_0\in F^\times$ and $U_t\in L^\times$. The Weber values are invariant under simultaneous multiplication by a global $\mu_6$ unit. Such a unit at the $q$-factor is absorbed in $r$ and, in the second product, in $v$. The rational units at $q$ permute $u$. Multiplication by $\delta$ interchanges the two sets of $q$-summands since $\delta^2=-3$ is rational. The $t$-factor is fixed by $B_t$. These are precisely the invariances needed to descend the displayed products. The copies from the six old representatives and the rational sign at $q$ have fixed multiplicities prime to $p$. One may divide the resulting additive classes by these multiplicities to use the original transfer conventions. The $B_t$ product is the full complementary norm in these representatives. All products are units since their conductors have at least two prime factors.

There is an exact identity $N_{L/F} U_t=1$. Indeed the cosets of $B_t$ cover every nonzero point of $E[t]$. For a summand with argument $W=rP+duZ$, their product of $\theta(W+S)$ equals $\theta([t]W)/\theta(W)$ by the Robert distribution. The permutation $r\mapsto-r$ and $u\mapsto tu$ gives exact cancellation in the complete product, since $t\equiv-1\bmod N$ and $a(-r)=a(r)$. This proof holds for any integer weight on $B$ with this evenness.

Choose $g\in L^\times$ with $\sigma g/g=U_t$, and define
$$
                         k_t(U)= (N_{L/F}g)^{-1}\ \bmod F^{\times p^b}.
$$
Multiplication of $g$ by an element of $F^\times$ changes its norm by an $m$-th power. A different set of even lifts $a(r)$ changes $U_t$ by a $p^b$-th power of another norm-one product, so it leaves $k_t(U)$ unchanged. The identity $D_t(\sigma-1)=m-N_{L/F}$ gives
$$
          \operatorname{res}_{L/F}k_t(U)=U_t^{D_t}\ \bmod L^{\times p^b}.
$$
Thus this construction gives a specified descent of the actual group-ring operator, including the choice fixing its valuation. Changing the cyclic generator multiplies the resulting local singular coordinate by a unit.

The two coordinates assemble by the original coefficient twist to a class with values in $E[p^b]$. To see that it descends from $F$ to $J_q$, every automorphism in $\operatorname{Gal}(F/J_q)$ acts on the old products by the original reciprocal CM coefficient, as follows by replacing $r$ by its product with the CM scalar on $P$. Its action on $Z$ is absorbed by the rational residues, the global units and the $\delta$-pair. One may lift it identically on $K_t$ since $K_t$ is totally ramified at $t$. The construction $U_t\mapsto k_t(U)$ is additive on multiplicative norm-one inputs, commutes with these automorphisms, and is independent of the integer lifts just considered. The resulting twisted class is invariant. The finite abelian group $\operatorname{Gal}(F/J_q)=\operatorname{Gal}(k/K)$ has a central tame scalar acting on $E[p^b]$ with scalar minus one invertible. Its positive cohomology therefore vanishes, by the central-element identity. Inflation–restriction identifies the invariant class with a unique class $k_{i,q}$ over $J_q$. This also covers the case where $[k:K]$ is divisible by $p$.

## The actual singular valuation

At a place of $F$ over $t$ let $\pi_L$ be a uniformizer in the totally and tamely ramified local extension of degree $m$. The residue $\xi=\overline{\sigma(\pi_L)/\pi_L}$ generates $\mu_m$. Supersingularity at the inert prime $t$ makes every geometric point of $E[t]$ reduce to the origin. The other arguments reduce to points disjoint from the divisor of $\theta$, by their nonzero prime-to-$t$ primary components. Hence
$$
         \bar U_t=\bar U_0^{\,e}
              =\overline{\sigma g/g}
              =\xi^{v_L(g)}.
$$
Since the local residue degree is one, the singular valuation of the descended Kummer class, in the same two coefficients, is
$$
                 v_w(k_{i,q})=-\log_\xi(\bar U_0^{\,e})\ \bmod p^b .              \tag{1}
$$
This formula interprets $k_{i,q}$ on the trivializing local marking (and hence in $E[p^b](-1)$). Taking the $e$-th power identifies the $p$-primary quotient of $\mathbf F_{t^2}^\times$ with $\mu_m$ up to a unit. At the detecting place over $t_i$, the right side of (1) is nonzero modulo $p$ after combining the original two coordinates, by the rank-zero return and the vanishing of the paired old orbit. It is a unit in the rank-one local $\mathcal O/p^b$ module.

At a finite place of residue characteristic different from $t$ the extension $L/F$ is unramified. Since $U_t=\sigma g/g$ is a unit, the valuations of $g$ are constant on each orbit above this place. Its norm has valuation divisible by $m$. In particular at any $w_j\mid t_j$ with $j\ne i$ the class $k_{i,q}$ has zero singular valuation. All these detecting places already have trivial residual extensions upon passage to $F$ over the completion of $J_q$. The $s$ singular valuations therefore give a diagonal matrix with unit diagonal on the $s$ classes. Inverting this diagonal gives the direct-summand assertion.

The singular calculation descends the entire $t_i$ factor in the $t_iq$ units. Returning further from $J_q$ to $K$ sums the local valuations over the places over $t_i$. Their total is the finite-field logarithm of the toric norm of $U_0$. For instance, when $q\equiv-1\bmod N$ that norm has trivial $p$-primary Kummer value: multiplying the rational-residue and involution products across the remaining ring class orbit covers the nonzero $E[q]$ points up to the global unit multiplicities, and $[q]rP=-rP$. More precisely the cube of the complete norm product equals that full product on taking the $\mu_6/\{\pm1\}$-orbits, so at least its $p$-primary Kummer value is zero, which suffices for the total valuation. The independent valuations in (1) concern specified places of $J_q$. The remaining $q$-direction on the fixed curve requires the weighted toric operator there.