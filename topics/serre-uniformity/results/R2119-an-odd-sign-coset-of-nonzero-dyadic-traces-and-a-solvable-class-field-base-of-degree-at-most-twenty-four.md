# An odd-sign coset of nonzero dyadic traces and a solvable class-field base of degree at most twenty-four

Let $E/\mathbf Q$ be non-CM, $p>37$ an actual nonsplit-normalizer prime, $K=\mathbf Q(\sqrt\kappa)$ the rotation field with squarefree $\kappa<0$, and $\chi$ its sign. Write $G_2$ for the image on $E[2]$, viewed inside $S_3$. There is no lower bound on the size of the dyadic image in the hypotheses. Put
$$
  X=\begin{cases}p^2& G_2\text{ contains a transposition},\\
                  p^2/4&\text{otherwise}.
      \end{cases}
$$

**Theorem.** There is a totally imaginary field $D$ inside the compositum of $K$ and the dyadic torsion field, of degree at most $12$, not containing $K$. At every odd nonpole $q<X$, all primes of $D$ over $q$ split in $DK/D$. That quadratic extension is unramified away from two. The following bounds hold before the further quadratic base change:
$$
 \begin{array}{c|c}
  \text{case}&[D:\mathbf Q]\ \text{at most}\\ \hline
  G_2=S_3,\ K\subset\mathbf Q(E[2])&6\\
  G_2=S_3,\ K\not\subset\mathbf Q(E[2])&12\\
  |G_2|\le3&4|G_2|
 \end{array}                                                        \tag{1}
$$

For every finite set $V$ containing two and the inert poles there exists a field $F\supset D$ of degree at most $24$ over $\mathbf Q$, with **solvable normal closure**, such that $FK/F$ is quadratic everywhere unramified and split above all $q<X$, all $q\in V$ and all poles. In particular (3) of [the three-fiber class bound](R2119-all-three-rational-fibers-and-all-small-primes-split-in-a-nontrivial-class-field-of-bounded-base-degree.md) holds with this degree, solvability and the stated threshold $X$. In the first row of (1) the final base degree is at most $12$. The class of the extension is always induced by the given rotation field.

## 1. A group-theoretic reduction

Let $G$ be the joint image on $T_2E$ and $\chi$, and $H$ the kernel in $G$ of reduction on $E[2]$ and of $\chi$ together. Write group elements as matrices in computations, retaining their signs in subgroup definitions. By the open image theorem, the matrix image of the finite-index $H$ is open in $\mathrm{GL}_2(\mathbf Z_2)$. Consequently
$$
                         A=\mathbf Z_2[H]\subset M_2(\mathbf Z_2)
$$
has rank four. Indeed differences from the identity span a principal matrix lattice. We use the ordinary linear span of group elements, already a ring.

If $G_2$ contains a transposition, choose a coset $gH$ with sign negative and reduction a transposition. This is possible since either $\chi$ is independent of $G_2$ or the nontrivial quadratic quotient takes that value there. In all other cases take negative sign and identity reduction, possible because $|G_2|$ is odd. In every case $g^2\in H$. We construct a subgroup $J\subset G$ with negative elements, all of whose negative elements lie in $gH$ and have nonzero dyadic trace.

First we give an index bound valid for every case. The minimum $\nu$ of the valuations of traces on $gH$ is finite by the rank-four assertion and nondegeneracy of the matrix trace pairing. Choose $g$ realizing it. Then
$$
                   f(x)=2^{-\nu}\operatorname{tr}(gx)\pmod2
$$
is a linear form on $A/2A$ with $f(1)=1$. Reduction of $A$ in $M_2(\mathbf F_2)$ has image the scalars. Its kernel modulo $2A$ is a three-dimensional ideal $I$. Each $x\in I$ has square zero by Cayley–Hamilton on an even lift, so $A/2A$ is commutative by polarization. In particular the image of $H$ is contained in $1+I$ of order eight, with multiplication giving a group of exponent two.

