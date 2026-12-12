# Auxiliary ideal bases and the sharp one-quarter common-value bound

This sharpens [the $35/96$ bound](R2119-thirty-five-over-ninety-six-for-the-entire-common-ideal-fibre.md). The inputs are the full ordinary class table theorem ([full table](R2119-bounded-rank-blocks-on-the-whole-ordinary-class-group-are-impossible.md)) and the scalar independence lemma ([polynomial independence](R2119-polynomial-independence-on-the-translated-ideal-table-at-every-short-column-scale.md)). Neither a supply of short split primes nor an assertion of independence for prescribed coordinate pairs is needed here.

## 1. Statement

Let $K$ vary through imaginary quadratic fields of fundamental discriminant $-D$, with $D\to\infty$, and write $O=\mathcal O_K$, $G=\operatorname{Cl}(K)$, $h=|G|=D^{1/2+o(1)}$. Let $P$ be supported on inert rational primes and $P=D^{O(1)}$. Suppose there is a multiplicative map on fractional ideals prime to $P$

$$
 \Phi:\mathcal I(P)\longrightarrow (O/PO)^\times,\qquad
 \Phi((z))=z^{12}\pmod P
$$

for $P$-units $z$, with image in the twelfth powers. Suppose that for $D^{1/2-o(1)}$ classes $u\in S$ one has an integral ideal $I_u$ in class $u$, of norm at most $D^{1+o(1)}$, with the common reading of [the earlier common-value proof](R2119-three-eighths-for-every-enhanced-product-by-excluding-the-entire-common-ideal-fibre.md). Explicitly, for one $R\in O/PO$, possibly a nonunit,

$$
 I_u=(z_u)\mathfrak b_u,\qquad
 z_u\equiv R\lambda_u\bmod P,\qquad
 \lambda_u^{12}=\Phi(\mathfrak b_u)^{-1},
$$

where $\mathfrak b_u$ is prime to $P$, $\lambda_u$ is a residue unit and the congruence makes sense locally at $P$.

**Theorem (proved).** Under these hypotheses,

$$
                              P\le D^{1/4+o(1)}.
$$

All exponent limits are along sequences. A dense set or graph has relative size $D^{-o(1)}$. We allow further subsequences and first take $D\to\infty$ with all auxiliary integer parameters fixed.

## 2. The table and simultaneous balance

For a class $c$ let $m(c)$ be its minimal integral ideal norm. Conjugation gives $m(c)=m(c^{-1})$, and $m(c)\ll\sqrt D$ by the planar lattice bound. The number of classes with $m(c)\le T$ is $O(T\log(2T))$ by the elementary ideal count. For each row class $c$ choose a minimal integral ideal $a_c$ of class $c^{-1}$. For each column class $y$ choose a minimal integral ideal $b_y$ of class $y$. Both ideals are primitive, hence prime to $P$. Start with the dense graph $c/y\in S$.

For any fixed $\epsilon>0$ it costs a power-small proportion of all pairs to remove those with any of $m(c),m(y),m(c/y)$ below $D^{1/2-\epsilon}$. This follows by counting each of the three class labels separately. We also remove a second power-small set. Put $n_y=Nb_y$. For a positive integer $M$, let $n[M]$ denote the product of the full prime-power factors of $n$ supported on primes of $M$. We may require $n_y[DNa_c]\le D^\epsilon$. Indeed for each fixed $c$, there are only $D^{o(1)}$ integers of size $\ll\sqrt D$ supported on the prime divisors of $DNa_c$. To see this, there are $o(\log D)$ such primes, and the sum of exponents is $O(\log D)$, so the stars-and-bars count is $\exp(o(\log D))$. Each such divisor above $D^\epsilon$ divides $O(D^{1/2-\epsilon})$ possible norms, each with at most $D^{o(1)}$ ideal representatives. This proves the claim uniformly in $c$.

Let $\epsilon$ decrease sufficiently slowly. The remaining graph is dense and on every incidence

$$
 Na_c,\ n_y,\ m(c/y)=D^{1/2+o(1)},\qquad
 n_y[DNa_c]=D^{o(1)}.                                      \tag{1}
$$

For an integral ideal $J$, the square of its shortest nonzero complex length is $NJ\,m([J]^{-1})$. Indeed $z\mapsto (z)/J$ runs over the integral ideals of the inverse class, up to units. Its area is $NJ\sqrt D/2$. Completing a shortest vector to a basis and reducing the other vector along the first gives an angle bounded away from zero and $\pi$, with second length comparable to the area divided by the first length. Thus a reduced basis $(\alpha_c,\gamma_c)$ of $a_c$ has both lengths $D^{1/2+o(1)}$. Also a reduced basis of $a_c b_y$ has both lengths $D^{3/4+o(1)}$ on every incidence, by (1) and $[a_c b_y]^{-1}=c/y$.

