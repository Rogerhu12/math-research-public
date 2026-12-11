# A scalar or simultaneously inert dichotomy for the full mass of each CM polynomial

**Proved.** Fix a negative order discriminant $\Delta$, write $\mathcal O=\mathbf Z[\theta]$, $F=\mathbf Q(\sqrt\Delta)$, $h=h(\Delta)$, and use the integer $M_\Delta=B^h H_\Delta(J)$ and $\eta$ in [the CM polynomial estimate](R2119-every-fixed-cm-class-polynomial-forces-many-primes-and-distinct-torsion-positions.md). Let $K$ be the actual nonsplit Cartan field at $p$ and $E_1$ the single [good-outside-the-defects twist](R2119-five-sixths-and-unbounded-height-over-log-conductor-at-every-height.md). For all sufficiently large exceptional $p$ one has
$$
                   |M_\Delta|=U V\,N_{F/\mathbf Q}(\lambda),
 \qquad \log U\ll_\Delta\eta H,\qquad
                  \lambda\in\mathbf Z+p\mathcal O .                 \tag{1}
$$
The three factors are positive, pairwise coprime integers. The last two use only primes $q\nmid 30p\Delta$ of good reduction of $E_1$.

* Each prime of $V$ is inert in **both** $F$ and $K$, with $a_q(E_1)=0$ and supersingular reduction.
* Each prime of the norm factor splits in both fields, acts as a scalar on $E_1[p]$, and is itself the norm of an element in $\mathbf Z+p\mathcal O$. In particular $q\ge p^2|\Delta|/4$, and $(q/p)=1$.

There is also a restriction on the relative torsion positions of the inert primes, given in §3. Neither branch is asserted separately to have positive mass. The total log mass of the two is $hH+O_\Delta(\eta H)$.

## 1. Removing two exceptional positions

Exclude $2,3,5,p$, the prime divisors of $\Delta$ and of the discriminant of $H_\Delta$, and any primes at which a CM root distinct from $0,1728$ meets either of these two values. Apart from $p$ this is a fixed finite set. Their entire contribution to $\log|M_\Delta|$ is $O_\Delta(\eta H)$ by the CM polynomial estimate.

At any remaining prime divisor the matching CM invariant reduces to a root in $\mathbf F_q$, with different CM invariants having different reductions. The CM action on the special curve obtained from the marked identification yields on $p$-torsion the pure element
$$
                u=2g-\operatorname{Tr}(\theta)I,\qquad u^2=\Delta I ,
$$
where $g$ is the transported matrix for $\theta$. Write the original nonsplit Cartan algebra as $\mathcal C=\mathbf F_p[\xi]$ with $\xi^2=dI$ for a nonsquare $d$ and $\operatorname{tr}\xi=0$. Decompose
$$
                u=s\xi+v,\qquad v\xi=-\xi v,\qquad
                s=\operatorname{tr}(\xi u)/(2d).
$$
Indeed the matrix algebra is the direct sum of the linear and antilinear maps on the plane $\mathbf F_{p^2}$. Remove the two positions $v=0$ or $s=0$. The first has at most two matrices. For the second, write $v(z)=b z^p$; the equation is $b^{p+1}=\Delta$, and conjugation by the full Cartan is transitive on this set. Since the actual image has bounded index in the normalizer, these positions use only boundedly many actual conjugacy classes. By (2) of the CM polynomial estimate all their valuations together cost $O_\Delta(\eta H)$. Put all removed prime powers into $U$.

## 2. Two normalizers on the same marked special curve

The special CM order is defined as a subring of geometric endomorphisms by specialization. Its action is preserved by any good-fibre identification up to the two orientations. More explicitly the root $j_0$ is in $\mathbf Q_q$ by simple reduction and Hensel's lemma. A model of this invariant has potential good reduction. Its endomorphism ring is preserved by Galois, and on the two embeddings of $\mathcal O$ into the characteristic-zero local algebraic closure via the action on invariant differentials the Galois action is that on $F$. Specialization after good reduction therefore intertwines this action with the action via the resulting descent maps on the special fibre. Any change between descent identifications differs by an automorphism of the geometric special curve. At the retained primes these automorphisms all commute with the specialized order: they are signs except at $0,1728$, and there the original CM automorphisms of order six or four specialize to the full group. This argument applies to the descent maps coming from $E$ under the chosen good-fibre identification, since the reduced invariants agree. Prime-to-$q$ torsion specializes faithfully. It follows that an inertia matrix commutes with $u$ and a Frobenius lift $\Pi$ satisfies
$$
                       \Pi u\Pi^{-1}=(\Delta/q)\,u.                 \tag{2}
