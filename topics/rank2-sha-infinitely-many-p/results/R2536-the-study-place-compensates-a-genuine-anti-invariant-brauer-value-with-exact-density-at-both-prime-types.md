# R2536 — The study place compensates a genuine anti-invariant Brauer value with exact density at both prime types

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-the-study-place-compensates-a-genuine-anti-invariant-brauer-value-with-exact-density-at-both-prime-types.md)。以下保留全部证明正文。

# The study place compensates a genuine anti-invariant Brauer value with exact density at both prime types

Fix $E=G_{137}$ or $G_{219}$, where $G_d:y^2=x^3-d^2x$, and $K=\mathbf Q(i)$. Choose two rational points $P_1,P_2$ generating a subgroup of finite index in the free part. Auxiliary primes $\ell$ run through the fixed family split in $F_0=K\mathbf Q(\sqrt{685},\sqrt{1095})$. Ignore the fixed finite exceptional set for the joint CM and marked images, primes of bad reduction, and divisors of the point index. Put $\delta_p=\operatorname{corank}_{\mathbf Z_p}\Sha(E/\mathbf Q)[p^\infty]$.

For every remaining study prime $p$ and $e\ge1$ we define a rational point $B_{p,e}$ using only $P_1,P_2$ and their local logarithms at $p$. There is a unique norm-kernel Brauer class of $K$ with invariants $1/p^e,-1/p^e$ over $\ell$ in a chosen ordering and zero elsewhere. Consider the following positive witness:

- a rational $E$-torsor of $p$-power period locally soluble outside $\{p,\ell\}$, with local order exactly $p^e$ at $\ell$;
- its boundary for the norm-one torus extension marked by $[i]B_{p,e}$ is the specified global Brauer class.

The relative natural density of $\ell$ admitting this witness is exactly
$$
                                p^{-e(2+\delta_p)}.                    \tag{1}
$$
This includes ordinary and supersingular $p$ with the same constant. Reversing the ordering of the places negates the desired class and preserves the test. The allowable second support of the torsor is always the study place. Its local order can be bounded using just the two old points. At depth one the whole usual primary is finite if and only if the frequency exceeds $p^{-3}$, using the even parity of $\delta_p$ for these curves. The missing horizontal input is a lower bound of this size for infinitely many $p$ on one fixed curve.

## Choosing the marked direction from the old points

For large $p$ of good reduction the Hasse interval is contained in $(0,2p)$. The order of $E(\mathbf F_p)$ is divisible by four because the curve has full rational two-torsion, hence its order is prime to $p$. The group $L=E(\mathbf Q_p)^{\wedge p}$ is free of rank one over $\mathbf Z_p$ by good reduction and the formal logarithm. Write $W=\mathbf Z_p P_1+\mathbf Z_pP_2$. The local logarithm on $W$ is nonzero: the kernel of the logarithm on the local elliptic group consists of torsion, and $P_1$ is nontorsion. Let $p^{a_{\rm old}}=[L:\operatorname{loc}_p W]$. Take a primitive generator $b_p$ of the kernel of $W\to L$, and represent it modulo $p^eW$ by an integral combination $B_{p,e}$ of $P_1,P_2$. The residues can be taken compatibly for all $e$. The events are independent of the lift and of multiplying the primitive direction by a $p$-adic unit.

Let $S=\varprojlim_j\operatorname{Sel}_{p^j}(E/\mathbf Q)$ with multiplication transition maps, viewed in $H^1(\mathbf Q,T_pE)$. It is free of rank $R=2+\delta_p$. The inclusion $W\subset S$ is saturated since its quotient is $T_p\Sha$. The localization $\rho:S\to L$ is nonzero and its image has index $p^a$ with $a\le a_{\rm old}$. Its saturated kernel $H$ has rank $R-1$ and contains $b_p$ as a primitive vector. This simultaneously gives the required direction in compact cohomology while the prescription of the marking itself only requires genuine points.

## Exact two-place support and the vanishing boundary at the study place

Put $n=p^e$. At a split $\ell$ choose either Gaussian embedding, so $i$ acts on $E(\mathbf F_\ell)$. Write $\lambda$ for a local Tate character of order dividing $n$ on the local point group, or equivalently on $A_\ell=E(\mathbf F_\ell)/n$. For the prescribed nonzero invariant we require $\lambda([i]B_{p,e})=1/n$. A local class at $p$ can compensate $\lambda$ exactly when
$$
                        \lambda(\operatorname{loc}_\ell H)=0.         \tag{2}
$$
Indeed the compact Poitou–Tate obstruction is the sum of the local characters on $S$. Its kernel in the direct sum of local Weil–Châtelet groups is the localization image of genuine rational $p$-primary torsors, with no uniform global period bound assumed. This follows by passing from finite Kummer conditions to their direct limit as in [R2344](../notes/2026-12-12-unbounded-global-period-removes-every-finite-selmer-error-from-the-one-place-torsor-density.md). Necessity follows by evaluating the sum on $H$. For sufficiency the negative character of $S$ at $\ell$ descends to a character of $\rho(S)=p^aL$ of order dividing $n$. It extends to a character of $L$ of order dividing $p^{e+a}\le p^{e+a_{\rm old}}$. This local Tate character cancels the obstruction at $p$ and prescribes zero at all other places.

