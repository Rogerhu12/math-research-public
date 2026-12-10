# A moving rotation field, a moving index and exact cancellation of all positive odd shifted contacts

**Proved.** The class-number-one and fixed-field restrictions in [the Gross nonvanishing theorem](R2119-nonvanishing-on-the-gross-class-and-rotation-family-and-the-actual-conductor.md) can both be removed in the following uniform range. Put
$$
                  W=\exp\big(\log p/(\log\log p)^2\big).
$$
In the analytic statement (1) allow any imaginary quadratic $K$ with $2,p$ inert, $|D_K|\le W^A$, and allow $C\le W^A$, for any fixed $A>0$. Keep the remaining hypotheses, including $B\le p^{1/32}$. The conclusion holds for all $p$ sufficiently large in terms of $A$ alone, ineffectively.

On the original non-CM curve let $p\equiv3\bmod8$ be exceptional with actual rotation field $K$, $2$ inert in $K$, projective inertia of order three at two, and binary sign $\delta$ unramified there. Suppose $|D_K|\le W^A$. Every order $m$ seen on the actual binary-twisted Gross system with
$$
     (p+1)/m\le W^A,\qquad
     v_3(m)=v_3(p+1)
$$
satisfies $N\mathfrak f^{(2p)}(\nu\,\delta|_{G_K})>p^{1/32}$ for all sufficiently large such $p$. If also $v_2(m)=v_2(p+1)$, then
$$
 \boxed{\quad U_{\ne p}\,S_{\rm odd}\gg p^{1/64},\quad}              \tag{1}
$$
where
$$
 U_{\ne p}=\prod_{q\ge5,\ q\ne p,\ v_qJ>0,\ 3\nmid v_qJ} q,\qquad
 S_{\rm odd}=\prod_{v_qJ<0,\ 2\nmid v_qJ}q .
$$
No prime of **positive** odd shifted contact is counted. This applies without any angular hypothesis when $J$ is nonintegral and the [primitive order criterion](R2119-simultaneous-prescribed-prime-powers-in-every-quartic-cuspidal-rotation-support.md) holds, in particular along sequences with bounded $\omega(p+1)$. The condition on $|D_K|$ uses the actual quadratic quotient.

## 1. Direction bounds in moving ordinary ideal classes

Use the notations of the preceding proof. All its local calculations and (4)–(6) are unchanged, since $d=|D_K|$ is odd and square-free, and the order at $p$ exceeds four uniformly. The parameter $H$ satisfies
$$
                         p\ll H\le p^{1+1/64+o(1)}.
$$
All terms with $2\sqrt{N\mathfrak A}>p^{1+1/40}$ may thus be dropped at cost $O_A(p^{-10})$. The implied constants in the rest of the proof may depend on the fixed $A$.

Fix an ordinary ideal class in $K$ and an integral representative $\mathfrak l$ of its inverse class of norm $w\ll\sqrt d$ by Minkowski. It is prime to $p$. For $\mathfrak b$ in this class write $\mathfrak b\mathfrak l=(\beta)$. Even if the representative meets other conductor primes, for any two eligible ideals in this class the ratio of the two generators generates $\mathfrak b_1/\mathfrak b_2$, a local unit at the conductor. Fixing the order $t$ of the character value or of its square, this ratio therefore has $p$-residue in a subgroup of order at most $96Ct$ by the product formula argument of §3 of the preceding theorem. Thus per class there are at most $96Ct$ directions for $\beta$. The number of classes is $O(\sqrt d\log(2d))$ by the same Minkowski and divisor estimates.

In the nonreal part $y\ne0$, using $\beta=(u+v\sqrt{-d})/2$, we now count
$$
                   w(x^2+py^2)=u^2+d v^2 .
$$
The proof of [the two norm lemma](R2119-two-norm-equations-off-the-real-generator-uniformly-in-the-residual-direction.md) applies with the following details. If the original common norm is at scale $Z^2$ take the box of size $O(\sqrt w Z)$, which is below $p^{1+1/32}$ for the retained terms. The same two lines modulo $p$ suffice since $p\nmid w$.

Use the integral lattice form $w(u^2+dv^2-wx^2)/p$ taking the value $(wy)^2$. The determinant squareclass of the four-dimensional form remains $dp$, so the exclusion of a square planar slice is unchanged. On linear slices or the line through zero count the original $y$ with $|y|\ll Z/\sqrt p$. All coefficients in the divisor argument are still polynomial in $p$, uniformly. All factors from enlarging the box, the number of classes, $C$ and the divisor sums are $p^{o(1)}$. Thus the nonreal part costs $p^{-1/16+o(1)}$.

The decomposition (8)–(10) of the preceding theorem uses ideals, so it holds without principality in $K$. The quadratic partial sums for $\chi_K$ are $O(d)$ by periodicity, instead of $O_K(1)$. This changes the hyperbola estimates by only $p^{o(1)}$. Thus (11) there holds uniformly with error $O(p^{-1/20})$, and its main term $M_0$ is $\gg_\epsilon p^{-\epsilon}$ by applying Siegel's theorem to **both** characters.

