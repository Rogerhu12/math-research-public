# R3158 — Haar distribution of every wild coefficient of the direct point orbits at inert primes and the exact law of their local defects

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-haar-distribution-of-every-wild-coefficient-of-the-direct-point-orbits-at-inert-primes-and-the-exact-law-of-their-local-defects.md)。以下保留全部证明正文。

# Haar distribution of every wild coefficient of the direct point orbits at inert primes and the exact law of their local defects

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, and $p$ be a sufficiently large split prime. Use the actual projective fields $L_b=K((\Phi_p/\bar\Phi_p)\bmod p^b)$, the tame group $\Delta$ of order $n=p-1$, and its character $\theta$ in the [integral orbit theorem on the fixed curve](../notes/2026-12-13-free-integral-orbits-of-direct-heegner-points-and-exact-descent-of-usual-sha-at-half-the-faithful-coefficient-primes-through-every-wild-layer.md). Put $G_b=\operatorname{Gal}(L_b/L_1)$ of order $p^{b-1}$ and $R_b=\mathbf F_p[G_b]$. Let $U=\{u\in(\mathbf Z/n)^\times:u\equiv1\bmod 6\}$. Let $I\subset U$ be any set of indices at which that theorem's direct point family generates both of the specified full Mordell–Weil lattices at every wild level. Thus $m=|I|$ can be taken at least $(1/2-o(1))|U|$. At index $u$ the first slot has CM character $\Phi$ and field character $\theta^u$, the conjugate slot has CM character $\bar\Phi$ and field character $\theta^{-u}$. The source theorem gives trace-compatible generators after ordinary stabilization, and a conjugate pair of nonzero tame-level lines. We retain the physical labels of these fields.

Fix a positive integer $M$ divisible by $3$ and the required old marking level, prime to $p$. Take good rational primes
$$
                    q\equiv-1\bmod Mp,\qquad p^2\nmid q+1.           \tag{1}
$$
All densities below are natural densities relative to (1), with $p$ fixed, discarding finitely many ramified primes. In particular $q$ is inert in $K$. Its prime in $K$ splits completely in every $L_b$: the squared Frobenius on the CM Tate module is the scalar $-q$ and hence acts trivially on its projective quotient. All the completions at these split primes have residue field $\mathbf F_{q^2}$. Since $E(\mathbf F_{q^2})=E[q+1]$, the maps $F_q=[(q+1)/p]\operatorname{red}$ identify the local point quotients modulo $p^h$ with $E[p]$ for every $h\ge1$.

For each $u\in I$, say that $q$ detects $u$ when, on both of its indicated CM and field slots, the genuine global points realize the full $R_b$ of local readings on the complete orbit above the $K$-prime at every level $b\ge1$. The tame projection of the local group ring in one CM slot and field character has rank one over $R_b$. Then for **every** subset $J\subseteq I$ one has
$$
 \operatorname{dens}\{q:q\text{ detects exactly the indices in }J\}
           =(1-p^{-1})^{|J|}p^{-(m-|J|)}.                            \tag{2}
$$
Failure at an index already occurs at $L_1$ and persists at every depth. Thus the number of failed indices has the binomial law $\operatorname{Bin}(m,1/p)$. All the tests use one rational prime with the same reductions at all wild levels. In particular a proportion $1-p^{-m}$ of the primes in (1) detect at least one member of $I$. For every such prime and every $v\mid q$ in $L_1$ one obtains the actual surjection
$$
 E(L_b)/p^h\longrightarrow
     \bigoplus_{w\mid v} E(L_{b,w})/p^h \simeq R_b^2
                   \quad (b,h\ge1).                                  \tag{3}
$$
This is a lower bound on the density in (3), since other indices can also supply both directions. It applies to **every sufficiently large split study prime**, without a shortness assertion for $q$. For each detected subset one has the simultaneous direct sum of its indicated distinct tame and CM projected local spaces on the whole place orbit above the $K$-prime. Projection to one $L_1$ fiber in (3) discards the tame equivariance and retains every value in both CM slots.

## Kummer translations of the two actual lines at each index

Let $T=E[p]=T_+\oplus T_-$ be the split CM lines. The Cartan over $K$ at large $p$ has characters $(a,b)$ on these lines, each varying independently in $\mathbf F_p^\times$. Over the fixed old and cyclotomic data of order prime to $p$, this still gives the full two split unit coordinates for sufficiently large $p$, by the CM open image on the finite ideles. In particular $\theta\bmod p=a/b$. Let $W$ be the sum inside $E(L_1)/p$ of the $2m$ marked tame point lines. Reduction of the completed point generators gives actual point classes here since $E(L_1)$ is finitely generated and the direct points are primitive on the designated lines. The lines are Galois-stable over $K$ and pairwise distinct as CM and field slots. Complex conjugation interchanges the members of each pair. The chosen lines generate their complete one-dimensional residual slots. They are therefore carried to one another irrespective of the choice of scalar normalization of their generators.