Write

$$
       z_{cy}=\alpha_c x_{cy}+\gamma_c y_{cy},\qquad
       (z_{cy})=a_c b_y I_{c/y},\qquad
       v_{cy}=(x_{cy},y_{cy})\in\mathbf Z^2 .
$$

Here $y$ as a column index is distinguished by position from the second coordinate $y_{cy}$. The bound on $NI_{c/y}$ gives

$$
 \|v_{cy}\|\le D^{1/2+o(1)}.                                 \tag{2}
$$

For the same incidence let $v_{cy}^{(1)},v_{cy}^{(2)}$ be the two coordinate vectors, in the same basis of $a_c$, of the reduced basis of $a_c b_y$. These are independent integral vectors satisfying

$$
 \|v_{cy}^{(j)}\|\le D^{1/4+o(1)},\qquad
 \alpha_c v_{cy,1}^{(j)}+\gamma_c v_{cy,2}^{(j)}\in a_c b_y.
                                                               \tag{3}
$$

These auxiliary choices need not satisfy any low-rank residue relation.

Exactly as in [the earlier common-value proof](R2119-three-eighths-for-every-enhanced-product-by-excluding-the-entire-common-ideal-fibre.md), fix one sign and one twelfth root of unity on a dense subgraph. In detail take residue roots $A_c^{12}=\Phi(a_c)$, $B_y^{12}=\Phi(b_y)$. A generator of $a_c b_y\mathfrak b_{c/y}$ and the common reading give $z_{cy}\equiv R A_c B_y \xi_{cy}\pmod P$, $\xi_{cy}^{12}=1$, by comparing roots before multiplication by $R$. There are $D^{o(1)}$ root choices by the local fixed-power bound in [scalar rigidity](R2119-scalar-rigidity-for-dense-graphs-of-ideal-products.md), since $P=D^{O(1)}$. For the complex ideal homomorphism $\lambda$ of [full table](R2119-bounded-rank-blocks-on-the-whole-ordinary-class-group-are-impossible.md) one has $z_{cy}=\pm\lambda(a_c)\lambda(b_y)\lambda(I_{c/y})$. After thinning, signs and roots are constant.

On every complete rectangle the actual integer coordinate matrix, using both scalar rows per row class, factors modulo $P$ in dimension two. This follows from the $B_y$ coordinates in an integral basis and the change to the $a_c$ basis, invertible modulo $P$ since $a_c$ is prime to $P$. On no dense subgraph can the coordinate pairs admit a bounded-rank assignment. Such an assignment would give one for $\lambda(I_{c/y})$ by combining the two scalar entries using $\alpha_c,\gamma_c$ and rescaling rows and columns, contrary to [full table](R2119-bounded-rank-blocks-on-the-whole-ordinary-class-group-are-impossible.md).

## 3. Scalar independence and the multilinear lattices

Fix an integer $d$, $1\le k\le d/2$, and an integer $h_0$ with $k\le h_0<d$. Here $h_0$ counts allowed coordinate substitutions, unrelated to the class number. Let $\eta>0$. We impose

$$
 \sum_{j=0}^{h_0}\binom dj >
       \left(1+\frac1{2\eta}\right)\,2\sum_{j=0}^{k-1}\binom dj .
                                                               \tag{4}
$$

The parameters will be chosen at the end. For arbitrarily large fixed $m\ge d$, the scalar independence lemma gives $m$ distinct row classes and dense common columns on which the squarefree products of degree $d$ in one selected scalar entry per pair are linearly independent. Apply it after pruning columns of low degree. A scalar selection may take either coordinate at a step and omit the already selected indices in later steps. This is justified by the absence of bounded-rank assignments for pairs. Swap each chosen scalar to the first position, also swapping the basis elements and the auxiliary coordinates. Index these pairs by $i=1,\ldots,m$, and write $x_{iy}$ for the selected scalar.

For each $d$-subset $S$ of these rows, take multilinear forms $F$ on their coordinate pairs, with coefficient vectors in $\mathbf Z^{2^d}$. In the $i$-th pair use the two $K$-linear forms

$$
 L_i(X,Y)=\alpha_i X+\gamma_iY,\qquad
 \bar L_i(X,Y)=\bar\alpha_i X+\bar\gamma_iY.
$$

