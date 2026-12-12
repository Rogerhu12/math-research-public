# A class-number independent trace bound on ordinary products

Use one profile and either gluing of [the six free marks](R2119-six-free-binary-marks-and-an-exact-pole-depth-for-two-small-gluings.md), with $n=fp$, $A_\pm$ the quotients of $E^3$ and $G=\operatorname{diag}(M,n)$ their common pullback polarization in original coordinates. Write $W=W_\tau$ for the ratio of the two products and $F=K\mathbf Q(E[2])$.

**Theorem (proved).** Consider all $q>7$, $q\nmid n$ split in $K$ but not completely split in $F$, of potentially good ordinary reduction. Let $v_q$ be either valuation of $K$ above $q$. A nonzero $v_q(W)$ requires both polarized reductions to be products of three elliptic curves. For every fixed discriminant $\Delta$ of the full geometric endomorphism ring of the good elliptic reduction,
$$
               \sum_{q\ {\rm as\ above\ of\ discriminant}\ \Delta}
                            |v_q(W)|\log q\ \le\ 576\log n .       \tag{1}
$$
In particular the cost does not grow with the number of ideal classes or with the depths of the CM specializations. No simultaneous choice of places or of CM orientation is necessary.

## 1. The same projector algebra for a fixed order

Write $E_0$ for the ordinary good fibre and $\mathcal O=\operatorname{End}(E_0)$, $C=\mathcal O\otimes\mathbf Q$. The following argument also excludes geometric products in characteristic zero for the non-CM generic curve. A polarized elliptic projection composed with the quotient isogeny $\pi$ has a row $(f_1,f_2,h)$ of homomorphisms to one elliptic curve. Put $m=\deg h$. The polarization identity implies
$$
             \operatorname{tr}(M^{-1}S)+m/n=1,
$$
where $S$ is the binary Gram matrix for the degree pairing of the first two maps. If $m=n$, the binary maps vanish, forcing $h$ to kill all of $E_0[n]$ by the graph, impossible. If $m=0$, the binary row kills the full kernel of $M$ (the second $n$-torsion slot) and factors integrally as a row times $M$. The resulting degree pairing contracted with $M$ is at least half the binary minimum by reduction of $M$, impossible for large $p$. In the reduced basis each $\deg f_i=O(\sqrt p)$ by $S\le M$ and the balanced reduced entries of this construction. Thus for a nonzero $f_i$, the endomorphism $f_i^*h$ is nonzero modulo $p$ since $0<m\deg f_i=O(p^{3/2})<p^2$. By the graph it and its right product by the nonsplit rotation $u$ lie in the reduced endomorphism algebra, using that the original second binary map is an integral combination of the reduced ones. They are independent even if the endomorphism has rank one modulo $p$, since $u$ has no left eigenline. This rules out the non-CM generic case. In the ordinary case rank one is impossible since their span would omit the identity. Hence
$$
                   \mathcal O/p\mathcal O=\mathbf F_p[u]
$$
on the marked torsion, as in [the ordinary product test](R2119-an-exact-criterion-for-every-ordinary-product-in-the-marked-threefold.md). Injectivity modulo $p$ follows by factorization through multiplication by $p$. In particular the two graph operators are the two opposite roots with the prescribed nonsquare square in this fixed quadratic residue field.

Transfer endomorphisms to $M_3(C)$ by $\pi$. Each integral one lies in $n^{-1} M_3(\mathcal O)$ since the kernel is killed by $n$. For every prime $l\mid n$, $T_l E_0$ is free of rank one over $\mathcal O_l$. Indeed a quadratic generator acts nonscalarly modulo $l$ by the same injectivity, giving a cyclic vector, which lifts to a basis over the order. In these coordinates the transported lattice is
$$
      \Lambda_l=\mathcal O_l^3+l^{-1}\mathcal O_l(0,1,\widetilde U_l)^t
$$
with any lift of the graph scalar at $l\mid f$ or the chosen rotation at $p$. This follows by taking the inverse image of the kernel in the rational Tate module. An element of $n^{-1} M_3(\mathcal O)$ is integral on the quotient precisely when it preserves each such lattice. Indeed after transport to the quotient only denominators dividing a power of $n$ occur, and clearing them gives a morphism killing the corresponding torsion if the lattices are preserved. This is the denominator argument of the ordinary product test.

Thus for fixed abstract order and choice of one of the two roots at $p$, the ring and Rosati involution $P\mapsto G^{-1}\bar P^tG$ are independent of the particular elliptic curve of that order. Entrywise conjugation interchanges the two rings, since the graph at $f$ is scalar, and preserves the involution. The primitive self-adjoint projections, which are the projections onto the unique indecomposable polarized factors, are bijective for the two signs and have matching ranks. We may orient the order so that the plus root is always the same abstract one. Reversing the signs does not affect (1).

## 2. The marks and the deformation matrices

On two-torsion, identify $E_0[2]$ with $\mathcal O/2$ by the same cyclic-vector argument. Entrywise conjugation of the projector matrices corresponds to simultaneous application of a binary linear automorphism on the elliptic labels. Indeed the quotient maps are of odd degree and the changes of multiplicity basis are common rational matrices integral and invertible at two. The binary transformation preserves the odd elliptic refinement. Thus the six-element set is preserved and the numbers of its marks odd on any specified factors agree after conjugating. For a product $1+2$, vanishing means odd on the elliptic plane. For a triple it means odd on exactly two elliptic planes.

