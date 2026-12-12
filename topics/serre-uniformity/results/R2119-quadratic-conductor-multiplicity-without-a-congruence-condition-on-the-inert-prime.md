# Quadratic conductor multiplicity without a congruence condition on the inert prime

**Theorem (proved).** Fix an imaginary quadratic field $K$ ramified at two. Take the actual hypotheses of [the quadratic conductor theorem](R2119-a-quadratic-conductor-obstruction-in-characteristic-two-at-every-inert-level-three-modulo-four.md), dropping $p\equiv3\bmod4$. Thus $p$ is a sufficiently large exceptional prime with Cartan field $K$, $\theta=\delta|_{G_K}\psi$ uses the binary sign and a rotation of order at least $(p+1)/6$, $\theta$ is unramified at two and all unit characters away from $2p$ have order dividing two. Write $U_0$ for the conductor primes away from $2p$. Choose a primitive principal character $\xi$ modulo $p$, a joint reduction at two and $A_*=\exp(L_2^2)$ with $L_i$ the iterated natural logarithms of $p$.

For $s\bmod p-1$ let $e_s$ count the labelled lines of principal pair $\xi^s,\xi^{-s}$ of binary sign type at $4p^2$ failing (1) of the cited theorem at one or more $q\in U_0$. Then
$$
                        \sum_{(s,p-1)\le 2A_*} e_s
                              \ge p^2\exp(-C_K L_2 L_3).              \tag{1}
$$
The conclusion concerns the entire family, without imposing irreducibility. It applies to both ramified rows of [the odd quartic cancellation theorem](R2119-nearly-quadratic-conductor-barriers-and-cancellation-of-all-odd-quartic-contacts.md).

For $p\equiv3\bmod4$ take the even $s$ and use the previous result with $\xi^2$. Hence suppose $p\equiv1\bmod4$. In particular $K\ne\mathbf Q(i)$ since $p$ is inert, and every base order has only signs as units.

## 1. The integral image of the full unit sum

Use the dual homogeneous models of [the two residue characters](R2119-the-two-residue-characters-and-ramified-cm-embeddings-on-the-hurwitz-order.md). In the left model denote the full unit sum by
$$
           A=\sum_{h\in H}\eta(h_2)\pi(h_p),
             \qquad H=R_{\rm Hur}^\times/\{\pm1\},
$$
with $\eta$ a nontrivial character of the residue group of order three. Use $A^\vee$ with the opposite character and dual action on the right. For each $s$, over a sufficiently large complete coefficient DVR $\mathcal O$ at two, take **the image lattices** $A V_{\mathcal O}$ and $A^\vee V^\vee_{\mathcal O}$, where the input functions are integral at all directions. They span the full required spaces over the fraction field. Their ordinary invariant dot product divided by four is integral since
$$
                    [A v,A^\vee w]/4=3[A v,w].
$$
This argument allows involutions with fixed directions; no saturation of the image is asserted.

These lattices are stable under every spherical $T_n$ away from $2p$. Indeed the norm formula applied to $A v$ gives all norm-$n$ representatives modulo signs with the dyadic residue weights, since one side of the unit action completes the ideal representatives. Regrouping by the other unit action gives a sum of full projections of integral vectors. This is also the two-sided Hecke action on the class map of the cited proof. Thus each full projection and its Hecke translates can be reduced in the image lattice. Whenever an unprojected term changes by $2v$ with $v$ integral, its projection changes by $2A v$ **in that lattice**. This last assertion is needed for reduction modulo the full ideal $(2)$.

## 2. Varying the angle before lowering

Write $\theta=\chi\theta_2$ with $\chi$ of odd order $d$. Since $2\Vert p+1$, $\theta_2$ has order at most two. The local order bound in §1 of the quadratic conductor theorem shows $d\asymp p$, and the local odd order $d_0$ at $p$ has index at most $72$ in $p+1$. Thus $\chi$ is a ring character at order conductor $p$, kills the idèle of the prime over two, and $\kappa=\chi_p^{-1}$ has bounded kernel on the projective torus. Write $W=\exp(c_0 L_2 L_3)$ as in [the unequal-order separation theorem](R2119-separating-two-angular-sets-of-unequal-orders-through-the-entire-radial-ramification.md).