Expand $F$ in products choosing one of $L_i,\bar L_i$ at each slot. Require coefficients to vanish whenever fewer than $k$ slots of either kind occur. These are at most

$$
                       R_d=2\sum_{j=0}^{k-1}\binom dj
$$

integer linear conditions. Indeed the two tails are conjugate for rational coefficients. One tail gives $K$-linear expressions in the coefficients. Clear the common product of determinants of the changes of basis. Each expression now has coefficients in $O$ given up to signs by products of $d$ basis elements or their conjugates. By (1) both integral coordinates of every such coefficient have size at most $D^{d/2+o(1)}$.

Let $\mathcal F_S$ consist of the integral solutions with coefficient bound $D^{\eta d}$. Their span has codimension at most

$$
                   (1+1/(2\eta))R_d+o(1).                        \tag{5}
$$

Indeed map the integer box of side $\lfloor D^{\eta d}\rfloor$ by the equations. There are at most $D^{R_d(\eta d+d/2)+o(1)}$ possible images. Subtract one member of a largest fiber from that fiber. The resulting solutions in a rank-$l$ space have cardinality at most $(2D^{\eta d}+1)^l$ by projection to $l$ independent coordinates. This gives (5).

## 4. A triangular argument for the substitutions

Write $e_2=(0,1)$. For $S$ fixed and each $H\subseteq S$ with $|H|\le h_0$, first make formal substitutions in the actual evaluation vectors,

$$
              v_{iy}\longmapsto x_{iy}e_2 \quad (i\in H).
$$

The collective span of the resulting evaluations of $F\in\mathcal F_S$ contains the vector $(\prod_{i\in S}x_{iy})_y$. To see this, otherwise take a rational linear functional $\Lambda$ on column-indexed vectors killing every such evaluation but nonzero on the displayed product. For each $H$, applying $\Lambda$ after substitution defines a linear functional on the $2^d$ form coefficients annihilating $\mathcal F_S$. Index the coefficients by $K'\subseteq S$, indicating the slots where the second coordinate is used. The functional for $H$ is zero in position $K'$ unless $H\subseteq K'$, and at $K'=H$ its value is precisely $\Lambda((\prod_{i\in S}x_{iy})_y)\ne0$. Taking the submatrix with $|K'|\le h_0$ gives a triangular matrix with nonzero diagonal, in order of cardinality. The number of independent functionals contradicts (4) and (5).

