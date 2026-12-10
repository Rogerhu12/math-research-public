# Splitting of the actual coefficient prime in the ray class field for every surviving prime-order rotation quotient

**Status.** Proved. Let $p>37$ be an actual nonsplit-normalizer prime of a non-CM $E/\mathbf Q$. Write $K$ for the actual Cartan quadratic field and $J=j(E)$. Take an odd prime $\ell$ with either
$$
   \ell\ge5,\quad \ell\mid p+1,\qquad\text{or}\qquad
   \ell=3,\quad 9\mid p+1.                                      \tag{1}
$$
There is no assumption on the two-division sign field, positive prime support, dyadic or triadic type, or denominator of $J$. The coefficient prime is tested already at the residual level.

Set $F=K(\mu_\ell)$, $R=F^+$, $\Delta=\operatorname{Gal}(R/\mathbf Q)$, and $\nu=\omega_\ell\chi_K$, where $\omega_\ell$ is the mod-$\ell$ cyclotomic character. This product is even and defines a character on $\Delta$. For a positive integer $f$ supported on any collection of the true denominator primes of $J$, with any multiplicities, put
$$
 C_f=\operatorname{Cl}_{f\mathcal O_R}(R)/\ell,\qquad
 e_\nu=\frac1{|\Delta|}\sum_{\sigma\in\Delta}\nu(\sigma)^{-1}\sigma
                       \in\mathbf F_\ell[\Delta].
$$
The ray class group has ordinary infinite-place convention. Let $H_{\nu,f}/R$ be the ray class subfield with Artin group $e_\nu C_f$, using the projection $x\mapsto e_\nu x$. Then:

* $p$ splits completely in $H_{\nu,f}$ for **every** $f$ above. In particular, in the ordinary class group this already tests the specified component of every prime above $p$ in $R$.
* If $n$ distinct primes dividing $f$ split in $K$, then
$$
 [H_{\nu,f}:R]\ \ge\
 \begin{cases}
     \ell^{\max(0,n-1)}, &\nu\ne1,\\
     3^n,                &\nu=1.
 \end{cases}                                                       \tag{2}
$$
  For nontrivial $\nu$ the same field and estimate are obtained from the class group of the order $\mathbf Z+f\mathcal O_R$. The only trivial case is $\ell=3,K=\mathbf Q(\mu_3)$, where $R=\mathbf Q$ and $p$ must be a rational $\ell$-th power locally at *every* true pole. In particular $p$ is a cube in $\mathbf F_q^\times$ at each pole $q\equiv1\bmod3$.
* For fixed $E,K,\ell,f$ the field is a single class field, independent of the choice of the actual coefficient prime satisfying (1). No bound on its ordinary class number or calculation of a Selmer rank is needed for (2). One can take $f=1$ in the integral case; that case supplies the ordinary component condition without any positive lower bound on its rank. For $\ell=3$ with $3\parallel p+1$, geometric inertia can survive in the rotation quotient, as in the [exact cubic support and ring class theorem, §§1–5](R2119-the-exact-prime-support-of-the-cubic-rotation-radical-and-a-dyadic-class-obstruction.md). The absence of that support in (1) is essential here.

## 1. The actual dihedral extension and its inertia

By the [remaining image theorem](R1-exact-remaining-image.md), the actual projective image is the full dihedral group on the non-split torus of order $p+1$. Its unique rotation quotient of order $\ell$, together with the actual reflections, gives a dihedral extension $H/\mathbf Q$ of degree $2\ell$ with quadratic subfield $K$. The latter is imaginary and $p$ is inert there by [the original coefficient-place theorem](R5-quadratic-self-twist-and-inertness.md). Over $K$ the extension is cyclic of degree $\ell$. Since its dihedral group has abelianization of order two, the intersection $H\cap F$ is $K$. In fact $F/\mathbf Q$ is abelian and contains $K$.

