# Effective binary witnesses for the real sign and the unramified cubic at two

**Proved.** Suppose the non-CM $E/\mathbf Q$ has an actual Gaussian coefficient above $37$ and its positive nontriple contact support outside six is empty ($U=1$). Let $H=\mathbf Q(E[2])$, let $F$ be its quadratic sign field and write $D=|\operatorname{disc}F|$. For any selected Gaussian layers of product $P$, the following statements hold effectively.

* If $F$ is real, or $H/F$ is unramified at its dyadic places, there is an odd split prime of $F$ with nontrivial three-cycle in $H/\mathbf Q$ of size $r\ll\sqrt D$. As a consequence $D\gg_\epsilon P^{2\sqrt{\mathrm e}-\epsilon}$. If all but a bounded product of the layers have one quartic companion, the exponent improves to four, with the implied constant depending on that bounded product.
* The only case beyond these hypotheses has $F$ imaginary, two inert in $F$, and $H/F$ tamely ramified at its unique dyadic prime. In this case, writing $h(F)$ for the ordinary class number, one has an effective odd three-cycle
$$
                         r\ll D(1+\log D)/h(F).                         \tag{1}
$$
In particular a common quartic companion of product $m$ forces $m^2 h(F)\ll D(1+\log D)$. The [all-input effective square-root bound for $P$](R2119-quadratic-and-cubic-differences-on-the-same-gaussian-levels.md) covers this case without a class number assumption.

Here $F$ is the actual binary field of $E$ in the indicated branch. [R1332, §3](R1332-original-Gaussian-cubic-difference-removal-and-variable-sign-witness.md) proves $H/\mathbf Q$ has group $S_3$ and the cubic character $\theta$ of $H/F$ has conductor dividing $2\mathcal O_F$, with no archimedean sign. At any odd split ideal detecting $\theta$ the rational prime is unramified in $H$ with three-cycle Frobenius. Conversely, an ideal prime to two with nontrivial $\theta$ contains such a prime factor: conjugation inverts the character, so it evaluates trivially at every nonsplit odd prime ideal fixed by conjugation. These observations apply also to a split prime ideal of norm $r$ in the unramified class group argument below, which initially permits dyadic factors.

## The split dyadic symbol of the original curve

At two the curve is potentially good (a pole is incompatible with $2=\pm1\bmod p$ for an exceptional $p>37$). In the genuine quartic comparison $E[p]\simeq A_b[p]$ provided by R1332, the reference has dyadic inertia of two-power order. Indeed over $I=\mathbf Q(i)$ inertia acts through Gaussian units on prime-to-two torsion: the finite geometric automorphisms commute with the full CM action, and its centralizer in the rational good-fiber endomorphism algebra is $I$. The twists multiply this inertia by fourth roots of unity. The passage from $I$ to $\mathbf Q$ contributes at most two. On the potentially good original curve finite inertia is faithful after reduction modulo $p>37$. Hence $E$ acquires good reduction over a local field of two-power ramification index $e$: one may take the inertia-kernel extension over the maximal unramified base and descend to a sufficiently large finite unramified base. The change of discriminant to a good equation gives $12\mid e\,v_2(\Delta_{\min})$, so
$$
                            3\mid v_2(j(E)).
$$
This uses $j=c_4^3/\Delta$ and applies to all genuine quartic Gaussian coefficients, including $p=11\bmod12$.

Suppose two splits in $F$. The image of the local decomposition group on the binary module is then in the cyclic group of order three. An abelian cubic character of $\mathbf Q_2$ is unramified, since the residue units and principal units have no cubic quotient. A nontrivial Frobenius would therefore permute the three nonzero two-points cyclically over the unramified cubic extension. Take their three $x$-coordinates in a short Weierstrass model over $\mathbf Q_2$. All three pairwise differences have identical valuation, since Frobenius is an isometry cycling the pairs. Thus the cross-ratio $\lambda$ defining the Legendre invariant satisfies $v_2(\lambda)=v_2(1-\lambda)=0$. In the residue field $\mathbf F_8$, $\lambda^2-\lambda+1$ is nonzero, since there is no primitive cube root of unity. The formula
$$
       j=2^8(\lambda^2-\lambda+1)^3/(\lambda^2(1-\lambda)^2)
