# Counting connected reduction triples across all free profiles

Use [the six free marks](R2119-six-free-binary-marks-and-an-exact-pole-depth-for-two-small-gluings.md) and [the ordinary trace bound](R2119-an-ordinary-triple-trace-bound-for-both-odd-free-theta-gluings.md), with $f$ from the two-gluing table, $n=fp$, $G=\operatorname{diag}(M,n)$, $D=\operatorname{diag}(1,1,-1)$ in original coordinates. At an ordinary geometric triple of discriminant $\Delta$ identify the elliptic factors between the two signs by conjugating the projectors. Make an undirected graph on the three factors, joining distinct $i,j$ if the component from plus $j$ to minus $i$ of $\Psi_f=\pi_-[f]D\pi_+^{-1}$ is nonzero. This condition is symmetric as explained below.

**Theorem (proved).** Counting both choices of scalar gluing, the number of pairs of profiles and ordinary discriminants admitting a connected triple is $O_f(p^{1/2+o(1)})$. This counts an abstract discriminant just once per profile and choice. It does not use the local binary action or theta valuations.

## 1. The lattice and the three ideal classes

Write $C$ for the ordinary field and $\mathcal O$ for its order of discriminant $\Delta$. Use the free rank-three $\mathcal O$-lattice $\Lambda$ of the plus sign of the ordinary trace bound, equal to $\mathcal O^3$ away from $n$ and to the graph lattice there. Explicitly, for $u_0\in\mathcal O$ lifting the prescribed graph operator modulo $n$ by the Chinese remainder theorem,
$$
      \Lambda=\mathcal O^3+n^{-1}\mathcal O(0,1,u_0)^t .