At a prime $q\ne p$ of potentially good reduction the inertia image on $E[p]$ comes from automorphisms of the good geometric special fiber preserving the origin, whose order divides $24$ (at characteristic three it divides $12$). Thus its intersection with the projective rotation can have no prime divisor $\ell\ge5$. If $\ell=3$, each element in this intersection has three-primary order at most three, and every such element maps trivially to the order-three quotient of the cyclic group $C_{p+1}$ when $9\mid p+1$. Therefore $H/K$ is unramified there, also at wild residue characteristic two or three. At any true pole the projective image over the local group of $K$ is trivial on the **whole decomposition group**: Tate uniformization makes the linear image triangular up to a scalar twist, and a triangular matrix in the nonsplit Cartan is scalar. This includes all primes of potentially multiplicative reduction. The actual $p$ is potentially good and the original Tate criterion excludes poles at $2,3$.

At $p$ the actual fundamental level-two inertia characters have exponents $B_\delta,pB_\delta$, where
$$
 B_\delta=1-\delta(p^2-1)/12,\qquad \delta=v_p\Delta_{\min}
$$
by [the original inertia formula, (294.4)–(294.7)](R294-cartan-scalars-hasse-vanishing-and-exact-inertia.md). Their projective ratio takes the generator of the norm-one torus to a power with exponent $\pm B_\delta$. Under (1), $\ell\mid (p^2-1)/12$, including $\ell=3$ because $9\mid p+1$. Thus $B_\delta=1\bmod\ell$, and the order-$\ell$ quotient has full inertia. This calculation uses the characteristic-$p$ inertia on the original coefficient representation.

## 2. The radical in the real field and the Artin condition

The complex conjugation $c$ on $F$ restricts to $-1$ on $K$ and to inversion on $\mu_\ell$. The automorphisms of $F$ are determined by their two restrictions, so the kernel of $\omega_\ell\chi_K$ on $\operatorname{Gal}(F/\mathbf Q)$ is precisely $\{1,c\}$. In particular $\nu$ embeds $\Delta$ in $\mathbf F_\ell^\times$ and $|\Delta|$ is prime to $\ell$. If $\nu=1$, then $F$ has degree two; this requires $\ell=3$ and $K=\mathbf Q(\mu_3)$. As $p$ is unramified and inert in $K$ and $p=-1\bmod\ell$, its Frobenius on $F$ is $c$. Hence $p$ splits completely in $R$.

Choose an isomorphism $\operatorname{Gal}(HF/F)\simeq\mu_\ell$. The Kummer theorem gives a nonzero class in $F^\times/F^{\times\ell}$. Its transformation law is $\sigma\Gamma=\Gamma^{\nu(\sigma)}$: conjugation on the cyclic rotation quotient acts by $\chi_K$ while the Galois action on its values in $\mu_\ell$ is $\omega_\ell$. Equivalently apply these two actions to $\sigma(z(\sigma^{-1}g\sigma))$ for its character $z$ of $G_F$. In particular $c$ fixes the class. For the degree-two extension $F/R$, taking its norm and raising to an inverse of two modulo $\ell$ descends it to $R^\times/R^{\times\ell}$, and restriction from $R$ is injective. Write $\Gamma$ for this descended class, which still transforms by $\nu$.

All valuations of $\Gamma$ away from $p$ are divisible by $\ell$. Indeed $HF/F$ is unramified there by §1, and an unramified extension in which a local representative acquires an $\ell$-th root has unchanged value group. This argument also handles primes above $\ell$. Restriction from $R$ to $F$ changes valuations by at most a factor two. At any true pole the character is trivial, so $\Gamma$ is in fact a local $\ell$-th power at every place of $R$ there, by the same prime-to-$\ell$ restriction argument. At $p$, full inertia persists on extending to $F$ since $F$ is unramified there. As $p\ne\ell$, a unit gives an unramified Kummer extension over $F$ (the derivative of the unit equation is invertible). Thus the valuation of $\Gamma$ at a chosen prime $\mathfrak p$ of $R$ above $p$ is a nonzero number $h$ modulo $\ell$. At its translates the transformation law gives
$$
 v_{\sigma\mathfrak p}(\Gamma)
    =v_{\mathfrak p}(\sigma^{-1}\Gamma)
    =h\nu(\sigma)^{-1}\pmod\ell .
