# A conic unit equation for many odd-trace contacts and local agreement of the two sign fields

**Proved.** Let $E/\mathbf Q$ be non-CM with a sufficiently large actual exceptional $p$. Let $K$ be its Cartan field, $\epsilon$ the corresponding quadratic character and $J=j(E)$. In any subfamily of $m$ distinct geometric classes of the original norm-minus-one graph surfaces $B_\alpha$, there is a matching of size at least $c\log m-C$ with the following properties, for absolute $c>0,C$.

* The rational primes $q\nmid2p$ are distinct and $v_q(J)\ge0$. The graph surface labels and the negative CM order discriminants $\Delta$ are also separately distinct.
* At each incidence the graph has a polarized elliptic splitting after good reduction, obtained by specializing a characteristic-zero CM marking. There is an endomorphism $F$ of degree $k(p-k)$, $1\le k<p$, acting by $k\alpha$ on $p$-torsion, with **odd** trace. We have $-p^2<\Delta<0$, $(\Delta/p)=-1$, $v_q(H_\Delta(J))>0$ and $\Delta\equiv1\bmod8$.
* On the whole decomposition group at $q$ the original binary image has order at most two and its sign equals $\epsilon$. In particular the binary sign field and $K$ agree locally as quadratic characters, allowing both to be split.

This gives $\gg\log p$ such incidences without bounding the denominator, separately from [the even-trace matching](R2119-forcing-logarithmically-many-distinct-even-trace-decompositions-of-the-original-fourfolds.md). The proof uses six ratios on the original six branch points. Their supports avoid every even-trace separating divisor.

## 1. Six ratios and their allowed support

Use [the original cross-ratio construction](R2119-cubic-cross-ratios-and-forced-reduction-divisors-for-the-original-cartan-polarisations.md), choosing a full ordering of $E[2]\setminus0$ and writing the pairs as $(x_i,y_i)$, $1\le i\le3$. In homogeneous coordinates with bracket the determinant put
$$
             f_i(v)=\frac{[x_i,v][y_i,v]}{[x_i,y_i]} .
$$
The bracket normalization removes the separate scalings of the two branch points. Each binary quadratic has discriminant one. For each cyclic ordering $(i,j,k)$ of $(1,2,3)$ set
$$
                   t_{j,+}=\frac{f_i(x_j)}{f_k(x_j)},\qquad
                   t_{j,-}=\frac{f_i(y_j)}{f_k(y_j)} .              \tag{1}
$$
The six values are projective invariants because a change of coordinates multiplies all the quadratics evaluated on the changed vectors by the same determinant. No choice of a square root depending on the graph is used. They are in the one field $L=K\mathbf Q(E[2])$ of degree at most twelve. Indeed the Cartan preserves the slope, and the two labels of each pair are distinguished over the indicated field. The construction is by rational functions on the common curve with Cartan marking and full binary marking, as in the original construction with the reversal and permutation ambiguities now removed.

At a smooth branch configuration all six functions are units. At a compact-type separating degeneration the six labels partition into two triples, one on each elliptic component. If $\varphi$, the binary exchange, interchanges the two factor planes, every pair is separated, by the odd theta characteristic description in §2 of the even-trace matching. In this case **all six functions are again units**. In fact choose a stable coordinate for one side, so three points are distinct on that side and the other three coalesce at the node to a common positive depth, with pairwise differences of exactly that valuation in a finite affine chart. One can keep infinity away from all the reductions after base extension. For $v=x_j$ or $y_j$ the two denominators $[x_i,y_i],[x_k,y_k]$ are units. If $v$ is on the separated side the two numerators in the ratio are units. If it is in the cluster each numerator has one difference of the common depth and one unit, so their valuations cancel. The coordinate description follows equally from the two-component stable marked rational line by scaling the cluster to three distinct points.

Thus horizontal interior orders can occur only when the product planes are **not exchanged**. By §2 of [the even-trace test](R2119-the-even-trace-test-on-two-adjacent-graphs-for-every-fourfold-decomposition.md), the corresponding elliptic projector gives exactly an odd-trace $F$ as in the statement. Its discriminant $(\operatorname{Tr}F)^2-4k(p-k)$ is negative and $1\bmod8$, because $k(p-k)$ is even. Its ratio to the full endomorphism order discriminant is an integer square, necessarily odd. The nonscalar reduction at $p$ gives the inertness and $|\Delta|<p^2$ as in [R1846](R1846-original-polarized-Cartan-graphs-and-decomposable-reduction.md).

## 2. The conic and three equal discriminants

Consider the characteristic-zero configurations of the original non-CM point. The three $f_i$ are linearly independent. Indeed the symmetric discriminant pairing on binary quadratics here has Gram matrix with diagonal one and off-diagonal entries equal up to sign convention to
$$
                        \frac{1+u_{ij}}{1-u_{ij}}
$$
where $u_{ij}=[x_i,x_j][y_i,y_j]/([x_i,y_j][y_i,x_j])$. This follows by setting one pair equal to $(0,\infty)$, or identifying the quadratics with the traceless involutions in the original cross-ratio calculation. Its determinant is nonzero there: dependence would give the simultaneous reversal projectivity, hence an extra automorphism. Denote the Gram matrix by $G$.

