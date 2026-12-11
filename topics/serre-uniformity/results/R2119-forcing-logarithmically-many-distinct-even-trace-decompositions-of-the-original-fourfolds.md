# Forcing logarithmically many distinct even-trace decompositions of the original fourfolds

**Proved.** Take any actual sufficiently large exceptional prime $p$ of a non-CM $E/\mathbf Q$. Put $J=j(E)$. In the family of [rational fourfold polarizations](R2119-the-exact-rational-principal-spectrum-on-a-fourfold-with-no-geometric-jacobians.md) there is a matching of size $\gg\log p$ of three simultaneous labels:

* distinct rational primes $q\nmid2p$ with $v_q(J)\ge0$,
* distinct negative quadratic order discriminants $\Delta$, with $|\Delta|<p^2$ and $(\Delta/p)=-1$,
* distinct geometric classes of the rational principal polarizations of the fourfold.

At each such edge, after passing to good reduction of the elliptic curve, the fourfold with that polarization decomposes geometrically as a polarized square. An adjacent surface graph admits the **even-trace** test of [the two-graph theorem](R2119-the-even-trace-test-on-two-adjacent-graphs-for-every-fourfold-decomposition.md). This comes by specializing an actual characteristic-zero CM marking of discriminant $\Delta$ with the same graph test. In particular $v_q(H_\Delta(J))>0$ for the class polynomial $H_\Delta$. The radical of these primes has logarithm $\gg\log p\log\log p$.

More generally in any prescribed subfamily of $m$ distinct fourfold labels the matching size is at least $c\log m-C$ for absolute $c>0,C$. As in [the original cross-ratio theorem](R2119-cubic-cross-ratios-and-forced-reduction-divisors-for-the-original-cartan-polarisations.md), there is no hypothesis on the number of denominator primes. The new restriction to even trace matters: a split surface by itself can come from an odd trace and need not split the fourfold. We remove the odd-trace support before the unit count.

## 1. The four functions

Choose a representative $X$ and the first of its adjacent slopes $\alpha=(a-\eta^{-1})/b$ for each class. Distinct fourfold classes give distinct surface classes here: a signed permutation between the two surface presentations preserves the binary coordinate exchange, so induces an isomorphism of their double gluings. Use the original cross-ratio theorem with the binary cubic field $F$ of a nonzero point of $E[2]$. This is a field since a rational two-isogeny is excluded by the result of Lemos cited there. In particular the Galois action on the three embeddings contains a three-cycle.

For clarity, on the genus-two graph surface $B=B_\alpha$ the branch points are labelled $(x_i,y_i)$ for $i$ running through the three nonzero binary points. The labels use the two summands in $B[2]=E[2]\oplus E[2]$ and odd theta characteristics. The exchange $\varphi$ of these summands acts on the six labels by reversing each pair. Write $x,y,z$ for the three cross-ratios
$$
                   u_{ij}=\frac{(x_i-x_j)(y_i-y_j)}
                                   {(x_i-y_j)(y_i-x_j)}
$$
indexed by the missing label. They are conjugates of $u\in F$, are distinct, and their ordered triple determines the geometric curve by the reconstruction in the cited theorem. Put
$$
 P(x,y,z)=(x+y+z-xyz)^2-4(xy+xz+yz)+8xyz,\qquad w=P(x,y,z).
$$
Then $w\in\mathbf Q^\times$ by the same theorem. For the count we use only $x,y,z,w$, **omitting** $1-x,1-y,1-z$.

As functions, $u$ and $w$ are rational on the modular curve of the nonsplit normalizer marking and one nonzero binary point, with $w$ already rational on the curve without that binary point by symmetry. They are viewed on the full-level cover for divisor calculations, exactly as in the original cross-ratio argument. The following explains why every horizontal interior zero or pole now requires the desired decomposition.

## 2. Removing the odd-trace part of the support

