# R2556 — One ideal in a field of degree twice the totient constructs every ordinary two-place singular value

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-one-ideal-in-a-field-of-degree-twice-the-totient-constructs-every-ordinary-two-place-singular-value.md)。以下保留全部证明正文。

# One ideal in a field of degree twice the totient constructs every ordinary two-place singular value

Fix either original Gaussian curve $E$ of rank two, put $K=\mathbf Q(i)$, and take a sufficiently large ordinary study prime $p=\pi\bar\pi$. Set $n=p^e$, $e\ge1$, and $R=\mathbf Z/n$. We give a necessary and sufficient ideal test, with an actual Kummer construction, for a local class of exact order $n$ at an inert auxiliary $\ell=-1\bmod n$ to occur on a rational torsor of period $n$ soluble outside $\{p,\ell\}$. The field in the test has degree $2\varphi(n)$ over $\mathbf Q$. The larger ordinary degree $\varphi(n)^2$ of the single horizontal branch in [R2552](../notes/2026-12-12-a-one-branch-rational-torsor-family-of-minimal-degree-and-the-two-equal-prime-support-sieve-weights.md) arose because a rational parameter had to meet a degree-one residue place. Here a degree-two place contributes a primitive trace.

Take a generator $w:\mu_n\to E[\pi^e]$ over the algebraic closure. Write $\psi,\bar\psi$ for the two CM characters on the $\pi,\bar\pi$ lines over $K$. Thus $\psi\bar\psi$ is cyclotomic. The character on $w$ is $\tau=1/\bar\psi$. The one-sided field and its group are
$$
        M=K(w)=K(E[\bar\pi^e]),\qquad
        \Delta=\operatorname{Gal}(M/K)\simeq R^\times .
$$
The field of definition of $w$ over $\mathbf Q$ already contains $K$ since conjugation interchanges the two lines. Use the actual finite quotient
$$
 C_n=\frac{\operatorname{Cl}(\mathcal O_M[1/p])/n}
        {\sum_{\sigma\in\Delta}(\sigma-\bar\psi(\sigma))
                         \big(\operatorname{Cl}(\mathcal O_M[1/p])/n\big)}.
                                                                    \tag{1}
$$
No idempotent involving division by $|\Delta|$ occurs. Every good Gaussian inert $\ell=-1\bmod n$ is completely split in $M/K$ after its unramified quadratic residue extension. Choose a prime $v\mid\ell$ in $M$. All choices give unit multiples of one class in $C_n$.

**Theorem.** There is a rational $E$-torsor of global period $n$ soluble away from $\{p,\ell\}$ with primitive local value at $\ell$ if and only if $[v]=0$ in $C_n$. If so every primitive local value at $\ell$ is obtained. A generator of a principal fractional ideal with explicit group-ring corrections in $M$ gives such a torsor. Writing
$$
 b_n=\log_p [E(\mathbf Q_p)^{\wedge p}/n:
                         \operatorname{loc}_p\operatorname{Sel}_n(E/\mathbf Q)]
$$
as in R2544, one has exactly
$$
                         |C_n|=n\,p^{b_n}|\Sha(E/\mathbf Q)[n]|.     \tag{2}
$$
The relative density of the tested inert $\ell$ giving the zero class is $1/|C_n|$. The same holds if the exact valuation $v_p(\ell+1)=e$ is required. The eventual logarithmic growth rate of (1) is $1+\delta_p$, where $\delta_p$ is the usual primary corank. The direct construction here concerns primitive local value at $\ell$; its value at $p$ can be zero. On the old-point candidates of R2544 the opposite rational Brauer evaluations force a primitive study-place value with the prescribed evaluations.

## The dual of the ideal quotient at every depth

The character dual of (1) is the group of $\Delta$-equivariant homomorphisms from the $p$-inverted class group of $M$ to $R(\bar\psi)$. By class field theory these are the indicated character-valued homomorphisms of the absolute Galois group of $M$, unramified everywhere and zero at the places above $p$. They descend uniquely to $H^1(K,R(\bar\psi))$: the abelian group $\Delta$ contains a Teichmüller scalar acting nontrivially modulo $p$, so $H^1(\Delta,R(\bar\psi))$ and $H^2(\Delta,R(\bar\psi))$ both vanish by the central-scalar identity. This argument retains the full depth when the wild part of $\Delta$ is nontrivial.

At both places of $K$ above $p$, the local inflation kernels also vanish. On the ordinary formal side inertia has the full residual multiplicative character. On the étale side Frobenius acts by the unit root, which is $a_p(E)$ modulo $p$ and is different from one: the Hasse interval for $\#E(\mathbf F_p)$ lies in $(0,2p)$ and this order is divisible by four. Thus each decomposition image contains an element acting by a scalar different from one modulo $p$. Its commutativity gives the required $H^1$ vanishing. A descended class is consequently zero at the $p$-places exactly when its restrictions in $M$ are zero there.

At good places away from $p$, the division field is unramified and the usual cohomological condition is unramifiedness. At the fixed bad places of $K$ the full local $H^1(K_u,E[n])$ vanishes for large $p$: both the local point group modulo $n$ and the dual local torsor group killed by $n$ vanish. Conversely a global class with these strict and ordinary conditions gives, after restriction to $M$, an unramified character split above $p$. Finally the rational representation $E[n]$ is induced from $R(\bar\psi)$ over the index-two subgroup for $K$. Shapiro, or restriction followed by projection to this CM slot, identifies these conditions with the rational usual Selmer condition made zero at $p$. Unramified conditions are preserved at good places away from $p$, and the two $p$-places give the entire rational zero condition. We obtain
$$
            C_n^\vee \simeq S_n^0,\qquad
            S_n^0=\ker\{\operatorname{Sel}_n(E/\mathbf Q)
                                       \to E(\mathbf Q_p)/n\}.
