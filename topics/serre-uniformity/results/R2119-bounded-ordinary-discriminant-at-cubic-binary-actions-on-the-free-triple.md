# An absolute discriminant bound for a free triple with a cubic binary action

Use the [odd scalar gluing of the six free marks](R2119-six-free-binary-marks-and-an-exact-pole-depth-for-two-small-gluings.md), with $n=fp$, $G=\operatorname{diag}(M,n)$ and the geometric quotients $\pi_\pm:E^3\to A_\pm$. Let $q\nmid2fp$ be a place of potentially good ordinary reduction. Everything below is on the geometric special fibre after good reduction. Write $\mathcal O=\operatorname{End}(E)$ and $\Delta=\operatorname{disc}\mathcal O<0$.

**Theorem (proved).** Assume that $\mathcal O/2\mathcal O=\mathbf F_4$ and that one quotient is a product of three principally polarized elliptic curves on which a free even mark vanishes. Then
$$
                              |\Delta|\le 4 f^8 .
$$
This applies in particular if the local action on $E[2]$ over the sign field contains an element of order three. No condition on unequal valuations is needed.

## 1. The ordinary action and both quotient lattices

We record the local justifications. For an ordinary elliptic curve the geometric endomorphisms form an imaginary quadratic order. The local action on this order is trivial, as seen on the rank-one étale Tate module at the ordinary prime. More explicitly an element of the decomposition group identifies the conjugate geometric special fibre with the given one, including the descent isomorphism on a good model. Its action on the étale Tate module conjugates the endomorphism scalars trivially. The map from $\mathcal O$ to these scalars is injective since a nonzero isogeny cannot kill all geometric $q$-power torsion. By prime-to-$q$ specialization the local action on $E[2]$ thus centralizes $\mathcal O/2\mathcal O$. This is a faithful two-dimensional algebra in $M_2(\mathbf F_2)$ by factorization through $[2]$, and its centralizer is itself by the cyclic-vector argument. The only quadratic binary algebra admitting a unit of order three is $\mathbf F_4$.

Suppose the product is $A_+$, exchanging signs if necessary. By §1 of [the ordinary triple trace bound](R2119-an-ordinary-triple-trace-bound-for-both-odd-free-theta-gluings.md), the $p$-rotation $u$ generates the quadratic residue field $\mathcal O/p\mathcal O$ acting on $E[p]$. The diagonal $\mathcal O$-action descends to each quotient because the scalar $f$-graph commutes with it and so does the $p$-graph. It is central in the rational endomorphism algebra $M_3(C)$ for $C=\operatorname{Frac}(\mathcal O)$. For every finite prime $l$ the $\mathbf Z_l$-order of integral endomorphisms of either quotient inside $M_3(C_l)$ is conjugate by an element of $\mathrm{GL}_3(C_l)$ to $M_3(\mathcal O_l)$. For $l\ne p$ this follows on dividing out the scalar graph first, giving an elliptic cube, and then using the remaining isogeny of $p$-power degree. At $p$ it follows from the rank-three free $\mathcal O_p$-lattice
$$
       \Lambda_\pm=\mathcal O_p^3+p^{-1}\mathcal O_p(0,1,\pm\widetilde u)^t
$$
in original graph coordinates. Here $T_pE$ is free of rank one over $\mathcal O_p$ and $\widetilde u$ is an arbitrary lift. Lattice preservation gives integrality at $p$ by the usual factorization through $[p^a]$ after clearing denominators. In particular every elliptic factor has endomorphism order exactly $\mathcal O$, since its idempotent locally cuts out a rank-one projective summand of $\mathcal O_l^3$, free of rank one on each local component. The latter assertion follows by the generic ranks, one on both components in the split case.

The entrywise conjugation $B\mapsto\bar B$ in original graph coordinates carries the integral endomorphism ring for $A_+$ to that for $A_-$. Away from $p$ the intermediate change to the cube is rational and at $p$ this follows by the lattice formula and $\bar u=-u$. It commutes with the Rosati involution $G^{-1}\bar B^{\,t}G$. Thus three orthogonal rank-one self-adjoint idempotents for $A_+$ give the corresponding product decomposition of $A_-$, labeled by conjugating the idempotents.

## 2. A bounded isogeny and the binary frame

Put $D=\operatorname{diag}(1,1,-1)$ in original coordinates. There is an actual isogeny
$$
                       \Psi_f=\pi_- [f] D\pi_+^{-1}
$$
where the expression is in the isogeny category. Indeed $D$ exchanges the two $p$-graphs and $[f]$ kills the small graph. Its polarized adjoint satisfies $\Psi_f^*\Psi_f=[f^2]$, since $D^tGD=G$. Write $L_{ij}$ for its components from the $j$th plus factor to the $i$th minus factor. Each has degree at most $f^2$ by the diagonal entries of the last identity.

