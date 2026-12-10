# One untwisted zero fiber for the actual positive cubic orbit

**Proved.** Let $p>37$ be inert in $M=\mathbf Q(\zeta_3)$ and put $n=p+1$. On the original nonsplit-normalizer curve $X_{\rm ns}^+(p)$ form the normalization
$$
               Y_p:\qquad T^3=j .
$$
There is a distinguished rational point $B_0$ at the order-three elliptic point, and a nonconstant map over $M$
$$
                    \Phi_p:Y_p\longrightarrow B_p,\qquad
                              \Phi_p(B_0)=0,
$$
where $B_p$ is a quotient of its Jacobian. The curve, base point, map and target depend only on $p$. They are independent of every varying cubic class, rotation field and denominator below.

Take any non-CM original $E/\mathbf Q$ with $p$ exceptional, $J=j(E)$, and let $P'$ be the point of $Y_p$ over its true rational normalizer marking obtained by adjoining any cube root of $J$. This point has degree at most three over $\mathbf Q$. Suppose for some $\eta>0$ that
$$
             w_J=+1,\qquad p>c_\eta(1+R_J)^{1+\eta},              \tag{1}
$$
with the sign and support in [the cubic-support theorem](R2119-a-cubic-support-bound-for-the-actual-invariant-independent-of-the-rotation-field.md) and $c_\eta$ sufficiently large. Then
$$
                              [2]\Phi_p(P')=0.                    \tag{2}
$$

In fact $\Phi_p(P')=0$ unless **all** the following hold:
$$
 \begin{gathered}
         J\in\mathbf Z,\qquad n=3\cdot 2^a,\qquad R_J=1,\\
       [J]=[2p^r]\ \text{in }\mathbf Q^\times/\mathbf Q^{\times3},
       \qquad
          r=\begin{cases}2&a\ \mathrm{even},\\1&a\ \mathrm{odd}.\end{cases}
 \end{gathered}                                                    \tag{3}
$$
In particular all nonintegral inputs satisfying (1) for one $p$ have their points in the **same finite ordinary zero fiber**, even when the unit-coefficient factorization restrictions of [the convolution theorem](R2119-actual-cubic-cm-points-on-a-pole-for-both-splittings-via-quadratic-convolution.md) fail. We prove the stronger version with (1) replaced by the vanishing of all the specified $\kappa_J\Xi_\theta^{-1}$ point spaces in the CM embedding of $A:y^2=x^3+1$.

## 1. The cover and the quotient

The order-three elliptic point is unique. Over $j=0$ the order-three projective automorphism is regular nonsplit modulo $p$. A nonsplit normalizer containing it must contain it in its torus, since the other coset has order two projectively. Its centralizer is the unique such torus. Thus precisely one necklace is fixed; the corresponding point is rational by uniqueness. The map $j$ has order one there and order three at the other points above zero, by the stabilizer orders. Therefore $T^3=j$ is geometrically connected, with a single rational point $B_0$ over that fixed marking. The deck group $\mu_3$ over $M$ fixes $B_0$; it also fixes each point over a cusp, since the cusp widths downstairs are $p$ (the normalizer has no element of order $p$).

Start on the full arithmetic curve of width $3p$ with the standard Weil determinant at three, keeping all determinants at $p$. This union is defined over $M$. Quotient by the normalizer at $p$ and by the kernel at three of the cubic character of the modular function $j^{1/3}$. This gives $Y_p$ over $M$: the function is defined there by the full-level expansion as in [the four-character theorem, §3](R2119-four-actual-cm-character-spaces-from-one-archimedean-cusp.md); after the $p$ quotient the special-linear character cuts out a cover of degree three, nontrivial by the simple zero just proved. Choose the deck generator $\tau$ with $T\circ\tau=\zeta_3 T$.

Use the exact $J$ row of [the rotation-independent theorem, §§1–4](R2119-removing-the-actual-rotation-field-from-the-large-cusp-cm-comparison.md). At $p$ keep the normalizer-fixed line for each faithful $\theta$ on $(O_M/p)^\times/\mathbf F_p^\times$ satisfying $\theta(\zeta_3)=\zeta_3^{-1}$. At three keep the pullback character of $j^{1/3}$, the indicated one because $p\equiv-1\bmod3$. The resulting projected differentials descend through the quotient just described. For maps to $A$ tensored over $O_M$ with $\overline{\mathbf Q}$ the same descent is given by composing with pullback on Jacobians divided by the covering degree: pullback after pushforward is the sum of the deck actions. Restriction to the stated determinant at three keeps a nonzero row by the standard-component first-coefficient estimate there, and hence a nonzero row at every conjugate parameter. These statements require no input point of large size.

The span descends under exterior coefficient conjugation to an $M$-space of rationalized homomorphisms. Arithmetic $G_M$ acts on the part at $\theta$ by $\Xi_\theta^{-1}$ with $\Xi_\theta=\theta(\psi_{A,p})$, by the common-period computation there. Clear denominators in a basis and take $B_p$ to be the quotient by the identity component of their common kernel. This quotient is defined over $M$ because the span is arithmetically stable. The map $\Phi_p$ is quotient after subtraction of $B_0$, nonconstant since the Abel image generates the Jacobian and the selected differential space is nonzero. The induced action of $\tau$ gives the integral $O_M$-action with $\tau$ acting as $\zeta_3$ on maps by precomposition. Indeed $\tau^2+\tau+1$ has connected image killed by all chosen maps, so descends to zero on the quotient.

For use on Tate modules, the defining maps embed $B_p$ up to a finite kernel into a product of copies of $A$ over $M(A[p])$. In particular $B_p$ has good reduction away from $6p$ over $M$, by unramifiedness of that extension there and the good-reduction criterion. Over a coefficient splitting field the two CM parts of the rational Tate module have characters among
$$
           \psi_{A,\ell}\Xi_\theta
              \quad\text{and their conjugate CM types}.           \tag{4}
$$
Indeed evaluation under the maps gives an equivariant injection into the tensor of the Tate line of $A$ with the dual of the map space. Apply it via the two embeddings of $O_M$; in (4) the finite characters in the second type are the inverses. This argument also works for $\ell=p$. It does not identify integral Tate lattices by an isogeny.

## 2. A torsion value in a small field

Put $L=M(\sqrt[3]J)$. One has $\sigma P'=\tau^u P'$ for $\sigma\in G_M$, $\zeta_3^u=\kappa_J(\sigma)$. Hence $Q=\Phi_p(P')$ belongs to $B_p(L)$ and
$$
                       \sigma Q=[\kappa_J(\sigma)]Q .             \tag{5}
$$
Applying the maps of §1 with exterior coefficients gives the actual point characters $\kappa_J\Xi_\theta^{-1}$. They vanish in the point module by hypothesis, or by the positive mean and rank-zero implication of the cubic-support theorem under (1). Thus $Q$ is torsion, by the finite common kernel on $B_p$.

At $p$ the good supersingular CM scalar $\psi_{A,p}$ modulo $p$ maps inertia onto $\mathbf F_{p^2}^\times$. This is the fundamental character of level two, up to the conjugate convention. For $\ell\ne p$, $\psi_{A,\ell}$ is unramified there. Inertia over $L$ still surjects onto the $2$-primary part of the projective torus of order $n$, since $[L:M]$ divides three. In particular take an inertia element over $L$ projecting to its unique involution. On every summand in (4) this acts by $-1$, as the parameters are faithful. It therefore acts by $-1$ on the entire integral Tate module too. Thus all prime-to-$p$ torsion over $L$ is killed by two.

There is no $L$-rational $p$-torsion: one can take an element of inertia over $L$ whose mod-$p$ scalar on $A$ is a nonidentity rational scalar, since the index is at most three. The finite characters in (4) take value one there, while both CM types reduce to this same nonidentity scalar. The characteristic polynomial on the integral Tate module reduced modulo $p$ has no root one. This proves (2).

## 3. What a nonzero value would force

If $J$ has a pole at $q$, then $q\ge2p-1$ and $q\ne p$ by the original Tate argument of [the pole theorem, §6](R2119-a-cubic-support-bound-at-one-actual-pole-without-an-archimedean-threshold.md). In the prime-to-level Tate disk after finite extension, $P'$ reduces to the same point as a cusp $c$ of $Y_p$. One can work on the covering full curve of level $3p$, which has good reduction: the Tate basis and its cusp have the same reduction and their images give $P'$ and $c$ (apply a deck change if necessary). The composite into $B_p$ extends by the Néron mapping property. Now $\Phi_p(c)$ is killed by $1-\zeta_3$ since $\tau$ fixes the cusp. Thus the two values have orders dividing two and three respectively, and coincide on reduction. Injectivity on prime-to-$q$ torsion forces both zero.

Suppose $Q\ne0$. It remains to determine the two-torsion constraint with its **orientation**. At $2$ the ring $O_M\otimes\mathbf Z_2$ is unramified quadratic, and its residue field is $\mathbf F_4$. The integral Tate module is free over this ring since it is torsion-free. Use the embedding in (4) in which the deck generator acts by $\zeta_3$. After reduction the one-dimensional constituents are the reductions of $\Xi_\theta$ alone, because $A[2]$ is rational over $M$. To justify this on any stable lattice, intersect a full invariant flag over a splitting extension with the extended Tate lattice. The successive submodules are saturated and the rank-one factors reduce to the indicated characters. Reduction of $\mu_3$ is injective.

Accordingly (5) forces $\kappa_J$ to equal the odd-order part of some $\Xi_\theta$. Since the latter is faithful on the projective inertia of order $n$, this requires $n=3\cdot 2^a$ and $\kappa_J$ of order three, ramified at $p$. Away from $2,3,p$ the reference is unramified, giving $R_J=1$. At two the specified character is $\kappa_4^{-1}=\kappa_2$ and at three it is unramified of uniformizer value $-1$, as computed in the cubic-support theorem; its odd part at three is thus trivial. It follows that $v_2J\equiv1\bmod3$ and $J$ is a local cube over $M_3$, hence over $\mathbf Q_3$ by the prime-to-three extension degree. For the first assertion one uses that $M_2/\mathbf Q_2$ is unramified and $J/2$ is a local cube. Thus $[J]=[2p^r]$ for $r=1$ or $2$. The rational $3$-adic unit $2p^r$ must be $\pm1\bmod9$. As $p=3\cdot2^a-1$ is $2$ or $5\bmod9$ according as $a$ is even or odd, this selects precisely (3).

Both $\Phi_p^{-1}(0)$ and $([2]\Phi_p)^{-1}(0)$ are finite because the curve is connected and the maps are nonconstant. The issue left by this reduction is to exclude the non-CM points of degree at most three with the original rational projection in these particular fibers as $p$ varies. Finiteness for each $p$ alone does not give that exclusion.