$$

Now choose a representative in $R^\times$. At every place over $f$ it is an $\ell$-th power. Weak approximation gives one $t\in R^\times$ so close to its inverse local $\ell$-th roots that $\Gamma t^\ell\equiv1\bmod f\mathcal O_{R,w}$ at all these places. Its fractional ideal is trivial in the ray class group. The remaining valuations modulo $\ell$ therefore give
$$
             h\sum_{\sigma\in\Delta}\nu(\sigma)^{-1}
                        \sigma[\mathfrak p]=0\quad\text{in }C_f .
$$
Since $h|\Delta|$ is invertible, $e_\nu[\mathfrak p]=0$. The projector commutes with every conjugation in $\Delta$, so the same is true at each prime above $p$. The ray class subfield is stable under $\Delta$ and $p$ already splits in $R$. Artin reciprocity now gives the asserted complete splitting. In the trivial-character case, where $R=\mathbf Q$, the very same valuation statement gives $\Gamma=p^h$ modulo rational $\ell$-th powers because $-1$ is an odd power. Its local triviality gives the stronger local statement in that case.

## 3. The dimension contributed by the original split poles

All true poles $q$ are unramified in $K$ by the Tate criterion. Each has $q\equiv\pm1\bmod p$, with $p\mid v_q(\operatorname{den}J)$ and $q>p+1$. In particular $q\ne\ell$, and it is unramified in $F$ and $R$. For each of the $n$ primes $q$ split in $K$, fix a place $w$ of $R$ above it and let $D_w\subseteq\Delta$ be its decomposition group generated by $\sigma_q=\operatorname{Frob}_q$. Because $q$ splits in $K$, $\nu(\sigma_q)=q\bmod\ell$. If the residue degree is $t=|D_w|$ then $q^t=1\bmod\ell$ and $\kappa(w)^\times/\kappa(w)^{\times\ell}$ is one-dimensional. The residue Frobenius acts there by exponent $q$. Thus, in the product over the primes of $R$ above this single $q$, the quotient of the residue units by $\ell$ is the induced module from the restriction of $\nu$ to $D_w$. Its $\nu$-component has dimension exactly one: the value in the chosen coordinate determines all the others and is unrestricted by the stabilizer. Chinese remaindering and reduction modulo each selected $q$ give the product of these $n$ modules as a quotient of $(\mathcal O_R/f\mathcal O_R)^\times/\ell$.

The kernel $U$ of the ray class group onto the ordinary class group is the image of $(\mathcal O_R/f\mathcal O_R)^\times$ modulo the image of global units. If $\nu\ne1$, the $\nu$-component of $\mathcal O_R^\times/\mathcal O_R^{\times\ell}$ has dimension exactly one. Indeed Dirichlet's logarithmic embedding identifies the real representation of the free units with the regular representation of $\Delta$ minus its trivial representation, since $R$ is totally real Galois. Its characteristic-zero character gives the same multiplicities after extension to $\mathbf Q_\ell$, where $|\Delta|\mid\ell-1$ and all characters lift to Teichmüller characters. The integral Teichmüller projector preserves the $\ell$-adic unit lattice, so reducing modulo $\ell$ preserves the rank of this summand. The only roots of unity in the real field are $\{\pm1\}$. If $\nu=1$ then $R=\mathbf Q$ and the unit space is zero. Consequently $e_\nu(U/\ell U)$ has dimension at least $n-1$ and at least $n$ in the trivial case.