On two-torsion identify $V=E[2]$ with $\mathbf F_4$ by the ordinary action, choosing any nonzero generator. The unique nonzero alternating binary form is $(x,y)\mapsto\operatorname{Tr}_{4/2}(x\bar y)$. In a binary dot-product basis of the multiplicity space the pairing on $V^3$ is the trace of the standard Hermitian pairing. Both quotient identifications agree through $\Psi_f$, since $D$ is the identity modulo two, $f$ is odd and the change of basis is the same for both signs. The plane of each plus elliptic factor is a one-dimensional $\mathbf F_4$-subspace of $V^3$. Orthogonality on the whole subspace for the binary pairing is Hermitian orthogonality by nondegeneracy of the trace pairing. A generator of a nondegenerate plane has Hermitian norm one. Thus the three plus generators make a unitary matrix $U$, and we can take $\bar U$ for the minus generators by §1. In particular the entries of $L_{ij}$ on two-torsion in these generators are the entries of
$$
                         (\bar U)^{-1} U=U^t U .
$$

The canonical odd binary refinement is $Q_0(z)=\sum_i z_i\bar z_i$. It restricts to the unique odd refinement on each of the three planes. The translate by a free label $m$ is odd on a plane precisely when $m$ is orthogonal to it. A vanishing even theta-null on a product of three elliptic curves is odd on exactly two factors, so $m$ is proportional to the remaining column of $U$. Up to permuting coordinates, scaling and choosing $\omega$ of order three, that column is $(1,1,\omega)^t$ by freeness in the designated six-mark orbit. The other two columns have all entries nonzero, since a norm-one column has one or three nonzero entries and a coordinate axis is not orthogonal to this column. After scaling and permuting columns one therefore has
$$
       U=\operatorname{diag}(1,1,\omega)
           \begin{pmatrix}1&1&1\\1&\omega&\omega^2\\1&\omega^2&\omega\end{pmatrix}.
$$
Indeed the other two columns, after dividing entrywise by the first, must each have three distinct nonzero entries summing to zero. All entries of $U^t U$ are nonzero, by the formula $1+\omega^{i+j}+\omega^2\omega^{2(i+j)}$ with indices $0,1,2$. This matrix is invertible, so it has a nonzero two-by-two minor.

Choose its rows $i,k$ and columns $j,l$. The self-map of plus factor $j$
$$
                    L_{kj}^* L_{kl} L_{il}^* L_{ij}
$$
has degree at most $f^8$. Its action modulo two is the cross-ratio of these four entries, since the adjoint of a nonzero binary scalar here is its inverse. This ratio is different from one by the nonzero minor and different from zero. The endomorphism is therefore nonscalar. Its order has absolute discriminant at most four times its degree, proving the proposition by the equality of the elliptic endomorphism orders in §1.

## 3. Consequence for the rank

In the [free product rank theorem](R2119-all-height-free-theta-product-rank-by-eliminating-one-angle.md) one may delete every ordinary prime where the decomposition group over $K$ contains a three-cycle on the binary labels. The rank and matching lower bounds remain $M p^{-o(1)}$ for every $M\ge p^\nu$ with fixed $\nu>0$.

Indeed on such primes away from the bounded exclusions the trace bound leaves only triple products. For each profile and choice the present theorem confines these to the at most $4 f^8$ possible discriminants. Hence
$$
                          \sum |v_q(W_\tau)|\log q\ll\log p
$$
there since $f$ is absolutely bounded. Use the separated profiles of §2 of the free product rank theorem and restrict to digits zero and one. Keep at most $\lfloor\sqrt p/(\log p)^3\rfloor$ profiles, thinning if necessary. Their number $m$ remains at least $M p^{-o(1)}$. Any nontrivial difference of two digit products (their quotient $U$) satisfies $h(U)\gg H/\sqrt p$. At the dominant archimedean place the first active small logarithm dominates and is at most $\exp(-cH/\sqrt p)$ in absolute value by the depth estimate, so use $h(1/(U-1))$. When the finite poles carry more than half the height, use their logarithmic valuations instead, since the first active digit is a unit at every pole.

The discarded rows contribute at most $O(m\log p)=o(H/\sqrt p)$ to the weighted absolute valuation norm of any such quotient, since $H\gg p$. All archimedean logarithms of absolute values vanish and the field is imaginary quadratic. Temporarily keeping also the bounded number of excluded small primes, the remaining valuation vectors of the digit products are therefore mutually separated by $\gg H/\sqrt p$ inside a ball of radius $O(mH)$. Packing gives dimension $\gg m/\log p$, just as in §4 of [the common-twist proof](R2119-removing-all-nonscalar-inertia-from-the-odd-gluing-matching.md). Removing the bounded temporary rows and taking a maximal minor gives both claims.