Consider a characteristic-zero interior specialization, using a local extension for stable reduction and labelling. The genus-two Jacobian has good reduction. In the smooth case $x,y,z$ and all their complements are units. If $w$ vanishes then there is a projectivity interchanging each of the three pairs. Indeed in the coordinates $(0,\infty),(1,b_0),(t,v t)$ the two reconstruction roots are $t$ and $b_0/(v t)$, and their discriminant is $w$ up to a nonzero factor as in the original theorem. Coincidence gives the projectivity $s\mapsto b_0/s$. It fixes no branch point. After a coordinate change it is $s\mapsto-s$ with all six branch points off zero and infinity, so the sextic is even and there is an involutory lift to the curve. This is a polarized involution inducing $\varphi$ on binary torsion, by the faithful branch action. Thus the fourfold decomposes by [the binary lift criterion](R2119-absolute-exclusion-of-smooth-jacobians-and-the-precise-binary-lift-for-a-paired-decomposition.md).

If the stable curve is singular it is two elliptic components meeting at one node. Its six marked branch points split into two triples, one on each side, and these are the two triples of odd theta characteristics for the two elliptic factors. To see the identification intrinsically, differences within a triple specialize to nonzero binary points of the same elliptic component, the other coordinate being zero. Indeed the involution restricts to negation with origin the node on each component, and the three other fixed points there are the nonzero binary points. Thus the two triples recover the unordered pair of binary planes. If every marked pair is separated by the partition, $\varphi$ exchanges these planes and the fourfold again decomposes.

Otherwise one pair is wholly on one side, another wholly on the other side and the third is split. For the two whole pairs the cross-ratio specializes to $1$; for each of the other two choices the cross-ratio is different from $0,1,\infty$. This follows by forgetting the other marks on the stable rational branch line: in the latter choices three marks are on one component and the fourth becomes the node there, giving four distinct points. In the former the two groups of two specialize to the boundary corresponding to the within-pair grouping. Hence all three cross-ratios are units, and
$$
                         P(1,y,z)=(1-y)^2(1-z)^2
$$
shows $w$ is a unit too, after relabelling. No order of contact on this odd-trace component is counted. This proves the assertion about horizontal divisors. In every contributing case the two-graph theorem gives (1) of that theorem over the characteristic-zero residue field, hence CM by the nonscalar action.

## 3. A uniform count including degenerate subsums

Let $\Gamma\subset\overline{\mathbf Q}^\times$ be generated by all the values of $x,y,z,w$ from any chosen subfamily, and put $r=\operatorname{rank}\Gamma$. Then its size $m$ satisfies
$$
                             \log m\ll 1+r .                        \tag{3}
$$
We include the argument because applying a nondegenerate unit theorem directly to $P=w$ would leave an uncontrolled exceptional set.

