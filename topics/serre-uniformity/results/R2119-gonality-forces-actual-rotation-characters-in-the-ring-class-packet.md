# The common ring class quotient and a supply of actual rotation characters

Let $p>37$ be an actual exceptional prime of a non-CM elliptic curve over $\mathbf Q$ in the full nonsplit normalizer case. Let $M$ be its projective $p$-division field, $K$ the quadratic field fixed by rotations, $n=p+1$ and $\rho$ a faithful character of $\operatorname{Gal}(M/K)=C_n$. The field $K$ is imaginary because complex conjugation is a reflection. Put
$$
 b=2^{\mathbf1_{p\equiv3\bmod4}}3^{\mathbf1_{p\equiv2\bmod3}},
 \quad m=n/b,\quad M'=K(\rho^b),\quad
 H=H_{\mathbf Z+p\mathcal O_K},\quad
 w_K=[\mathcal O_K^\times:\{\pm1\}].
$$
Write $\gamma_p$ for the geometric characteristic-zero gonality of $X_0(p)$.

**Theorem (proved).** $M'\subset H$ and inertia at $p$ is the entire rotation group of $M'/K$. Let $t=b h_K/w_K$.

* If $4t<\gamma_p$, some nonquadratic rotation character factoring through $M'$ has a nontorsion Heegner projection on some prime-level form. Thus it gives [the paired logarithm identity and cusp inequality](R2119-paired-rotation-logarithms-in-the-actual-dihedral-division-field.md) without an analytic nonvanishing hypothesis. For each prime power $\ell^a\Vert m$ with $\ell$ odd, or with $\ell=2$ and $a\ge2$, there exists such a system for which the character order is divisible by $\ell^a$.
* For any $d\mid m$, $d>2$, the exact order $d$ occurs provided
$$
                     2^{1+\omega(d)}(m/d)t <\gamma_p .             \tag{1}
$$
Whenever one order occurs, all the characters of that order occur, allowing the form and coefficient embedding to vary. In particular $h_K=o(p)$ suffices for the first assertion as $p$ grows, and $h_K\le p^{1-\varepsilon}$ for any fixed $\varepsilon>0$ suffices for exact order $m$ at all sufficiently large levels.

## 1. Local inertia and the common field

By [the exact inertia theorem, (294.4)–(294.7)](R294-cartan-scalars-hasse-vanishing-and-exact-inertia.md) the inertia at $p$ lies in the Cartan and has projective index dividing three in the rotations. If its index is three, $p\equiv2,5\bmod9$ so $3\Vert p+1$ and the factor three is removed in $m$. Thus in the quotient of order $m$ its image is the whole group. Also $p$ is inert in $K$. Indeed inertia is rotational and Frobenius conjugates a tame generator to its $p$-th power, its inverse in this cyclic group of order greater than two. Hence Frobenius is a reflection.

At $q\ne p$ with potentially multiplicative reduction, projective inertia is unipotent of $p$-power order by Tate uniformization after a quadratic twist, hence trivial in the normalizer. With potentially good reduction the inertia action is through automorphisms of a geometric good special fibre. The part lying in rotations is cyclic. Any projective element of that part is induced by an elliptic automorphism. Its order is $1,2$ or $3$, also in residue characteristics two and three. Indeed the automorphism acts with determinant one on the prime-to-$q$ Tate module, has integer trace of absolute value at most two and finite order, so a nonscalar automorphism has trace $0,1$ or $-1$. This gives projective orders two or three. Projective order two has characteristic polynomial $X^2+1$ on the original two-dimensional representation and can be nonsplit only when $p\equiv3\bmod4$. Projective order three has eigenvalue ratio of order three and can be nonsplit only when $p\equiv2\bmod3$. The cyclic rotational inertia is therefore killed by $b$. In particular $\rho^b$ is unramified over $K$ away from $p$. At $p$ its order is prime to $p$, so the conductor divides $p\mathcal O_K$.