For clarity, passing from the local kernel to the full ray class group does not require a splitting of the integral class sequence. For every finite $\ell$-primary $\Delta$-module $V$, the component of $V[\ell]$ has the same dimension as the component of $V/\ell V$, using the integral Teichmüller projector and the finite abelian group identity on its image. The inclusion of $U[\ell]$ in the ray class $\ell$-torsion now proves the lower bound on $e_\nu C_f$. Finally, passing to the ideal class group of the order $\mathbf Z+f\mathcal O_R$ amounts to additionally killing local units from $(\mathbf Z/f\mathbf Z)^\times$: the ideals prime to the conductor are the same, and an order-principal generator is allowed any invertible rational residue at $f$. This kernel has trivial $\Delta$-action. Its nontrivial $\nu$-component vanishes, proving the ring class assertion. None of these estimates bounds $p$ uniformly when the curve and all poles vary.

## 4. One more local condition at the auxiliary prime and a nontrivial test from a single split pole

There is a stronger version of (2) using modulus $f\ell^2\mathcal O_R$. For every considered $p$ this modulus is prime to $p$. Write $C^+=\mathrm{Cl}_{f\ell^2\mathcal O_R}(R)/\ell$ and let
$$
                 U_\ell=\prod_{w\mid\ell}
                       \mathcal O_{R_w}^\times/
                            \mathcal O_{R_w}^{\times\ell}.
$$
For odd $\ell$, every element of $1+\ell^2\mathcal O_{R_w}$ is an $\ell$-th power in $1+\ell\mathcal O_{R_w}$, by the convergent logarithm and exponential on the latter group. Thus $U_\ell$ is also the units modulo $\ell^2$ quotient by $\ell$-th powers. The natural ray map $j_\ell:U_\ell\to C^+$ uses these local residues at $\ell$ and residue one at $f$; either simultaneous Artin convention gives the same subspaces.

If $\ell$ does not split in $K$, put $W=0$. If $\ell$ splits in $K$, let $W\subseteq U_\ell$ be the product of the unramified Kummer lines in the unit classes modulo $\ell$-th powers over the fields $R_w$: this means the classes whose $\ell$-th roots generate unramified extensions, including the zero class. In this split case each $R_w$ contains $\mu_\ell$. Indeed the decomposition subgroup of $\operatorname{Gal}(F/\mathbf Q)$ at an $\ell$-adic place acts trivially on $K$ and therefore does not contain $c$. It maps isomorphically onto the decomposition subgroup in $\Delta$ and $F/R$ splits there. The unramified line has dimension one by the uniqueness of the unramified extension of degree $\ell$ over the local field containing $\mu_\ell$. Its valuations are multiples of $\ell$, so it is a subspace of the specified units modulo powers.

Let $H^+_{\nu,f}$ be the stable subfield of the ray class field with quotient group
$$
                 e_\nu C^+\big/e_\nu j_\ell(W).
$$
Then $p$ splits completely in $H^+_{\nu,f}$, and
$$
        [H^+_{\nu,f}:R]\ \ge\
          \begin{cases}
             \ell^n,&\nu\ne1,\\
             3^{n+1},&\nu=1 .
          \end{cases}                                               \tag{3}
$$
In particular, a **single** pole split in $K$ forces a completely split coefficient prime in an extension of degree divisible by $\ell$, even if the ordinary component vanishes. This field is determined by $K,\ell,f$ also in the split case; its definition uses the canonical unramified local lines, without orienting the actual rotation or specifying its local Frobenius. It contains the field of (2), by forgetting the auxiliary modulus. For $\nu\ne1$ rational residue units still have trivial projection and one may use the corresponding quotient of the order class group.