At an inert $p$ the norm kernel in the local Brauer groups is zero since corestriction preserves the Hasse invariant. At a split $p$ the two actions of $i$ on $L$ are inverse in sign and each is scalar in $\mathbf Z_p$. Any compensating character as above kills $\rho(B_{p,e})$, since $b_p\in H$ and $B_{p,e}-b_p\in nW$. It also kills $i\rho(B_{p,e})$. The boundary at $p$ is thus zero at both splitting types. At $\ell$ it is precisely the indicated pair of opposite evaluations by [R2520](../notes/2026-12-12-one-fixed-rational-point-and-positive-single-place-torsor-certificates-for-the-third-moment-at-every-prime.md). All other invariants vanish by the actual local support of the torsor. Exact order at $\ell$ follows from the required invariant.

## Counting the two independent coordinates

Identify the order-$n$ subgroup of $\mathbf Q/\mathbf Z$ with $\mathbf Z/n$, sending $1/n$ to $1$. Write $v=\operatorname{loc}_\ell b_p\bmod n$; this is also the value of the genuine $B_{p,e}$. Conditions (2) and $\lambda(iv)=1$ give $\lambda(v)=0$. The map
$$
                        x\longmapsto(\lambda(x),\lambda(ix))
$$
on $A_\ell$ takes $v,iv$ to $(0,1),(1,0)$ because $i^2=-1$. As $A_\ell$ is a quotient of $(\mathbf Z/n)^2$, it follows that $A_\ell$ is the full free module, $v,iv$ form a basis, and Frobenius at $\ell$ fixes all of $E[n]$. Conversely if $v,iv$ are a basis, exactly one character has the two specified values. Its kernel is the free line through $v$.

On the fixed split family the full linear splitting condition has probability
$$
 \frac{1}{p^{2(e-1)}(p-1)^2}\quad\text{or}\quad
 \frac{1}{p^{2(e-1)}(p^2-1)}
$$
according as $p$ is ordinary or supersingular. Conditional on it, localization of a basis of $S/nS$ is a list of independent uniform vectors in $E[n]$. Indeed $S/nS$ injects into the finite marking: the global cohomology reduction has kernel $nH^1(\mathbf Q,T_pE)$, and the compact local Kummer subgroups are saturated since their quotients embed into the torsion-free local Tate modules of Weil–Châtelet groups. Over the linear field its translation image is the full two-coordinate evaluation dual, by the independent central scalar, the full rational matrix algebra on $E[n]$, and finite-module duality as in [R2476](../notes/2026-12-12-the-exact-independent-distribution-of-original-period-realization-by-whole-quadratic-point-groups.md). Adjoining $F_0$ and imposing all the linear conditions at a fixed finite set of large study primes preserves these independent translation factors, as in [R2480](../notes/2026-12-12-one-fixed-rank-one-point-tests-both-original-gaussian-curves-at-every-study-prime-in-a-finite-set-with-summable-error.md). These statements concern bases over $\mathbf Z/n$ of the rational compact classes, including the primitive $b_p$. Conjugation exchanges the signs of the Gaussian marking without changing existence.

The probability that $v,iv$ form a basis is $(1-1/p)^2$ in the split coefficient algebra: both components must be units. It is $1-1/p^2$ in the unramified quadratic coefficient ring: the reduction of $v$ must be nonzero. Their product with the respective full splitting probability is $p^{-2e}$ in both cases. Extend $b_p$ to a basis of $H$, then to a basis of $S$. Each of the remaining $R-2$ vectors from $H$ must land in the free line through $v$, independently with probability $p^{-e}$. The last basis direction is unrestricted. This proves (1) and the asserted invariance under all the choices of representatives.

## The second moment over all large study primes

Let $J_{\ell,p}=p^{j_{\ell,p}}$, where $j_{\ell,p}$ is the greatest successful depth or zero when there is no witness. The tests are nested by the compact formulation and the compatible choice of $b_p$. Also $p^{j_{\ell,p}}$ divides the smaller invariant factor of $E(\mathbf F_\ell)$ by the two-coordinate argument. Define $J_\ell(Y)=\prod_{p>Y,\,p\ne\ell}J_{\ell,p}$; this is a finite product at every auxiliary prime.

For fixed $Y$ above the exceptions, the relative distribution on actual $\ell$ is the independent product of the laws with tails (1). Finite windows use the joint marked Chebotarev assertion. Removing the upper prime cutoff costs a subset of auxiliaries splitting in some full $E[p]$ beyond that cutoff, whose upper density tends to zero by the CM large-division tail in [Cojocaru, Sections 3.1–3.2](https://www.alinacarmencojocaru.com/cojocaru-TAMS-2003.pdf), applied as in [R2504](../notes/2026-12-12-the-actual-all-inert-prime-distribution-of-gaussian-point-generation-and-of-invisible-original-selmer-obstructions.md). In each finite window the unbounded depth tails vanish by (1). These steps give natural densities and expectations for bounded truncations.

The second moment in this limiting distribution, equivalently the supremum of the limiting bounded second-moment truncations, is infinite exactly when some $p>Y$ has finite usual primary. Indeed one local factor is
$$
         1+(p^2-1)\sum_{e\ge1}p^{2(e-1)}p^{-eR}.
$$
It diverges when $R=2$. Otherwise $R\ge4$ by parity and it is $1+(p^2-1)/(p^R-p^2)=1+O(p^{-2})$. The product of those finite factors converges by independence and monotone convergence. In particular the main infinitude assertion for the chosen curve is equivalent to this limiting second moment being infinite for every sufficiently large $Y$. The bounded-truncation formulation requires no uniform integrability of the raw averages over finite prime ranges.