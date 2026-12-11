# The determinant-paired original angles and the positive sign at every full split auxiliary quartic type

**Proved.** Let $p>37$ be an exceptional prime of the original rational non-CM curve $E$. Use the auxiliary primes $d$ and CM forms of [the simultaneous auxiliary support theorem](R2119-a-single-original-prime-forces-full-rotation-support-at-almost-every-small-auxiliary-cm-level.md). For the assertions about a full marking assume the actual projective image at $d$ is $\mathrm{PGL}_2(\mathbf F_d)$. Set $p^*=(-1/p)p,\ d^*=(-1/d)d,\ k=\mathbf Q(\sqrt{-pd})$, and write $\epsilon_p,\epsilon_d$ for the quadratic characters of $p^*,d^*$. Let $\pi_\psi=\operatorname{Ind}_{k}^{\mathbf Q}\psi$ denote the weight-two CM parameter for any of the ordinary class twists in that theorem. Its finite conductor is $p^2d^2$, its central character is trivial, and $\chi_k=\epsilon_p\epsilon_d$. We use unitary normalization when computing root numbers.

Write $V_d$ for the quartic local type pulled back by the actual projective representation of $E[d]$. It is the split principal series of degree $d+1$ at $d\equiv1\bmod4$, and the nonsplit discrete series of degree $d-1$ at $d\equiv3\bmod4$. Write $A$ for a finite orthogonal original angle on the actual projective normalizer at $p$. This includes its real one-dimensional characters and the two-dimensional dihedral characters. The character pairing below also holds after any common Artin twist.

1. For every allowed $d,\psi,A$, the full parameters satisfy
$$
 \pi_\psi\otimes V_d\otimes A
       \simeq \pi_\psi\otimes V_d\otimes(A\epsilon_p)
       \simeq \pi_{\psi\gamma}\otimes V_d\otimes A,                       \tag{1}
$$
where $\gamma$ is the nontrivial genus character of $k$. On the determinant-square rotation subgroup at $p$ the two angles have the same character. On the full rotation group they differ by its quadratic character. On complex conjugation their factors differ by $(-1/p)$.

2. Suppose $p\equiv3\bmod4$ and $d\equiv1\bmod4$, with full image at $d$. For every such original angle and every ordinary class twist,
$$
                    w(\pi_\psi\otimes A\otimes V_d)=+1.                 \tag{2}
$$
In this split auxiliary case the complex $L$-function is entire, and a central zero, if present, has even order. The assertion applies also when $E$ has additive reduction at its own coefficient $p$. In the opposite case $p\equiv1\bmod4,\ d\equiv3\bmod4$, the same positive root number holds for every two-dimensional orthogonal original angle when $d\nmid p+1$, including angles ramified at $d$. Section 4 proves the local assertion and the associated meromorphic functional equation.

3. In the full-image range $d\ge5$, the auxiliary type cannot be obtained, even as a constituent of sums and tensor products, from Artin characters induced from finite characters of totally real or CM fields. The split principal series is nevertheless monomial over its actual line field, which has signature $(2,(d-1)/2)$. Thus (1) identifies the same varying-level $L$-function for a pair of original angles. Positivity of its sign permits both zero and positive even analytic order.

## The determinant pairing

The only nontrivial linear character of the full projective group is the squareclass of the determinant. On either maximal torus its restriction is the quadratic torus character. The split case follows from the diagonal ratio, and the nonsplit case from the norm on $\mathbf F_{d^2}^{\times}$ modulo rational scalars. Thus tensoring a quartic series by this character replaces its parameter $\xi$ by $\xi^3=\xi^{-1}$. The Weyl involution identifies these two parameters in both the principal and discrete series. The Weil pairing on $E[d]$ identifies the pulled-back character with $\epsilon_d$, giving $V_d\epsilon_d\simeq V_d$. Cyclic induction gives $\pi_\psi\chi_k\simeq\pi_\psi$. Their product proves the first equality in (1). The quadratic genus field of $k$ is $\mathbf Q(\sqrt{p^*},\sqrt{d^*})$, and genus theory identifies
$\gamma=\epsilon_d\circ N_{k/\mathbf Q}=\epsilon_p\circ N_{k/\mathbf Q}$ on ideals. The second equality follows by induction. These identities hold before taking traces or deleting Euler factors. They also identify the corresponding twists of the modular abelian varieties up to isogeny after collecting coefficient conjugates, by the isogeny theorem. For original angles measured on the full projective rotation group the determinant character is nontrivial there because the nonsplit torus norm map has both determinant squareclasses.

