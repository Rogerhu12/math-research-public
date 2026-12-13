# R2797 — A joint height determinant for independent rational usual classes over one arbitrary splitting field

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-a-joint-height-determinant-for-independent-rational-usual-classes-over-one-arbitrary-splitting-field.md)。以下保留全部证明正文。

# A joint height determinant for independent rational usual classes over one arbitrary splitting field

Let $A:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, $O=\mathcal O_K$. One may replace $K$ as base by a fixed finite Galois extension $k/\mathbf Q$ containing it. Fix $s\ge1$, $\epsilon>0$. Let $n=p^m$, $m\ge1$, and take $s$ rational usual classes $\xi_i$ giving an injection
$$
                    (\mathbf Z/n)^s\hookrightarrow\Sha(A/\mathbf Q).
$$
Use arbitrary $n$-coverings $\pi_i:X_i\to A$ representing these classes. Let $D/k$ be a common point field, $R_i\in X_i(D)$, and put
$$
 d=[D:k],\quad f=[Dk^{\rm ab}:k^{\rm ab}],\quad
 P_i=\pi_iR_i,\qquad Y_i=P_i-\tfrac1d\operatorname{Tr}_{D/k}P_i
$$
in the rational point space. Form the Hermitian matrix $G$ of the $Y_i$ for the CM height, normalized to have diagonal $\widehat h(Y_i)$. If $p$ is sufficiently large depending on $k,s,\epsilon$, then
$$
 \boxed{\qquad n^2\nmid d\quad\Longrightarrow\quad
       \prod_i\widehat h(P_i)\ \ge\ \det G\
                  \gg_{k,s,\epsilon} n^{2s} f^{-1-\epsilon}.\qquad}       \tag{1}
$$
There is no hypothesis on the normal closure or on the prime-to-$p$ part of $d$. The estimate also holds for fixed $p$ outside a fixed exceptional set depending just on $k$, when $2m-v_p(d)$ is sufficiently large depending on $k,s,\epsilon$.

In particular two independent classes on a common field of degree $n$ require at least one height $\gg n^{3/2-\epsilon}$, even with arbitrary choices of their lifts. This contrasts with the separate $O(n\log(2n))$ upper bounds from [R2750](../notes/2026-12-12-hriljac-sections-of-small-canonical-height-and-the-local-splitting-of-their-minimal-degree-fields.md) over its fixed good base. If both heights are $n^{1+o(1)}$ or smaller, the common degree is at least $n^{2-o(1)}$ as $p\to\infty$. In general the same small-height condition gives either $n^2\mid d$ or $f\ge n^{s-o(1)}$.

## Every nonzero CM row has many conjugates

Take the $d$ embeddings $x:D\to\bar k$ over $k$, with distinguished embedding $0$. In $A(\bar k)\otimes\mathbf Q$ put $v_{i,x}=Y_i^x/n$. These are the centered vectors of the individual torsor points. For two embeddings their difference is the genuine difference $R_i^x-R_i^y$ modulo torsion. We claim that for every fixed $C$ no nonzero row $a\in K^s$ gives $\sum_i a_i v_{i,0}$ of orbit size at most $C$, in the two asymptotic ranges of (1).

Scale the row to a primitive integral row over the principal ring $O$. Form the pushout of the product torsor by $\sum a_i$ acting on the factors, with its induced point $R$ over $D$. In each split slot the resulting class has order $n$. Indeed the classes $p^{m-1}\xi_i$ stay independent over $\mathbf F_p$ upon restriction by corestriction. A relation in a single slot over $\mathbf F_p$ would also hold in the other by complex conjugation. The row has a unit in each slot, possibly at different indices. At an inert prime these classes are independent over $\mathbf F_{p^2}$, since conjugation fixes the classes and acts by the nonidentity field automorphism on coefficients. Subtract conjugate relations and use an $\mathbf F_p$-basis containing $1$. Thus here too the resulting order is $n$.

If the row has orbit size $e\le C$, its stabilizer fixes a field $B\subset D$ of degree $e$ over $k$. All $B$-conjugates of $R$ have torsion differences. For $p>C+1$ the order over $B$ stays $n$ in the indicated components. Apply the orbit-divisor proof of [R2754](../notes/2026-12-12-the-square-degree-of-torsion-difference-orbits-and-relative-lehmer-bounds-for-minimal-splitting-points.md) and [R2762](../notes/2026-12-12-both-cm-components-of-rational-usual-classes-and-almost-quadratic-heights-in-solvable-splitting-fields.md). The proof over $B$ needs only the component orders, which we have just proved for the CM row. It gives $n^2\mid[B(R):B]\mid d/e$, a contradiction.