Put $B=L_1(E[p],\mu_M,\mu_{p^2})$, an abelian extension of $K$, Galois over $\mathbf Q$. Adjoin to $B$ the $p$-division points of representatives of $W$. The result $D$ does not depend on the representatives modulo $pE(L_1)$, and is Galois over $\mathbf Q$. Over $B$, division defines an injection
$$
           N=\operatorname{Gal}(D/B)\ \longrightarrow\
                    \operatorname{Hom}_{\mathcal O_K/p}(W,T).
$$
The CM linearity follows by taking the same integral endomorphism on points and on their division lifts. Each single coordinate in this target is nonzero on $N$. Indeed there is a scalar $-I$ on $T$ represented in $\operatorname{Gal}(B/L_1)$: take the two split units $-1,-1$ at $p$ and the identity on fixed old data. Their ratio is one on $L_1$ and their determinant is one even at cyclotomic precision $p^2$ when one takes the actual $p$-adic units. The group over $L_1$ is abelian. The central-element cohomology identity gives $H^1(\operatorname{Gal}(B/L_1),T)=0$ because $-I-1$ is invertible. Restriction of a nonzero Kummer class over $L_1$ to $B$ is therefore nonzero. Every chosen residual point vector is primitive by the orbit theorem.

On conjugating $N$ by $G_K$, its two coordinate characters belonging to $u$ are respectively
$$
                a^{1-u}b^u,\qquad a^ub^{1-u}.                        \tag{4}
$$
The action on the output is its CM line and the action on the input is the inverse field character. The full Cartan permits one to compare both exponents modulo $n$. Within either list the characters are distinct. A cross coincidence would give $u'=1-u\bmod n$, excluded by $u,u'\equiv1\bmod6$ and $6\mid n$. Thus their sum is multiplicity-free, with every coordinate present. Semisimplicity for the prime-to-$p$ Cartan, or its explicit character idempotents, proves
$$
                   N=\operatorname{Hom}_{\mathcal O_K/p}(W,T)
                              \simeq\mathbf F_p^{2m}.                 \tag{5}
$$
The extra cyclotomic precision in $B$ leaves (5) valid. Its Galois group factors through the mod-$p$ Cartan for the action on these translation coordinates. This argument uses no ramification estimates for $D$.

## Frobenius squares at inert rational primes

Fix a base Frobenius $f\in\operatorname{Gal}(B/\mathbf Q)$ satisfying (1) on the indicated cyclotomic groups. It restricts nontrivially to $K$. It squares to the identity on $L_1E[p]$. On $L_1$ this follows from the projective ratio and reflection. On $E[p]$ it follows either from the off-diagonal Cartan action with determinant $q\equiv-1\bmod p$, or the good inert reduction formula. It need not square to the identity on $\mu_{p^2}$.

For a lift $\tilde f$ to $D$ the square fixes $L_1$ and $E[p]$, so its Kummer evaluations on $W$ give a well-defined vector $s\in\operatorname{Hom}_{\mathcal O_K/p}(W,T)$ even when $\tilde f^2$ acts nontrivially on $\mu_{p^2}$. These evaluations depend only on restriction to the division extension over $L_1E[p]$. They satisfy $f s=s$, since $\tilde f$ commutes with its square and Kummer evaluation on this subgroup is equivariant. For the lifts obtained by multiplying by $z\in N$ the square evaluations form
$$
                              s+(1+f)N .                              \tag{6}
$$
Here $f$ acts on $N$ by its conjugation representation, with $f^2=1$ on $N$ because it fixes $W$ and $T$. Each pair in (4) is interchanged, preserving its index $u$. In each two-dimensional summand the $+1$ and $-1$ eigenspaces thus have dimension one, and $(1+f)N=N^f$ since $p$ is odd. The fixed vector $s$ is in this image. Consequently (6) ranges uniformly over the product of $m$ independent one-dimensional lines, even after the complete base Frobenius has been fixed. A zero in the $u$-line means zero in both its original coordinates; a nonzero element has nonzero components in both.

Choose a place with this Frobenius at a good prime. For an actual point $P$ representing a member of $W$ and a lift $pH=P$, the reduction of the Kummer evaluation at the square is
$$
             (\operatorname{Fr}_{q^2}-1)\bar H
                       =[-q-1]\bar H=-[(q+1)/p]\bar P.              \tag{7}