Summing dimensions over the possible sets $H\subseteq\{1,\ldots,m\}$, the total is at least $\binom md$, by independence of the scalar products. Thus some **fixed** $H$ of size $h'\le h_0$ has evaluation rank $\gg_d m^{d-h'}$, using supports $S\supseteq H$. Indeed one cardinality contributes at least $\binom md/(h_0+1)$, and there are $\binom m{h'}$ sets of that cardinality. Remove the common factor $\prod_{i\in H}x_{iy}$ columnwise, in the sense of using $e_2$ instead of $x_{iy}e_2$ in the substitutions. This cannot decrease rank, even for zero factors, since the former matrix is obtained from the new one by multiplying its columns.

Now for each original column $y$ use all $2^{h'}$ choices of one of the two short basis vectors (3) in each slot $i\in H$, leaving all other slots unchanged. The enlarged matrix still has rank $\gg_d m^{d-h'}$. Indeed the evaluations with $e_2$ are linear combinations of these evaluations, separately for each $y$, by the basis property and multilinearity. The coefficients of these combinations are irrelevant to the next estimates. The determinant will be taken directly in the enlarged integer matrix.

## 5. The ideal and residue divisibilities

Choose a nonzero square minor $\Delta$ of size $l\gg_d m^{d-h'}$ of this enlarged matrix. For a given column $y$ put

$$
 n_y^* = n_y\,\big/\,n_y\left[D\prod_{i=1}^m Na_i\right]
        =D^{1/2+o(1)}.                                        \tag{6}
$$

The notation in brackets is the full supported part defined in §2. The equality follows from (1) for the fixed number $m$ of rows. For each $q^e\parallel n_y^*$, primitivity of $b_y$ and the removal of ramified primes show that $q$ splits and precisely one prime over $q$ occurs in $b_y$, with exponent $e$. At this prime identify the completed ring with $\mathbf Z_q$. The change of coordinates $(L_i,\bar L_i)$ belongs to $\mathrm{GL}_2(\mathbf Z_q)$, as its determinant is $\pm\sqrt{-D}\,Na_i$. The first component lies in $q^e\mathbf Z_q$ at both the actual and the auxiliary entries, by (1)–(3) and the defining ideal of $z_{iy}$. Equivalently the lattice condition in these two coordinates is the diagonal condition $q^e\mathbf Z_q\oplus\mathbf Z_q$. The multilinear expansion has integral $q$-adic coefficients, and every retained term uses at least $k$ first components. Hence every entry in that column is divisible by $q^{ke}$. Extracting these factors from each selected column gives

$$
                \prod_{\text{selected columns }(y,\text{choice})}
                        (n_y^*)^k\ \mid\ \Delta.                  \tag{7}
$$

This uses every column with its multiplicity and needs no independence of choices above the same $y$.

Independently, write the stacked actual coordinates outside $H$ as $T u_y+P z_y$ in integers, using the rank-two residue factorization, where $u_y$ has two coordinates. Put $s=d-h'$. In every row of the enlarged matrix the actual coordinates occur to degree $s$, and each of the $h'$ auxiliary pairs contributes one factor. Expanding in $P z_y$, the sum of the terms of order below $s$ has rational rank at most

$$
 J=2^{h'}\sum_{j=0}^{s-1}(s-j+1)\binom{2(m-h')+j-1}{j}
                                       =O_d(m^{s-1}).             \tag{8}
$$

This counts monomials in the auxiliary coordinates, in $z_y$, and in the two coordinates of $u_y$. It does not require any residue bound on the auxiliary entries. The remaining integer matrix is divisible by $P^s$. Expanding the determinant by columns thus gives

$$
                              P^{s(l-J)}\mid\Delta               \tag{9}
$$

for large fixed $m$. This factor is coprime to (7), since each $b_y$ is primitive and the primes in $P$ are inert.

## 6. Closing the estimate

By (2), (3) and the coefficient bound, every entry of the minor has size at most

$$
                      D^{s/2+h'/4+\eta d+o(1)} .
$$

Write $P=D^{\theta+o(1)}$ on any subsequence with limiting logarithmic exponent. Taking $D\to\infty$ first and comparing the determinant bound with (7) and (9) gives

$$
 s\theta(1-J/l)+k/2\le s/2+h'/4+\eta d .
$$

For fixed $d,k,h_0,\eta$ let $m$ tend to infinity. Since $J/l\ll_d 1/m$ and $h'\le h_0$,

$$
                \theta\le \frac14+
                    \frac{(1/2-k/d)/2+\eta}{1-h_0/d}.            \tag{10}
$$

Take any small fixed $\delta>0$, put $\eta=\delta$, $k=\lfloor(1/2-2\delta)d\rfloor$, and $h_0=\lfloor(1/2-\delta)d\rfloor$. For large fixed $d$ condition (4) holds. Indeed the ratio of successive binomial coefficients between $k-1$ and $h_0$ is bounded below by a constant greater than one depending on $\delta$, and there are $\delta d+O(1)$ such steps. Equation (10), followed by $\delta\to0$, proves $\theta\le1/4$.

## 7. Sharpness of the abstract hypothesis

For $\theta\le1/4$ the same abstract common-reading condition has easy realizations, assuming the stated $\Phi$. Take the balanced classes $u$ and their minimal inverse ideals $a_u$. In a reduced basis of $a_u$ choose a nonzero vector $z_u$ with coefficients $O(P)$ in the residue class $R A_u$, where $A_u^{12}=\Phi(a_u)$. This is possible since $a_u$ is prime to $P$. Then $I_u=(z_u)/a_u$ is integral, has class $u$ and has norm $\ll P^2D^{1/2+o(1)}\le D^{1+o(1)}$. Use $\mathfrak b_u=a_u^{-1}$ in the common reading. Thus a stronger exponent would require further arithmetic information. In particular one cannot count the full determinant of each auxiliary basis as an additional independent factor in (7).

## 8. Consequence at the attained modulus

In the setting of [the enhanced product theorem](R2119-a-fixed-power-below-three-eighths-for-every-actual-enhanced-product.md) any sequence with $P=D^{\theta+o(1)}$ and $\theta>1/4$ must have a power saving in the number of split primes in every dyadic interval with $1/2+\epsilon\le\log_D T\le 2\theta-\epsilon$ for any fixed $\epsilon>0$. The proof is [the trace implication, §5](R2119-thirty-five-over-ninety-six-for-the-entire-common-ideal-fibre.md) with the new threshold. Thus in any family admitting full-exponent split prime counts at exponents arbitrarily close to $1/2$ from above (each fixed exponent strictly larger than $1/2$), one obtains $P\le D^{1/4+o(1)}$. This last prime-supply hypothesis is not assumed in the abstract theorem. Without such a supply or an alternative source of traces, the argument does not establish the quarter power for every actual curve.