Conjugation by $g$ preserves $I$ and $f$, and its square acts trivially on $A/2A$ since $g^2\in H$. Thus on $I\cap\ker f$ of dimension at least two it fixes a nonzero vector $z$. Let $H_0$ be the preimage in $H$ of $\{1,1+z\}$. Its index is at most four, whether or not $1+z$ is attained. It is normalized by $g$. For $J=\langle H_0,g\rangle$ the negative elements have the form $g^{2j+1}h$, $h\in H_0$. Modulo $2A$ the even power is trivial or $g^2$. In the latter case
$$
    f(g^2)=2^{-\nu}\big((\operatorname{tr}g)^3-
                           3\det(g)\operatorname{tr}g\big)=1\pmod2,
$$
since $\operatorname{tr}g$ is even. Also $g^2-( -\det g)1=(\operatorname{tr}g)g$ by Cayley–Hamilton. For an even lift $\widetilde z$ of $z$,
$$
     2^{-\nu}\operatorname{tr}(g^3\widetilde z)
       =((\operatorname{tr}g)^2-\det g)\,
                    2^{-\nu}\operatorname{tr}(g\widetilde z)
         -\det g\,2^{-\nu}\operatorname{tr}(g)\operatorname{tr}(\widetilde z)
                         \equiv0\pmod2 .
$$
So every negative trace has the same finite valuation $\nu$. We obtain $[G:J]\le 4[G:H]/2\le4|G_2|$, enough for the last row.

## 2. Saving a further factor of two in the full binary case

Suppose now $G_2=S_3$. Lift an element of order three to one of order three in $G$ by prime-to-two splitting over the pro-two kernel. It has positive sign. In an integral basis it acts on the unramified quadratic integers $O=\mathbf Z_2[\zeta]$ by a primitive cube root $\zeta$, since its residual polynomial is irreducible. Write $\tau$ for the involution of $O$ and $\bar x=\tau(x)$. We have
$$
                  \operatorname{End}_{\mathbf Z_2}(O)=O\oplus O\tau.
$$
This follows already modulo two by linear independence of $x,x^2$ as functions on $\mathbf F_4$, then by Nakayama. Trace on the first component is field trace and on the second it is zero.

The ring $A$ is stable under conjugation by $\zeta$. Averaging over this order-three group projects onto the first summand, while conjugation multiplies the second by $\zeta^2$. Hence the second summand of $A$ is $2^a O\tau$ for a finite $a\ge1$, by rank four and scalar reduction. For any negative $g=u+v\tau$ in our transposition coset, $v$ is a unit and $u$ even. In fact $u\in2^a O$. Indeed $g\zeta g^{-1}\zeta\in H$ by reduction and sign, and the semilinear coefficient of $g\zeta g^{-1}$ is
$$
                     uv(\bar\zeta-\zeta)/(u\bar u-v\bar v).
$$
Multiplication on the right by $\zeta$ changes this by a unit. Thus $2^a\mid u$. It follows that $\nu=a$ since the pairing with $2^a O\tau$ attains this valuation by the perfect unramified trace pairing. This uses the whole span of $H$, hence gives the same minimum on the coset itself.