For every $u\bmod d$ with $(u,d)\le W^6$ take an odd lift $u'$ and the **actual** product
$$
                      \theta^{u'}=\chi^u\theta_2
                                      =\delta|_{G_K}\psi^{u'} .
$$
It is independent of the lift. The angular rotation order is at least $(p+1)/(6W^6)$, the local angular order grows, and the conductor outside $p$ is unchanged even at three. At each principal index $(s,p-1)\le W^{1/128}$ the good systems for this product number $O_K(\log p)$. To verify the use at unequal orders, apply the single rotation orbit argument of [the class-number test, §1](R2119-a-class-number-test-for-every-detectable-rotation-order.md) with the principal orbit of order $(p-1)/(s,p-1)$ as in [the stacked proof, §1](R2119-a-carmichael-bound-for-unbounded-conductors-by-stacking-principal-series.md). The loss in the first coefficient estimate is bounded by
$$
              O(W^{6+1/128}2^{\omega(p-1)+\omega(p+1)})=p^{o(1)} .
$$
The shift operator uses the ratio of total lines to good lines on that orbit. For a positive good count $t$ it gives integrality and $1+h(J)\ll p^2\log p/t$, and R2065 gives $1+h(J)\gg_K p^2$. This proves the required uniform bound, including the case of zero count. The goodness implication for toric support is the joint dihedral comparison of the Hurwitz proof. Since the fields of $d$th and $(p-1)$st roots are disjoint, simultaneous Galois transport gives the incidence hypotheses of the unequal-order theorem: take a finite normal field containing the systems and the roots, and for the action on positions use the subgroup fixing the principal roots. The binary sign and the two-part of the product are rational. The two dyadic residue lines label the same systems.

## 3. Rank-length comparison at the actual conductor

Project the toric sums with $A$ and $A^\vee$ using the raw angular vectors. All base unit divisors are one. At the full conductor replace $\chi^u\theta_2$ by $\chi^u$ **modulo two**, leaving the same order and same representatives at this step. Each changed scalar is congruent modulo two, including in the angular function before projection, so the assertion holds on the image lattices of §1. The unramified auxiliary characters give the exact Hecke recursion from the maximal order to these orders as in §2 of the quadratic conductor theorem. At a split $q$ the factor is
$$
                         T_q-\chi(\mathfrak q)^u-\chi(\mathfrak q)^{-u},
$$
and at an inert $q$ it is $T_q$. There is no fibre shift. On every primary component outside the $e_s$ failures all these factors are invertible already over the coefficient ring: their residues are units of the appropriate local Hecke algebras. The spherical algebra here is the finite commutative algebra acting on the paired lattices, with its lifted primary idempotents. The adjoint spherical characters agree on the two sides by trivial central character.

It follows that on the good primary part one can lift the initial pairing modulo two by applying these inverses to the genuine full-conductor vectors. In characteristic zero these lifted columns are still supported only on systems incident at the chosen positions. With any fixed spherical insertion the resulting pairing rank is at most the common incidence count. The failing part of the initial pairing has integral lifts of rank at most $e_s$, using the complementary idempotent. The integral divided product of §1 allows reduction of both matrices. The length comparison in §4 of [the truncated cyclotomic theorem](R2119-averaging-the-full-radial-character-in-a-truncated-cyclotomic-ring.md), with $\ell=2$, proves precisely the upper bound (1) of the unequal-order theorem. In particular one does not replace the highly ramified coefficient ring by its residue field in this comparison.

## 4. The whole class pairing

At the maximal order expand with the class representatives of [the characteristic-two graph lemma](R2119-the-two-ramified-ideal-contributions-in-characteristic-two.md). Its expansion is valid by §1 above, with $w=1$ and coefficient three. The labels are $c_i\kappa(x),c_j\kappa(gx)$ with $c_i=\chi(t_i)^{-1}$. The dyadic residue factors and class transports are fixed independently of $u,v,s$, the two angular powers are $u,-v$, and the remaining radial power is $\xi(r_g(x))^{\pm s}$. Normalizer graphs vanish exactly when $u\not\equiv\pm v\bmod d_0$, by local orthogonality. Modulo two the radial arguments are identified up to sign, retaining all the truncated powers of the primitive radial character.

For clarity, the graph lemma used $p\equiv3\bmod4$ for freeness of the Klein subgroup in the pairing on the saturated lattice. This was replaced in §1. Its remaining CRT, lifting, and counting arguments use only inertness and the kernel bound, with the residue line at two nontrivial. Use step one and no two-primary indicators. At one of its fixed indices $\gg_K p$ edges have nonzero sums after grouping by the two labels and radial argument up to sign. In fact the two-label comparison alone excludes all nonidentity collisions outside $o(p)$ inputs. All identity shifts preserve the exact norm ratio, and the two stable representatives have combined residue coefficient $-3$. The first powers in the start-weight version of the lemma are common nonzero scalars at fixed labels, so do not affect this count. The bounded multiplicity of each label turns the surviving edges into $\gg_K p$ distinct nonzero entries. Thus the graph hypothesis and all other assumptions of the unequal-order theorem hold. That theorem gives (1) even with the smaller principal cutoff $W^{1/128}$ in this congruence class.