To prove the splitting statement, first consider a nonsplit $\ell$ in $K$. The dihedral extension $H/K$ is unramified at $\ell$ by §1. If $K$ is unramified inert there, the whole local extension over $\mathbf Q_\ell$ is unramified. Its Frobenius lies outside the rotation subgroup and has square one, so the relative extension over $K$ is trivial. If $K$ is ramified instead, the inertia group at $\ell$ in $H/\mathbf Q$ is generated by a reflection, of order two: it surjects onto quadratic inertia and its intersection with the rotations is trivial. Inertia is normal in the decomposition group; an order-two reflection in an odd dihedral group is its own normalizer. Thus again the relative extension is trivial. In either nonsplit case $\Gamma$ is an $\ell$-th power locally at all places above $\ell$, using restriction from $R$ to $F$ as in §2. If $\ell$ splits in $K$, the unramifiedness of $H/K$ ensures precisely that the class of $\Gamma$ is in the unramified Kummer line in each $R_w=F_w$. In both cases the valuations at $\ell$ are divisible by $\ell$. By weak approximation multiply the same representative by an $\ell$-th power so it is a unit at all these places and congruent to one at the given $f$. The residue tuple above $\ell$ now represents an element of $W$. The ray class of the resulting principal fractional ideal lies in $j_\ell(W)$ modulo $\ell$, by the principal idèle relation. Repeating the last displayed ideal calculation in §2 gives $e_\nu[\mathfrak p]\in e_\nu j_\ell(W)$, as asserted.

For the dimension, the free part of the compact $\ell$-adic completion of the product $\prod_{w\mid\ell}\mathcal O_{R_w}^\times$ has characteristic-zero representation $R\otimes\mathbf Q_\ell$, by the logarithm on an open subgroup. This is the regular representation of $\Delta$ by the normal basis theorem. The integral Teichmüller projector therefore shows that its free $\nu$-part has rank one. The dimension of this component modulo $\ell$ is at least one, and it increases by the dimension of the $\nu$-part of the local $\ell$-power torsion modulo $\ell$; this follows from the elementary structure of a finitely generated $\mathbf Z_\ell$-module applied to the projected component.

When $\ell$ splits in $K$ there is one additional dimension. Each $R_w=F_w=\mathbf Q_\ell(\mu_\ell)$ then has $\ell$-power roots of unity exactly $\mu_\ell$. The product of these lines is induced from $\omega_\ell$ on a chosen decomposition subgroup; there $\nu=\omega_\ell$ since $\chi_K$ is trivial. It contributes exactly one $\nu$-dimension. Also in this case $\dim e_\nu W\le1$: the product of the one-dimensional unramified Kummer lines is induced from a single one-dimensional decomposition-group character, so its $\nu$-component has multiplicity at most one. Thus the loss in the final quotient is at most the extra torsion dimension in this case. When $\ell$ is nonsplit there is no loss from $W$.

The $n$ split-pole residue factors and these $\ell$-adic units are independent factors of the modulus before quotienting by global units. The latter cost at most one $\nu$-dimension, and none if $\nu=1$. Applying the $\ell$-torsion injection argument of §3 to the full modulus gives $\dim e_\nu C^+\ge n+1+\mathbf 1_{\ell\ {\rm split\ in}\ K}-\mathbf 1_{\nu\ne1}$. Subtracting $\dim e_\nu j_\ell(W)\le\mathbf 1_{\ell\ {\rm split\ in}\ K}$ proves (3). For $\nu=1$ this simply includes the cubic cyclotomic ray quotient at $9$; $p\equiv-1\bmod9$ already satisfies that component.


## 5. Explicit ordinary obstructions for arbitrary original invariants