$$
Reduction is an isomorphism on the $p$-torsion. This gives the original finite elliptic reduction in each coordinate with its scalar normalization. Proportions of Frobenius elements therefore give (2) by Chebotarev. The zero pattern is invariant under changing the prime above $q$ or conjugating the Frobenius: $G_K$ rescales each line and reflection interchanges its two coordinates. No choice of one preferred sign of rational Frobenius is required.

## From one tame reading to all wild levels

In the indicated tame and CM slot of $E(L_b)\otimes\mathbf Z_p$, the integral orbit theorem gives a free rank-one $\mathbf Z_p[G_b]$ on a norm-compatible generator, with a primitive generator at the first layer. The residual localization is a map from $R_b$ to its identified local copy of $R_b$. The augmentation of the image of the generator is the reduction of its actual trace to $L_1$. This is exactly the tame reading in (7), up to a nonzero scalar from the tame identification (the order $p-1$ is a unit). The trace of completed points is enough since the local targets have exponent $p$. The ring $R_b$ is local with nilpotent augmentation ideal, so the localized ideal is the whole ring if and only if this augmentation is nonzero. When it vanishes the complete slot is in the augmentation ideal at every positive wild depth, since the stated generator spans its entire source. At tame level a vanishing reading gives the zero local slot. Point projection to both CM slots is realized by integral CM representatives of the two idempotents; the tame projections also have integral representatives modulo $p$. All sums of the resulting point readings thus come from actual points. This proves the definition of detection used in (2) and surjectivity in (3).

## Every coefficient and every finite torsion precision

There is a stronger distribution behind (2). For any $a\ge1$, replace (1) by the good primes
$
       q\equiv-1\bmod Mp^a,\qquad p^{a+1}\nmid q+1,                   \tag{8}
$
and let $F_{q,a}=[(q+1)/p^a]\operatorname{red}$ with values in $E[p^a]$. Fix compatible generators on the two Tate axes and compatible generators of $G_\infty=\operatorname{Gal}(L_\infty/L_1)$. For each $u$ use the integral stabilized point generator $z_{b,u}$ in its $\Phi,\theta^u$ slot. For one choice of place above $q$ consider the (scalar in its CM axis) vector
$
         B_{q,b,u}=\sum_{g\in G_b}F_{q,a}(g z_{b,u})\,g^{-1}
                         \quad\in R_{b,a}=(\mathbf Z/p^a)[G_b].       \tag{9}
$
The basis used in its scalar component is reduced from the fixed geometric torsion basis at that place. The reductions of the trace-compatible generators are unambiguous: reduce their coefficients modulo $p^a$ and apply $F_{q,a}$ to actual point representatives. The vectors project compatibly under $R_{b,a}\to R_{i,a}$ by the trace identity. The vector in the companion $\bar\Phi,\theta^{-u}$ slot is determined by rational Frobenius on the places, the two CM axes and the two point generators. One can take the companion generator to be the complex conjugate of the first.

At every finite $b$ the $m$ vectors in (9) are uniform independent elements of $R_{b,a}$ in the marked Frobenius distribution conditional on (8). This means the distribution counting lifts of a fixed admissible base Frobenius element with a geometric prime chosen above the rational prime; equivalently give each rational prime equal weight and average over its conjugate markings, conditioning on the base Frobenius if desired. For any property invariant under conjugating the prime and basis, the formula gives the ordinary relative density of rational primes themselves. Individual position coordinates with a specified value require the marking convention. For the whole sequence the distributions on all finite cylinders agree with those of $m$ independent Haar series in $(\mathbf Z/p^a)[[t]]$, where $t=\gamma-1$ for the wild generator. No assertion on an arbitrary infinite intersection of Chebotarev sets is needed.

Indeed, replace $B$ in (5) by $B_{b,a}=L_b(E[p^a],\mu_M,\mu_{p^{a+1}})$ and $W$ by the reduction modulo $p^a$ of the full sum of the selected $2m$ Mordell–Weil lattice components at level $b$. This is a direct sum of free $R_{b,a}$-modules of rank one, embedded as a direct summand of the full point group modulo $p^a$ by the tame and CM projections. The simultaneous scalar $-1,-1$ fixes $L_b$ at the full projective precision, and the whole extension $B_{b,a}/K$ is abelian. As before restriction over this base kills no nonzero residual Kummer class of a global point over $L_b$. Form the full $p^a$-division extension of these marked point classes. Its translations lie in the CM-linear additive dual into $E[p^a]$. Reduction of this image modulo $p$ is the image for the residual division problem over the same $B_{b,a}$, since a $p^a$-division of a representative gives a $p$-division by multiplication by $p^{a-1}$.