Expand $P-w=0$ into distinct monomials with their nonzero integer coefficients. For each solution partition the terms into minimal zero subsums. There are absolutely boundedly many partitions. In each block divide by a chosen term. By J.-H. Evertse, H. P. Schlickewei and W. M. Schmidt, [*Linear equations in variables which lie in a multiplicative group*, Theorem 1.1](https://arxiv.org/abs/math/0409604), the number of possible lists of monomial ratios in the block is at most $\exp(O(1+r))$. Indeed the tuple of ratios belongs to a power of $\Gamma$ of absolutely bounded exponent in the sense of Cartesian product, and minimality gives nondegeneracy. For a two-term block there is only one ratio. The same bound holds for the combined list and we can also record its two simultaneous cyclic conjugates within this bound. Equivalently take the union of the within-block exponent differences and their cyclic translates, since the cycle permutes $x,y,z$ and fixes $w$.

We show that these exponent differences span $\mathbf Q^4$. If not, their orthogonal complement is a nonzero cyclically stable rational space of weight vectors $(a,b,c,e)$. The projection to the first three coordinates is injective, since the term $-w$ must share a block with at least one other term. This projection is a nonzero cyclically stable subspace. It contains either the diagonal line or the entire plane $a+b+c=0$ by the rational representation of a three-cycle. Every integral weight in the original complement gives the identity of Laurent polynomials
$$
                  P(xT^a,yT^b,zT^c)=w T^e                         \tag{4}
$$
because the weights in each zero block agree. Rational weights can first be cleared of denominators.

If the diagonal line occurs, take $a=b=c>0$. The coefficient of $T^{3a}$ is $8xyz$ and the coefficient of $T^{6a}$ is $(xyz)^2$, both nonzero. If the plane occurs, take a vector with $a,b,c$ distinct and nonzero. In the square $(xT^a+yT^b+zT^c-xyz)^2$ the extreme exponents are twice the unique lowest and highest weights, with nonzero coefficients. Neither the pairwise products nor the constant term can cancel them. In either case (4) is impossible. This proves full rank. Four independent differences now determine at most an absolutely bounded number of triples and fourth coordinates, by the determinant bound for this fixed finite list of integer exponents. Injectivity of the branch reconstruction proves (3).

## 4. Valuations and matching

Here are details for transferring (3) to distinct contacts. On the full-level arithmetic curve over the cyclotomic integers with $2p$ inverted there are no vertical components in the divisors of $u$ or $w$. At a generic point of an odd special fibre away from $p$ the elliptic invariant is transcendental, hence its endomorphism ring is $\mathbf Z$. Both adjacent surface graphs are indecomposable by [R1846](R1846-original-polarized-Cartan-graphs-and-decomposable-reduction.md). The fourfold is indecomposable by the two-graph test, so the six points are distinct and the same smooth reconstruction argument makes $w$ nonzero. All the formulas used to reconstruct and interchange pairs hold in every characteristic other than two. They also show that $w$ has no pole there.

Every horizontal interior component from §2 has a CM order discriminant $\Delta$ dividing $-4N$ up to an integer square, with $N$ from the two-graph test. Thus $|\Delta|<p^2$ and $(\Delta/p)=-1$. Its marked Cartan algebra is the image of that order modulo $p$, since the prescribed nonzero trace-zero element is nonscalar. This gives just one normalizer marking over each such CM invariant for this order, and at most three possibilities for the marked binary point. The CM invariants of fixed order form one Galois orbit. As in the original cross-ratio theorem there are therefore at most three arithmetic orbits of order vectors per discriminant. Orders on the full-level cover are pullbacks up to common ramification factors. All these CM invariants are algebraic integers, so their horizontal closures do not meet the cusps. At true poles all valuation rows for the rational functions $u,w$ have rank at most two in total, by the two arithmetic cusp orbits on the curve with one nonzero binary point and the unit-times-local-parameter description proved there. This also applies to $w$, whose interior support and absence of vertical components we have just checked.

Make an incidence triple $(q,\Delta,X)$ when a chosen value $u$ or $w$ for that fourfold has a nonzero order on an interior horizontal divisor of discriminant $\Delta$ met by the actual section above $q\nmid2p$, $v_q(J)\ge0$, for some choice of binary label. At such a meeting the endomorphism in (2) of the two-graph test specializes, retaining its trace, norm and prescribed $p$-action by good reduction and finite étaleness. Thus every incidence supplies the claimed geometric reduction and class-polynomial divisibility.

Suppose all incidences of a retained subfamily are covered by $a_0$ rational primes and $b_0$ discriminants. For the group generated by $u,w$ in $F$ the valuation rows over the chosen primes have rank at most $3a_0$. The other potentially good rows away from $2p$ have rank at most $3b_0$: locally each function is a unit times powers of the equations of the horizontal components on the regular full-level model. This sums their order vectors with the same local intersection multiplicities across all columns, even in a collision. Add at most two for the cusp rows, six for the primes above $2,p$ and two for ordinary units. Passing to all three conjugates therefore gives
$$
                      r\le3(10+3a_0+3b_0).
$$

Finally take a maximal matching of size $n$. Delete its $n$ fourfold labels. Every remaining incidence is covered by the $n$ selected primes or $n$ selected discriminants. If any labels remain, (3) gives $\log(m-n)\ll1+n$, proving the required bound. Applying it to (1) of the fourfold count gives the assertion for $p$. The factorial bound for a product of distinct rational primes gives the radical estimate.
