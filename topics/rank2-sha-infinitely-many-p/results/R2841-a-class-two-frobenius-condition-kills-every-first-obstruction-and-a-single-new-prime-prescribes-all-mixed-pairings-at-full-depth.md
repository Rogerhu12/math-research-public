# R2841 — A class-two Frobenius condition kills every first obstruction and a single new prime prescribes all mixed pairings at full depth

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-a-class-two-frobenius-condition-kills-every-first-obstruction-and-a-single-new-prime-prescribes-all-mixed-pairings-at-full-depth.md)。以下保留全部证明正文。

# A class-two Frobenius condition kills every first obstruction and a single new prime prescribes all mixed pairings at full depth

Fix $A:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, $J=[\sqrt{-3}]$ and any sufficiently large $p$ of either CM type. Put $R=\mathbf Z/p^a$, $V=A[p^a]$ and $D=K(V)$ for arbitrary $a\ge1$. Put
$$
 S_a=\operatorname{Sel}_{p^a}(A/\mathbf Q),\qquad
 L_a=\operatorname{im}\big(H^1_f(\mathbf Q,T_p A)\to S_a\big).
$$
Thus $L_a$ is free over $R$ of rank $2+\operatorname{corank}\Sha(A/\mathbf Q)[p^\infty]$ and a basis reduces to independent residual classes. Indeed the compact Selmer group is the Tate module of the discrete Selmer group and the latter's divisible subgroup gives these images. There is no residual rational torsion.

Let $\Sigma$ contain $p,2,3,5$ and no other primes are required. Over $D$ take the maximal extension $U$ unramified away from $\Sigma$ with Galois group of nilpotency class at most two and exponent dividing $p^a$. It is finite and Galois over $\mathbf Q$. Indeed $H^1$ with constant $\mathbf F_p$ coefficients for this allowed ramification is finite by Kummer theory, so the pro-$p$ group has finitely many generators. Their powers and pairwise commutators suffice in the indicated bounded class and exponent quotient. Include also the fixed old cubic field by compositum, imposing trivial Frobenius there.

Use rational primes $q$ split in $K$ for which Frobenius over $K$ acts by $-1$ on $V$ and has order two on $U$. Call this the involution condition. It uses the same field for every $q$ at a given $p,a$, without using any Selmer basis to define the field. These primes have positive density: the CM image contains $-1$ at every such depth, and its lift fixing the cubic field exists since the scalar has order two. The remaining extension has $p$-power degree, so the preimage of this order-two subgroup contains an involution. In particular $q\equiv1\bmod p^a$, and the primes are regular simultaneously for $A,C=E_{25}$.

Choose a generator of the cyclic angular quotient of order $p^a$ at each prime, with additive character $\lambda_q$ on $G_K$ extended as a crossed homomorphism to $G_{\mathbf Q}$ with sign $\varepsilon_K$, zero at complex conjugation. The first deformation is the module over $R[X]/X^2$ with action
$$
                 g\longmapsto (1+X\lambda_q(g)J)\rho_V(g).
$$
Use two commuting factors for two primes, over $R[X,Y]/(X^2,Y^2)$. This is the rational normalization of the angular variables as in [the alternating presentation](../notes/2026-12-12-an-integral-alternating-presentation-of-the-actual-angular-selmer-complex-over-every-regular-group-ring.md). Projection on a CM line just multiplies each variable by the unit eigenvalue of $J$.

**Theorem.** At every prime satisfying the involution condition the entire usual first connecting map on $S_a$ is zero. In particular every class lifts with its finite conditions. For any distinct such $q_1,\ldots,q_h$, a single further prime $r$ satisfying the same condition can prescribe **arbitrarily and independently** the mixed obstruction forms
$$
             B_{q_i,r}|_{L_a}\in\bigwedge^2_R L_a^\vee,\qquad 1\le i\le h .
                                                                    \tag{1}
$$
Here the mixed obstruction is the coefficient of $XY$ paired by usual duality, after lifting on the axes. These choices occur with positive density with suitable orientation of $r$. One may impose splitting of $r$ over $K$ in all the $q_i$ angles and local triviality of $\lambda_r$ at every $q_i$. All choices of $r$ can avoid any additional fixed finite set.