Use a minimizing $g$ as before. For $h,h'\in H$ both components of $h-1,h'-1$ are even and the semilinear ones are multiples of $2^a$. Their product has semilinear component divisible by $2^{a+1}$ and even linear component. Therefore $f((h-1)(h'-1))=0$. The map $h\mapsto f(h-1)$ is an additive character. Its kernel $H_0$ has index at most two, is stable under $g$ by trace invariance, and contains $g^2$ by the trace identity of §1. Again take $J=\langle H_0,g\rangle$. Every negative element lies in $gH_0$ with trace valuation $a$. Now $[G:J]\le[G:H]$, proving the first two bounds in (1).

## 3. Splitting by the sign and parity of the Frobenius trace

Take $D$ fixed by $J$ in the joint extension. The bounds on the index give (1), and the negative elements give $K\not\subset D$. Every complex conjugation has negative sign and trace zero so $D$ is totally imaginary. Its normal closure is solvable since the congruence kernel at two is pro-two and $S_3$ is solvable.

We apply [the small nonpole trace argument](R2119-a-quadratic-class-extension-with-every-small-nonpole-split-for-arbitrary-rotation-field.md) to the dyadic Tate module itself. For odd $q\ne p$ at a nonpole, inertia traces and traces of all Frobenius lifts are integers of absolute value at most $2$ and $2\sqrt q$, independent of the Tate prime away from $q$. Thus negative inertia has trace zero, as do all negative Frobenius lifts when $q<p^2/4$. The same Cayley–Hamilton argument with one Frobenius lift and arbitrary inertia then gives zero trace for every negative element in the decomposition group. At $p$ the potential supersingularity argument of §2 there works on the characteristic-zero dyadic module without change. So negative elements in the indicated groups are excluded over $D$, including at each conjugate place. At poles $K$ is already unramified.

For the stronger threshold suppose our negative coset reduces to transpositions and $p^2/4\le q<p^2$ is a nonpole. Now $q>3$ and its potential good inertia is cyclic. If all negative Frobenius lifts have even trace, each such trace is zero since it is divisible by $2p$ and $2\sqrt q<2p$, and the preceding proof applies. Otherwise a negative lift of odd trace reduces to a three-cycle on $E[2]$. That three-cycle normalizes the cyclic inertia image in $S_3$, which therefore has order one or three. Hence the entire decomposition group has image contained in the alternating subgroup on the three letters. It cannot meet the negative elements of any conjugate of $J$. This proves complete splitting at the claimed larger threshold.

## 4. Two and arbitrary further places

Let $L$ be the compositum of the normal closure of $D$ with $K$. It has absolutely bounded degree, at most $2\cdot12!$. Use the two-prime construction of [the three-fiber calculation, §1](R2119-all-three-rational-fibers-and-all-small-primes-split-in-a-nontrivial-class-field-of-bounded-base-degree.md) with $V$ as specified, increasing the required number in a common pattern to a sufficiently large absolute constant. Products of a fixed first prime with each other prime in this pattern give distinct positive square classes locally trivial on $V$. We can thus take $d$ with $\sqrt d\notin L$, since a field of bounded degree has only a bounded number of quadratic subfields. As before
$$
                     \log d\le 2|V|\log 2+O(\log(2+|V|)).
$$
Take $F=D(\sqrt{\kappa d})$. It is quadratic over $D$ and does not contain $K$ by the choice of $d$. The local sign becomes trivial on $V$ and all other required splittings follow from §3. Thus $FK/F$ is an ordinary quadratic class field, and the normal closure of $F$ is still solvable.

To check the stated discriminant consequence, write $\mathcal N$ for the conductor of the small-conductor twist of [the sharp split-kernel estimate](R2119-the-sharp-weighted-split-kernel-gain-with-a-total-degree-budget.md). The subgroup $J$ contains every scalar in the joint image with positive sign: in §1 or §2 such a scalar is in $H$ and differs from the identity by an element of $2A$. Thus the normal closure of $D$ lies in the joint **projective** dyadic field with $K$, unchanged by twisting. The bounded-degree Galois field $L$ is therefore unramified outside two, $\mathcal N$ and the discriminant of $K$. The elementary different bound of [the polynomial preselection calculation](R2119-polynomial-root-discriminant-with-the-exact-local-degree-and-a-single-torsion-row.md) gives $\log\operatorname{rd}(L)=o(H)$ as $p\to\infty$, with $H=h(j(E))$ now denoting height. For the requested three fibers take $V$ to consist of the primes dividing $6AB(A-1728B)$ in the notation $j(E)=A/B$ in lowest terms. Their number is $O(H/\log(2+H))$ by the factorial bound. Since $FK\subset L(\sqrt d)$, the tensor order estimate gives $\log\operatorname{rd}(FK)\le\log\operatorname{rd}(L)+\tfrac12\log(4d)=o(H)$. This also bounds the log discriminant of the bounded-degree solvable normal closure of $F$ by $o(H)$, as that closure too lies in $L(\sqrt d)$.
