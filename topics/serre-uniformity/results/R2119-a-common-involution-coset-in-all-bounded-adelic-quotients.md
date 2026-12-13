# A common involution coset for every bounded projective quotient

Let $X\to\infty$. On a non-CM elliptic curve $E/\mathbf Q$ select attained nonsplit-normalizer levels at primes above 37. Let $\lambda$ be a nontrivial product of their signs. Suppose for fixed $A,\nu>0$
$$
 \operatorname{cond}\lambda,\ \operatorname{cond}\psi\le X^A,\qquad
 W_\lambda=\min_{\lambda(g)=-1}\prod_{\chi_K(g)=-1}P_K\ge X^\nu,
 \qquad \frac{L(1,\psi)}{L(1+1/\log X,\psi)}\to0 ,
$$
where $\psi$ is **any** nonprincipal quadratic character, including a character unrelated to the actual signs. Put $H=\ker\psi\cap\ker\lambda$ in the absolute Galois group and choose $\sigma$ with $\lambda(\sigma)=\psi(\sigma)=-1$. Such a choice is always possible.

**Theorem (proved).** For each fixed $n,C$ consider any finite Galois extension $F/\mathbf Q$ of degree at most $n$, absolute discriminant at most $X^C$, and contained in a projective division field of $E$ at some finite modulus $m$ (take the product of the projective images at all prime powers dividing $m$). The modulus, its number of prime factors, its exponents and the quotient may vary. Eventually, simultaneously for all such $F$, in $\operatorname{Gal}(F/\mathbf Q)$
$$
         (\sigma u)^2=1\quad (u\in H),\qquad
         H\text{ has abelian image, inverted by }\sigma.          \tag{1}
$$
In particular the group is metabelian. The same conclusion holds for the compositum of **all** such $F$ at a given $X$.

For fields contained in an arbitrary **linear** division field with these same degree and discriminant bounds, (1) holds modulo the center of the Galois group. In particular its third derived subgroup is trivial. For a non-Galois subfield of bounded degree and polynomial discriminant one may apply the assertions to its normal closure, by the compositum discriminant bound on the bounded number of conjugates.

**Proof.** If the assertion fails, choose a violating $F$ on a subsequence and take its compositum with the fields of $\lambda,\psi$. The resulting Galois extension has bounded degree and polynomial discriminant by the compositum discriminant bound. By [the negative-coset theorem](R2119-all-frobenius-classes-at-a-vanishing-normalized-quadratic-value.md) each conjugacy class above $\lambda=\psi=-1$ occurs on a set of primes of positive reciprocal mass in $(X^{\nu/8},X^{\nu/4})$. We can pass to a fixed isomorphism type and class on a subsequence. Take $q>\max(37,n)$ throughout. No true pole occurs in this range since the selected product divides $q^2-1$ at a pole.

Choose a degree-one good-model Frobenius lift at any such $q$ as in [the small-residue trace argument](R2119-superpolynomial-separation-of-every-other-actual-field-at-small-normalized-residue.md). Its image in the compositum is a Frobenius since the latter is unramified at $q$, even if the entire division field is ramified. Its true integral trace vanishes. Indeed $q$ itself being a selected coefficient implies potential supersingularity, and otherwise a negative product at least $W_\lambda$ divides that trace, which has absolute value at most $2\sqrt q$. The lift therefore has scalar square on the entire prime-to-$q$ torsion by Cayley–Hamilton.

We must account for the possibility $q\mid m$ even for **every** prime just found. Let $J$ be the joint projective image at all prime powers exactly dividing $m$. The square just considered belongs to the normal subgroup $N$ supported only at $q$. If $q\nmid m$ this is trivial. Otherwise the reduction $\bar N$ is normal in the actual projective image modulo $q$. The kernel of $N\to\bar N$ is a $q$-group and dies in the quotient of order at most $n$.

* If the image at $q$ is full, the reduced square lies in $\mathrm{PSL}_2(\mathbf F_q)\cap\bar N$ by its determinant. This intersection is trivial or the full simple group, of order larger than $n$. In either case its image in the quotient is trivial.
* Otherwise $q$ itself gives an actual nonsplit normalizer, and its rotation field is unramified inert at $q$, as in [the actual angle calculation](R2119-a-growing-cartan-angle-excludes-positive-reciprocal-mass-of-split-trace-zero-primes.md) and [R2118, §4](R2118-effective-same-class-primes-and-all-original-Cartan-depths.md). Our lift acts as a reflection modulo $q$, so its projective square is the identity.

This proves the first assertion of (1) on every indicated conjugacy class. Taking $u=1$ and then any $u$ shows inversion on the image of $H$. Inversion being an automorphism forces this image to be abelian. The quotient by it is elementary abelian. The asserted identities persist in every product of the quotients, proving the final statement. This argument uses bounded degree for only a single violating quotient.

Finally the linear division image maps to the joint projective image with central kernel consisting of simultaneous local scalars. Its image in any quotient is central there as well. Thus the field cut out by the quotient modulo its center is contained in the joint projective field and satisfies the same degree and discriminant bounds. Its group is metabelian, so the original group's second derived subgroup is central and the third is trivial.
