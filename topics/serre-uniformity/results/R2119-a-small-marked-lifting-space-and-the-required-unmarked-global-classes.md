# Few full Selmer lifts inside the marking space and a forced unmarked cost

Assume the noncyclic second field, use $i\ge3$, and work on the indicated sibling types of total dimension $w_N$. Keep the notation of [the dihedral vanishing theorem](R2119-a-dihedral-vanishing-theorem-for-the-full-selmer-lifting-obstruction.md). In particular
$$
        F=F_{\mu,i},\qquad F^0=\mu\bar S_{i-1},\qquad U=F/F^0 .
$$
Inside $U$, let $L$ be the subspace having full Selmer lifts over $H_i$ and $L^{\rm mark}$ the subspace having such lifts with restriction to $H_{i+1}$ in $B_{i+1}+\bar S_i$. Here $B_i$ is the space of additive derivatives, with $q$-finite part $F_{C,i}$ at the places over $p$. Write
$$
               s=p^{i-1},\qquad A=s/p,\qquad D=s^3,\qquad n=p+1 .
$$
Use $k_C,I_C,S_C$ from [the additive tower](R2119-exact-additive-descent-throughout-the-noncyclic-higher-tower.md) at $i$, and $j$ for the transverse jump.

**Theorem.** Write $P_i$ for the multiplicative sphere space at level $i$, $T=\tau-1$ for a first principal axis operator and $\delta=T^A$. Every member of $F$ with such a marked full Selmer lift belongs on each sibling multiplicity to
$$
                      \mathbf F_p\beta_0+\delta^{p-2} P_i .
$$
In particular there is an absolute bound, uniform in $i$ and the auxiliary depth,
$$
                         \dim L^{\rm mark}\le (2A+1)w_N .                  \tag{1}
$$
In particular with $Z=\mathcal S_B/F$ and $Z_C^+=\mathcal S_C^+/(\mathcal S_C+B_i)$ as in the dihedral vanishing theorem,
$$
              \dim Z+\dim Z_C^+\ge\dim U-(2A+1)w_N
                                         =(j+O(1))A w_N .                  \tag{2}
$$
Whenever the index condition of [the lifts away from the exceptional prime](R2119-full-lifts-finite-away-from-the-exceptional-prime-at-all-sufficiently-high-depths.md) holds, $\dim Z$ in (2) can be replaced by $\dim Z_p^*$ of [the local norm theorem](R2119-local-norms-and-the-surviving-endpoint-obstruction-for-full-lifts.md).

One ingredient of (1) is the exact dimension of the following joint local kernel. Denote by $F^\dagger$ the subspace of $F$ of multiplicative depth $>(p+2)D$ on all sibling inputs at every place over $p$. Then
$$
   F^\dagger\subset F^0,\qquad
   \dim F^\dagger=\big(n(A-k_C-1)+|I_C|+|S_C|\big)w_N .                    \tag{3}
$$
The inclusion in (3) by itself concerns the extra depth condition. Inequality (1) allows arbitrary additive corrections in the full marking space.

## 1. High ramification after restriction

Use [the local cutoff theorem](R2119-a-sharp-local-multiplicative-cutoff-for-high-full-differences.md) with $K=L_i$ as there, and put $H=L_{i-1}$. We first show that **every** full residual class from $H$ satisfies the ramification bound (1) there after restriction to $K$.

Indeed over $H(M)$ all characters obtained by restricting such classes have break at most $d_0p\cdot pn A^3/(p-1)$ by local reciprocity, with $d_0=(p-1)/2$. The last break for $H(M)/H$ is $b_M<B_2$ by §1 there, and the inverse Herbrand function above it is $u\mapsto d_0(pu-(p-1)b_M)$. Thus all the classes vanish on absolute upper groups over $H$ of indices exceeding
$$
                           \frac{pn A^3}{p-1}+(1-1/p)b_M .
$$
For $K/H$ the last lower jump is $B_i=B_{i-1}+(j+(n-j)p^2)A^3$ and the corresponding upper jump is $B_{i-1}+nA^3$, by [the full ramification filtration](R2119-the-entire-upper-ramification-filtration-above-every-noncyclic-second-projective-level.md). Therefore
$$
            \varphi_{K/H}(pD)
              =B_{i-1}+nA^3+\frac{pD-B_i}{p^3}
              >\frac{pn A^3}{p-1}+(1-1/p)b_M .
$$
Here $B_i<D$, $B_{i-1}>b_M$ and $p$ is large. This proves the assertion by upper numbering on absolute groups. Consequently a full class obtained by such restriction is Kummer over $K$ if and only if its multiplicative projection there has depth $>(p+2)D$. Necessity includes the $h$-finite condition by projection, and sufficiency includes that condition by the stated depth.

## 2. Which sphere is tested

