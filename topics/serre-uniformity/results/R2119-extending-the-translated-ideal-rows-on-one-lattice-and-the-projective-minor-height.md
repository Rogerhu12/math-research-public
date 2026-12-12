# Extending the translated ideal rows on one lattice and the projective minor height

**Theorem (proved).** Use the hypotheses and parameters $\theta,\beta,\delta$ of [the translated dual ideals theorem](R2119-nonproportional-rows-and-bounded-rank-for-the-translated-dual-ideals.md). Work along subsequences, calling a set of columns large if its size is $D^{\beta-o(1)}$. For each fixed small $\epsilon>0$ there are integers $s,t$, a rank $t$ column lattice $\Gamma$ with an integral basis, weights $H_i\ge1$ in decreasing order and a $K$-subspace $V\subset K^t$ of dimension $s$ with the following properties:
$$
 2\le s<t\le 2s,\qquad V+\bar V=K^t,\qquad
 D^{\beta t/(t-s+1)-o(1)}\le\prod H_i\le D^{2\theta-t\delta+o(1)}.   \tag{1}
$$
For a matrix of basis rows of $V$ write $w_I$ for its maximal minors, $\mathfrak g$ for the fractional ideal they generate, and put
$$
       \mathcal H(V)=\frac{(\sum_I |w_I|^2\prod_{i\in I}H_i^2)^{1/2}}
                                 {\sqrt{N\mathfrak g}} .
$$
This is independent of the choice of rows. Then
$$
   \mathcal H(V)\le
         D^{(1/2+\beta/2)s-(s-1)\theta-1/4+2\epsilon+o(1)}.          \tag{2}
$$
Moreover every nonzero integral vector $w\in V\cap\mathbf Z^t$ satisfies
$$
                           \max_i |w_i|H_i\ge D^{\beta-o(1)} .       \tag{3}
$$
The $\epsilon$ loss comes from stabilizing a lattice index and an archimedean determinant. The ranks in (1) are bounded independently of $\epsilon$.

## 1. Selecting ranks that survive extension

Use the incidence relation of §1 of the translated ideal theorem, including its exclusions for the two ideal gcds and the balanced representatives. The number of incidences is $D^{1/2+\beta-o(1)}$. Discard columns of degree less than half the average, retaining a large set with $D^{1/2-o(1)}$ available rows per column. For any fixed number of rows we may exclude pairs whose difference is a square of a class represented below $D^{0.38}$, as there. Fix generators and roots $A_j,B_b$ for all incidences before making selections. For the existing rows always retain a single tuple of twelfth-root phases across the chosen columns.

Call a rational rank $t$ persistent on a large set if the rational coordinate columns span dimension $t$ and no proper rational subspace of this span contains a large set, even on a further subsequence. To obtain persistence restrict to the smallest rank achievable on a large subset along any subsequence. The uniform bound $t\delta\le2\theta-\beta$ follows for every fixed number of rows from the coordinate and minor argument of §3 there, even before persistence. Start with two rows as there. Among choices of any fixed finite number of admissible rows and large sets with persistence, maximize $t$, then the $K$-rank $s$, allowing subsequences. A maximum is attained since there are only finitely many possible rank pairs. The resulting rows are now fixed at each $D$. Every large subset spans the same rational and hence the same $K$-space. The nonproportionality and $s<t$ arguments of that theorem apply, with all their prescribed gcd exclusions.

Write the columns in integral coordinates using the reduced ideal bases, so their absolute coordinate bound is $W=D^{1/4+\beta/2+o(1)}$. Within their $t$-dimensional real span let $M$ be the largest absolute $t$-volume of any $t$ of them, and let $\Gamma$ be their integral span. We may assume that on every large subset, the new volume maximum is $\ge M D^{-\epsilon}$ and the new integral span has index $\le D^\epsilon$ in $\Gamma$. Indeed if either fails on a subsequence restrict to that large subset and repeat. The ratio of the volume maximum to the covolume of the integral span is at least one, initially polynomially bounded, and decreases by a factor at least $D^\epsilon$ each time. Thus this terminates after boundedly many restrictions. Persistence is preserved, as is the original availability of new rows on each retained column.

## 2. Coordinates adapted to the selected columns

Give the real column span a Euclidean norm for which $t$ columns attaining $M$ form an orthonormal basis. Then every column has norm at most $\sqrt t$ by the maximal minor property. In this metric take a reduced basis $v_1,\ldots,v_t$ of $\Gamma$ in increasing order of length. Use $H_i=C_t/|v_i|$ with a fixed sufficiently large $C_t$, so the weights are at least one and bound all column coordinates $n_i$ by the reduced basis cofactor estimate. The product of the weights is comparable to $M/\operatorname{covol}_{\rm original}\Gamma$. The lower bound $P^{t-2}$ for the original covolume and $M\ll W^t$ prove the upper bound in (1). Basis entries in the original ideal coordinates are polynomially bounded, since the new basis lengths are bounded and the normalizing columns have polynomial entries.

