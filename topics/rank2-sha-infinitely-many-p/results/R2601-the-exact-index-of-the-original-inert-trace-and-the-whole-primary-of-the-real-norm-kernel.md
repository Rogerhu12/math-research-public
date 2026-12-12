# R2601 — The exact index of the original inert trace and the whole primary of the real norm kernel

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-the-exact-index-of-the-original-inert-trace-and-the-whole-primary-of-the-real-norm-kernel.md)。以下保留全部证明正文。

# The exact index of the original inert trace and the whole primary of the real norm kernel

Let $A:y^2=x^3+225$, $B:y^2=x^3+2025$, $C:y^2=x^3+25$, $K=\mathbf Q(\sqrt{-3})$. Take $p$ sufficiently large of either type, $q\equiv-1\bmod120$ prime, $p\mid q+1$, and suppose $Q=(-9,36)$ has nonzero image in $B(\mathbf F_q)/p$. Let $F_q/K$ be the degree-$p$ ring class field factor at $q$, $D$ its degree-$p$ reflection field over $\mathbf Q$, and
$$
           V=\ker\left(\operatorname{Res}_{D/\mathbf Q}A
                                  \longrightarrow A\right).
$$
This is the connected kernel of the point norm. Let $T_A$ be the original integral single trace on $A$ from the $C$-source in [the free two-inert module](../notes/2026-12-12-a-free-two-inert-companion-module-and-the-specialization-of-its-actual-quotient-on-one-primitive-axis.md). Put $X=\sigma-1$ for a generator over $K$. Use the **uncapped** index
$$
       \nu_A=\sup\{i:T_A\in X^i(V(K)\otimes\mathbf Z_p)\},
$$
where $V_K$ is the norm kernel for $F_q/K$. The fixed normalizations are units here. We write $\nu_A=\infty$ in the torsion case.

**Theorem.** The following are equivalent:
$$
  T_A\ \text{is nontorsion}\quad\Longleftrightarrow\quad
  \operatorname{corank}_{\mathbf Z_p}\operatorname{Sel}_{p^\infty}
                                  (V/\mathbf Q)=p-1 .             \tag{1}
$$
In this case
$$
  \operatorname{rank}V(\mathbf Q)=p-1,\qquad
  \boxed{\ \log_p|\Sha(V/\mathbf Q)[p^\infty]|=2\nu_A.\ }          \tag{2}
$$
In particular the entire indicated primary is finite. If the finite row of $q$ on the residual rational Selmer group of $A$ is nonzero, then in this case
$$
        \dim_{\mathbf F_p}\Sha(A/\mathbf Q)[p]\le 2\nu_A .         \tag{3}
$$
If $\nu_A<p-1$, the length in (2) equals $2(p-1-L)$, where $L$ is the saturated orbit length of [the pure trace theorem](../notes/2026-12-12-polynomial-excess-over-half-the-residual-orbit-for-pure-prime-degree-traces-of-the-original-cm-points.md). This identifies the full arithmetic cost of the missing orbit length. No analytic minimality assumption or bound on the size of $q$ is needed in (1)–(3).

## The single primitive complex

Use the compact transverse complex at $q$ on one CM line over $S_0=O[\zeta_p]$, $O$ the corresponding unramified CM ring. Write $M$ for its alternating differential, $H=\ker M$, $d=\operatorname{rank}_{S_0} H$, and $t$ for the $S_0$-length of the torsion of $\operatorname{coker} M$. By [integral transverse duality](../notes/2026-12-12-alternating-integral-transverse-complexes-and-full-angular-tangents-after-any-even-number-of-inert-changes.md) its residual size is odd, so $d\ge1$. The two slots for split $p$ have the same invariants by complex conjugation and label inversion. In each slot $X$ is a uniformizer. All lengths below in this ring assign value one to $X$.

We detail the identification with $V$. The lattice of $V_K$ is the augmentation ideal in the permutation lattice tensored with the Tate module of $A$. That ideal is the norm quotient by multiplication by $X$. At $q$ the rational local complex is acyclic and the transverse subcomplex realizes all integral local degree-one cohomology, by the local model with regular $X$ of [the two-place division calculation](../notes/2026-12-12-integral-division-at-inert-auxiliaries-and-the-exact-two-place-mixed-cm-moment-at-every-depth.md). The other finite conditions are the usual ones as in the free two-inert module proof. Hence $H$ is the corresponding part of the compact usual Selmer group of $V_K$. In particular its completed point subgroup is saturated over $\mathbf Z_p$ and over $S_0$; $X^{p-1}$ is $p$ times a unit.

Under compact duality the terminal module is the dual of the usual discrete Selmer group of the dual lattice, up to the coefficient duality. More explicitly the scalar dualizing lattice for $S_0$ is its inverse different, free of rank one over this DVR. The local conditions on the discrete dual are annihilators of the compact ones, including the zero discrete condition at $q$. Global torsion invariants vanish by the permutation embedding, or for the dual by the isomorphism below, so the ordinary degree-two identification follows by Poitou–Tate. The dual abelian variety over $K$ is the quotient of $\operatorname{Res}_{F_q/K}A$ by the diagonal $A$. The map $\sigma-1$ gives an isomorphism of this quotient with $V_K$: its kernel on the restriction of scalars is precisely the diagonal scheme, and its image is the connected norm kernel, as seen after splitting the permutation factors. Thus counting both slots or a single quadratic unramified slot gives corank $2(p-1)d$ and reduced primary length $2t$ over $K$. Restriction over the quadratic extension identifies the plus group with the rational group at odd $p$, and the CM endomorphism $\sqrt{-3}$ interchanges the two signs isomorphically at $p$. This proves
$$
  \operatorname{corank}\operatorname{Sel}_{p^\infty}(V/\mathbf Q)=(p-1)d,
 \qquad
  \operatorname{length}_{\mathbf Z_p}
        \big(\Sha(V/\mathbf Q)[p^\infty]/\mathrm{div}\big)=t.       \tag{4}