In a single tame and CM type the projection of this residual translation space onto the **entire additive dual of the regular point module** is surjective. Any proper subspace of the dual would vanish on a fixed nonzero $\mathbf F_p$-linear combination of the $p^{b-1}$ independent conjugates. That combination is a nonzero point class over $L_b$, whose Kummer restriction over $B_{b,a}$ is nonzero. To combine the types, use the prime-to-$p$ Teichmüller lifts of the two split local units with identity at the fixed old data. They act on the projective field through the tame ratio, trivially on its wild factor, and on the translations in precisely the $2m$ distinct characters in (4). Their idempotents separate the full projected duals. Nakayama now gives the entire CM-linear dual at precision $p^a$ as the translation space, of rank $2mp^{b-1}$ over $\mathbf Z/p^a$.

For an admissible base Frobenius its square acts trivially on $L_b$ and on $E[p^a]$, the latter because $-q\equiv1\bmod p^a$. Its two actions on each pair of regular duals are mutually inverse isomorphisms exchanging the two summands. The fixed space on the pair is their graph, projecting isomorphically to either complete summand. On the full translation group $(1+f)$ maps onto that graph because $2$ is invertible. The affine square offset belongs to the same graph by commutation, even if $f^2$ is nontrivial on $\mu_{p^{a+1}}$. Formula (7) now uses $p^aH=P$. A uniform lift therefore gives a uniform complete vector on either chosen side of each pair. This proves the finite assertion and the cylinder assertion follows by projection and the ordinary norm relation. Chebotarev on each finite division field counts conjugacy-stable conditions, or uniformly marked Frobenius elements as just specified.

In particular, take $a=1$. The image ideal on the specified tame and CM slot at every level $b$ is generated by $B_{q,b,u}$, with a possible index inversion which preserves the $t$-order. At each rational prime in (1) define $h_{q,u}$ to be the $t$-order of the compatible series, allowing infinity. This order is intrinsic: at level $b$ it gives the codimension $\min(h_{q,u},p^{b-1})$ of the actual point image in that slot. The residual reduction of the full lattice is its free rank-one orbit, so this measures all points in that component. The companion has identical codimension: Frobenius interchanges the two reductions and transports the wild translations by inversion, up to a shift and nonzero scalar. Independently for all indices, the exact relative densities are
$
     \Pr(h_{q,u}\ge d)=p^{-d},\qquad
     \Pr(h_{q,u}=d)=(1-p^{-1})p^{-d}\qquad(d\ge0).                  \tag{10}
$
These are finite cylinder calculations by choosing $p^{b-1}>d$. The upper relative natural density of $h_{q,u}=\infty$ is at most $p^{-d}$ for every $d$, hence zero. For the least defect among the $m$ selected indices the tail is $p^{-md}$. Thus almost every eligible $q$ gives finite defect on **every** selected component, bounded in $b$ even when that component misses its first augmentation. At higher coefficient precision the constant coefficient valuation in (9) has the capped geometric law, with mass $p^{-a}$ at zero modulo $p^a$. The entire random element of the finite group ring, rather than that valuation alone, specifies the actual principal image ideal in the given tame slot.

For every $v$ and $b$ in (3), orthogonality to these global point Kummer classes under the local Tate pairings implies that relaxing all usual primary Selmer conditions on the displayed fiber produces no increment, at each finite $p^h$ and on taking the $p^\infty$ direct limit. The orthogonality is applied with the unrelaxed self-dual finite local conditions everywhere else. The density-$1-p^{-m}$ conclusion concerns all wild children of a **tame-layer** place. The [short-prime theorem](../notes/2026-12-13-full-local-mordell-weil-surjectivity-and-no-relaxation-of-any-usual-primary-selmer-condition-above-one-short-prime-on-the-wild-tower.md) gives a size bound and every child of a depth-two place; the [punctured-fiber theorem](../notes/2026-12-13-the-exact-defect-at-every-punctured-first-layer-fiber-on-the-wild-tower-and-a-uniform-geometric-improvement-at-short-inert-primes.md) controls its exact tame-level defect on short primes. The [earlier integral angular Kummer construction](../notes/2026-12-12-simultaneous-integral-kummer-control-of-the-exact-angular-rows-with-one-digit-separation-from-the-old-points.md) prescribes normalized rows at splitting primes. Here prime Frobenius is a rational inert reflection, the two conjugate coordinates give just one random scalar at each index, and each successful scalar detects the entire tower with its original point lattice. The conclusion entails no assertion that $1$ belongs to the set of primitive indices $I$; that question is needed to deduce the proposed finiteness for the original curve over $\mathbf Q$ from the designated direction.