The map $v\mapsto(f_1(v):f_2(v):f_3(v))$ identifies the projective line with a smooth conic of equation $Z^t M Z=0$, where one may take $M=G^{-1}$. To verify the duality, the evaluation functional at $v$ corresponds under the discriminant pairing to a scalar multiple of the square of the linear form $[v,\cdot]$, which has zero discriminant. This puts the image on that conic, and independence identifies the map with a change of coordinates of the quadratic Veronese embedding.

Write $A_i=M_{ii}$. All are nonzero since no two quadratics have a common zero. For each cyclic $(i,j,k)$ the two ratios in (1) are precisely the distinct roots of
$$
                      A_i T^2+2M_{ik}T+A_k=0 .
$$
Hence $t_{j,+}t_{j,-}=A_k/A_i$. The three discriminants agree, since
$$
             A_i A_k-M_{ik}^2=(\det M)G_{jj}=\det M .
$$
Consequently the six nonzero entries
$$
                       Z_{j,\pm}=(A_i/A_1)t_{j,\pm}                \tag{2}
$$
belong to the group generated by the six ratios, and the three differences $Z_{j,+}-Z_{j,-}$ have the same nonzero square.

The $A_i$ are pairwise distinct. Indeed $A_i=(1-G_{jk}^2)/\det G$. Equality would equate two of the original three cross-ratios up to inversion. Equality was excluded by the original reconstruction. If two were inverses, the Galois three-cycle on the three coordinates would imply that all three pairwise products are one, again a contradiction. This uses the irreducible binary cubic, guaranteed by the rational-isogeny exclusion in the original cross-ratio theorem.

## 3. The unit count

Let $\Gamma\subset L^\times$ be generated by all six ratios as the graph label varies in the selected subfamily. Write $r=\operatorname{rank}\Gamma$. For $j=2,3$ we have a four-term unit equation
$$
              Z_{1,+}-Z_{1,-}=\pm(Z_{j,+}-Z_{j,-}).
$$
There is no proper vanishing subsum. Indeed each difference is nonzero, and pairwise cross-cancellation would identify the products $Z_{1,+}Z_{1,-}$ and $Z_{j,+}Z_{j,-}$. By (2) these are products of different pairs of the $A_i$, divided by $A_1^2$, contradicting their distinctness.

After division by $Z_{1,+}$ each equation has at most $\exp(O(1+r))$ solution triples by Evertse, Schlickewei and Schmidt, [*Linear equations in variables which lie in a multiplicative group*, Theorem 1.1](https://arxiv.org/abs/math/0409604), with three variables and group rank at most $3r$. Allowing both signs has bounded cost. Together they determine all six entries up to one common scalar. Their three pair-products determine $A_1:A_2:A_3$ by ratios. This fixes the common scalar up to sign since the actual products are $A_i A_k/A_1^2$. Thus there are at most two choices of the six original ratios for each normalized list. The roots and the diagonal entries now determine the conic up to overall equation scale by the sum-of-roots formula. Its six intersections with the coordinate lines recover the branch set, so recover the genus-two curve. This proves
$$
                              \log m\ll 1+r .                       \tag{3}
$$

## 4. Actual primes and local signs

Apply the horizontal-divisor argument of §4 of the even-trace matching to the six rational functions (1). On the full-level model away from $2p$ the generic elliptic curve of every special fibre has endomorphism ring $\mathbf Z$, giving smooth distinct branch points and no vertical orders. In characteristic zero each contributing divisor has the marking by the full CM order modulo $p$ from §1. The chosen Cartan orientation adds at most two choices over the normalizer and the full binary marking at most six. Hence a single discriminant supplies at most twelve arithmetic orbits of order vectors. At cusps the Cartan is transitive on the nonzero $p$-vectors and the full binary marking has at most three vector labels. This gives at most three arithmetic cusp rows. Interior divisors have integral CM invariants, so none meets a cusp away from $2p$.

If $a$ rational primes and $b$ discriminants cover all retained incidences, the valuation rows over $L$ have rank at most $12a+12b+3$ away from $2p$, using horizontal intersection multiplicities exactly as in that argument. The primes over $2,p$ and the ordinary units add at most $24+11$. Thus $r\le38+12a+12b$. Take a maximal three-label matching, delete its graph labels and apply (3) to the remainder with the selected primes and discriminants as cover. This gives the claimed size, and specialization preserves the endomorphism and its odd trace.

Finally [R1846, §2](R1846-original-polarized-Cartan-graphs-and-decomposable-reduction.md) gives the actual local Weil action on the specialized $F$: it fixes $F$ on the kernel of $\epsilon$ and takes it to $F^\dagger$ on the other coset. On the original binary module the reduction of $F$ is a rank-one idempotent since its trace is odd and its degree even. Its adjoint is its complementary projector. The centralizer in $\mathrm{GL}_2(\mathbf F_2)$ is trivial, and the elements exchanging the two projectors consist of the unique permutation of the two basis lines. Since the action at $q\ne2$ is identified by good reduction after extension, this proves the asserted restriction on the whole local group, including inertia.
