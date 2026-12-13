# R3323 — Two independent Arakelov torsion classes from the original rational basis and the exact order of the original graph in the Arakelov class group

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-two-independent-arakelov-torsion-classes-from-the-original-rational-basis-and-the-exact-order-of-the-original-graph-in-the-arakelov-class-group.md)。以下保留全部证明正文。

# Two independent Arakelov torsion classes from the original rational basis and the exact order of the original graph in the Arakelov class group

For $A:y^2=x^3+225$ fix $P_1,P_2\in A(\mathbf Q)$ giving a basis up to finite index. Let $p=\pi\bar\pi$ be sufficiently large on the strong split ray, $N=p^b$, $B=K(A[\pi^b])$, $F=K(A[N])$, and choose a generator $S$ of $A[\pi^b]$. Use the three genuine multiplicative inputs from the [Miller product theorem](../notes/2026-12-13-one-cyclotomic-miller-product-of-the-original-graph-and-two-fixed-rational-point-values-give-the-same-unramified-kummer-radical.md): the two single evaluations
$$
                 w_i=m_S(P_i;H')\in B^\times
$$
with fixed rational shift $H'$, and the cyclotomic product $U=U_{p,b}\in F^\times$ from one original graph point. For an element $w$ with all its finite valuations divisible by $N$, write
$$
             \mathfrak d_N(w)=\bigl[(1/N)\widehat{\operatorname{div}}(w)\bigr]
                              \quad\text{in }\widehat{\operatorname{Pic}}^0 .
$$
Here one divides the whole principal Arakelov divisor, using its ordinary integral valuations and its usual real logarithmic entries. At the finite places the resulting divisor must be integral. This gives a torsion class of exponent dividing $N$.

For every $b$, **both individual inputs** $w_i$ have integral divided finite divisors, including at the two study places. They satisfy
$$
      \langle\mathfrak d_N(w_1),\mathfrak d_N(w_2)\rangle
          \simeq(\mathbf Z/N)^2
                 \quad\text{in }\widehat{\operatorname{Pic}}^0(\mathcal O_B)[N].
                                                                            \tag{1}
$$
The Galois group $\operatorname{Gal}(B/K)$ acts on this subgroup by the single scalar character on $S$. At $b=1$, the two *explicit ordinary* fractional ideals $(w_i)^{1/p}$ in $B$ give at least one nonprincipal ideal class of exact order $p$ in this same character. Thus one always has an actual ideal-class witness from the fixed rational basis at the tame layer, without any prior assumption about the usual primary.

For the original graph the exact answer in the degree-zero Arakelov class group of $F$ is
$$
                  \operatorname{ord}\mathfrak d_N(U)
                          =p^{\max(0,b-\nu_p)}.                          \tag{2}
$$
In particular finiteness of the whole usual primary is equivalent to the integral divided Arakelov divisor of (at least) one of the original products being nonprincipal. This retains the archimedean metrics in addition to the ordinary ideal class. No nondegeneracy hypothesis on a $p$-adic height pairing is used.

## Integrality and independence of both basis classes

The evaluation at $S$ is the Kummer class of $P_i$ paired by the Weil pairing, so it depends only on its opposite $\bar\pi$ coefficient. At a good finite place, including one of residue characteristic $p$, $A$ has an abelian scheme over the local ring. Both $P_i$ and $S$ extend to sections by properness. The $[N]$-division scheme of $P_i$ is a finite flat torsor, and pairing its group scheme with the integral dual section $S$ gives a flat $\mu_N$-torsor. Its generic class is the stated Miller evaluation. By the flat Kummer sequence over the local discrete valuation ring the class has a unit representative, since the Picard group of the local ring is zero. Thus the valuation of the specified $w_i$ is divisible by $N$. At the fixed bad places, multiplication by $p$ is surjective on $A(K_v)$ for all sufficiently large $p$ by the component group, nonsingular reduction and formal group. Base change to $B$ keeps these particular Kummer classes zero. This proves the required local integrality individually.

At the global level the Kummer restrictions of $P_1,P_2$ on their $\bar\pi$ component to the absolute commutator $G_{K^{\rm ab}}$ give a surjection onto $\mathbf Z_p^2$. Indeed a nonzero mod-$p$ linear combination is nonzero in $H^1(K,A[\bar\pi])$ by the CM Mordell–Weil basis and saturated Kummer injection. It cannot become zero on the commutator: $H^1$ of the abelian quotient with that nontrivial residual scalar action is zero. Thus the image modulo $p$ is the full plane; the closed integral image is full by Nakayama. Pairing with $S$ then gives two independent classes of order $N$, even after restriction to $K^{\rm ab}$ on the Galois side, where the torsion coefficients are constant. In particular they are independent in $B^\times/B^{\times N}$. Equivariance and bilinearity of evaluation show that the action on them is the scalar by which $\sigma$ acts on $S$.

For any number field $D$, the kernel of the divided Arakelov divisor map on these virtual units modulo $N$th powers is exactly the image of $\mu(D)$. In fact if $(1/N)\widehat{\operatorname{div}}(w)=\widehat{\operatorname{div}}(v)$ for $v\in D^\times$, then $w/v^N$ has zero valuations and absolute value one at every archimedean embedding. It is a root of unity, by Kronecker. The converse is immediate. The order of $\mu(B)$ is prime to $p$: by CM reciprocity the other torsion coordinate can realize an arbitrary unit while fixing $B$, and the determinant acts on $\mu_N$. Thus the kernel vanishes over $B$, proving (1).

At $b=1$ the rational unit representation of $\operatorname{Gal}(B/K)\simeq(\mathbf Z/p)^\times$ is the regular representation minus the trivial one, by Dirichlet and the single archimedean place of $K$. Since $p$ is prime to this group order, integral $p$-adic idempotents split off each character. In the particular nontrivial character on $S$, the kernel of the forgetful map from divided Arakelov classes to ordinary ideal classes is at most one-dimensional over $\mathbf F_p$. Indeed if the divided finite ideal is principal, dividing $w$ by the $p$th power of a generator leaves a unit. The indicated character of $\mathcal O_B^\times/\mathcal O_B^{\times p}$ has dimension one, and roots of unity have order prime to $p$. The two-dimensional span in (1) therefore has ordinary ideal-class image of dimension at least one. This argument concerns the actual ideals of the two displayed evaluations; it does not identify the kernel with the strict logarithmic relation.

## The original product and the root of unity issue

The original class in $F^\times/F^{\times N}$ has order $p^{(b-\nu_p)_+}$, and all of its powers are locally $N$th powers at the study places by the Miller product theorem. Although $F$ contains $\mu_N$, these two facts give the same order in the Arakelov group. To see this, at a place of $F$ over the connected study place the local absolute ramification index is $\varphi(N)$: the étale CM line is unramified by ordinary reduction, and on the connected line inertia is the cyclotomic action on level $N$, by the determinant. The local field contains $\mu_N$ but not $\mu_{p^{b+1}}$, by the ramification degree of that cyclotomic extension of $\mathbf Q_p$ and $K_\pi=\mathbf Q_p$. A root of unity in $F$ that is a local $N$th power at this place consequently has trivial $p$-part. Indeed an $N$th root of a root of unity is itself a root of unity. Roots of unity of prime-to-$p$ order are global $N$th powers. Thus the cyclic subgroup generated by $[U]$ meets the possible Arakelov kernel trivially, proving (2).

The equality of radicals in the Miller theorem also gives the equality of the corresponding cyclic Arakelov subgroups after extension from $B$ to $F$ and multiplication of the reference strict combination by $p^{\min(b,\nu_p)}$. At a given prime a nonzero original class is a multiple of the strict combination of the two inputs in (1). The explicit nonprincipal tame ideal guaranteed above can come from a different linear combination.
