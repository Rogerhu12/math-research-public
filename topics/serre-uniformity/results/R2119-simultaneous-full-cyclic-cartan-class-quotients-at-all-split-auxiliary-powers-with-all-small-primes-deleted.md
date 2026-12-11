# Simultaneous full cyclic Cartan class quotients at all split auxiliary powers with all small primes deleted

Use the integral original comparison
$$
 E[p]\simeq A_C[p],\qquad A_C:y^2=x^3+C,\qquad
 M=\mathbf Q(\sqrt{-3}),\qquad p>37,\qquad p\equiv2\bmod3
$$
of [the five-torsion calculation](R2119-a-real-cyclic-quartic-class-extension-over-the-five-torsion-pair-field.md), with $E/\mathbf Q$ non-CM of invariant $J\in\mathbf Z$ and actual nonsplit-normalizer prime $p$ of rotation field $M$. No assumption at five is made. Define
$$
       \mathcal R=\{\ell\text{ prime}:37<\ell<p^2/16,\quad
                                         \ell\equiv1\bmod3\}.
$$
Take any nonempty subset $\mathcal L\subseteq\mathcal R$ and any integers $n_\ell\ge1$. For each $\ell$ choose a nonsplit Cartan on the $\ell$-adic Tate module, reduced compatibly at every depth. Inside the original projective $\ell^{n_\ell}$-division field $K_\ell$ take the fixed field $F_\ell$ of that projective Cartan $T_\ell$. Write
$$
                    F=\prod_{\ell\in\mathcal L}F_\ell ,
           \qquad K=\prod_{\ell\in\mathcal L}K_\ell
$$
for the composita. Let $\mathcal B(F)$ be generated in the ordinary class group by **all** prime ideals over all rational primes satisfying either
$$
                    q<p^2/16\qquad\text{or}\qquad 3\nmid v_qJ .
$$

**Theorem.** The fields exist with
$$
 [F:\mathbf Q]=\prod_{\ell\in\mathcal L}\ell^{2n_\ell-1}(\ell-1),\qquad
 \operatorname{Cl}(F)/\mathcal B(F)
       \ \twoheadrightarrow\
      \prod_{\ell\in\mathcal L}\mathbf Z/\big(\ell^{n_\ell-1}(\ell+1)\big).
                                                                    \tag{1}
$$
The map comes from an explicit everywhere unramified extension inside $KM$. It is compatible with norms under increasing the depths or adding primes with compatible Cartans. For a fixed subset, taking inverse limits through all the depths gives a quotient
$$
           \prod_{\ell\in\mathcal L}
                     \big(\mathbf Z_\ell\times\mathbf Z/(\ell+1)\big).
$$
Already at the first layers, taking every prime of $\mathcal R$ gives a quotient of the ordinary class group after the indicated deletions of two-rank
$$
             \#\mathcal R\sim\frac{p^2}{64\log p}.
$$
The varying auxiliary list is available at a single original prime. The fields of (1) also vary with the list and depths.

## 1. Split characteristic polynomials and traceless elements

Let $\chi$ be the quadratic character of $M$. For every $\ell\in\mathcal R$ and every $g$ in a decomposition group at a prime in the deletion set we have, on $V_\ell E$,
$$
 \begin{cases}
  g\text{ has an eigenline over }\mathbf Q_\ell,&\chi(g)=1,\\
  \operatorname{tr}(g)=0,&\chi(g)=-1 .
 \end{cases}                                                       \tag{2}
$$
For inertia at any finite prime the same conclusions hold.

First suppose $q\ne p,\ell$ and $q<p^2/16$. By §1 of the five-torsion calculation the characteristic polynomials on $V_\ell E$ and $V_\ell A_C$ agree on the full decomposition group, here keeping the $\ell$-adic equality. Indeed the integer traces of inertia and of all Frobenius lifts agree by reduction modulo $p$ and the bounds $2$ and $2\sqrt q$, then Cayley–Hamilton and continuity apply. On $V_\ell A_C$ the two CM lines are rational over $\mathbf Q_\ell$ because $\ell$ splits in $M$. They are separately preserved or interchanged according to $\chi$. This proves (2). At arbitrary $q\ne p,\ell$ the inertia part of the same argument uses only the bound $2$.

For $q\ge p^2/16$ with $3\nmid v_qJ$, scaling gives inertia containing an element of order three as in §4 there. Its eigenvalues are the two distinct primitive cube roots, in $\mathbf Q_\ell$. Tame Frobenius conjugation centralizes that element or inverts it according as $q\equiv1$ or $2\bmod3$, while inertia itself is cyclic. This proves (2). At $q=p$, use §3 there. Either a quadratic twist has good supersingular reduction, in which case even powers of Frobenius are scalar and odd powers traceless, or inertia has order divisible by three and the same eigenline argument applies.