$$
Since $E(\mathbf Q_p)^{\wedge p}\simeq\mathbf Z_p$ and the old rational rank is two, the size of this strict kernel gives (2). The one-sided fields and descent of strict classes used for a different, adjoint norm-ideal construction in [the earlier ordinary calculation](../notes/2026-12-09-an-elliptic-unit-and-one-norm-ideal-for-the-ordinary-adjoint-obstruction-at-every-depth.md) likewise require distinguishing Teichmüller descent from an integral wild projector. Here the ideal being tested is a prime over the actual auxiliary, and (1) allows realization on the original curve.

## Necessity and the local quadratic trace

At a good rational inert $\ell$ one has $a_\ell=0$. If $\ell=-1\bmod n$, rational Frobenius $g$ on $E[n]$ has $g^2=-\ell=1$, and interchanges the CM lines. In particular the prime of $K$ over $\ell$ splits completely in $M/K$, and $M_v/\mathbf Q_\ell$ is unramified quadratic. The rational unramified point group modulo $n$ is cyclic of order $n$. For $z\in S_n^0$, represented by a finite cocycle, evaluation at $g^2$ gives $(1+g)z(g)$. Projection to the $\bar\pi$ slot identifies its value with the Artin evaluation of $[v]$ on the character corresponding to $z$, with the common Frobenius convention. On the plus Frobenius eigenline this projection after $1+g$ is an isomorphism up to a unit: $2$ is invertible and the two slots are interchanged. Thus this evaluation is zero exactly when the rational localization $z_\ell$ is zero.

If a primitive local torsor character at $\ell$ is realized with global period $n$ and support in $\{p,\ell\}$, finite Poitou–Tate forces its functional on every $z\in S_n^0$ to vanish. A primitive character of the cyclic local quotient is faithful, so $z_\ell=0$ for all such $z$. Perfect character duality gives $[v]=0$ in (1). This calculation also gives the density assertion: on the indicated inert progression the single cyclic Frobenius row on the fixed finite marking $S_n^0$ is uniform in its entire dual by the joint linear-field evaluation argument of R2544. Independence persists on conditioning the linear action through level $e+1$ for the exact-valuation version.

## Constructing the rational torsor from an element

If $[v]=0$ in (1), choose fractional ideals $B,D_\sigma$ and $\alpha\in M^\times$ such that, on divisors away from $p$,
$$
          \operatorname{div}(\alpha)= v+n B+
                    \sum_{\sigma\in\Delta}(\sigma-\widetilde a_\sigma)D_\sigma,
            \qquad
          \widetilde a_\sigma\equiv\bar\psi(\sigma)=\tau(\sigma)^{-1}\pmod n .
                                                                    \tag{3}
$$
This is exactly the ideal-class definition of the quotient. It does not require $v$ itself to be an $n$th power in the full class group. Form the finite class
$$
                     \operatorname{cor}_{M/\mathbf Q}
                              \big(w_*\kappa_n(\alpha)\big).
$$
For every good place away from $p$ its singular residue depends linearly on the valuation divisor of $\alpha$: the local map is residue multiplied by $w$ followed by the local corestrictions. On arbitrary divisors this defines the same linear trace map to all singular values. First tracing to $K$, replacing any divisor by $\sigma D$ multiplies this map by $\tau(\sigma)^{-1}$, since pulling its coefficient back by $\sigma^{-1}$ replaces $w$ by $\tau(\sigma)^{-1}w$. Consequently every correction term in (3) has zero singular trace at every such place, before tracing from $K$ to $\mathbf Q$. Multiples of $n$ also disappear. Units yield unramified local finite classes, hence zero local Weil–Châtelet values at good places.

The contribution of the sole remaining $v$ at $\ell$ is the unramified quadratic trace on tame coefficients, $(1+\operatorname{Fr}_\ell)w$ on $E[n](-1)$. It has exact order $n$, since its two summands lie in the opposite CM slots and each is primitive in its own slot. At every rational bad place of $E$ the local Weil–Châtelet group has trivial large-$p$ part as used above. Thus the resulting actual torsor has the indicated support and period, with no condition needed on the prime divisors of the correcting ideals. A global unit multiple matches any chosen primitive singular value at $\ell$.

For $n=p^e$ tending through one fixed ordinary study prime, $b_n$ stabilizes to the index valuation of the compact localization, by the finite-image argument of [R2544](../notes/2026-12-12-genuine-two-place-genus-one-splitting-at-the-sharp-period-and-the-exact-price-of-the-index.md). The finite reduced primary group likewise stabilizes in the size formula after removal of the factor $p^{e\delta_p}$. Hence
$$
                \lim_{e\to\infty}\frac{\log_p |C_{p^e}|}{e}
                                   =1+\delta_p.
$$
An upper rate strictly below three for infinitely many ordinary $p$ on one fixed original curve would therefore suffice by parity. The single-ideal realization supplies no such horizontal upper rate on its own.