## Local root numbers in the split auxiliary case

Put $R=A\otimes V_d$. The split principal series $V_d=\operatorname{Ind}_{B}^{\mathrm{PGL}_2(\mathbf F_d)}\xi$ is orthogonal. To check this directly, lift the model to $\mathrm{GL}_2(\mathbf F_d)$ with inducing character $\xi(a)\xi(b)^{-1}$ on $\operatorname{diag}(a,b)$. Equivalently realize it on the vectors $v\ne0$ with $f(cv)=\xi(c)^2 f(v)$, and let the group act by $f(v)\mapsto \xi(\det g) f(g^{-1}v)$. On scalar matrices the action is trivial. The nonzero pairing between two such functions obtained by summing
$$
                     f(v)h(w)\,\xi^{-2}(\det(v,w))
$$
over independent line representatives is well-defined, invariant under the action, and symmetric because $\xi^2(-1)=1$ for $d\equiv1\bmod4$. Irreducibility makes it nondegenerate. The corresponding flag stabilizer has the stated character or its inverse, giving the same principal series. In particular $R$ is orthogonal and has even dimension.

With the standard global additive character, local duality in [Deligne's local constants](https://publications.ias.edu/book/export/html/365) gives is $w(X)w(X^\vee)=\det X(-1)$. At every finite place other than $p,d$, the unitary parameter of $\pi_\psi$ is an unramified inverse pair. At $d$ it is a ramified inverse pair. Indeed, at the ramified quadratic local field the residue character is the quadratic symbol, and conjugation changes a trace-zero uniformizer by $-1$, whose symbol at $d\equiv1\bmod4$ is $+1$. Hence the inducing character is invariant, the parameter splits, and determinant one makes the two characters inverse. For either kind of pair $\lambda\oplus\lambda^{-1}$, local duality gives
$$
         w((\lambda\oplus\lambda^{-1})\otimes R)=\det R(-1),             \tag{3}
$$
since $\lambda(-1)^{\dim R}=1$. This includes any extra ramification of $E$ away from $p,d$.

At $p$ put $\tau=(\pi_\psi)_p\otimes A_p$. This is tame and symplectic. The CM parameter has trivial determinant after normalization, and the original projective normalizer has order dividing $2(p+1)$, prime to $p$. For any tame symplectic parameter of finite inertia and zero monodromy the conductor is even: the inertia-fixed space is symplectic by averaging its pairing, and its codimension is therefore even. If $U$ is an even-dimensional unramified orthogonal parameter, the unramified-twist formula gives
$$
                        w(\tau\otimes U)=1.                              \tag{4}
$$
Indeed the two factors are $w(\tau)^{\dim U}$ and a power $a(\tau)$ (up to the Frobenius convention) of $\det U(\mathrm{Fr})=\pm1$. Both are one. Formula (4) applies equally after tensoring $\tau$ by a finite tame orthogonal parameter.

At $p$ the curve $E$ is potentially good. Otherwise a potentially multiplicative parameter fixes a projective line and the diagonal ratio on inertia has order $p-1$. The point stabilizer in the nonsplit projective normalizer has order at most two. Since $p>37$, this is impossible. For residue characteristic $p\ge5$, prime-to-$p$ inertia for a potentially good elliptic curve acts through a cyclic subgroup of the automorphisms of its good reduction, of order dividing four or six. Thus its projective image on $E[d]$ has order $e=1,2$ or $3$, and lies in $\mathrm{PSL}_2(\mathbf F_d)$ because the determinant is cyclotomic and unramified at $p$.

For $e=1$ apply (4) directly. For $e=2$ the inertia involution is split at $d$, since $d\equiv1\bmod4$ and its determinant is square. Its two eigenvalues in $V_d$ have multiplicities $(d+1\pm2\xi(-1))/2$, both even: exactly two lines are fixed, each with character value $\xi(-1)$. Frobenius preserves the two orthogonal eigenspaces. The nontrivial one becomes unramified after a tame quadratic twist, and (4) applies to both.

For $e=3$, each nontrivial inertia character has multiplicity
$$
              m=\begin{cases}(d-1)/3,&d\equiv1\bmod3,\\
                              (d+1)/3,&d\equiv2\bmod3.\end{cases}
$$
Indeed the trace is two at a split element of order three and zero at a nonsplit one. In the split case the quartic character is trivial on the element of order three. Since $d\equiv1\bmod4$, $m$ is even in both cases. The trivial inertia part has even dimension and contributes $+1$ by (4).

If Frobenius fixes each of the two nontrivial cubic inertia characters, their spaces are mutually dual Weil representations. Their contributions after tensoring with $\tau$ multiply to $\det(\tau\otimes U)(-1)=1$, since $\tau$ has determinant one and even dimension. If Frobenius interchanges them, let $D_3$ be the orthogonal two-dimensional representation of the tame quotient $C_3\rtimes C_2$ with nontrivial cubic inertia eigencharacters and a reflection for Frobenius. The nontrivial part is $D_3\otimes U$ with $U$ an unramified orthogonal representation of dimension $m$. To verify this, diagonalize $\mathrm{Fr}^2$ on the first cubic inertia space. Each eigenvalue $b$ gives a two-dimensional constituent with $\mathrm{Fr}^2=b$, with its multiplicity. Such constituents are $D_3$ times an unramified character of Frobenius value a square root of $b$, and both choices give isomorphic constituents. Orthogonality pairs $b\ne\pm1$ with $b^{-1}$, so choose inverse roots there. For $b=1$ choose 1. For $b=-1$ each constituent is symplectic: in the two inertia eigenvectors Frobenius interchanges them with square $-1$, preserving an alternating pairing and no symmetric one. The multiplicity in an orthogonal module is even. Use equally many roots $i$ and $-i$ for these constituents. This proves the stated factorization with $U$ orthogonal. Apply (4) to the tame symplectic parameter $\tau\otimes D_3$. In all three cases the local sign at $p$ is $+1$.

The determinant of $V_d$ factors through the determinant squareclass, so is unramified at $p$. Even dimension gives $\det R_p(-1)=1$. Complex conjugation maps into $\mathrm{PSL}_2(\mathbf F_d)$ for $d\equiv1\bmod4$, whence $\det R(c)=1$ since this group is perfect. At infinity, tensoring the real weight-two parameter by the sign character preserves its isomorphism class, and the even number of copies has sign $+1$. The product formula for $\det R$, (3), and the calculation at $p$ yield (2).

## Analytic continuation and descent

In the split auxiliary case $V_d$ is induced from a finite one-dimensional character of the stabilizer of an actual $d$-line. The two-dimensional original angles are induced from characters of the rotation quadratic field. By Mackey decomposition the tensor product with $\operatorname{Ind}_k\psi$ is a direct sum of inductions of one-dimensional characters from finite composita containing $k$. These are algebraic Hecke characters up to the common unitary normalization. Their infinity types remain nontrivial after the norm pullback, and the other factors have finite order. Their Hecke $L$-functions are entire and satisfy their functional equations. This gives analytic continuation without a general Artin holomorphy hypothesis. Orthogonality of $A\otimes V_d$ and self-duality of the normalized CM parameter identify the functional equation with its dual, so (2) implies the assertion on central order.

For clarity, the field fixed by an actual split Borel has degree $d+1$ and exactly two real embeddings: complex conjugation is a non-scalar split involution and fixes precisely its two eigenlines. Hence its signature is $(2,(d-1)/2)$. The compositum of this field with $k$ is not CM because a subfield of a CM field is totally real or CM. There is also an intrinsic obstruction. Fix a complex conjugation $c\in G_{\mathbf Q}$ and let $J_c$ be the closed normal subgroup generated by its commutators with $G_{\mathbf Q}$. For a totally real or CM field the action of $J_c$ on its embeddings is trivial, since its normal closure is totally real or CM with central complex conjugation. Consequently $J_c$ acts diagonally on any representation induced from a one-dimensional character of such a field. The derived subgroup of $J_c$ acts trivially on all sums, tensors, subrepresentations and quotients of these representations.

For the actual full projective group the image of $J_c$ lies in $\mathrm{PSL}_2(\mathbf F_d)$ and is nontrivial, because the image of $c$ is noncentral. Simplicity and perfectness of $\mathrm{PSL}_2(\mathbf F_d)$ for $d\ge5$ show that even the derived subgroup of $J_c$ maps onto it. The quartic representation is irreducible of degree greater than one and is nontrivial on this simple subgroup. This proves assertion 3. The substitutions in (1) preserve the nonabelian factor. Likewise a rational scalar twist cannot turn $\pi_\psi$ into a form unramified at $d$: the ramification of $k/\mathbf Q$ produces an inertia element interchanging its two inducing lines, and scalar twisting preserves that projective action. The sign and the available Artin formalism leave the actual central nonvanishing and any mixed-field rank-zero implication as separate conditions.

## 4. The positive sign for a two-dimensional original angle at a nonsplit auxiliary type

Now let $p\equiv1\bmod4,\ d\equiv3\bmod4$, still with full projective image at $d$. Let $A$ be a two-dimensional orthogonal original angle, and take $d\nmid p+1$ as in the auxiliary support theorem. The unramified subcase has a useful explicit test. For $A=\operatorname{Ind}_{G_K}^{G_{\mathbf Q}}\nu$, with $K$ the actual rotation quadratic field and $\nu\ne\nu^c$, unramifiedness of $A_d$ is equivalent to
$$
       d\nmid D_K,\qquad \nu|_{I_w}=1\quad\hbox{for every }w\mid d
                       \hbox{ in }K.                                     \tag{5}
$$
If $K$ is ramified, an inertia element outside $G_K$ exchanges the two inducing lines. If $K$ is unramified, restriction to inertia is diagonal with the two conjugate character restrictions, proving (5). For a rational scalar twist use its restriction to $G_K$ times $\nu$ in the same test. The hypothesis holds whenever $E[p]$ is projectively unramified at $d$, in particular at a prime of good reduction of $E$ or of a local quadratic twist. The criterion also allows ramification of the full rotation representation in the kernel of the indicated angle.

Here $V_d$ is the finite discrete series of degree $d-1$. It is self-dual because its torus parameter and its inverse give the same series. Its restriction to the split torus is the regular representation: the character vanishes there off the identity and the degree is the torus order. An irreducible self-dual representation is either orthogonal or symplectic. The one-dimensional space fixed by the split torus excludes a symplectic pairing, so $V_d$ is orthogonal.

Put $\tau=(\pi_\psi)_d\otimes (V_d)_d$. This parameter is symplectic with finite inertia and zero monodromy. Its inertia-fixed codimension is even. Its Swan conductor is $2\operatorname{Sw}((V_d)_d)$, since $(\pi_\psi)_d$ is tame of degree two and acts trivially on all positive higher ramification groups. In particular $a_d(\tau)$ is even without a tameness assumption on the actual $E[d]$. This proves $w_d(\tau\otimes A_d)=1$ in the unramified subcase by (4).

In fact this local sign is one for every such $A_d$. It is tame since $d\nmid 2(p+1)$. Let $K_u/\mathbf Q_d$ be the unramified quadratic extension, with nontrivial automorphism $\sigma$. The irreducible tame quartic parameter $(\pi_\psi)_d$ is $\operatorname{Ind}_{K_u}^{\mathbf Q_d}\mu$, where the two inertia eigencharacters have order four and are interchanged by Frobenius. One can read this from the original ramified quadratic induction: a tame inertia generator exchanges the two inducing lines, has determinant one and square $-1$, while $d\equiv-1\bmod4$ interchanges its eigencharacters under Frobenius. In the unramified quadratic description $\mu^\sigma=\mu^{-1}$, and $\mu(\mathrm{Fr}_{K_u})=-1$ by the determinant-one normalization. Moreover
$$
                \mu^{-1}=\mu\,\epsilon_d|_{W_{K_u}}.                    \tag{5c}
$$
The squares of the order-four residue characters give the quadratic character on $\mathbf F_{d^2}^{\times}$, precisely the norm pullback of the residue quadratic character of $\mathbf F_d^\times$. Both sides of (5c) have the stated uniformizer value because the pulled-back quadratic character takes value one there.

The parameter $\tau$ has every quadratic character of $\mathbf Q_d^\times$ as a self-twist. Its CM factor has the unramified quadratic self-twist by induction, and its marking factor has the ramified $\epsilon_d$ self-twist proved in (1). These generate the local quadratic characters at odd $d$. If $A_d$ is reducible and consists of mutually inverse characters $\lambda,\lambda^{-1}$, the two signs multiply to $\det(\tau\otimes\lambda)(-1)=1$. If the two summands are individually self-dual, they are quadratic or trivial. Both twists of $\tau$ are then isomorphic to $\tau$, and the sign product is $w(\tau)^2=\det\tau(-1)=1$.

If $A_d$ is irreducible, its tame inertia eigencharacters are distinct and are interchanged by Frobenius. Thus $A_d=\operatorname{Ind}_{K_u}^{\mathbf Q_d}\eta$, where $\eta^\sigma=\eta^{-1}$ by self-duality. Indeed a self-inverse inertia character would be Frobenius-fixed and could not belong to an orbit of size two. By (5c) and $V_d\epsilon_d\simeq V_d$, the restriction of $\tau$ to $W_{K_u}$ consists of two isomorphic copies of $\mu\otimes V_d|_{W_{K_u}}$. The projection formula gives
$$
   \tau\otimes A_d\simeq H\oplus H,\qquad
   H=\operatorname{Ind}_{K_u}^{\mathbf Q_d}
                   \big(\mu\eta\otimes V_d|_{W_{K_u}}\big).
$$
The inducing representation is conjugate to its dual, so $H$ is self-dual. The determinant formula for quadratic induction evaluated at $-1$ gives $\det H(-1)=1$: the unramified quadratic factor is trivial on this unit, the character $\mu\eta$ has even exponent $\dim V_d$ in the determinant, and the determinant coming from $V_d$ evaluates the base-field character at $N_{K_u/\mathbf Q_d}(-1)=1$. Thus the sign of $H\oplus H$ is one. This completes the local calculation, including ramification in the actual rotation quadratic field.

At $p$ the CM local parameter is now a principal inverse pair, by the same local uniformizer argument as at the split auxiliary prime above. At the remaining finite places it is an unramified inverse pair. Since $A$ and $V_d$ are both orthogonal of even degree, $\det(A\otimes V_d)=1$. Formula (3) gives local sign $+1$ at every finite place other than $d$, and the weight-two infinity sign is $+1$ in even multiplicity. Thus (2) holds in this case too.

For precision, in this nonsplit auxiliary case there is an elementary virtual induction formula. In $G=\mathrm{PGL}_2(\mathbf F_d)$ let $U$ be the standard unipotent subgroup and $T$ the nonsplit torus. For any nontrivial additive character $\alpha$ of $U$ and the quartic parameter $\xi$ on $T$,
$$
                   V_d=\operatorname{Ind}_U^G\alpha-
                                      \operatorname{Ind}_T^G\xi.         \tag{6}
$$
The difference has degree $d-1$. Its character is $-1$ at a nonidentity unipotent (all nonidentity elements of $U$ are conjugate, with centralizer of order $d$), zero at a nonidentity split semisimple element, and $-\xi(t)-\xi(t)^{-1}$ on nonidentity nonsplit elements $t$. At a nonsplit involution the centralizer has order $2|T|$, giving the same formula. These are the finite discrete-series character values.

Mackey decomposition after pulling (6) back by the full actual projective representation expresses the completed $L$-function as a quotient of products of completed Hecke $L$-functions. This proves meromorphic continuation and the functional equation with the computed positive sign. Its central order is even as an integer, allowing also poles in this formalism. Holomorphy at the center or an implication for algebraic rank requires further input in the nonsplit auxiliary case.