The Artin character kills rational idèles. In fact class field transfer from the dihedral group to rotations sends a rotation to its product with its inverse and a reflection to its square. Locally the character therefore kills $\mathbf Z_p^\times(1+p\mathcal O_{K,p})$, and away from $p$ it kills all maximal-order units. These are the ring class conditions, so $M'\subset H$. By the ring class number formula for an inert prime,
$$
           [H:K]=h_K(p+1)/w_K,\qquad [H:M']=t .
$$
Here one may use the ideal class description in D. Cox, *Primes of the Form $x^2+ny^2$*, 2nd ed. (2013), Chapters 2–3.

## 2. Small-degree traces on the prime-level curve

On $X_0(p)$ let $x$ be the CM point with lattice $\mathcal O_K$ and any cyclic $p$-line. Its field over $K$ is $H$. Indeed on the local lattice at $p$ the unramified nonsplit units act transitively on the $p+1$ lines, with line stabilizer $\mathbf Z_p^\times(1+p\mathcal O_{K,p})$. At every other prime the stabilizer is the full local unit group, and global units are factored out. This is exactly the CM reciprocity stabilizer. Thus for $D=\operatorname{Tr}_{H/M'}x$, an effective divisor of degree $t$, all $m$ rotations of $D$ have pairwise disjoint support over the algebraic closure.

Let $\sigma$ generate $\operatorname{Gal}(M'/K)$, choosing a lift in inertia at $p$. On $J_0(p)(M')_{\rm tors}$ we have
$$
                            (\sigma^2-1)^2=0.                      \tag{2}
$$
For prime-to-$p$ torsion, semistable monodromy gives $(\sigma-1)^2=0$. For $p$-primary torsion use purely toric reduction over an unramified extension. The $p$-adic Tate module is an extension of an unramified lattice by a lattice with cyclotomic inertia action, by toric uniformization. Thus the prime-to-$p$ part of the exponent of each finite inertia image on $J_0(p)[p^a]$ divides $p-1$. On the $M'$-rational subgroup it also divides $m\mid p+1$, so $\sigma^2$ acts trivially there. The toric assertion follows from the two genus-zero components of the Deligne–Rapoport model of $X_0(p)$; for semistable Tate module uniformization see S. Bosch and W. Lütkebohmert, *Degenerating abelian varieties*, Topology **30** (1991).

Suppose that $U\in\mathbf Z[C_m]$ has augmentation zero, and that every character in its support has order greater than two. If none of those characters occurs with nonzero projection of $[D-t\infty]$ modulo torsion, then $[UD]$ is torsion. This follows by the characteristic-zero cyclic group decomposition, together with the prime-level newform decomposition. Equation (2) implies that $(\sigma^2-1)^2UD$ is principal. This is a nonzero divisor if $U\ne0$, since multiplication by $(\sigma^2-1)^2$ is injective on the indicated support and the translates of $D$ are disjoint. Its positive part has degree at most $2t\|U\|_1$ by the coefficient norm on the group ring. A nonconstant function of this degree forces
$$
                             \gamma_p\le 2t\|U\|_1.                \tag{3}
$$

For the first assertion take $U=\sigma^2-1$. For a specified prime power take $U=\sigma^{m/\ell}-1$. The latter has support exactly on characters of order divisible by the full $\ell$-part of $m$, with no quadratic character for the indicated prime powers. For exact order $d$ take
$$
            U=\left(\sum_{j=0}^{m/d-1}\sigma^{dj}\right)
                  \prod_{\ell\mid d\ {\rm prime}}
                     (\sigma^{d/\ell}-1).
$$
The first factor selects characters of order dividing $d$ and the product removes all proper divisors. This gives (1) from (3). All claims follow by contradiction. This argument does not require four distinct translates after expanding a third difference. It also applies when the order of the translating element is two or three.

## 3. The paired equation

A surviving character $\theta$ is ramified at $p$ since inertia is the full rotation group. On $H$ its Heegner projection of $x$ equals the one computed from $D$ by transitivity of the sum. Passing to the character field by trace and multiplying by a rational denominator do not remove a nonzero characteristic-zero projection. This is the prime-level CM situation of J. Nekovář, [*The Euler system method for CM points on Shimura curves* (2007), §3.1 and Theorem 3.2](https://webusers.imj-prg.fr/~jan.nekovar/pu/euler.pdf). The cusp correction in the modular parametrization makes no difference at a nontrivial character. The prime-level factor does not acquire CM by semistability as explained in the paired logarithm theorem. Thus the character line has dimension one after scalar extension at the chosen embedding. Reflection symmetrization after translation as in that theorem gives the comparison packet and all its disk and cusp conclusions. The projection is of a rational tensor of points before splitting the Hecke and character actions, so scalar conjugation supplies all primitive characters of the same order, together with the conjugate Hecke embeddings.

Finally D. Abramovich, [*A linear lower bound on the gonality of modular curves* (1996), Theorem 0.1](https://arxiv.org/abs/alg-geom/9609012), gives $\gamma_p\ge7(p+1)/800$. Since $b\le6$ and $2^{\omega(m)}=p^{o(1)}$, this proves the asymptotic claims.