Work on one multiplicity. Write $P_h$ for the multiplicative sphere space at $h\ge2$, a permutation space modulo its one constant relation, as in [the sphere relations](R2119-exactly-one-relation-on-each-higher-sphere-of-multiplicative-projections.md). Thus $F$ is contained in $\mathbf F_p\beta_0\oplus P_i$. The root belongs to $F^\dagger$ by §1 and actual Kummer evaluation already at the preceding level.

The joint localization over $p$ on $P_i$ is injective. Here and below take all sibling inputs on the indicated copy. In fact the kernel is stable under the full first principal projective group. If nonzero it has a nonzero fixed vector since that group is a finite $p$-group. An invariant function on sphere $i$ modulo constants has changes given by a character of the principal group. This character vanishes on the stabilizers of leaves, hence vanishes identically by the spanning and $p$-power argument of §1 of [the multiplicative tower](R2119-exact-multiplicative-descent-throughout-the-noncyclic-tower.md). Thus the fixed space is spanned by the first differences $\gamma_x=\beta_{1,x}-\beta_0$. Their only relation even after localization is the constant relation by the moment tests of §1 of the sphere relations. Those local tests remain valid by injectivity of multiplicative restriction from $L_1$ to $L_i$ since $\mu_p(L_i)=1$.

Set $T=\tau-1$ with $\tau$ a first principal axis generator, $\delta=T^A$. At each place over $p$ the terminal $\sigma=\tau^A$ has lower break $B_i$ and $\delta=\sigma-1$. Applying $\delta$ to a unit of depth $>(p+2)D$ gives depth $>(p+2)D+B_i>pnD/(p-1)$, hence a $p$-th power. The inequality uses $B_i\ge D/3$. By the preceding injectivity,
$$
                              F^\dagger\cap P_i\subset\ker\delta .
$$
The operator $T$ acts on the source sphere in $n$ cyclic blocks of length $s$, with the single relation the sum of their bottom vectors. Use the space $R_h=\mathbf F_p\beta_0\oplus P_h$ for $h\ge2$. One has
$$
              R_{i-1}=\mathbf F_p\beta_0+T^{s-A}P_i
                 \ \subset\ \ker(\delta:R_i\to R_i),\qquad
              \dim(\ker\delta/R_{i-1})=1 .                                 \tag{4}
$$
Indeed $T^{s-A}$ sums the children of each preceding vertex $u$. The image is $\beta_u-\beta_{\mathrm{parent}(u)}$, the ball indicator for the incoming edge. These indicators span all functions on the preceding sphere modulo constants in the boundary description of §1 of the multiplicative tower. Adding the root gives $R_{i-1}$ by that description. Using the root in (4) avoids identifying the edge and vertex presentations of the complementary subspace. The dimension claim follows also directly by the single bottom relation: there are $n-1$ blocks of length $s$ and one of length $s-1$ on $P_i$.

## 3. The lower rows and their test

In $R_{i-1}$ write a nonroot vector as $h=\sum h_u\beta_u$ on that sphere. Suppose the sum over each initial subtree is zero. This is exactly $h\in TP_{i-1}$, since the relation itself has these zero sums. There is a global lift to full residual cohomology over $H_{i-1}$ whose restriction to $H_i$ modulo $\bar S_{i-1}$ is a common nonzero multiple of
$$
                   c(h)=\sum_u h_u\ell_{x(u)}(J)^{-1}
                                                 \delta\lambda_{u,0},      \tag{5}
$$
where $x(u)$ is the initial line, $J$ is the leading matrix of $\tau$, and $\lambda_{u,0}$ is an additive derivative at a chosen child of $u$. This is §5 of [the high additive test](R2119-the-high-additive-selmer-test-and-restriction-from-one-level-lower.md) or §1 of the lifts away from the exceptional prime. The lift construction uses only the row sums. In particular it does not assume lower-level finiteness. Modulo $\delta^2 B_i$ the formula is independent of the choice of child.

Since $\bar S_{i-1}$ is actual Kummer at $H_i$, §1 now gives
$$
                h\in F^\dagger\quad\Longleftrightarrow\quad
                                   c(h)\in F_{C,i} .                        \tag{6}
$$
Here $R_{i-1}\subset F^0$ because those vertex markings are evaluated over $H_i$. The additive test on the right is exactly the pullback of the full condition. There is no need to deduce a criterion for a logarithmic derivative at orders exceeding the absolute index.

Before imposing the constant relation the map in (5) from the preceding permutation space to $\delta B_i/\delta^2 B_i$ is an isomorphism. Indeed the images through $\delta$ identify the $A$ child orbits on each initial subtree, and the factor $\ell_x(J)^{-1}$ is nonzero and constant on that subtree. This is an isomorphism of $T$-modules with the rooted normalization. By the additive tower the finite part on the right is contained in the $T^{k_C-1}$ part, with $k_C-1>1$, and has dimension
$$
                         n(A-k_C-1)+|I_C|+|S_C|.