$$

## An unbounded probe of a primitive compact class

For each $b\ge1$ take a fresh inert $\ell\equiv-1\bmod120p^b$ as in the free two-inert module proof. We may require that its finite row on a specified primitive $z\in H$ be a unit, in the following situation. For $d=1$ take a generator, and for $T_A$ nontorsion we can instead take $z$ obtained by dividing $T_A$ by its full local $X$-content. In the latter case the two slot contents agree. Indeed the fixed old reflection calculation of [the real Selmer line](../notes/2026-12-12-a-real-selmer-line-gives-the-exact-alternative-between-point-norms-and-capitulation-of-the-entire-original-primary-group.md), formula (2), transports $T_A$ to a fixed nonzero CM scalar times a translate, by comparison of the fixed point maps. That calculation of the maps uses only the old markings and the conjugate downward line. The size and length hypotheses of that note are unnecessary for the identity, and the scalar and its inverse are units outside fixed exceptions. Also a nonzero rational trace is nonzero in both slots since the rational primitive coefficient algebra $K(\zeta_p)$ is a field. The contents in $H$ and in completed points agree by saturation.

For the row assertion, reduction of a primitive kernel vector modulo $X$ is nonzero in residual transverse Selmer: in a minimal presentation the kernel is saturated in the source. In the rank-one case its image line is stable under conjugation with the conjugate slot, and the same is true for the divided trace by the reflection identity. The two lines for split $p$, or the quadratic line for inert $p$, therefore descend to one rational residual line. This follows by taking the sum of a generator and its conjugate in the split case and by scalar descent in the inert case; on coefficients conjugation sends $X$ to an associate of $X$ and acts by CM conjugation modulo $X$. A sign can also be reversed by $\sqrt{-3}$. The rational class need only be unramified away from a fixed finite set, since the transverse condition at $q$ may allow ramification there.

Now prescribe a nonzero finite value on this line and on the exchanged residual $C$ derivative $x_q$ by the simultaneous Chebotarev argument at the end of the free module proof. It follows that localization of $z$ in the unramified coordinate at $\ell$ is a unit over $S_0/p^b$. Indeed $\ell$ splits in $F_q/K$, its scalar on the CM line is $-\ell=1\bmod p^b$, and the finite coordinate reduces modulo $X$ to exactly the prescribed residual evaluation. In the permutation embedding this is the divided array of that proof: multiplying by $X$ gives the actual finite array. The same choices work in both slots.

## A single border and a comparison at every precision

Over $S_0/p^b$, specialize the two-place transverse differential at $Y=\tau-1=0$ for $\ell$. Up to unit pairs its determinant is that of
$$
                \begin{pmatrix} M & u\\ v & w\end{pmatrix}
                                  \pmod {p^b}.                    \tag{5}
$$
Here $v$ on the integral kernel is unramified localization at $\ell$, and the projection of $u$ to the dual free quotient is the transpose localization for the dual kernel up to local units. This is the single-border version of the cone calculation (5) of the two-place division proof: retain $q$ on its primitive component, append the singular quotient at $\ell$ to the relaxed complex and cancel the identity on its top local term when imposing transversality. The local complexes at $\ell$ have zero differential after specialization, since $F_q$ splits there and $-\ell-1$ vanishes modulo $p^b$. The conjugate duality of the $q$ complex identifies the two free tests, so both are units for the chosen probes when $d=1$.

If $d>1$, (5) has zero determinant at every such precision, by the zero columns in Smith bases for $M$. If $d=1$, expansion along the single zero column and row shows that its valuation truncated at $b(p-1)$ is $\min(t,b(p-1))$ for the probes chosen above. Apply [the divided central value identity](../notes/2026-12-12-the-divided-central-value-identity-for-the-two-inert-companion-points-in-the-entire-norm-quotient.md) and then the actual specialization of the free module theorem. If $T_A=0$ in the completion, both quotient entries at $Y=0$ vanish. If $T_A$ is nontorsion, the primitive row choice shows that $\Theta(X,0)$ has truncated valuation $\min(\nu_A,b(p-1))$ on both slots. Its dagger has the same valuation since inversion preserves the uniformizer ideal. Thus (5) always has truncated valuation
$$
                          \min(2\nu_A,b(p-1))                    \tag{6}
$$
for these choices, with the infinite convention as above. The generator choice is needed only when $d=1$ and the trace vanishes; when both $d>1$ and the trace vanishes any probe detecting $x_q$ suffices.

Letting $b$ grow proves $d=1$ exactly for a nontorsion trace, and then $t=2\nu_A$. The trace generates a rank-one rational space over $K(\zeta_p)$, so over $K$ its point rank is at least $2(p-1)$. Equality of the Selmer corank forces equality of ranks and zero divisible primary corank. This proves (1) and (2) using (4).

Finally, if the original finite row at $q$ is nonzero, the residual transverse group has dimension $s_p-1$ in one slot, with $s_p=\dim\operatorname{Sel}_p(A/\mathbf Q)$, by the same strictness and duality argument. When $d=1$, the Smith list of $M$ has one free factor and $s_p-2$ nonzero torsion factors, each of length at least one. This proves (3) since $A$ has rank two. The orbit assertion follows by reducing the saturated primitive point lattice modulo $p$, where a vector of content $\nu_A<p-1$ has length $p-1-\nu_A$. The comparison leaves open whether that content is zero, or the original usual primary is finite, for infinitely many different $p$.
