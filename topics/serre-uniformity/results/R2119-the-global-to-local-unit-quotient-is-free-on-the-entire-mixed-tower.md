# The global-to-local quotient is free on the mixed tower

Let $L=K(\mu_{p^h})M_{h-1}$, $F_1=K(\mu_p)$, $G=\operatorname{Gal}(L/F_1)$ and $R=\mathbf Z_p[G]$ as in [the two-ratio presentation](R2119-two-explicit-ratios-present-the-whole-middle-unit-module.md), with the same hypotheses. Retain just the tame cyclotomic $\omega$ component for $D=\mu_{p-1}$. Use the unique $p$-prime $\mathfrak p$ of each intermediate field $A$, and put
$$
      U(A)=(\mathcal O_A^\times\otimes\mathbf Z_p)^\omega,\qquad
      W(A)=(\mathcal O_{A,\mathfrak p}^{\times,\wedge p})^\omega
$$
using the pro-$p$ completion of the units of the completed local field in the second expression. Let $c$ induce the nonidentity automorphism on $K$, fix $\mu_{p^h}$ and act by a reflection on the anticyclotomic extension.

**Theorem (proved).** Localization is a split injection over $R$ and fits into
$$
                0\longrightarrow U(L)\longrightarrow W(L)
                   \longrightarrow R\longrightarrow0 .             \tag{1}
$$
On the last term $c$ can be taken to act on coefficients trivially and on group elements by conjugation, inverting the anticyclotomic coordinate alone. A splitting can respect this action. The same assertion with $\mathbf Z_p[G/B]$ in place of $R$ holds at every $A=L^B$, with the involution when $B$ is stable. Thus the localization is primitive on the entire tame module including roots of unity. In particular no nonzero Kummer class modulo $p^j$ represented by an ordinary unit in this component can vanish at the unique $p$-prime, for any $1\le j\le h$.

## 1. Localization at the bottom

On the $c$-minus part, localization at $F_1$ is an isomorphism by [the middle-depth theorem](R2119-the-ordinary-unit-line-through-the-entire-attained-cartan-depth.md). This applies also in [the allowed pole family](R2119-one-full-doubled-field-and-one-count-with-unrestricted-deep-pole-support.md), since the bottom unit line there is ramified at $p$. Explicitly the completed global and local $\omega\epsilon_K$ lattices are torsion free of rank one, and a primitive global radical is nonzero in the local lattice modulo $p$. The global plus part is precisely $\mu_p$ by Dirichlet and complex conjugation. The local plus part has this same torsion and free rank one by the local logarithm over $\mathbf Q_p$ and the normal basis theorem. Thus localization is injective at $F_1$ with cokernel $\mathbf Z_p$ in the plus part.

## 2. Norms and coinvariants

For each subgroup $B\subset G$, the norms are isomorphisms
$$
                 U(L)_B\longrightarrow U(L^B),\qquad
                 W(L)_B\longrightarrow W(L^B).
$$
The first is the Tate vanishing from the two-ratio presentation. For the second, work first across a cyclic step. The norm kernel on local multiplicative groups is the generator difference by Hilbert 90. The norm cokernel is the relative Galois group by local class field theory, on which $D$ acts trivially since $D$ commutes with $G$. Passing to the $\omega$-component kills both this cokernel and the valuation terms. These assertions pass to the completed units: after removing prime-to-$p$ torsion, local units are finite free $\mathbf Z_p$-modules up to finite $p$-torsion; equivalently apply the integral tame projector to their pro-$p$ factors. To see the kernel statement directly, the generator difference applied to an element of nonzero valuation can first be multiplied in additive notation by $|D|-\sum_{\delta\in D}\delta$, killing the valuation and acting by a $p$-adic unit on the desired component. The norm image on the component is closed and its cokernel is trivial by the same projector. Composition across cyclic steps proves the general case.

## 3. A rank argument

Let $Q$ be the cokernel of localization at $L$, without assuming injectivity. By right exactness of coinvariants and §2, $Q_G$ is the bottom cokernel, hence $\mathbf Z_p$. A lift of a generator can be chosen fixed by $c$ by averaging. Nakayama gives a surjection $R\to Q$ using this lift. But
$$
   \operatorname{rank}_{\mathbf Z_p} W(L)=2|G|,\qquad
   \operatorname{rank}_{\mathbf Z_p} U(L)=|G|
$$
by the local normal basis theorem and the complex-place count of the two-ratio presentation. Thus the rank of $Q$ is at least $|G|$, forcing the surjection to be an isomorphism. The localization kernel is finite, and hence zero because torsion units embed in the local field. This proves (1). Lift the free generator again, now to $W(L)$, averaging under $c$ to obtain the claimed splitting. Taking $B$-invariants gives the assertion below, since $R^B$ is the free $\mathbf Z_p[G/B]$ module on the sum over $B$.

The same argument gives a class field interpretation. In the tame $\omega$ part of the Galois group of the maximal abelian pro-$p$ extension of $L$ unramified away from $p$, the inertia image is a free $R$ of rank one. The quotient by this image is precisely [the mixed class module](R2119-the-entire-mixed-class-module-and-its-mandatory-growth.md). This is the inverse limit of the ray class exact sequences, with the image of the ordinary units replaced by its closure, which is the image of $U(L)$ on this component.
