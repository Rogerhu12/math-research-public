# R1758 — The one-sided ray field and the two-point quotient of its full trace kernel

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-the-one-sided-ray-field-and-the-two-point-quotient-of-its-full-trace-kernel.md)。以下保留全部证明正文。

# The one-sided ray field and the two-point quotient of its full trace kernel

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, and let $p$ be sufficiently large. Write $O=\mathcal O_{K,\mathfrak p}$ at a chosen coefficient prime, unramified over $\mathbf Z_p$. At split $p$ use the chosen idempotent. Put $D=\Sha(E/K)[\mathfrak p^\infty]$, let $d$ be its $O$-corank, let $b_i$ be the lengths of the nonzero cyclic factors modulo its divisible subgroup, and put $r=2+\dim_{O/p}D[p]$. The CM decomposition by rational points and their $J=[\sqrt{-3}]$ multiples identifies these dimensions and Smith lengths with those of the original rational curve. The point directions have $O$-rank two.

Choose a depth $a$ and a conductor $q=\mathfrak q\bar{\mathfrak q}$ from the [full split pencil](../notes/2026-12-10-the-full-split-ray-pencil-and-the-integral-galois-lattice-of-a-single-marked-value.md), allowing the [ordinary coefficient case](../notes/2026-12-10-the-ordinary-coefficient-primes-and-the-simultaneous-horizontal-readings.md). Take the cyclic quotient supported at $\mathfrak q$ alone. Let $k_j/K$ be its degree $m=p^j$ subfield, $1\le j\le a$, and $\sigma$ a generator. The argument also works for each other cyclic quotient on this selected pencil. The extension is unramified at $p$ and residual Frobenius at the primes over $q$ has no fixed vector. The nontrivial primitive trace factors have rank zero and elementary primary group of $O$-length $r$ at each step. Define the full trace kernel and the action
$$
 H_j=\ker(\operatorname{Res}_{k_j/K}E\longrightarrow E),\qquad
 C_j=\Sha(H_j/K)[\mathfrak p^\infty],\qquad Y=\sigma-1.
$$
Then $C_j\simeq(O/p^j)^r$ and $YC_j[p]=0$. Its canonical subgroup $C_j[Y]$ is the full $\mathfrak p^j$-Selmer group of $E/K$. The norm boundary gives precisely its original point subgroup $P_j$, free of rank two over $O/p^j$. The induced map
$$
                        Y:C_j/P_j\longrightarrow P_j^\perp
$$
between free modules of equal rank $r-2$ has kernel $D[p^j]$. Its Smith exponents are $\min(b_i,j)$ and $d$ additional copies of $j$, with $j$ denoting a zero entry. At split $p$, the target denotes the annihilator under the duality with the point subgroup on the conjugate coefficient component. Thus at any one-sided witness a nonzero determinant at some depth implies finiteness of the original primary, and if $d=0$ the determinant is nonzero at every $j>\sum_i b_i$.

## The first two layers inside the full kernel

Use the multiplicity lattice $I_m=\ker(\mathbf Z[C_m]\to\mathbf Z)$. Its reduction is the augmentation ideal in $(O/p)[Y]/Y^m$, with $E[p]$ or its marked component as residual coefficient. All subquotients of the $Y$-flag have zero global invariants by the nontrivial old inertia scalar on each successive copy of the original residual module. Both $H_j$ and its dual have rank zero and finite primary by the rational primitive-factor isogeny. Therefore $C_j[p]=\operatorname{Sel}_p(H_j/K)_{\mathfrak p}$.

The bottom two layers have action $(u,v)\mapsto(gu,gv+\xi(g)gu)$ for the reduced character $\xi$ of the chosen quotient. The finite first-order obstruction on the pencil gives no nonzero lift from the bottom through these layers. To apply it inside $H_j[p]$, a cohomology class killed by $Y^i$ lifts uniquely to $\ker(Y^i,H_j[p])$: inclusion of $\operatorname{im}Y^i$ is injective on global $H^1$ because its quotient has no invariants, and the same vanishing gives uniqueness of the lift. The inverse image of the local finite condition on a flag submodule is its own finite condition. At $p$ all the flag sequences extend to finite flat groups, since after unramified base change they are constant flags of copies of $E[p]$. Flat $H^1$ of a finite flat group over the local integers injects in generic $H^1$ by properness of torsors. Apply this fact to the quotient, and use equality of integral and generic $H^0$ on it, to get the inverse-image statement. At good unramified primes away from $p$ it follows by restricting cocycles to inertia, which acts trivially. At old bad primes and the conductor primes the successive residual local $H^1$ groups vanish by local Euler characteristic and duality. Thus the two bottom local conditions coincide with those of the primitive obstruction.