For the other range here are details allowing bounded $e$ divisible by $p$. The adelic image over $k$ contains the full local Cartan at $p$ supported only at $p$. Over $B$ it contains all $e!$-th powers of that group by the action on cosets. Put $b=1+v_p(e!)$. These powers contain $1+p^b(O\otimes\mathbf Z_p)$ by the odd-prime logarithm. In the orbit-divisor proof let $H$ be the $p$-primary translation image of the zero fiber over $B(A_{\rm tors})$. The restricted torsor orders are at least $p^{(m-v_p(e))_+}$. Sah's lemma with scalar $1+p^b$ shows that the exponent of $H$ in the inert case, and of each projection in the split case, is at least $p^{(m-v_p(e)-b)_+}$. Stability gives $p^b(O\otimes\mathbf Z_p)H\subset H$. In the split case this contains $p^b$ times both projected groups on their own axes. In the inert case it contains the $p^b O_p$-multiples of an element of maximal order in the rank-one CM torsion module. Thus
$$
                 v_p(d/e)\ge 2(m-v_p(e)-2b)_+ .
$$
This is impossible when $2m-v_p(d)$ exceeds a constant depending only on $C$. This proves our claim.

## Independence with a common set of embeddings

Let $W_x$ be the $K$-span of the $s$ vectors at $x$, inside their joint finite-dimensional $K$-span $V$. The claim gives $\dim W_x=s$. For any fixed $t$ we can choose $t+1$ of the $W_x$ in direct sum. To prove this, suppose a maximal direct sum $M$ has at most $t$ summands. Then $\dim M\le st$ and every $W_x$ meets $M$ nontrivially. For $K$-subspaces $U\subset V$ use
$$
        L(U)=\dim U-\frac{st+1}{d}\sum_x\dim(U\cap W_x).
$$
One has $L(M)<0$. This functional is submodular, since the sum of two intersections with $W_x$ is contained in the intersection of the sum with $W_x$. Its minimum exists since it has finitely many values. Any two minimizers have sum and intersection minimizing, so the minimizer of largest dimension is unique. It is Galois stable. By negativity it has dimension less than $(st+1)s$ and meets some $W_x$, thus every $W_x$, nontrivially. This gives a nonzero row at $0$ with bounded orbit, since finite groups of matrices over the fixed number field $K$ in bounded dimension have bounded order. For the latter take a stable integral lattice after restriction of scalars and reduce modulo three, as in [R2777](../notes/2026-12-12-a-sharp-height-exponent-without-a-normality-condition-and-large-relative-degrees-for-every-pair-of-conjugates.md). This contradicts the claim for a constant depending just on $s,t$.

Relabel the chosen embeddings $x_0,\ldots,x_t$. The $st$ genuine points
$$
                U_{ij}=R_i^{x_j}-R_i^{x_0},\qquad 1\le j\le t,
$$
are independent over $K$ modulo torsion by the direct sum. Their joint degree over $k^{\rm ab}$ is at most $f^{t+1}$, since the same embeddings work in every coordinate.

## Balancing and the determinant

Let $a_1,\dots,a_s$ be any independent integral CM rows. Write $H_i$ for the height of $\sum_l a_{il}v_{l,0}$ and $H_*=\min H_i>0$. The points obtained by applying the rows to each column of $U$ are independent, with heights at most $4H_i$ by the triangle inequality. Divide those in row $i$ by the integer $\lceil\sqrt{H_i/H_*}\rceil$. This keeps independence and gives heights at most $4H_*$. With $r=st$, the joint relative degree is bounded by
$$
                 Q=4^r f^{t+1}\left(\prod_i H_i\right)^t H_*^{-r}.
$$
This uses just the degrees of multiplication maps. [Carrizosa, Theorem 0.2 and the following paragraph](https://www.numdam.org/item/CRMATH_2008__346_23-24_1219_0.pdf), [full paper](https://doi.org/10.1093/imrn/rnp042), on $A^r$ with the fourth power of the product polarization gives $H_*\gg Q^{-1/r-\delta}$ for each $\delta>0$, as in R2777. Also $H_*\gg f^{-3}$ by the one-dimensional bound on a non-torsion undivided difference in a minimizing row, of relative degree at most $f^2$. Rearrangement gives
$$
  \left(\prod_i H_i\right)^t\gg f^{-(t+1)}H_*^{\,r-1/(1/r+\delta)} .
$$
Take $1/t<\epsilon/2$ and then $\delta$ small enough. We obtain $\prod_i H_i\gg f^{-1-\epsilon}$ uniformly in the rows.

The CM height on $O^s$ given by the $v_{i,0}$ is positive definite, since they are independent over $K$ in the rational point space of a number field and the real Néron–Tate pairing there is positive definite. Its Hermitian matrix is $G/n^2$ by the Rosati involution. The real covolume of $O^s$ for this metric is a fixed factor times $\det(G/n^2)$. By Minkowski's second theorem, take independent CM rows successively of lengths at most the real successive minima numbered $1,3,\ldots,2s-1$. Indeed the previous CM span has real dimension $2i-2$ at stage $i$. The product of the squared lengths is at most the product of all $2s$ minima, hence $\ll_s\det(G/n^2)$. The row bound now proves (1), using Hadamard and the orthogonality of centering for its first inequality.

This bounds every simultaneous realization. Existence of simultaneous points below this threshold for a hypothetical divisible pair remains open.
