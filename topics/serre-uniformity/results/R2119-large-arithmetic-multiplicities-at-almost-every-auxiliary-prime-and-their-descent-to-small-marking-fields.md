# Large arithmetic multiplicities at almost every auxiliary prime and their descent to small marking fields

**Proved.** Let $E/\mathbf Q$ be non-CM with exceptional $p>37$, projective field $L_p$, Cartan quotient $K_p$ and rotation group $T_p$. Write
$$
                  b=p+1-2\mathbf1_{p\equiv3\bmod4}.
$$
Fix $0<\delta<1/2$. For primes $p^\delta\le d\le p^{1-\delta}$ with $D=pd\equiv3\bmod4$ use the projective $d$-field $L_d$ and the CM factor $A_D$ of level $D^2$ and dimension $h=h(-D)$ from [the squarefree auxiliary theorem](R2119-full-original-rotation-support-at-almost-every-squarefree-auxiliary-level-below-the-original-prime.md). In the following assertions one may omit a common set of $O_{\delta,\epsilon}(p^\epsilon)$ auxiliary primes for each $\epsilon>0$, uniformly in $E$.

Over the original $p$-field together with two distinct marked $d$-directions chosen appropriately, in either order, $A_D$ has rank at least $hb$. In the split auxiliary case $d\equiv1\bmod4$ a marking over an extension of $\mathbf Q$ of degree at most $4(d+1)$ suffices in addition to $L_p$. One can choose the resulting field stable under complex conjugation $c$, with rank at least $h(b-2)/2$ over the subfield fixed by $c$.

When the image at $d$ is full, put $V_d$ equal to the quartic finite type pulled back by the projective $d$-representation, of dimension $d+(-1/d)$. At each coefficient embedding, the complex Mordell–Weil representation over $L_p L_d$ contains
$$
                   (V_p|_{N_p})\boxtimes V_d ,                     \tag{1}
$$
where $N_p$ is the actual projective normalizer and $V_p$ is the quartic finite type at $p$. In particular
$$
 \begin{aligned}
    \operatorname{rank} A_D(L_p L_d)&\ge h b(d+(-1/d)),\\
    \operatorname{rank} A_D^{\chi_{K_p}^{\kappa_p}}(L_d)
                            &\ge h(d+(-1/d)),
              \qquad \kappa_p=(1-(-2/p))/2.
 \end{aligned}                                                       \tag{2}
$$
In these expressions $(-1/d)$ and $(-2/p)$ are Legendre symbols. In this full-image case if $d\equiv1\bmod4$ the degree-$4(d+1)$ assertion improves to $2hb$ over the compositum. For $d\equiv3\bmod4$ one may instead use an unordered conjugate pair of nonrational directions over $\mathbf F_{d^2}$, adding at most a quadratic orientation, of total degree at most $d(d-1)$. The representation statement identifies an actual algebraic occurrence for each positive-sign two-dimensional angle in [the full auxiliary sign theorem](R2119-the-determinant-paired-original-angles-and-the-positive-sign-at-every-full-split-auxiliary-quartic-type.md).

## 1. Full auxiliary image

Omit the exceptional set of the squarefree auxiliary theorem and the divisors of $p+1$. The intersection of $L_d$ and $L_p$ is trivial apart from at most one additional prime. In fact the dihedral group $N_p$ is solvable, so every common quotient of it and $\mathrm{PGL}_2(\mathbf F_d)$ kills the perfect $\mathrm{PSL}_2(\mathbf F_d)$. The only possible quadratic field from $L_d$ is $\mathbf Q(\sqrt{d^*})$, $d^*=(-1/d)d$, by the determinant squareclass. The three quadratics in $L_p$ come from $K_p,\mathbf Q(\sqrt{p^*})$ and their product, with $p^*=(-1/p)p$. The latter two ramify at $p$ since $K_p$ does not. Therefore only $K_p=\mathbf Q(\sqrt{d^*})$ can give an intersection.