The local decomposition group acts over $K$ and preserves each factor projection. To see this, an ordinary elliptic fibre has a model over $\mathbf F_q$ since its invariant is in that field. All endomorphisms commute with its Frobenius, hence are defined over $\mathbf F_q$, and the automorphisms from changing the chosen descent commute with them too. Thus the action fixes the matrices of the projections. It acts nontrivially on the binary labels since $q$ does not split completely in $F$. Each free mark has orbit size at least two, with equal theta valuations throughout the orbit on a given sign. In particular a vanishing free mark has a companion of the same order vanishing on the very same factor or pair of factors.

Take the good lift after a strict unramified extension and a tame extension of index at most six. Write $l_0$ for the logarithm of its elliptic Serre–Tate parameter. It is nonzero since the canonical lift would have CM. Logarithms preserve the valuations here because $1/6>1/(q-1)$. On the étale Tate module at $q$ the CM algebra acts through one embedding into $\mathbf Q_q$. In this embedding take the columns of $X_0\in\mathrm{GL}_3(\mathbf Z_q)$ to be a basis adapted to the factors on the plus sign, pulled back via $\pi$. Then $G^{-1}X_0^{-t}$ is adapted on the minus sign, since the conjugate projections are $G^{-1}P^tG$. By functoriality of the polarized Serre–Tate pairing the two logarithm matrices in these bases are
$$
             l_0 H_0,\qquad l_0 H_0^{-1},\qquad H_0=X_0^t G X_0 .
$$
This uses the same original elliptic deformation in all slots, with polarization pullback $G$, as in [the ordinary triple deformation, §4](R2119-unequal-swapped-theta-valuations-on-ordinary-products.md).

For a $1+2$ decomposition, the ideals generated by the mixed blocks of $H_0$ and $H_0^{-1}$ coincide, since being block diagonal modulo each power of $q$ is equivalent for an invertible matrix and its inverse. The two mixed Serre–Tate coordinates generate the ideal of the product deformation by the projection lifting criterion. By the distinct normal derivatives of the six vanishing theta-nulls proved in §3 of the ordinary triple deformation reference, at most one can have higher order than this ideal. Thus every vanishing free mark has the ideal's order by its companion. This order is finite by generic indecomposability. The matching counts give $v_q(W)=0$, as the weight-eight forms in good frames are units times the sixteenth powers of the raw evaluations and $q\nmid 2n$. In the indecomposable case the same conclusion follows already from uniqueness of a vanishing mark.

## 3. A fixed integer for each pair in a triple

Suppose there are three elliptic factors with projections $P_i$. Define
$$
                d_{ij}=n^2\operatorname{tr}(P_i\bar P_j),\qquad i\ne j .
$$
These are rational integers of absolute value at most $n^2$. Indeed the denominator bound gives integrality over $\mathbf Z$, and in the complex Hermitian space with metric $G$ they are $n^2$ times the squared absolute inner products of unit generators of the two lines. Hence they are real and rational. The integers are unchanged by simultaneous conjugation.

They are all positive. To see this take an orthonormal basis of the three complex lines for $G$. The matrix of the bilinear pairings with metric $G$ in this basis is symmetric unitary, and the squares of the off-diagonal absolute values are $d_{ij}/n^2$. A zero off-diagonal entry forces a second zero off-diagonal entry by orthogonality of the corresponding two rows. One line is then fixed by conjugation, so its projector $P_i$ is rational. This is impossible. Indeed $nP_i$ would be integral over $\mathbf Z$ entrywise and the same rational matrix would preserve the transported lattices of the characteristic-zero graph. At primes of $f$ this follows by the scalar graph, and at $p$ by identifying the original marked two-dimensional residual space with the special one carrying the same nonsplit operator and lifting the basis change over $\mathbf Z_p$. Lattice preservation for a rational matrix transfers by this identification, including for the overlattice specified by the kernel. Equivalently the actual specialization identifies these prime-to-$q$ Tate modules with their graph lattices. So the projector would give a generic elliptic factor, excluded in §1.

On the étale modules the matrix formula for the conjugate projector gives
$$
             d_{ij}/n^2=(H_0)_{ij}(H_0^{-1})_{ij}.
$$
Both entries are integral at $q$. Write $a=v_q(l_0)$. On each sign the common raw order for any vanishing free orbit odd on $i,j$ lies in
$$
                             [a,\ a+v_q(d_{ij})].
$$
Indeed [the joint two-null ideal](R2119-two-theta-nulls-generate-the-mixed-product-ideal-at-a-triple.md) of the mark and its companion is generated by the $ij$ mixed coordinate and the product of the $ik,jk$ mixed coordinates, with $k$ the remaining index. This gives the lower bound, while the $ij$ coordinate alone gives the upper bound by the matrix formula. Consequently
$$
                  |v_q(W)|\le 96\sum_{i<j}v_q(d_{ij}).
$$
The three integers are fixed up to permutation for a given order by §1. Summation gives (1).
