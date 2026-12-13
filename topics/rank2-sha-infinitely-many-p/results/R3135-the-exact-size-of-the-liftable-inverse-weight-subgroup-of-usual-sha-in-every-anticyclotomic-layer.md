# R3135 — The exact size of the liftable inverse-weight subgroup of usual Sha in every anticyclotomic layer

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-the-exact-size-of-the-liftable-inverse-weight-subgroup-of-usual-sha-in-every-anticyclotomic-layer.md)。以下保留全部证明正文。

# The exact size of the liftable inverse-weight subgroup of usual Sha in every anticyclotomic layer

Let $A=E_{225}$, $K=\mathbf Q(\sqrt{-3})$ and let $p=\pi\bar\pi$ be a sufficiently large split prime on the strong old ray. Use the genuine tame holomorphic point character $\Phi=\Phi_{B,1}$ of [the two-axis comparison](../notes/2026-12-13-the-exact-interchange-of-the-two-original-selmer-conditions-at-every-inverse-weight-wild-character.md). Let $K_n/K$ be the anticyclotomic extension of degree $p^n$. Put
$$
 \rho=\Phi/\bar\psi_A,\qquad
 \rho((\beta))=\langle\beta/\bar\beta\rangle,\qquad \gamma=1+p.
$$
Choose the generator $\tau$ of $\operatorname{Gal}(K_\infty/K)$ with $\rho(\tau)=\gamma$; write $\tau$ also for its finite image. The principal-unit quotient of the two split factors by diagonal units identifies $\rho$ with an isomorphism onto $1+p\mathbf Z_p$. Here the class number is one and the old global units have prime-to-$p$ order. Put $m=n+1$.

Consider the image
$$
 B_n=\operatorname{im}\left(
 \operatorname{Sel}_{p^m}(\Phi/K_n)[\tau-\gamma]
       \longrightarrow \Sha(\Phi/K_n)[p^m]\right).                    \tag{1}
$$
These are groups on the chosen full-order CM coefficient component. The kernel in (1) is taken on the entire usual finite Selmer group before mapping to the usual Tate–Shafarevich group. Define $b_m$ by the localization index of $\operatorname{Sel}_{\bar\pi^m}(A/K)$ in its usual local Kummer group at $\bar\pi$, a free $\mathbf Z/p^m$ line: the index is $p^{b_m}$. Then
$$
    |B_n|=|\operatorname{Sel}_{p^m}(A/\mathbf Q)|\,p^{\,2b_m-2m}.       \tag{2}
$$
In particular boundedness of these specified subgroups of finite Tate–Shafarevich groups of rank-one twists detects finiteness of $\Sha(A/\mathbf Q)[p^\infty]$ when the original rational rank is two.

## Integral descent at the moving thickness

Write $S_m=A[\bar\pi^m]$. On $G_{K_n}$ the two lattices after reduction modulo $p^m$ give the same character since $(1+p)^{p^n}\equiv1\bmod p^{n+1}$. The identification on $G_{K_n}$ changes the quotient group action by $\rho$. Thus restriction on $S_m$ identifies the Selmer group over $K$ with the exchanged conditions (full at $\pi$, zero at $\bar\pi$) with the entire $[\tau-\gamma]$ of the finite $\Phi$-Selmer group in (1).

Here are the local details at this thickness. Both $S_1$ and its Tate dual have vanishing invariants at the two primes over $p$, also over $K_n$. Indeed the extension is totally ramified of $p$-power degree, whereas the nontrivial residual étale Frobenius and the nontrivial prime-to-$p$ inertia of the connected line persist. Inflation-restriction gives the global isomorphism onto the twisted invariants and local injectivity at the two primes. The local integral first cohomology is free over $\mathbf Z_p$ of rank equal to the degree of the local field, with reduction modulo $p^m$ equal to the full finite first cohomology. For both lifts one CM place has full finite condition by its tangent dimension and the other has zero. For $\Phi$ those conditions are full at $\pi$, zero at $\bar\pi$; for $\bar\psi_A$ they are reversed. These assertions hold after base change to $K_n$ as well. At places away from $p$ the common condition is unramified, including the prime-to-$p$ old inertia as in the two-axis comparison. The tower is unramified there, so the condition is detected after restriction. This proves the asserted integral descent.

## Two axes over the whole finite coefficient ring