The point of prescribing (1) is that all individual linear terms have already vanished **at the precision in question**, including on the finite Selmer classes. The commutators prescribing the mixed terms lie one step deeper than those prescribing the ordinary first obstruction in [the simultaneous split calculation](../notes/2026-12-12-a-point-stable-mixed-cm-tower-with-a-prescribed-coordinate-at-every-sufficiently-large-degree-prime.md).

## The one-place cup formula

We give the cochain details, including the first vanishing. Use additive notation for the Weil form $e$ and
$$
                         b(v,w)=e(Jv,w).
$$
It is perfect symmetric with target $R(1)\varepsilon_K$. It is also symmetric and equivariant after the first deformation, by extending $e,b$ bilinearly: $J$ is skew adjoint and commutes with the deforming factor. The following argument works with $V$ over $R$, and with an already deformed module over $R[X]/X^2$ at one old $q_i$, denoting the coefficient ring by $B$ and the module by $M$. Include that old prime in the allowed set $\Sigma'$ for the second case. Assume the new $\lambda$ is locally zero on $\Sigma'$ and its split prime $s$ acts by $-1$ on $M$.

For any two finite Selmer cocycles $x,y$ of $M$, the cup $b(x\cup y)$ has a primitive $f$ with
$$
                 df=b(x\cup y)
$$
on the Galois group unramified outside $\Sigma'$. Here and below we may antisymmetrize in the two classes. The cup is locally zero by finite orthogonality over $K$: at $p$ the old deformation is split, at the old auxiliary prime the local complex is acyclic, and away from these places the ordinary finite conditions suffice. The symmetric form uses $J$, which preserves the finite conditions over $K$. The localization injection for $H^2$ of the target follows after restriction to $K$ by the Kummer sequence on the ring of $\Sigma'$-integers and Brauer injection, since $K$ has class number one. This applies componentwise to the coefficient ring and descends by the quadratic degree.

Normalize the two cocycles to vanish at the new Frobenius by subtracting coboundaries, possible since $-2$ is invertible. Use the primitive for these normalized representatives. The paired connecting map for twisting by $1+Y\lambda J$ is up to the common sign
$$
                     \lambda(\mathrm{inertia}) f(\mathrm{Frob}_s).        \tag{2}
$$
The inertia argument denotes an oriented tame generator. In particular it supplies a unit. To check (2), the global connecting cochain is $\lambda\cup Jx$. At the old allowed places use constant local lifts since $\lambda$ is zero there. At $s$ use the zero lift since the unramified normalized cocycle vanishes on the whole decomposition group. At other places the construction is unramified. Pairing with $y$ in the compact-support cone thus gives the triple cup $\lambda\cup b(x\cup y)$ with the indicated zero local terms. A global primitive is $-\lambda\cup f$. Its local terms vanish except at $s$, where $f$ is unramified and additive and local invariants give (2). This also proves the formula without any freeness hypothesis on $S_a$ or choice of a global lift solving a separate embedding problem. For the deformation ring, coefficientwise pairing uses multiplication and extraction of the $X$ coefficient as perfect trace functional. Retaining the whole $B$-valued formula amounts to pairing with all scalar multiples of the second input.

## Why the involution works at all finite levels

For each place of $K$ above $\Sigma$ choose a generator. The fields of its $p^a$-th roots over $D$ are abelian of exponent dividing $p^a$ and unramified away from $\Sigma$, hence in $U$. An involution acting as $-1$ on $V$ fixes $\mu_{p^a}$ and fixes these radicals: the translation of a chosen root doubles on squaring. Therefore the angular character at the new prime is locally trivial at the old places by the split ratio formula and class number one. At inert or ramified places the same statement follows also from the rational scalar and prime-to-$p$ torsion. This gives the required local triviality as a sign-valued cocycle with the stated normalization at conjugation, or after a local coboundary. At nonsplit places the character is unramified, so it can be made zero on a local reflection by a local change of splitting. In the cone formula over $K$ no change of splitting is needed. Equivalently compute over $K$ and divide by two, the two new places contributing equally by conjugation.

On $G_D$ the ordinary $x,y$ are additive and the primitive has the central multiplication rule of a Heisenberg group, with cross term $\pm b(x(g),y(h))$. This finite group has class at most two and exponent dividing $p^a$ since $p$ is odd. The restriction thus factors through $U$. This remains true after normalizing the representatives at Frobenius, since the new primitive also has this property. On the square of that Frobenius it is zero. The normalized cocycles vanish there and on Frobenius itself, so its primitive at Frobenius is zero by doubling in the target. Formula (2) and perfect finite duality now kill the first connecting map on all of $S_a$.

