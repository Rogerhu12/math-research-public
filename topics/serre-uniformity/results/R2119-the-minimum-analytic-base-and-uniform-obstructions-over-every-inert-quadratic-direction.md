# The minimum analytic base and uniform obstructions over every inert quadratic direction

**Theorem (proved).** Keep the notation of [the division tower calculation](R2119-exact-unramified-projective-quotients-at-every-finite-anticyclotomic-layer.md) and the [single radical extension](R2119-one-radical-removes-all-pole-inertia-with-exact-finite-level-control.md). Consider Galois extensions $A/\mathbf Q$ whose Galois groups are compact $p$-adic Lie groups with solvable Lie algebra. Ask that $VA/A$ have an infinite everywhere-unramified quotient split at every prime above $p$.

* Such an $A$ exists precisely when $b=\infty$. In this case the minimum possible Lie dimension of $A/\mathbf Q$ is one for integral $j$ and three for nonintegral $j$.
* For **every** imaginary quadratic $J\ne K$ in which $p$ is inert, let $J_m^-$ be its anticyclotomic layers and $u'_m=(m-s_J)_+$, with $s_J$ its initial unramified length. Over
$$
                 A'=L J_m^- F_n
$$
the maximal unramified $p$-split quotient in the relative division tower, for arbitrary $b$, is
$$
 \frac{U(a,1)}{U(\min(b,a+1+u'_m,\max(t,n)),
                   \min(1+u'_m,a+b,\max(t,n)))}.                    \tag{1}
$$
In particular if $b=\infty$, take $n=m+a+1$ for nonintegral $j$ and $n=0$ for integral $j$. At every finite $m$ the log degree is exactly $3u'_m+2$. As soon as $u'_m\ge2a-1$, the class group of this $A'$ modulo the primes above $p$ has a quotient
$$
                       (\mathbf Z/p)^2\oplus\mathbf Z/p^{2a-1}.
$$
This last conclusion holds simultaneously for every such $J$, without controlling its class number or its intersection with the residual field.

## 1. Necessary local fields

Use the standard closed subgroup and Lie correspondence results for compact $p$-adic Lie groups (Dixon, du Sautoy, Mann and Segal, *Analytic pro-p Groups*, 2nd ed., 1999, Chapters 8–9). The image $H$ of $\operatorname{Gal}(VA/A)$ in $\operatorname{Gal}(V/\mathbf Q)$ is normal. Its Lie algebra is an ideal of $\mathfrak{sl}_2$, and the quotient Lie algebra is solvable since it comes from $A/\mathbf Q$. Hence $H$ is open. Any closed normal subgroup of $H$ of infinite index has zero Lie algebra and is finite. A finite normal subgroup centralizes an open subgroup, and is therefore trivial by the faithful projective adjoint action. Consequently an infinite quotient as in the question requires the full extension $VA/A$ to be unramified and split at $p$.

The local field of $A$ above $p$ must thus contain the whole local image field of $V$ (local fields here mean unions inside a fixed algebraic closure). For finite $b$ this has nonsolvable Lie algebra by the local calculation, impossible. For $b=\infty$ it contains over $K_p$ the unique anticyclotomic $\mathbf Z_p$-extension, so the dimension is at least one.

At any pole $q$ the kernel on absolute local inertia of the map to $A$ must be contained in the kernel of the map to $V$. Hence the inertia of $A$ there has an infinite pro-$p$ quotient by the Tate calculation. Wild inertia has finite image in a compact $p$-adic analytic group for $q\ne p$. The remaining inertia has one-dimensional Lie algebra and a Frobenius lift acts there by $q$ (use arithmetic Frobenius). These statements follow from the tame relation, after quotienting the finite wild image. In particular the local Lie algebra has dimension at least two and is nonabelian. Indeed some positive power of the lift is in any chosen open normal uniform subgroup and still acts by a nontrivial scalar, which is impossible in an abelian open subgroup.

## 2. Why two dimensions cannot suffice

Suppose the global Lie algebra $\mathfrak g$ is two-dimensional with a pole present. It is nonabelian, with one-dimensional derived line. The logarithm of the character of the global group acting on this line is a nonzero additive character to $\mathbf Q_p$, by the Frobenius action just found. It is proportional to the logarithm of the cyclotomic character by global class field theory over $\mathbf Q$. For instance by Kronecker–Weber, the product of the local unit groups away from $p$ has no continuous additive character to $\mathbf Q_p$, since elements of finite order are dense in it.

The decomposition group at $p$ now has two independent additive characters upon restriction over $K_p$. One is cyclotomic and the other comes from the required anticyclotomic extension. They are independent even on arbitrarily small open subgroups by their opposite conjugation actions. Their differentials are therefore independent. This would force the local Lie algebra to be all of $\mathfrak g$ and at the same time abelian, a contradiction.

The bounds are attained by $LK^-_\infty$ for integral $j$ and by $LK^-_\infty F_\infty$ otherwise, by the single radical theorem. The latter has dimension at most three since the radical over the cyclotomic field contributes at most one. This proves minimality.

## 3. Replacing the anticyclotomic direction

Work globally over $KJ$. Its projective image is a subgroup of index at most two in the image over $K$. It contains $U(a,1)$ since $p$ is odd, and the remaining rotations still have order greater than two. Its derived group is thus $U(a,2a)$ by the same commutator calculation. Over $KJ$ the single radical argument again shows the intersection with $A'$ is abelian: the derived subgroup of the radical side is procyclic while the first abelian quotient of $U(a,2a)$ is a pure rotation plane. The field $KJ$ is unramified at $p$, so the nontrivial mod-$p$ cyclotomic action used there is available.

The $p$-part of this projective abelianization transforms by the quadratic character of $K$ under $\operatorname{Gal}(KJ/\mathbf Q)$. On the abelian side of $A'$ only the trivial character and the character of $J$ can occur in the $p$-part. They are distinct from the character of $K$. This proves the claimed global relative group, even if $J$ already lies in $L$. Locally at $p$ the two quadratic completions are identical and the anticyclotomic local direction is unique. Thus only $u_m$ changes to $u'_m$ in the local calculation. At the poles the new tower is unramified over $J$ and any quadratic ramification of $J$ has degree prime to $p$. The pro-$p$ tame coordinate has the same index as before. This proves (1) by taking all conjugates, since $A'$ is normal over $\mathbf Q$. The [derived group formulas](R2119-the-class-exponent-cost-of-the-initial-unramified-layers-and-exact-derived-groups.md) and class field theory give the last assertion.