Let $V$ be the row span over $K$ of the original $K$-valued evaluations on $v_1,\ldots,v_t$. The rows together with their conjugates span $K^t$ by rational independence of the $v_i$, using the two rational coordinates of each quadratic entry. Killing $v_1,\ldots,v_{s-1}$ by a nonzero $K$-linear functional as in §3 of the translated ideal theorem proves the lower bound in (1) with the new weights: the remaining coordinate tuples must have at least $D^{\beta-o(1)}$ values since each nonzero output has only $D^{o(1)}$ ideal divisors. Persistence excludes a large zero set.

For (3) take a fixed nonzero $s$-minor $M_0$ of the original evaluation rows. Every integral vector $w\in V$ becomes an integral $\mathcal O_K$-combination of those rows after multiplication by $M_0$. Thus $b$ divides $M_0\sum_i w_i n_i$ at every listed column. For any fixed $\eta>0$ all but $O(D^{\beta-\eta+o(1)})$ columns have $N\gcd(b,(M_0))\le D^\eta$ since $M_0$ has polynomial norm. Discard also the columns below norm $D^{\beta-\eta}$. For any nonzero $w$ some remaining column gives a nonzero integer sum, by persistence. It is divisible by the norm of $b/\gcd(b,(M_0))$, by primitivity. This gives (3) since $\eta$ is arbitrary. Uniformity in $w$ follows by applying the argument to a shortest vector.

## 3. Extending one further row at a time

After excluding the finitely many existing rows and forbidden differences from them, every column still has $D^{1/2-o(1)}$ available rows. Thus $D^{1/2-o(1)}$ distinct further rows each see a large subset of the selected columns, by averaging. Pigeonhole a single phase for each further row on its own subset at subpower cost.

On a large subset of its incidences each such row can be expressed by a rational linear map from the existing column span to its two rational coordinates, whose corresponding $K$-valued row belongs to $V$. Here is the precise selection argument. For a proposed extra row take the smallest rational rank of the augmented columns on large subsets, allowing subsequences. It is at least $t$ by persistence, and cannot exceed $t$ by maximality since the minimum is persistent. The projection to the old columns is thus an isomorphism on the augmented rational span. Moreover the $K$-rank remains $s$ by its maximality, so the graph row is in $V$. These conclusions apply uniformly up to subpower losses: if the largest size of such a graph subset for any available row fell below $D^{\beta-\eta}$ for some fixed $\eta>0$ along a subsequence, that choice of rows would contradict the same argument. In this uniform assertion take the available rows above half the average incidence count, after the exclusions.

For such an extension row $z$ associated with $a$, the chosen subset contains $t$ columns with volume $\ge MD^{-\epsilon}$. In the norm of §2 they have bounded lengths and determinant at least $D^{-\epsilon}$. By (1) of the translated ideal theorem each output on these columns has absolute value $\le\sqrt{Na}\,D^{1/2+\beta/2+o(1)}$. Therefore
$$
             |z(v_i)| H_i\ll_t \sqrt{Na}\,
                                   D^{1/2+\beta/2+\epsilon+o(1)}.   \tag{4}
$$
The original rows have this bound without $\epsilon$. The extension's subset spans a sublattice of index $e\le D^\epsilon$. Multiply the extension row by $e$. It now takes $\Gamma$ into $a$. On the sublattice, all original evaluations and the unscaled extension reduce modulo $P$ to fixed multipliers of the same quadratic element for each input, by the phase choices. This holds for every integral combination of the selected columns. In particular evaluating at $ev_i$ gives this property for those inputs, with the original evaluations also multiplied by $e$.

## 4. The class factor in the contents of the minors

Fix $s$ independent original rows. Replace one of them by an extension row to retain a basis of $V$, using a nonzero coefficient of the extension in that basis. Pigeonhole the replaced position, retaining $D^{1/2-o(1)}$ distinct extension classes with the other $s-1$ rows fixed. For each take the basis with the extension multiplied by its index $e$. Write $\mathfrak a$ for the product of the $s$ row ideals, and $\mathfrak g$ for the ideal of the basis minors. All entries of each row lie in its ideal. On the full lattice the original rows modulo $P$ are proportional by **unit** ratios of the fixed multipliers $A_j\xi_j$. For the extension the relation on $ev_i$ says that the scaled row on $v_i$ is congruent to $e$ times the same unit ratio times one original row. Such a remaining original row exists since $s\ge2$. Thus the scaled basis matrix itself has rank-one factorization modulo $P$, with no division modulo $P$. Hence
$$
                    \mathfrak g\subset (P^{s-1})\mathfrak a
$$
by coprimality to $P$. The class of $\mathfrak g$ is fixed independently of the extension: all bases of $V$ have proportional exterior products over $K$. Thus the integral ideals $\mathfrak g/((P^{s-1})\mathfrak a)$ run over $D^{1/2-o(1)}$ distinct ordinary classes. Some one of them has norm $\ge D^{1/2-o(1)}$ by the ideal count. Use this basis. In its weighted minors (4) and the index cost on the single extension give numerator $\le\sqrt{N\mathfrak a}\,D^{(1/2+\beta/2)s+2\epsilon+o(1)}$. Dividing by the square root of the content norm proves (2).
