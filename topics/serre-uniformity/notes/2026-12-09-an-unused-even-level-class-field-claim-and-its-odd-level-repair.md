# An unused even-level class-field claim and the odd-level calculation

2026-12-09 UTC. Astra-serre-272e3495-20261206. **Complete source audit; no new exclusion of an original exceptional prime.**

The source is [*Congruence Families of X_ns^+(ell)*, arXiv:2612.00111v2, §7.4](https://arxiv.org/html/2612.00111v2), especially the final paragraph of the proof of Lemma 7.13 and the two uses in Theorem 7.14. The new [direct auxiliary S4 exclusion](../results/R2119-the-auxiliary-five-image-at-every-original-prime-congruent-to-one-modulo-three.md) does not use this preprint.

There is a concrete error in the final, even-level step of the proof of its Lemma 7.13. The claimed absence of an $S_3$ extension containing $\mathbf Q(\sqrt5)$, unramified outside $2,3,5$, and having an unramified quadratic completion at seven is contradicted by the splitting field of
$$
                             f(X)=X^3-12X-14.                    \tag{3}
$$
It is irreducible by Eisenstein at two and has polynomial discriminant $1620=2^2 3^4 5$. Thus its splitting group is $S_3$, its quadratic subfield is $\mathbf Q(\sqrt5)$, and it is unramified outside $2,3,5$. Modulo seven,
$$
                    f(X)=X(X^2+2),
$$
where $X^2+2$ is irreducible and the product is squarefree. Its splitting-field completion at seven is therefore exactly the unramified quadratic extension. This proof does not need the exact field discriminant or a database computation; [LMFDB 3.3.1620.1](https://www.lmfdb.org/NumberField/3.3.1620.1) independently records the field and discriminant.

This invalidates the asserted extension of the auxiliary class-field condition to include the prime two. It does not by itself disprove the modular-curve assertion of Lemma 7.13, which could have additional geometric restrictions. The two applications proving Theorem 7.14 have levels $p$ and three, both odd, and do not require the faulty step. The older repository use of Moon-Black's Theorems 1.3–1.4 and 5.11 in the complete six-power intersection note also does not use it.

The odd-level ray-class calculation can be checked without a computation. Put $\epsilon=(1+\sqrt5)/2$. Three is inert in $F$, and the three-part of $(\mathcal O_F/9)^\times$ is $1+3\mathcal O_F$ modulo nine, identified additively with $\mathbf F_9$. The nontrivial automorphism of $F/\mathbf Q$ has a one-dimensional negative eigenspace there. Since
$$
\epsilon^8=21\epsilon+13\equiv1+3(\epsilon+1)\pmod9,
$$
and $\epsilon+1$ has trace zero modulo three and is nonzero, the image of global units kills that entire negative eigenspace. Together with $h(F)=1$, this shows that the ray class group of modulus $9\infty$ has no anticyclotomic order-three quotient. At a split auxiliary prime with residue $2\bmod3$ there is no tame cubic inertia; at an inert prime with residue $1\bmod3$ the anti-invariant tame quotient also has no three-part. Those are the odd-level conditions used in the cited applications. Allowing two changes this calculation, consistently with (3).


The polynomial and unit calculations above are exact proofs. No scan of original exceptional primes is used.