$$
In particular its preimage automatically has zero row sums and contains the single constant relation, of $T$-order $A-1$. Thus after imposing that relation and restoring the root the dimension in (3) holds on $\mathbf F_p\beta_0+TP_{i-1}$.

There are no further classes from $R_{i-1}$. Otherwise applying $T$ to a vector with nonzero initial row sums gives an element of $F^\dagger\cap TP_{i-1}$ of order one, contradicting (6). Here $F^\dagger$ is stable since the conditions are joint over places and inputs. The additional direction in (4) is excluded as well. For any vector of its nonzero coset the $P_i$ component has $T$-order $s-A-1$, so its $T$-image is in $R_{i-1}$ with $P_i$ order $s-A$. If this image is in $\mathbf F_p\beta_0+TP_{i-1}$ then (4) puts it in $\mathbf F_p\beta_0+T^{s-A+1}P_i$, impossible. This proves (3).

## 4. Correcting within the marking space

For the following dimension argument take the preimage $F^{\rm mark}\subset F$ of $L^{\rm mark}$, including $F^0$. For $f\in F^{\rm mark}$ there are two lifts over $H_i$.

* Take a full Selmer lift $Z_f$ with restriction to $H_{i+1}$ in $B_{i+1}+\bar S_i$.
* Take the lift $Y_f$ of §1 of the local norm theorem, with the same membership on restriction and satisfying the high ramification bound at $p$. For its nonroot part this follows from the local cutoff theorem, without the index exclusions in the norm theorem. Take the old root lift from $H_{i-1}$ so that §1 applies to it.

Their difference is a unique additive class in $B_i$. Indeed its restriction is additive in the simultaneous marking module and fixed over $H_i$, so belongs to the invariant derivative space $B_i$ by (5) and its proof in the dihedral vanishing theorem. Restriction is injective on the indicated sibling types. Consequently
$$
               E:f\longmapsto Z_f-Y_f\bmod F_{C,i}
$$
is a well-defined linear map to $B_i/F_{C,i}$. Two choices of the first lift differ by an additive class finite at $p$, and two choices of the second differ by an additive class satisfying the high ramification bound, also finite at $p$. The latter follows from the additive test of §3 of the local cutoff theorem. Its kernel on $F^{\rm mark}$ is precisely $F^\dagger$ by (2) of that theorem and (3) above.

The map $E$ commutes with $T$, since the choices can be transported and all conditions hold jointly at all places above $p$. For $h\in TP_{i-1}$ we can use in place of $Y_h$ the restriction giving (5). It has the required high bound by §1 and belongs over $H_i$ to $B_i+\bar S_{i-1}$, so also satisfies the required membership over $H_{i+1}$. Choose $Z_h$ in $\bar S_{i-1}$. Their additive difference agrees with the negative of (5), up to the common scalar, modulo $B_i\cap\bar S_{i-1}\subset F_{C,i}$. Consequently
$$
                      E(TP_{i-1})=\delta T B_i/F_{C,i},
$$
using $F_{C,i}\subset\delta T B_i$ and the isomorphism of §3. For any $f\in F^{\rm mark}$ we now have
$$
            E(\delta T f)=\delta T E(f)\in E(TP_{i-1}) .
$$
By the kernel formula and §3, $\delta T f\in\mathbf F_p\beta_0+TP_{i-1}=\mathbf F_p\beta_0+T^{s-A+1}P_i$. In each block on $P_i$ of length $s$ or $s-1$ this implies that the sphere component of $f$ has order at least $s-2A$, since $\delta T=T^{A+1}$ and $s-A+1\le s-1$. This proves the asserted inclusion.

Per multiplicity the additive tower gives
$$
                  \dim(B_i/F_{C,i})=n(A+k_C+1)-|I_C|-|S_C| .
$$
Adding the multiplicity in (3) gives $2nA$. Subtract the old multiplicity $2s-1$ of $F^0$ to obtain (1). Finally the dihedral vanishing theorem gives the two injections
$$
                   U/L\hookrightarrow Z^\vee,\qquad
                   L/L^{\rm mark}\hookrightarrow Z_C^+ .
$$
Combining them with (1) proves (2), including its refinement by the local norm theorem. All dimensions in (1)–(3) carry the stated weights because the independent prime-to-$p$ auxiliary action splits the sibling types, with endomorphism field $\mathbf F_p$ on each. In particular the alternating form used for the first injection is the global invariant form on these types as in §2 of the dihedral vanishing theorem. Factoring out the symmetric sibling pairing leaves an alternating pairing on multiplicities, with no determinant weight.