Here is a consequence of the $f=1$ theorem which already excludes original fields with no true-pole hypothesis. Use the real cubic fields of [the exact-support theorem, §4](R2119-the-exact-prime-support-of-the-cubic-rotation-radical-and-a-dyadic-class-obstruction.md). Let $t\ge5$ be odd and prime to three, with $D_t=4t^3-27$ nonsquare; write $R_t=\mathbf Q(\sqrt{D_t})$, $K_t=\mathbf Q(\sqrt{-3D_t})$, and let $T_t$ be the splitting field of $g_t(X)=X^3-tX-1$. For *any* $p>37$ with $p=8\bmod9$, if $g_t$ is irreducible modulo $p$, no non-CM curve of any rational invariant can have $K_t$ as its actual Cartan field at $p$. For each fixed $t$ this excludes exactly two thirds of the primes satisfying the two elementary conditions $p=8\bmod9$ and $p$ inert in $K_t$, up to the finite ramified primes, by this irreducibility test. For every finite preassigned set of such integers $p$ (with only primality and the residue modulo nine required in advance), infinitely many different $K_t$ are ruled out simultaneously at all of them.

For completeness the polynomial is irreducible over $\mathbf Q$ since its reduction at two is $X^3+X+1$. Its positive nonsquare discriminant is $D_t$, so $T_t$ is totally real with group $S_3$ and quadratic field $R_t$. Its cyclic cubic extension over $R_t$ is everywhere unramified. The primes two and three do not divide $D_t$. At $r\ge5$ a repeated factor of $g_t\bmod r$ cannot be a triple root: the second derivative would force that root to be zero, contradicting its constant term. A repeated-root polynomial must therefore have one simple rational root, which lifts by Hensel, and the local Galois group of its splitting field has order at most two. The unramified assertion follows even when $D_t$ has square factors. A rational prime $p>37$ with $g_t$ irreducible modulo $p$ has Frobenius a three-cycle. It splits in $R_t$ but not in $T_t$. Since $p=8\bmod9$ it is inert in $\mathbf Q(\mu_3)$ and hence inert in $K_t$. For $\ell=3$ the field $R$ of the theorem is $R_t$; conjugation on its ordinary ideal classes acts by inversion since the norm ideal has rational generator. The cubic class field $T_t/R_t$ therefore lies in precisely the component $e_\nu C_1$. The required splitting of $p$ is contradicted. This differs from the earlier dyadic test of the cited §4, which required the specific support $S=\{2\}$ and $3\parallel p+1$.

The intersection $T_t\cap\mathbf Q(\mu_9)$ is $\mathbf Q$: the only nontrivial abelian subfield of $T_t$ is its real quadratic field, while the only quadratic subfield of $\mathbf Q(\mu_9)$ is imaginary. Chebotarev consequently makes the specified progression independent of the $S_3$ condition. Within that progression, inertness in $K_t$ means an even permutation, and exactly two of the three even permutations are three-cycles. This computes the density of the explicit test among candidate primes, with no distribution assumption on exceptions.

To construct the simultaneous examples, at each preassigned $p$ cubing is bijective on $\mathbf F_p$, so $4t^3-27$ ranges over all residues. There are $(p-1)/2$ nonsquare-discriminant rows, each with one root, and one singular row with two distinct roots. The number of pairs $(t,x)$ with $g_t(x)=0$ is $p-1$, since each $x\ne0$ gives the unique $t=x^2-x^{-1}$. It follows that the number of distinct-three-root rows is $(p-5)/6$, and exactly $(p+1)/3$ rows have irreducible cubic. Choose one such residue of $t$ at each $p$. The values of the nonconstant integer polynomial $4x^3-27$ have infinitely many prime divisors: for a proposed finite list containing $3$, take $x$ divisible by $27$ times their product; $(4x^3-27)/(-27)$ is an integer coprime to that whole list and can have absolute value greater than one. Hence choose a new prime $r\nmid6$ outside the preassigned primes and all previously constructed quadratic discriminants at which $4x^3-27$ has a root. The derivative is nonzero there, so choose a lift mod $r^2$ of valuation exactly one. Chinese remaindering gives positive large $t$ with this lift, the required irreducible residues, odd parity and $t=1\bmod3$. Then $D_t$ is positive and nonsquare and $r$ ramifies in the new $R_t$ and $K_t$. Iterating supplies infinitely many distinct fields. Nothing here claims that smaller candidate primes in the complementary Frobenius classes are actually exceptional.
