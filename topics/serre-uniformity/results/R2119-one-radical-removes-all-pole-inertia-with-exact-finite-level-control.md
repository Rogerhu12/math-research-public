# One radical removes all pole inertia with exact finite level control

**Theorem (proved).** Use the hypotheses and notation of [the anticyclotomic layer theorem](R2119-exact-unramified-projective-quotients-at-every-finite-anticyclotomic-layer.md). In particular $V$ is the projective division tower of the original curve. Write
$$
   F_n=\mathbf Q(\mu_{p^n},j(E)^{1/p^n}),\qquad
   A_{m,n}=LK_m^- F_n,\qquad 0\le m,n\le\infty ,
$$
taking unions at infinite indices. The maximal everywhere-unramified quotient in $V A_{m,n}/A_{m,n}$ split completely above $p$ is exactly
$$
     U(a,d_m)/U(r_{m,n},s_{m,n})
$$
with
$$
 \begin{aligned}
 t_n&=\max(t,n),\\
 r_{m,n}&=\min(b,a+1+u_m,t_n),\\
 s_{m,n}&=\min(1+u_m,a+b,t_n).
 \end{aligned}                                                    \tag{1}
$$
Thus the formulas for the orders, the [abelianization and derived groups](R2119-the-class-exponent-cost-of-the-initial-unramified-layers-and-exact-derived-groups.md) hold with precisely this substitution. In particular over $A_{\infty,\infty}$ the quotient is infinite if and only if $e_p\le2$, **with no restriction on the denominator**. When this holds, the entire relative division group over this base is unramified and split at $p$. Already at $n=m+a+1$ and finite $m$, its maximal such quotient has log degree
$$
                   3(1+u_m)-d_m .
$$

## 1. Global and local intersections

We check that adjoining $F_n$ leaves both the global relative group and the decomposition group at $p$ unchanged. This step matters because a solvable extension can in principle intersect a noncommutative finite quotient of an open projective image.

Work over $K$, or over $K_p$ for the local assertion, with the fields in the latter case replaced by their local images in an algebraic closure. Write $x=a$ or $b$ respectively. Let $P$ denote the projective image over this quadratic field. The layer theorem gives $P'=U(x,2x)$, with the trivial group understood at infinite depth. For finite $x$ the derived group calculation gives
$$
               (P')^{\rm ab}=U(x,2x)/U(3x,2x)
                            \simeq(\mathbf Z/p^{2x})^2 .
$$
The residual rotation group acts irreducibly on the reduction of this plane modulo $p$. In particular $P'$ has no nonzero procyclic quotient with kernel normal in $P$. Indeed reduction modulo $p$ of such a quotient would give a one-dimensional quotient of the irreducible plane.

Over either quadratic base write $D$ for the Galois group of $A_{m,n}$ and $D_0$ for the group after omitting the radical but retaining the roots of unity. The omitted kernel $R$ is procyclic pro-$p$ by Kummer theory, while $D_0$ is abelian. For $n>0$ conjugation on $R$ is cyclotomic by the action on roots of unity. There is an element of $D$ acting by a scalar different from one modulo $p$, since $K$ is unramified at $p$ and the local quadratic field is unramified. Commuting with this element generates $R$. Thus $D'=R$, also true for $n=0$.

Any common Galois quotient of $P$ and $D$ has procyclic derived group. Its derived group is the image of $P'$, hence trivial. The intersection therefore lies in the abelian part on both sides. The prime-to-$p$ part of the projective abelianization already cuts out the residual field supplied by $L$. Its pro-$p$ part is anticyclotomic, also locally. In the abelian field on the other side the only minus pro-$p$ contribution is from $K^-_m$. Indeed the cyclotomic extension is plus, the residual extension has degree prime to $p$, and the $p$-primary plus and minus parts separate under conjugation since $p$ is odd. This applies to the intersection because the fields are Galois also over the rational base, locally or globally. Hence the intersection has not increased. The global group is still $U(a,d_m)$ and the decomposition group above $p$ is still $U(b,\min(2b,1+u_m))$.

## 2. Inertia at each pole

For a pole $q\ne p$ let $t_q=v_p(-v_q(j))$. The field $LK^-_m$ and the roots of unity of $p$-power order are unramified there. Over the maximal unramified local extension all units admit $p^n$-th roots by Hensel lifting, and the value group is still $\mathbf Z$. The radical therefore has exact ramification degree $p^{(n-t_q)_+}$ for finite $n$. Equivalently, on the pro-$p$ tame inertia coordinate the kernel cuts out precisely the subgroup of that index. The projective Tate representation on this same coordinate has image $1+p^{t_q}\mathbf Z_p N$ for a primitive nilpotent $N$ of square zero. Both maps kill wild inertia and the other prime components of tame inertia. Consequently the new projective inertia is exactly
$$
                        1+p^{\max(t_q,n)}\mathbf Z_p N .
$$
This holds for every pole with the **same** radical, regardless of the prime factors in the numerator. For infinite $n$ it is trivial. At primes of potentially good reduction away from $p$ the projective inertia was already killed by $L$.

## 3. Normal closures

The base is Galois over $\mathbf Q$, so all conjugates under the original global projective image must again be included. The calculation of the normal closure at $p$ is unchanged by §1. The joint normal closure at the poles is now $U(t_n,t_n)$ by §2 and the plane and axial projection argument in the layer theorem. Their product gives (1). These assertions hold directly for infinite indices using closed subgroups, or by intersecting the decreasing local kernels. Counting coordinates proves the last degree formula since $u_m\le m$.

This controls a specified quotient of the original division group. Existence of an infinite split unramified extension over an infinite solvable base does not on its own imply any contradiction.