For the mixed form, lift the two input classes over the $q_i$ dual numbers and apply (2) with $\lambda=\lambda_r$. Its constant term vanishes. The coefficient of $X$ is independent of the lifts, since a change by $X$ times an ordinary class uses just the zero first pairing for $r$. This is exactly the obstruction through $XY$: in the long exact sequence for the old dual numbers the first connecting map is zero, so the ordinary degree-two group embeds by $X$ as the kernel of reduction in degree two. Pairing this kernel with a lift reads its ordinary pairing times $X$. The same description results by lifting on both single axes and extracting the remaining mixed defect.

## Independent triple commutators

Fix a basis $x_j$ of $L_a$ and lifts $\widetilde x_{ij}$ on each first deformation. Use the finitely many primitives for the lifted pairs and let all this data factor through a finite normal extension. Include the $q_i$ angle fields, $U$, the old cubic field, and the $p^a$-radicals of the generators above the $q_i$. Over $D$ with the cubic field adjoined the extension can be taken of $p$-power degree. Indeed the coefficients have unipotent action there, the crossed homomorphisms adjoin additive coordinates and the primitives adjoin central coordinates after those. Intersecting the finitely many conjugate kernels preserves the assertion. As before choose an order-two lift $g_0$ of the scalar $-1$ fixing the cubic field. It is trivial on the old angles and fixes all the indicated radicals. Normalize the lifted cocycles to zero on $g_0$. To do this in the same finite quotient one can first include primitives for every choice of coboundary adjustment to the finitely many representatives. The new primitives then vanish at $g_0$ by the square identity.

On the kernel of the torsion representation with the old angles and cubic field fixed, the joint evaluations of the ordinary $x_j$ fill the whole $V^{\operatorname{rank} L_a}$. Modulo $p$ this follows by the independent residual classes, absolute irreducibility over $\mathbf Q$ and scalar endomorphisms. Restriction to this kernel is injective on residual classes: the splitting group has a central scalar $-1$ (trivial on the old angles) acting by minus one, so inflation contributes nothing. Such a scalar exists also on the combined field because all the odd-degree angle quotients are fixed, and it is central on the torsion field. The image on the kernel is additive and stable under the rational Galois action. Residual surjectivity implies full surjectivity by Nakayama.

Choose $\gamma_i\in G_D$ with $\lambda_{q_i}(\gamma_i)=1$ and with all other old angles zero. This is possible by their distinct ramification outside $D$. Let $u,v$ be in the evaluation kernel just described in the sense that they fix the torsion, angle and cubic fields, with arbitrary prescribed ordinary evaluations. For
$$
                        w_i=[[\,\gamma_i,u\,],v]
$$
the element $[\gamma_i,u]$ fixes all coefficient actions and has lifted evaluations
$$
             \widetilde x_{hj}([\gamma_i,u])
                           =X\,{\bf 1}_{h=i}\,Jx_j(u).
$$
This follows directly from the cocycle multiplication law since $u$ has trivial coefficient action. Hence $w_i$ has zero lifted evaluations on every module, and on the primitive for indices $j,k$ changes the value only for $h=i$, by
$$
             \pm X\big(b(Jx_j(u),x_k(v))-b(x_j(v),Jx_k(u))\big).         \tag{3}
$$
Here $b(Jz,t)=-3e(z,t)$ is perfect. Taking $u$ supported on $j$ and $v$ on $k$ gives any desired entry. Antisymmetrization leaves (3) unchanged. All $w_i$ fix $U$ by its class bound, and fix the radical fields since these are abelian over $D$. They do not change the vanishing of the normalized cocycles at the chosen Frobenius. Their primitive shifts add.

Use the product of these elements times $g_0$ and apply Chebotarev in the common finite normal extension, marking the place to use this representative. The resulting $r$ meets the involution and splitting conditions. Scale the new angular generator to fix the common inertia convention in (2). Equations (2) and (3) give exactly (1). The same argument at $a=1$ prescribes the mixed forms on **all** of $S_1$, since then any residual basis can be used. No finite-primary hypothesis was used.

This is a statement about genuine mixed pairings in the original usual Selmer complex. Their appearance in the bounded table is subject to the remaining zero and finite blocks of that complex.