Now use the full direct product. The translated cyclic maps in [the joint-label theorem, §3](R2119-simultaneous-ternary-labels-at-every-large-rotation-and-the-rank-in-each-large-ring-subextension.md) identify the arithmetic point evaluation with an equivariant map from the dual finite types to the corresponding coefficient component of the Mordell–Weil space, up to the inverse convention. Here the two marked directions at each prime give the cyclic quotient of level $D^2$ and their translates span its isotypic component. These finite types are self-dual by the quartic character formulas. On restriction to $T_p$ the source has one copy of $V_d$ for each allowed character and none otherwise, by the multiplicity-one list. They are distinct irreducibles of $T_p\times\mathrm{PGL}_2(\mathbf F_d)$, each with nonzero image by the squarefree auxiliary theorem. Thus the evaluation is injective, also for the full product group. This gives (1). The trivial $T_p$ line has reflection sign $(-2/p)$ by [the balanced product theorem, §3](R2119-simultaneous-cm-rotation-orders-on-every-balanced-set-of-exceptional-primes-and-a-rational-rank-obstruction.md), giving the second assertion of (2) by twisting and taking $N_p$-invariants.

For each unordered inverse pair of non-self-inverse allowed characters of $T_p$ the two lines form its irreducible dihedral induction. There are $(b-2)/2$ such pairs, so (1) gives all their tensor products with $V_d$, each with multiplicity at least $h$ after summing coefficient embeddings. This is the claimed match with the root-number calculation. The one-dimensional summands are the two characters attached to the trivial and quadratic rotation labels.

## 2. Descending the auxiliary marking

For the ordered pair use the split diagonal subgroup of $\mathrm{PGL}_2(\mathbf F_d)$ as stabilizer. The invariant dimension is one: at nonidentity elements the cuspidal character is zero, while for the principal series it equals the sum of the two inverse quartic characters of the diagonal ratio. The sums of these characters away from the identity are both $-1$. Including the dimension $d-1$ or $d+1$ and dividing by $d-1$ gives one in both cases. The index is $d(d+1)$.

For $d\equiv1\bmod4$ let $B$ be the stabilizer of a single direction. Fix a quartic character $\xi$ of the diagonal ratio and take the field of its kernel in $B$, of degree $4(d+1)$. The principal series is induced from $\xi$ and its restriction to $B$ contains $\xi$ and $\xi^{-1}$ once each, by the two Bruhat cells. The quotient at the fixed point has character $\xi$ and the open orbit gives induction from the diagonal subgroup of $\xi^{-1}$, which has one copy of that character. Both are trivial on the kernel. This proves the double lower bound.

For $d\equiv3\bmod4$ the nonsplit torus at $d$ has index $d(d-1)$, and its trivial line exists since only order four is missing. The normalizer is the stabilizer of the indicated unordered pair, with the torus of index two in it. Thus specifying at most the order of that pair suffices.

In all cases the arithmetic invariants give rational points over the fixed fields after tensoring with $\mathbf Q$. Complex conjugation $c$ fixes two distinct rational directions on $E[d]$, since its eigenvalues are $1,-1$. Choosing them gives a $c$-stable ordered marking field. Choosing one of them makes the quartic-kernel field $c$-stable by normality in $B$. On the $p$-factor $c$ exchanges the two lines of each non-self-inverse pair, so the fixed-space calculation is independent of its eigenvalues on the auxiliary invariants. One obtains at least $h(b-2)/2$ by taking one auxiliary invariant dimension, or $h(b-2)$ in the double case.

## 3. The other possible auxiliary image

For large $p$ one has $d>37$ throughout the given interval. If the image is not full, [the remaining-image theorem](R1-exact-remaining-image.md) gives the full projective nonsplit normalizer at $d$. Now the balanced product theorem applies to $D=pd$ with the balance exponent $\delta/(1+\delta)$, since $d\ge p^\delta$, and the primes dividing $p+1$ have already been omitted. It gives the claimed rank over $L_p$ after at most the twist by the actual $K_d$. Thus $L_p K_d$ suffices without twisting. The same pairing of the non-self-inverse $p$-rotations gives the fixed-field bound.

To realize this via an ordered pair of rational $d$-directions, the nonsplit torus acts freely transitively on the projective line over the prime field. In its normalizer the stabilizer of a direction has order two. Choose a second direction not fixed by its nonidentity element, possible since that element fixes at most two directions. The pointwise stabilizer is trivial, so the ordered pair generates $L_d$ itself. In particular its field is $c$-stable and contains $K_d$.

These conclusions do not require that most auxiliary primes have full image. Nor do they bound the rank from above when the auxiliary finite representation is non-solvable.