$$
The same identities hold on quadratic twists, as the matrices change by scalars.

Each matrix in the original normalizer sends $\xi$ to $\pm\xi$. If it commutes with $u$, invariance of the trace of $\xi u$ and $s\ne0$ force it to fix $\xi$. It then belongs to the Cartan and must be scalar since $v\ne0$. Thus inertia acts by scalars. This gives good reduction on $E_1$: for integral $J$ at $q\ge5$ the inertia on the good fibre is the scaling group of order $12/\gcd(12,b_q)$ where $b_q$ is the original minimal discriminant exponent, as in [the inertia proof](R2119-outside-inertia-at-every-ramified-prime-via-two-distinct-tori.md). Its action on $E[p]$ is faithful, and determinant-one scalars have order at most two. Hence $b_q=0,6$ and the indicated twist is good.

If $q$ is inert in $F$, (2) and $s\ne0$ force $\Pi\xi\Pi^{-1}=-\xi$, giving inertness in $K$. On the good special curve the actual Frobenius conjugates the pure CM generator to its negative in the rational endomorphism algebra by the same descent argument. Conjugation by that generator thus negates Frobenius, whose elliptic trace is consequently zero. This implies supersingularity.

If $q$ splits in $F$, the matrix $\Pi$ is scalar by the centralizer argument. The actual Frobenius endomorphism $\pi$ commutes with the CM field, and so lies in that field, by the ordinary or quaternionic description of elliptic endomorphism algebras (J. H. Silverman, *The Arithmetic of Elliptic Curves*, second edition, 2009, Chapters III and V). In fact $\pi\in\mathcal O$. To see optimality, any strictly larger order in this field would give a prime $l$ dividing the conductor of $\mathcal O$, hence $l\ne q$, and an element $\alpha\in\mathcal O\setminus l\mathcal O$ divisible by $l$ in the geometric special endomorphism ring. It would kill the special $l$-torsion and hence the original CM $l$-torsion, implying divisibility in $\mathcal O$ itself. Now scalarity at $p$ gives $\pi-a\in p\mathcal O$ for some integer $a$, by the same factoring through multiplication on the special curve and optimality. Its norm is $q$ and it is nonrational, so writing $\pi=a'+pb\theta$ with $b\ne0$ gives $4q\ge p^2 b^2|\Delta|$. The determinant gives $(q/p)=1$. Take the product of these elements, each raised to the valuation of $M_\Delta$, to get $\lambda$ in (1). This proves the dichotomy.

## 3. Relative positions and distinct primes

The value $s^2$ is independent of signs of the CM generator and is invariant under the actual group. For fixed $s$ and $v\ne0$, $v^2=(\Delta-ds^2)I$ fixes a nonzero norm in the antilinear plane. Thus each $s^2$ uses boundedly many $G$-classes by the same transitivity argument as in §1. At an inert prime, $\Pi$ on $E_1[p]$ is antilinear, $\Pi^2=-qI$, and it anticommutes with $u$ and with $\xi$. Therefore $v$ is an antilinear map anticommuting with $\Pi$, hence a nonzero multiple of $\xi\Pi$: writing $v=c\Pi$ with $c\in\mathcal C$ gives $c+\bar c=0$. Squaring $u$ gives the further condition
$$
                    \Delta/d-s^2=q b^2,\qquad b\in\mathbf F_p^\times .
$$

Thus any branch carrying a fixed positive fraction of $H$ contains $\gg_\Delta 1/\eta$ different values $s^2$, and at least one branch does so. For any fixed finite list of distinct discriminants these prime selections may also be taken disjoint across the list: common primes divide the nonzero pairwise resultants by monicity and $(A,B)=1$, and removing that fixed set costs $O(\eta H)$ after taking the smallest exponent constant in the list.
