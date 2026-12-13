# R3131 — An integral global-to-local isomorphism for the reference point character on the entire anticyclotomic tower

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-an-integral-global-to-local-isomorphism-for-the-reference-point-character-on-the-entire-anticyclotomic-tower.md)。以下保留全部证明正文。

# An integral global-to-local isomorphism for the reference point character on the entire anticyclotomic tower

Put $C=E_{25}$, $K=\mathbf Q(\sqrt{-3})$ and take any sufficiently large split study prime $p=\pi\bar\pi$ on the strong old ray. Write $K_n$ for the degree $p^n$ layer of the anticyclotomic $\mathbf Z_p$-extension of $K$ and $G_n=\operatorname{Gal}(K_n/K)$. Use the tame inverse-weight holomorphic character of the actual reference row
$$
 \Phi((\beta))=\Omega((\beta))\,\epsilon_B(\beta)^{-1}
                    \beta\,\omega_p(\bar\beta/\beta).
$$
Let $T_\Phi$ be its full-order rank-one local CM lattice at the chosen embedding, with coefficient ring $\mathbf Z_p$. The notation $M_n$ means the corresponding component of the $p$-adic completion of the Mordell–Weil group over $K_n$. Using the same full-order CM model throughout, the following are true at every $n\ge0$:
$$
 \begin{aligned}
 \Sha(\Phi/K_n)[p^\infty]&=0,\\
 M_n&\xrightarrow[\ \operatorname{loc}_\pi\ ]{\ \sim\ }
                 H^1_f((K_n)_\pi,T_\Phi)=H^1((K_n)_\pi,T_\Phi),\\
 M_n&\simeq\mathbf Z_p[G_n].
 \end{aligned}                                                        \tag{1}
$$
The equalities for the usual group refer to this coefficient component. The localization is canonical; a choice of generator is needed for the last display. All sufficiently large $p$ and all finite wild $\chi$ also have trivial entire $\varpi_\chi$-primary group for the individual reference point character $\Phi\chi$ over $K$.

## The strict group at the bottom and in the tower

We use the two actual holomorphic characters of [the common CM point realization](../notes/2026-12-13-every-inverse-weight-value-of-the-genuine-ordinary-point-quotient-is-transcendental-and-both-normalized-rows-are-linearly-independent.md). Since $\epsilon_C=\epsilon_B\Omega^{-1}$, the residual representation of $\Phi$ is
$$
 S=C[\bar\pi],\qquad
        \Phi((\beta))/\bar\psi_C((\beta))=\langle\beta/\bar\beta\rangle.
                                                                    \tag{2}
$$
The rank-zero curve $C/\mathbf Q$ has finite usual Tate–Shafarevich group, so that $\operatorname{Sel}_p(C/\mathbf Q)=0$ after omitting a fixed finite set. Restriction to $K$ and exchange of its two CM components by conjugation give $\operatorname{Sel}_{\bar\pi}(C/K)=0$. In particular the subgroup with the ordinary old conditions and strict zero localization at both primes above $p$ is zero. Applying [the two-axis comparison](../notes/2026-12-13-the-exact-interchange-of-the-two-original-selmer-conditions-at-every-inverse-weight-wild-character.md) to $C$ shows that the residual Selmer group for $\Phi$ has dimension one. The same comparison for $\Phi\chi$ gives dimension one for every wild $\chi$, since each reduction agrees with (2). The Mordell–Weil rank of each such component is one by the sign-minus simple zero and the rank-one theorem as in that comparison. Its Kummer sequence proves the last assertion of the theorem.

The tower is unramified outside $p$ and totally ramified at each of its two primes. This follows from the principal-unit quotient of the two split factors by the diagonal units and class number one. At either completion above $p$, the residual invariants of $S$ and of $S^\vee(1)$ still vanish over every $K_n$. The nontrivial residual inertia of the connected character has prime-to-$p$ order, and the nontrivial Frobenius of the étale character remains nontrivial under this totally ramified base change. Thus the finite local residual condition for $\Phi$ over $K_n$ is full at $\pi$ and zero at $\bar\pi$, by its CM type. At $\pi$ the dimension of the full first cohomology is $p^n$, by the local Euler characteristic. At the other places the condition is unramified, with the same description at potentially good old places as in the two-axis comparison.

Let $U_n$ denote the residual Selmer group strict at both $p$-places, with the same old conditions. Then restriction gives $U_n^{G_n}=U_0$. Indeed $H^0(K_n,S)=0$, so global inflation-restriction is an isomorphism onto invariants. Local restriction at $p$ is injective for the same reason. At every other finite place the unramified condition is detected after this unramified base change because the inertia group is unchanged. The identical reasoning applies to the full-at-$\pi$, zero-at-$\bar\pi$ Selmer condition. Since $U_0=0$ and every nonzero finite module over $\mathbf F_p[G_n]$ has nonzero invariants, $U_n=0$. In particular localization at $\pi$ injects the entire residual $\Phi$-Selmer group over $K_n$ into a space of dimension $p^n$.

## Filling the entire local group by global points

The rational Mordell–Weil rank over $K_n$ in the chosen CM component is $p^n$. Indeed induction from $K_n$ and the character decomposition of the regular representation split its scalar extension into the components $\Phi\chi$ for $\chi\in\widehat G_n$. This is a characteristic-zero decomposition up to isogeny. Each character has coefficient rank one by the preceding simple-zero argument. In particular the global mod-$p$ Kummer image already has dimension $p^n$, and there is no global torsion on this component by the vanishing of the residual invariants. The injection just proved must be an isomorphism onto the entire local first cohomology. Kummer gives the first formula of (1). The integral local first cohomology is free of rank $p^n$ with reduction equal to its residual first cohomology, since the dual has no residual invariants. It is all finite by the de Rham tangent dimension. The integral localization of $M_n$ is thus an isomorphism by reduction and Nakayama's lemma. This proves the second formula.

For the last assertion, the invariants of $M_n/p$ under $G_n$ have dimension one by the restriction assertion for the $\Phi$ condition. A finite module over $\mathbf F_p[G_n]=\mathbf F_p[t]/(t^{p^n})$ has one invariant dimension for each nonzero cyclic summand. Here its dimension is $p^n$, so it is a free rank-one module. Lift a generator to $M_n$ and apply Nakayama to obtain a surjection $\mathbf Z_p[G_n]\longrightarrow M_n$. Both sides are free of the same $\mathbf Z_p$-rank, which proves the isomorphism. Moreover the trace $M_n\longrightarrow M_m$ is onto at every lower layer. The trace of a regular integral module generates its subgroup fixed by $\operatorname{Gal}(K_n/K_m)$ over $\mathbf Z_p[G_m]$, and restriction identifies this fixed subgroup with $M_m$ by Galois descent of points and flatness of $\mathbf Z_p$.

The theorem describes the global and local lattices containing the reference point logarithm. A separate primitivity calculation is needed for a specified Heegner point to generate this free module. In the original $E_{225}$ row the strictly localized residual group can already be nonzero at the bottom; the injection used in (1) does not automatically hold there.