$$
It has determinant ideal $n^{-1}\mathcal O$, using the evident basis consisting of the first and third standard vectors and the displayed additional column. It is self-dual for the Hermitian form $h(x,y)=\bar x^t G y$. Indeed the additional column pairs integrally with the standard vectors, its norm is $(c'+u_0\bar u_0)/n\in\mathbf Z$ by graph isotropy, and the determinant of the Gram matrix in that basis is one. The semilinear involution $S:x\mapsto D\bar x$ is antiunitary for $h$, and $fS\Lambda\subset\Lambda$ since at $p$ the rotation has conjugate equal to its negative and at $f$ the multiplier clears the only denominators. The projections $P_i$ yield an orthogonal decomposition into three projective rank-one modules
$$
                      \Lambda=\bigoplus_{i=1}^3 I_i v_i
$$
for nonzero $v_i\in C^3$ and invertible fractional ideals $I_i$. Here projectivity follows by direct summand, with local rank one on every component from the generic rank. In particular $\prod_i[I_i]=1$ in $\operatorname{Pic}(\mathcal O)$, by taking determinants. Self-duality gives $h(v_i,v_i)=1/N(I_i)$, since $I_i\bar I_i=N(I_i)\mathcal O$. We use the ordinary absolute ideal norms, extended multiplicatively to invertible fractional ideals. The norm identity follows locally by using one generator and its conjugate.

Write $S v_j=\sum_i R_{ij}v_i$. The component defining the edge $ij$ is nonzero exactly when $R_{ij}\ne0$, by conjugating the target projections back to the plus sign. This is symmetric because $h(v_i,Sv_j)$ is symmetric in $i,j$. For a nonzero entry the integral invertible ideal
$$
             f R_{ij}\bar I_j I_i^{-1}
$$
has norm $f^2 |R_{ij}|^2 N(I_j)/N(I_i)\le f^2$ by antiunitarity. Its class is $[I_i I_j]^{-1}$. Thus each edge with distinct endpoints supplies an integral representative of norm at most $f^2$ for the class of the remaining line. If there are two edges, two classes are bounded this way and the third is represented by the conjugate of the product. After rescaling the $v_i$ we may therefore take all $I_i$ integral with $1\le N_i=N(I_i)\le f^4$.

## 2. A rational involution

The discriminants with $|\Delta|$ below any fixed bound depending only on $f$ cost $O_f(\sqrt p)$ in the theorem, by the one-profile-per-minimum convention. Assume henceforth that $|\Delta|$ exceeds a sufficiently large such bound. Since $N_j\in\bar I_j$, all $f N_j R_{ij}$ belong to $\mathcal O$, and their absolute values are bounded in terms of $f$ by the preceding estimate. Any nonrational element of $\mathcal O$ has imaginary part of absolute value at least $\sqrt{|\Delta|}/2$. Hence $R$ is a rational matrix in a fixed finite set. It is an orthogonal involution for $\operatorname{diag}(1/N_1,1/N_2,1/N_3)$, since the actual action is $R$ followed by entrywise conjugation.

Let $C_0$ be the coordinate matrix of the three standard columns of $\mathcal O^3\subset\Lambda$ relative to $v_1,v_2,v_3$. Then $R\bar C_0=C_0D$. Its determinant divided by $n$ belongs to $\prod_i I_i\subset\mathcal O$ by the determinant ideal of $\Lambda$. Its absolute value equals $\sqrt{N_1N_2N_3}$ by the Gram determinant. Thus it is rational, proving $\det R=-1$. If $R=-1$ every entry of the two binary columns is pure imaginary in $\mathcal O$, hence an integral multiple of $\sqrt\Delta/2$. The binary Gram determinant would give $|\Delta|^2\mid c_f fp$ with a fixed positive integer $c_f$ clearing the bounded denominators. Since $p$ occurs just once, this would bound $|\Delta|$, excluded here. Consequently $R$ has two positive eigendirections and one negative eigendirection.

Choose a rational orthogonal eigenbasis for each of the finitely many possibilities. Each of the first two columns of $C_0$ belongs to the fixed space of the semilinear operator. In the eigenbasis it has real coordinates on the positive eigenspace and pure imaginary coordinate on the negative one. Its entries in the old basis lie in $\mathcal O$, so the real parts have denominators at most two and the imaginary parts are integral multiples of $\sqrt{|\Delta|}/2$. Applying the fixed change of basis and clearing a bounded common denominator, we conclude that $M$ is the Gram matrix of two integral columns in a ternary rational quadratic form
$$
                         \operatorname{diag}(A,B,C_1|\Delta|)
$$
where $A,B,C_1$ run over a fixed finite set of positive rationals. The denominator is included in these constants.

## 3. Counting the planes

By the two-column minors identity, after clearing the bounded rational denominators there are positive integers $a,b,c,d$ in fixed finite sets such that
$$
                       d f p = c z^2 + |\Delta|(a x^2+b y^2),
$$
where $(x,y,z)$ is the signed cross product of the two columns. There are $O_f(\sqrt p)$ choices for $z$, and the difference $dfp-cz^2$ is strictly positive, since a fixed nonzero constant times $p$ cannot be a square up to a bounded factor when $p$ is large. Thus there are $p^{o(1)}$ choices of $|\Delta|$ per $z$. For each, the remaining fixed positive binary form represents the quotient in at most $p^{o(1)}$ ways. Indeed $a x+y\sqrt{-ab}$ has the prescribed norm times $a$ and one may count principal ideals of that norm in the maximal order, using the divisor bound and the finite unit group.

For a given nonzero cross product, the rational plane and the index of the generated lattice in its integral saturation are fixed, the latter being $\gcd(x,y,z)$. This index is bounded solely in terms of $f$ since its square divides a fixed integer times $fp$ by the Gram determinant, and $p$ occurs once. Hence there are boundedly many sublattices in the plane by Hermite normal form. Each gives only one minimum value of $M$, and at most one profile for that value before choosing the gluing. This proves the proposition.

In particular the total contribution of the connected ordinary triples with nontrivial local binary action to the weighted absolute valuations of all the $W_\tau$ is $O(p^{1/2+o(1)})$ by the ordinary trace bound. On the full family one can therefore zero out those matrix entries with the same digit packing as in [the cubic binary case, §3](R2119-bounded-ordinary-discriminant-at-cubic-binary-actions-on-the-free-triple.md), first retaining a positive fraction of the profiles with total cost per profile $p^{o(1)}$, then thinning by a subpower factor until the aggregate discarded height is $o(H/\sqrt p)$. In this statement remove only the entries lying on connected triples, since the same rational prime may give a different type on another profile. Indeed the proof uses the norm of the discarded part in each column, so the triangle inequality applies without requiring the same set of rows in all columns. The resulting matrix has rank at least $p^{1/2-o(1)}$ and a matching of this size supported on actual nonzero entries outside the connected case.