$$
would give $v_2(j)=8$, a contradiction. The dyadic primes of $F$ in the split case therefore both have trivial cubic Frobenius.

## Producing a short ideal and removing two

If $\theta$ is unramified, it factors through the ordinary ideal class group. By Minkowski some integral ideal of norm $\ll\sqrt D$ represents a class on which it is nontrivial, with an absolute constant in both signatures. For split two its dyadic factors have value one by the preceding argument. For inert or ramified two the unique prime ideal has trivial value by anticyclotomicity and odd order. Removing the dyadic factors leaves a nontrivial odd ideal and hence the desired odd three-cycle.

Now suppose $\theta$ is ramified at two. The order-three tame unit character requires residue units of order divisible by three. Therefore $2$ is inert in $F$ and $D$ is odd. For $F$ real, its signed fundamental discriminant is $D=5\bmod8$. Let $a$ be an odd integer closest to $\sqrt D$ and put $\gamma=(a+\sqrt D)/2\in\mathcal O_F$. Its residue at two is either of the two elements of $\mathbf F_4\setminus\mathbf F_2$, because $(1+\sqrt D)/2$ has irreducible minimal polynomial modulo two. Thus this residue has order three and the nontrivial local character detects it. By principal-idèle reciprocity $\theta((\gamma))\ne1$; there is no archimedean sign, and all other finite places are unramified. Also $0<|N\gamma|=|a^2-D|/4\ll\sqrt D$. Factoring its odd norm ideal proves the claimed bound for real $F$ in the ramified case.

To pass to $P$, if there are two sufficiently large different quartic parts then the [negative quadratic difference bound in the inactive branch](R2119-quadratic-and-cubic-differences-on-the-same-gaussian-levels.md) gives $D\ge V\gg_\epsilon P^{2\sqrt{\mathrm e}-\epsilon}$. Otherwise keep the common-companion class, losing a bounded product of levels. At the same odd three-cycle the actual integer trace of $E$ is odd and the reference trace even, and the common product divides their nonzero difference of size at most $4\sqrt r$, by the [degree-one good model argument](R2118-a-small-odd-three-cycle-and-all-Gaussian-depths.md). Thus $P\ll_\epsilon D^{1/4}$ in the latter alternative. A specified common companion yields the asserted $m$ bound at any such witness.

## An effective class-number dependence for genuinely ramified imaginary sign

It remains to prove (1). In an ordinary ideal class $C$ write $m(C)$ for the least norm of an integral ideal in it, and choose $C$ maximizing $m=m(C)$. Each ordinary class has an integral ideal of norm at most $m$. There are at most $\sum_{n\le m}\tau(n)\le m(1+\log m)$ integral ideals of norm at most $m$ in a quadratic field by comparison of Euler factors. Minkowski gives $m\ll\sqrt D$, so $m\gg h(F)/(1+\log D)$.

Choose an integral ideal $\mathfrak b$ prime to two representing $C^{-1}$ (one can remove its dyadic factor because the unique inert prime is $(2)$). In its complex lattice, $|x|^2\ge m N\mathfrak b$ for every nonzero $x\in\mathfrak b$, since $(x)\mathfrak b^{-1}$ is integral in $C$. The covolume is $\tfrac12\sqrt D\,N\mathfrak b$. A reduced basis $v_1,v_2$, in order of increasing length, has angle of sine at least $\sqrt3/2$. Thus both lengths are $O(\sqrt{D N\mathfrak b/m})$. Coprimality identifies $\mathfrak b/2\mathfrak b$ with $\mathcal O_F/2$. The reductions of this integral basis are a basis of $\mathbf F_4$ over $\mathbf F_2$, hence distinct nonzero elements. Their quotient is a primitive cube root there. Nontrivial dyadic ramification and principal-idèle reciprocity imply
$$
               \theta((v_1)/(v_2))\ne1.
$$
It follows that one of the odd integral ideals $(v_j)\mathfrak b^{-1}$ has nontrivial character, and each has norm $\ll D/m$. Factoring gives (1). No uniform lower bound on the class number is used. The results control the moving binary field and full Gaussian product in the stated branches and leave the unrestricted Serre problem open.