Put $R=\mathbf Z/p^m$. Impose the common old conditions over $K$, allow the entire local first cohomology at the two places over $p$, and denote the resulting localization image by $W_m\subset R^2$. Poitou–Tate, complex conjugation and the Weil pairing give $W_m=W_m^\perp$ for a perfect symmetric pairing with the two axes isotropic. This is the integral version of the two-axis proof: the dual of $S_m$ is its conjugate, the old local Kummer conditions annihilate the corresponding dual old conditions, and the two local invariants are exchanged under conjugation. The self-pairing in coordinates is $2dxy$ for a unit $d\in R$.

In fact $W_m$ is a rectangle of coordinate ideals. Write $p^aR$ for its first projection. If $a<m$, select a vector in $W_m$ with first coordinate of valuation $a$. Its self-pairing forces its second coordinate into $p^{m-a}R$. Pairing it with every other vector of $W_m$ then forces every second coordinate into $p^{m-a}R$. The inclusion in $p^aR\oplus p^{m-a}R$ is equality because both groups have order $p^m$, by self-annihilation. If $a=m$, equality with $0\oplus R$ follows from the same order. In particular
$$
 W_m=p^{m-b_m}R\oplus p^{b_m}R.                                      \tag{3}
$$
Indeed the full ordinary $\bar\pi$-local image is the intersection with the second axis; (3) also shows that it equals the entire projection onto that axis.

Both Selmer groups are inverse images of their respective axes in the same relaxed group. The ratio of the size of the exchanged group to the size of the usual one is thus $p^{2b_m-m}$. Restriction and conjugate exchange over the quadratic extension identify the latter size with $|\operatorname{Sel}_{p^m}(A/\mathbf Q)|$.

## Removing the whole Mordell–Weil contribution

The $\mathbf Q_p$-linear Mordell–Weil representation for $\Phi/K_n$ is the regular representation of $\langle\tau\rangle$. Indeed after extension of scalars each character occurs exactly once: the corresponding finite twists are precisely the holomorphic rank-one characters of the inverse-weight point calculation. Their simple zeros and the rank-one theorem give coefficient rank one and finite usual group. Rational induction also proves that the $\Phi$ component over $K_n$ has finite usual Tate–Shafarevich group. There is no $p$-torsion in the chosen point component since there are no residual local invariants. Write $M_n$ for its integral completed point lattice. On this actual lattice
$$
 v_p\det(\tau-\gamma)=v_p\big((1+p)^{p^n}-1\big)=n+1=m.                \tag{4}
$$
Every integral elementary divisor of this operator has valuation between zero and $m$, with total $m$. Its kernel on $M_n/p^m$ therefore has order exactly $p^m$, for any integral point lattice realizing this rational representation. The Kummer exact sequence shows that this entire kernel is precisely the point contribution removed in (1). Combining (4) with (3) gives (2).

## Growth and the stable localization index

Let $r=\operatorname{corank}_{\mathbf Z_p}\operatorname{Sel}_{p^\infty}(A/\mathbf Q)$, and $F$ its quotient by its maximal divisible subgroup. It is a finite $p$-group. The integer $b_m$ is bounded independently of $m$: a non-torsion point of $A(\mathbf Q)$ has a nonzero local $p$-adic logarithm in $A(\mathbf Q_p)$, and its projection onto the connected $\bar\pi$-component at that place has the same property. This gives a fixed finite index bounding $p^{b_m}$. Reduction of global classes shows that the local images at successive levels are nested after reduction. For $m$ above their common bound, the integers $b_m$ consequently increase to a finite constant $b$. Equivalently $p^b$ is the index of the image of the compact usual $\bar\pi$-Selmer group in the local integral Kummer line: compatible local elements in the eventual image lift by compactness of the inverse system of finite global classes. Since the original local Kummer conditions propagate and there is no global $p$-torsion, the usual finite Selmer groups identify with the corresponding torsion subgroups in the discrete usual Selmer group. Thus eventually
$$
                    |B_n|=p^{(r-2)(n+1)+2b}|F|.                       \tag{5}
$$
If the original primary is finite and the original rational rank equals two, the stable order is $p^{2b}|\Sha(A/\mathbf Q)[p^\infty]|$; the compact Selmer localization defining $b$ then comes from the true rational points. If the original primary is infinite, its positive corank gives $r>2$, and (5) grows without bound in the single specified finite-level weight. The argument gives the liftable subgroup (1); classes annihilated by $\tau-\gamma$ only after passage to the Tate–Shafarevich group can contribute further elements.