It remains to consider $q=\ell$. The integer trace comparison before passing to Tate modules at the residue characteristic gives equality over a common finite extension of good reduction. More precisely, take a good reduction extension for both curves and a Frobenius element for it. It is an inertia element times a positive power of a rational Frobenius lift. The exact trace comparison above at any auxiliary prime different from $\ell$ and $p$ therefore applies. The two reductions are simultaneously ordinary or supersingular, by divisibility of that trace by $\ell$. The CM reduction is ordinary since $\ell$ splits. The rank-one formal subgroup of the $\ell$-adic Tate module of the source is thus stable under the full decomposition group. It is the kernel of specialization to the ordinary special fiber, preserved also by the descent isomorphisms. Since $\chi$ is trivial here, this completes (2).

## 2. The simultaneous projective image

For each $\ell\in\mathcal R$ the residual image is full. Otherwise [R1](R1-exact-remaining-image.md) gives a nonsplit-normalizer prime, whose inertia on $E[\ell]$ is irreducible by [R294, (294.4)–(294.7)](R294-cartan-scalars-hasse-vanishing-and-exact-inertia.md). The ordinary line just proved contradicts this. Fullness passes to every $\ell$-adic depth by the special linear lifting lemma and the cyclotomic determinant, as in [the deep auxiliary neighbor calculation](R2119-positive-signs-and-genuine-mordell-weil-growth-in-every-deep-auxiliary-neighbor-layer.md).

Write $G_\ell=\mathrm{PGL}_2(\mathbf Z/\ell^{n_\ell})$ and $G_\ell^+$ for its subgroup of square determinant classes. The latter is perfect, being the image of the special linear group, itself generated by elementary matrices that are commutators with diagonal matrices of determinant one. Its only possible simple quotient is $\mathrm{PSL}_2(\mathbf F_\ell)$, because the congruence kernel is an $\ell$-group. These simple groups have different orders for distinct primes. The commutator of the joint projective image therefore fills $\prod G_\ell^+$ by Goursat's lemma and induction. Indeed a proper subdirect product would give a common nontrivial quotient, hence a common simple quotient. The determinant square classes are independent of one another and of $\chi$ by the Chinese remainder theorem on cyclotomic characters. Thus
$$
          \operatorname{Gal}(KM/\mathbf Q)=\prod G_\ell\times\{\pm1\}.
$$

The projective Cartan $T_\ell$ is the unit group of the unramified quadratic ring modulo $\ell^{n_\ell}$, divided by scalar units. It is cyclic of order $\ell^{n_\ell-1}(\ell+1)$, by the residue unit groups and the logarithm on principal units. Its index in $G_\ell$ is $\ell^{2n_\ell-1}(\ell-1)$, giving the degree in (1). Let $z_\ell$ be its unique involution. With a trace-zero unit $w$ in the unramified quadratic ring whose square is a nonsquare unit, this is the class of multiplication by $w$.

## 3. A single diagonal subgroup removes every local obstruction

Over $F$ the group of $KM$ is $\prod T_\ell\times\{\pm1\}$. Divide by the subgroup generated by
$$
                          ((z_\ell)_\ell,-1).
$$
The quotient identifies with $\prod T_\ell$, by multiplying each coordinate by $z_\ell$ exactly when the last sign is negative.

Let $g$ come from a decomposition group over $F$ at a deleted prime, or inertia at any finite prime. In the positive-sign case of (2) choose a primitive integral vector on an eigenline for the actual $\ell$-adic matrix. Its eigenvalue is a unit. The reduction of this vector in the unramified quadratic ring modulo $\ell^{n_\ell}$ is a unit because the vector is primitive. Multiplication by an element of that ring having this vector as eigenvector with scalar eigenvalue must itself be scalar, by cancellation. Thus the projective Cartan coordinate is trivial at the full given depth. This uses an eigenline over the local field and remains valid when the eigenvalues coincide modulo $\ell$.

In the negative-sign case the matrix has trace zero. In the unramified quadratic ring the trace of multiplication by $a+bw$ is $2a$. Consequently its unit class of trace zero is exactly $z_\ell$ at every depth. All coordinates use the same $\chi(g)$, proving triviality in the displayed quotient. Complex conjugation is split with distinct eigenvalues, so cannot lie projectively in even one of these nonsplit Cartans. Hence $F$ has no real places.

This proves everywhere unramifiedness and complete splitting, and ordinary class field theory gives (1). Cartan reductions take involution to involution and the quotient maps commute with restriction, so norm compatibility follows by Artin functoriality. A coherent element on the right lifts in the inverse limit on the left by compactness of the finite groups, since each finite set of requirements can be met at a common deeper level. Finally the prime number theorem in the class $1\bmod3$ gives the stated two-rank asymptotic.