If some class of $C_j[p]$ were not killed by $Y$, multiplication by a power of the nilpotent $Y$ would give a finite class killed by $Y^2$ with nonzero image under $Y$. It would lift a nonzero bottom class against the nonsingular obstruction. Hence $YC_j[p]=0$. Its residual dimension is exactly $r$, since the entire finite bottom space injects.

## Length and exponent

For $j>1$ the natural projection induces an exact sequence of integral lattices
$$
 0\longrightarrow\ker(\mathbf Z[C_{p^j}]\to\mathbf Z[C_{p^{j-1}}])
   \longrightarrow I_{p^j}\longrightarrow I_{p^{j-1}}\longrightarrow0.
$$
The left lattice gives the primitive factor $A_j$. This sequence and its dual give exact sequences of abelian varieties with connected kernels. The norm $H_j\to H_{j-1}$ is surjective on local $p$-completions. At good unramified places the sequence becomes a split sequence of sums of elliptic curves after unramified extension, and smoothness and Lang's theorem for the connected kernel give surjectivity on integral points. At the remaining conductor and bad primes $H^1(K_v,A_j)[p^\infty]=0$ by dévissage of its $p$-torsion. The kernel of $C_j\to C_{j-1}$ is therefore exactly the primary of $A_j$, since the rational points of $H_{j-1}$ have zero $p$-completion. The map onto $C_{j-1}$ is surjective by perfect finite Cassels–Tate duality: its dual is injective because $A_j^\vee(K)$ also has zero $p$-completion. Starting with $H_1=A_1$ gives $\operatorname{length}_O C_j=jr$.

The dual $H_j^\vee$ is $\operatorname{Res}_{k_j/K}E/E$ by product polarization, for the full diagonal. Multiplication by $\sigma-1$ gives an integral isomorphism from $\mathbf Z[C_m]/\mathbf Z\sum_g g$ to $I_m$. This supplies a perfect pairing with the conjugate coefficient component under which $\sigma$ has adjoint $\sigma^{-1}$. Applying $YC_j[p]=0$ on the dual component gives $YC_j\subset pC_j$ by annihilators. The operator
$$
 N_j(Y)=p^j+\sum_{i=1}^{p^j-1}\binom{p^j}{i+1}Y^i
$$
vanishes on the multiplicity lattice and its group. Each nonconstant term maps into $p^{j+1}C_j$ because $i-v_p(i+1)\ge1$. Thus $p^jC_j=p^{j+1}C_j=0$ by finiteness. Together with its length $jr$ and residual dimension $r$ this proves freeness.

## Points and the rotation

The intersection of the full diagonal with the trace kernel is exactly $H_j[Y]=E[p^j]$. The same is true on finite flat models at $p$ by unramified splitting. Both isogeny Kummer conditions there are the image of the flat cohomology of this group, using Lang's theorem and smooth lifting for the ambient abelian schemes. Elsewhere the conditions are unramified at good unramified places, and residual local $H^1$ is zero at the remaining places. Since the rational points of $H_j$ have no $p$-completion, its isogeny Kummer sequence identifies $C_j[Y]$ with $\operatorname{Sel}_{p^j}(E/K)_{\mathfrak p}$.

A point $P\in E(K)$ lifts for the trace map to the constant tuple with coordinate $P/m$. Its coboundary is exactly the original Kummer cocycle in diagonal $E[m]$. Thus the norm boundary in $C_j[Y]$ is the point subgroup $P_j$. An injected free submodule of $(O/p^j)^r$ which is free over $O/p^j$ is a direct summand by Smith reduction. Hence $P_j$ is a summand and its dual annihilator is free of the asserted rank. Dual points are fixed by $\sigma$, so $\langle Yu,v\rangle=\langle u,(\sigma^{-1}-1)v\rangle=0$ for all such $v$. The kernel of the displayed map is now $C_j[Y]/P_j=D[p^j]$ by the original Selmer exact sequence. Smith reduction gives the claimed exponents, with the empty matrix if $r=2$. The integral marked orbit on this same field has trace-zero index $j(r-1)$ whereas $C_j$ has length $jr$; the former length alone does not determine the rotation on the point quotient.