In the count for $\mathfrak c$ put $\mathfrak c\mathfrak l=(\gamma)$ as before. The largest positive rational integer dividing $\gamma$ divides $w$. In fact at a split prime at least one of the two valuations of $\mathfrak c$ vanishes, and at inert or ramified primes $\mathfrak c$ is prime to the rational prime. Thus the rational content can be removed in at most $\tau(w)$ ways without affecting direction. For $N\mathfrak c\asymp Z$ the remaining primitive vectors have size $O(\sqrt{w Z})$ in the integral basis $1,(1+\sqrt{-d})/2$. Each index-$p$ direction therefore gives $O(\tau(w)(1+w Z/p))$ choices. Here the implied constant is absolute. In particular the estimate (12) of the preceding theorem gains at most a factor polynomial in $d,C$, hence $p^{o(1)}$. The range $N\mathfrak c>p^{1/16}$ still costs $p^{-1/16+o(1)}$ up to the truncation and the errors of (11) sum to $O(p^{-1/20}\log^2 p)$ by the ordinary divisor bound.

## 2. Retaining a positive Euler product

It remains to bound below the multiplier of $M_0$. Write
$$
 M=\exp\big(\log p/(\log\log p)^{3/2}\big),\qquad Z_0=p^{1/16}.
$$
For $N\mathfrak c\le Z_0$ approximate the Ramanujan-weighted sum of (10) by retaining all $\mathfrak c$ supported only at rational primes at most $M$, without any norm cutoff. We show the error in the multiplier is $o((\log M)^{-2})$.

First, among the discarded terms of norm at most $Z_0$, those with $t_{\mathfrak c}>(\log p)^{12}$ contribute $O((\log p)^{-4})$ by the reciprocal totient bound and the sum of the divisor function divided by norm. The others have norm greater than $M$. Applying the direction bound in §1 to dyadic ranges between $M$ and $Z_0$ gives
$$
           \ll (2dC)^{O(1)}(\log p)^{O(1)} /M=o((\log M)^{-2}).
$$
The same assertion holds if $M>Z_0$ by interpreting an empty range literally. Second, the added smooth tail of norm exceeding $Z_0$ is bounded, with $a=1/\log M$, by
$$
          Z_0^{-a}\prod_{\ell\le M}(1-\ell^{-1+a})^{-2}
             \ll \exp(-(\log\log p)^{3/2}/16)(\log M)^{O(1)}.
$$
Here $\ell$ runs over rational primes, by bounding the ideal coefficients by the divisor function. Use $\ell^a\le\mathrm e$ and the prime harmonic sum, taking $p$ large. This is also $o((\log M)^{-2})$.

Before averaging over $j$, the complete sum on this smooth support factors into positive Euler factors. The character is
$$
      \mathfrak c\longmapsto
             \chi_k(N\mathfrak c)\xi^{2j}(\mathfrak c).
$$

At excluded primes or primes not split in $K$ only the trivial ideal occurs. At a split allowed $\ell\le M$ write $z$ for the character value on a prime over $\ell$. The two conjugate values are inverses. By primitivity one may use only one of these prime ideals at a time. Thus the local series sums to
$$
             \frac{1-\ell^{-2}}{|1-z/\ell|^2}
                        \ge\frac{1-1/\ell}{1+1/\ell}.
$$
The product is $\gg(\log M)^{-2}$ by Mertens' theorem. This holds separately for each $j$, hence also for the average. Therefore the real contribution has positive main term at least a fixed multiple of $M_0(\log M)^{-2}$. By §1 all errors together are smaller for sufficiently large $p$. This proves the uniform analytic statement.

## 3. Precise ramification on the given input

The original character is anticyclotomic and trivial on the rational ideles by transfer. At $p$ the field $K$ is unramified inert by the local classification. The quotient of $T$ by its inertia there has order at most $24h(K)$. Indeed killing also all other inertia gives an unramified abelian quotient of order dividing $h(K)$, and the group they generate in the first cyclic quotient has exponent dividing 24. Consequently the analytic condition on the kernel holds with $C\le24h(K)n/m\le W^{2A+1}$ for large $p$. The full three-part ensures nontriviality at two as before. Applying the analytic result and [the common order theorem](R2119-one-rotation-order-for-all-ideal-class-twists-of-the-gross-system.md) proves the asserted conductor obstruction.

Now suppose the two-part of $m$ is also full. Outside $6p$ consider a rational prime $q$.

* At a pole the projective inertia is trivial. The restricted sign ramifies precisely for odd width. The rotation field is unramified there.
* At a positive nontriple contact with zero the projective inertia is cyclic of order three inside $T$ and the binary sign is unramified. Thus the rotation field is unramified and $\nu$ retains the entire cubic inertia.
* At a positive odd contact with 1728 the projective inertia has order two and the binary sign acts nontrivially on that same quotient: over good reduction the order-four automorphism swaps two of the three nonzero two-points. If this involution lies outside $T$, both characters are trivial on inertia over $K$. If it belongs to $T$, the full two-part makes $\nu$ nontrivial on it and the two signs cancel.
* Else the projective and binary inertias are trivial by the tame valuation test in §7 of the preceding theorem.

Thus the conductor norm away from $6p$ equals $(U_{\ne p}S_{\rm odd})^2$. The factor above three is absolutely bounded, because there are only finitely many possible quadratic local algebras and the characters on their unit groups have exponent dividing 24. This proves (1). In particular no upper bound on the size or the number of positive odd shifted contacts enters this conclusion, except through the stated bound on the actual rotation discriminant.
