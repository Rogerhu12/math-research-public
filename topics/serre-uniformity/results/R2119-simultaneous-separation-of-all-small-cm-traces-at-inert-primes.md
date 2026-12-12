# Triangular separation for all small cyclic degrees of a CM class orbit

Let $K$ be imaginary quadratic of fundamental discriminant $-D$, $\mathcal O=\mathcal O_K$, $w_K=|\mathcal O^\times|/2$. Suppose $p>73$ is inert in $K$ and $M\ge1$ satisfies
$$
                              4DM^2<p .
$$
Take all the $h_K$ characteristic-zero elliptic curves $E_i$ with endomorphism ring $\mathcal O$, one for each ideal class. At one fixed place over $p$ denote their geometric good reductions by $x_i$, viewed also as supersingular vertices. Write $C_m[x]$ for the sum of targets of cyclic order-$m$ isogenies on $x$ counted by kernels, with $C_1=1$.

**Theorem (proved).** The $x_i$ are all distinct and $w_{x_i}=w_K$. For every $2\le m\le M$ and every $i$ there is a nonspecial vertex $z_{i,m}$ occurring in $C_m[x_i]$ with coefficient $w_K$, absent from every other $C_{m'}[x_j]$ with $1\le m'\le m$. In particular the assertion is triangular over all integers in the range, without a primality or squarefreeness requirement.

## 1. Small isogenies between the initial reductions

Choose the action of $\mathcal O$ on each $E_i$ using the same complex CM type, so that on invariant differentials every $a\in\mathcal O$ acts by the same embedding of $a$. The actions extend over a common field of good reduction, as do the isogenies under consideration. Thus after reduction they still have the same character on tangent spaces. We use the usual CM ideal description (D. Cox, *Primes of the Form $x^2+ny^2$*, 2nd ed. 2013, Ch. 3) and good reduction after finite extension since the CM invariants are integral. Supersingularity also follows from the embedding of the inert quadratic field into the endomorphism algebra at $p$, impossible in the ordinary case.

For any geometric isogeny $f:x_i\to x_j$ of degree at most $M^2$, let $\delta=\sqrt{-D}$ and form the difference
$$
                   h=\iota_j(\delta) f-f\iota_i(\delta).
$$
It has zero differential, while $\deg h\le 4D\deg f<p$ by the triangle inequality for the square root of the degree on the Hom lattice. If nonzero it would be inseparable, of degree at least $p$. Thus $f$ intertwines the $\mathcal O$-actions, since $\delta$ generates $K$ and the Hom group is torsion-free.

In particular every automorphism of $x_i$ lies in $\mathcal O^\times$, by the quadratic centralizer in the supersingular quaternion algebra and maximality of $\mathcal O$ in $K$. All these units occur, so the weight is as claimed. If $x_i\simeq x_j$, compose such an isomorphism back to $x_i$ with the reduction of an ideal isogeny $E_i\to E_j$ of integral ideal $\mathfrak a$ prime to $p$, chosen by the CM description. The resulting endomorphism is in $\mathcal O$ by the same centralizer argument, say $\iota_i(a)$, since the ideal isogeny already respects the action. Thus $N(a)=N\mathfrak a$ and $a$ kills $E_i[\mathfrak a]$ by faithful prime-to-$p$ specialization. This subgroup has annihilator $\mathfrak a$ by the complex lattice description, so $(a)=\mathfrak a$ and $i=j$. This proves distinctness.

## 2. A cyclic generator test

For $m$ as in the theorem the $\mathcal O/m$-module $x_i[m]$ is free of rank one by prime-to-$p$ specialization and the invertible ideal description of the complex elliptic curve. Choose an $\mathcal O/m$-generator $P$. Its additive order is $m$. Put $A=\langle P\rangle$ as a cyclic subgroup and $\phi:x_i\to z=x_i/A$. Then $\mathcal O A=x_i[m]$.

Compare with any $\phi':x_j\to z$ of cyclic degree $m'\le m$, using an isomorphism of targets. The composite $f=\widehat{\phi'}\phi$ has degree $mm'\le M^2$, hence is $\mathcal O$-linear by §1. Since $f$ kills $A$, it kills $x_i[m]$. Therefore $m^2\mid mm'$ and $m'=m$. Writing $f=[m]\nu$ gives an isomorphism $\nu:x_i\to x_j$, so $j=i$ and $\phi=\phi'\nu$. The only contributions are exactly the orbit of $A$ under the units.

The stabilizer of $A$ consists of the central signs. Indeed any unit stabilizing $A$ is an integer modulo $m\mathcal O$ by the generator property. In the two cases with extra units, $\mathbf Z[i]$ and $\mathbf Z[\zeta_3]$, every noncentral unit has second coordinate $\pm1$ in the indicated integral basis, so none can be an integer modulo $m\ge2$. This proves the coefficient assertion. Finally any automorphism of $z$ postcomposed with $\phi$ gives another comparison with the same kernel. It must therefore come from a stabilizing unit and is a central sign by surjectivity of $\phi$. Thus $z$ is nonspecial, as claimed.
