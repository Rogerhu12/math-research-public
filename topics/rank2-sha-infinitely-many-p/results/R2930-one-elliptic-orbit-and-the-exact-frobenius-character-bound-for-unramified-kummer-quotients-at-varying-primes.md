# R2930 — One elliptic orbit and the exact Frobenius character bound for unramified Kummer quotients at varying primes

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-one-elliptic-orbit-and-the-exact-frobenius-character-bound-for-unramified-kummer-quotients-at-varying-primes.md)。以下保留全部证明正文。

# One elliptic orbit and the exact Frobenius character bound for unramified Kummer quotients at varying primes

Let $E/\mathbf Q$ be non-CM, choose $r\ge1$ independent rational points, and let $C$ be any usual locally soluble torsor under $E$. Let $n\ge2$ be the degree of a rational line bundle on $C$. There exists one degree-$n$ point of $C$ with totally real $S_n$ normal closure $L$, and a list of $m=n+r-1$ independent actual points $X_i$ in $E(L)$. The first $n$ are a single conjugate orbit and the remaining $r-1$ are rational. All fields, points and finite lists of possible linear combinations below are fixed independently of the study prime.

For a good prime $p$ unramified in $L$, let $g$ be a Frobenius permutation with cycle lengths $c_1,\ldots,c_k$, and put
$$
 d(g)=\deg\operatorname{lcm}_i(T^{c_i}-1)
      =\sum_{\substack{j\mid c_i\ \mathrm{for\ some}\ i}}\varphi(j).
                                                                    \tag{1}
$$
Outside a set of natural density zero one can choose $d=d(g)$ marked points $Z_1,\ldots,Z_d$ from a fixed finite list of $d$-tuples of integral linear combinations of the $X_i$. For this choice and *all* $a\ge1$, set
$$
 B_{p,a}=L(E[p^a],p^{-a}Z_1,\ldots,p^{-a}Z_d),\qquad
 W_{p,a}=L(E[p^a],p^{-a}X_1,\ldots,p^{-a}X_m).                    \tag{2}
$$
Here adjoining divisions means adjoining every point in the fiber. The extension $W_{p,a}/B_{p,a}$ is everywhere unramified, completely split above $p$, and has the full group
$$
 \operatorname{Gal}(W_{p,a}/B_{p,a})=E[p^a]^{m-d}.                  \tag{3}
$$
Its group in the infinite tower over $B_{p,\infty}$ is $(T_pE)^{m-d}$. In particular each ordinary class group of (2) surjects onto the group in (3). There is no loss in depth at $a=1$ or at higher levels. The finitely many possible choices of markings are fixed in advance, while the selected choice may depend on $p$ but never on $a$.

One has $d(g)\le n-k+1$. Thus $m-d(g)\ge r+k-2$, with at least one extra copy beyond $r-1$ on the set of Frobenius types other than an $n$-cycle, of natural density $1-1/n$. For the split primes, of density $1/n!$, one marked point suffices for $m-1$ copies. The exact expression (1) handles permutations of order exceeding $n$. On a given conjugacy class and for any $\epsilon>0$, the fixed list can be chosen to contain a *single* tuple for which the success set has relative upper density at least $1-\epsilon$.

There is a version with only finitely many exceptional primes. Allow one extra mark, using $d=\min(m,d(g)+1)$, at each prime where some completion above $p$ has a nonzero local $p$-torsion point. Then (2) and (3) hold at all sufficiently large primes. For $r\ge3$, a nonzero full-depth ordinary class-group quotient exists in this finite collection at every sufficiently large prime, including the local torsion exceptions.

## A fixed independent orbit on a prescribed torsor

Let $D_0$ be a rational line-bundle class of degree $n$. Choose $R$ as the first of the independent rational points, and set $D=D_0+R$. Order the coordinates of a generic reduced divisor in $|D|$. Over an algebraic closure the ordered parameter space is the complement of diagonals in the degree-$n$ sum fiber, isomorphic before the deletion to $E^{n-1}$ by solving for the final coordinate. It is geometrically integral and gives an $S_n$ Galois cover of the reduced divisor space. Hilbert irreducibility with approximation produces a degree-$n$ closed point whose conjugates $P_i$ form such a divisor and give the full group. A totally real fiber can be prescribed by choosing $n-1$ real points and supplying the last from the sum.

One can require at least one difference $n(P_i-P_j)$ to be nontorsion. The torsion points of $E$ of degree at most $n!$ form a finite set by Northcott. For each value in this finite set, imposing the prescribed difference lies in a proper closed subset of the ordered space, also for $n=2$ when the difference varies by multiplication by two. Discard their finite images before specialization.

Put $X_i=n[P_i]-D_0\in E(L)$ for $1\le i\le n$. Their sum is $nR$. The equivariant map $\mathbf Q^n\to E(L)\otimes\mathbf Q$ given by the orbit is nonzero on the rational trivial line and on the rational standard representation by the two preceding observations. These two distinct constituents are simple, so the map is injective. The only invariant line in its image is $\mathbf QR$. Adding the other $r-1$ independent rational points gives the assertion. For $n\ge7$ the optional transposition-ramification refinement of R2910 can be applied to this choice, but no ramification count is required here.

## Full Kummer images outside finitely many primes

Write $A=E[p]$. By Serre's open image theorem the image over the fixed number field $L$ on $T_pE$ is $\mathrm{GL}_2(\mathbf Z_p)$ for all sufficiently large $p$. The $m$ fixed independent points also remain independent in $E(L)/p$ outside finitely many $p$ by Mordell–Weil finite generation. Over $L(A)$ the joint mod-$p$ Kummer image is a Galois-stable subspace of $A^m$. A proper subspace stable under $\mathrm{GL}_2(\mathbf F_p)$ is annihilated by a nonzero scalar-coefficient row $A^m\to A$. Indeed the ambient module is a direct sum of copies of the absolutely simple natural module, with scalar endomorphism ring. Applying such a row to the Kummer classes would give a global combination inflated from $H^1(\mathrm{GL}_2(\mathbf F_p),A)=0$. This cohomology vanishes because the central $-I$ acts as $-1$ on the coefficient module. Injectivity of the ordinary Kummer map would contradict the independence modulo $p$. Thus the full mod-$p$ translation group is attained.

The part of this translation extension lying in $L(E[p^\infty])$ has trivial conjugation by the scalar $-I$ on its congruence-tower side and conjugation by $-1$ on its translation side. Here one chooses the actual central $-I$ in the full $p$-adic image to lift the residual scalar; different lifts on the translation side have identical action on its abelian kernel. As $p$ is odd the intersection over $L(A)$ is therefore trivial. The compact Kummer image over $L(E[p^\infty])$ is a closed submodule of $(T_pE)^m$ surjecting modulo $p$, so it is the whole lattice. In particular at every finite level the group over $L(E[p^a])$ is exactly $E[p^a]^m$. These elementary residual and saturation steps give the case of the general Kummer-theoretic finite-index results needed here.

## The local cyclic representation

Exclude the fixed primes of bad reduction and the finitely many primes ramified in $L$. At $w\mid p$ in $L$ the extension $L_w/\mathbf Q_p$ is unramified and cyclic, generated by a conjugate of $g$. The pro-$p$ completion of $E(L_w)$, tensored with $\mathbf Q_p$, identifies by the formal logarithm with $L_w$ as a representation of this cyclic group. By the normal basis theorem this target is its regular representation. After extending scalars to an algebraic closure of $\mathbf Q_p$ each cyclic character occurs only once. On the source the orbit summand has each eigenvalue among the roots of the polynomials $T^{c_i}-1$ and no others. Adding rational points only repeats eigenvalue one. Thus the $\mathbf Z_p$-rank of the subgroup generated by the local images of all $X_i$ is at most $d(g)$, the exact number of distinct characters available in both representations. It can be smaller for particular points. As the root one is common to every cycle, the union of these roots has size at most $1+\sum_i(c_i-1)$, giving the stated bound.

For all but a density-zero set of $p$ the local pro-$p$ group at every $w\mid p$ is torsion-free. To see this, take $p\ge5$ and let $f$ be the residue degree, bounded in terms of $L$. The formal group over an unramified extension has no $p$-torsion, by the logarithm on the maximal ideal. If the reduction has $p$-torsion then $a_p^f\equiv1\bmod p$, by the Frobenius recurrence with determinant $p$. For $p\le x$ and $a_p\ne\pm1$, there are $O(\sqrt{x})$ possible integer traces by Hasse and each nonzero $a_p^f-1$ has $O_f(\log x)$ prime divisors; $a_p=0$ causes none. Taking the finite union of possible $f$ proves the claim except possibly the traces $\pm1$. Those have density zero: apply Chebotarev at one large auxiliary prime $\ell$ to the full image modulo $\ell^b$, and let $b$ increase. The trace congruence has measure tending to zero. At a remaining exceptional $p$, the $p$-primary torsion of $E(L_w)$ is cyclic: two independent points of order $p$ would give $\mu_p\subset L_w$ by the Weil pairing, impossible in an unramified extension. Consequently each local subgroup can still be generated with at most $d(g)+1$ elements, also when its nonzero cyclic torsion has higher exponent.

## Choosing actual fixed integral linear combinations

At every $w\mid p$ write $U_w$ for the closed $\mathbf Z_p$-submodule generated by the images of the $X_i$ in the local pro-$p$ completion. In the torsion-free case, $\dim_{\mathbf F_p}U_w/pU_w\le d(g)$, because $U_w$ itself is free. This concerns the quotient of the actual lattice $U_w$ by its own multiples; its image in the ambient local group modulo $p$ might vanish even when $U_w\ne0$. In the possible torsion case use instead the preceding bound $d(g)+1$, also bounded by $m$. Let $d$ be the chosen bound.

Fix a basis of the finite space $U_w/pU_w$ of dimension $b_w\le d$. The columns formed by the $m$ points give a full-row-rank $b_w$ by $m$ matrix $A_w$ over $\mathbf F_p$. Use a variable $m$ by $d$ matrix $T$ to form $d$ global marked points from its columns. The determinant of the first $b_w$ columns of $A_wT$ is a nonzero polynomial in the entries of $T$, since the linear map $A_w$ is surjective. For $b_w=0$ use the constant one. Multiply all these polynomials for $w\mid p$ and one fixed $d$ by $d$ coordinate minor of $T$. The resulting nonzero polynomial has total degree at most $H=d(1+[L:\mathbf Q])$. On a fixed grid $\{0,\ldots,N-1\}^{md}$ with $N>H$ and $p>N$ at most the fraction $H/N$ of the grid points are zeros, by the polynomial root bound in each successive variable. This gives the fixed finite list, independently of the prime or the local matrices. Some selected $T$ has full column rank modulo $p$ and its marked points span $U_w/pU_w$ simultaneously at all $w\mid p$. By Nakayama they generate $U_w$ integrally.

At each level $a$, express the image of any $X_i$ locally as an integral combination of the marks modulo $p^a E(L_w)$. A division of this combination using the roots of the marks and correcting by a point in $E(L_w)$ supplies all divisions of $X_i$ in the corresponding completion of $B_{p,a}$. This proves complete splitting over the primes above $p$ at exactly the original depth $a$. At a place above one of the fixed bad primes other than $p$, the local pro-$p$ completion is zero for all sufficiently large $p$, since the non-pro-residue-characteristic part is finite. At good places away from $p$, the finite étale multiplication map on the proper abelian scheme gives unramified specialization. The bases contain $\mu_{p^a}$ and are totally imaginary. This proves the ordinary unramified assertion.

Over the torsion field $L(E[p^a])$ the full group is $E[p^a]^m$. Fixing the divisions of the selected marks imposes precisely the $d$ column equations from $T$. The coordinate minor invertible modulo $p$ makes their kernel the free complementary $E[p^a]^{m-d}$. The identical argument on the full Tate lattice proves the infinite assertion. This verifies (3).

For a specified Frobenius class Chebotarev gives natural density its class size divided by $n!$. Deleting the local torsion exceptions does not alter it. On this set the sum of the success indicators over the fixed grid is at least $(1-H/N)$ times the size of the grid at every sufficiently large prime. Averaging up to $x$ and taking a subsequence for the finite grid gives at least one fixed tuple with relative *upper* density at least $1-H/N$. This argument provides no assertion about existence of a natural density for that individual tuple. Choosing $N>H/\epsilon$ proves the individual claim. In the split case a smaller explicit list suffices to cover every sufficiently large torsion-free prime: take the single marks
$$
 Z(t)=X_1+tX_2+\cdots+t^{m-1}X_m,\qquad
 1\le t\le(m-1)[L:\mathbf Q]+1.
$$
At each place with $U_w\ne0$ the forbidden values of $t$ are the roots of a nonzero polynomial of degree at most $m-1$ after reduction in the one-dimensional space $U_w/pU_w$. Avoiding their union proves the statement. Every such coefficient vector is already primitive.

## Relation to the original group

R2926 treats an entire compatible tower on a potentially nontrivial torsor at one specified prime and uses its trace-root constants. Here one point on the original torsor is chosen *once* and then gives an unconditional positive result on varying primes with exact unramified quotients even at the first level. The marked fields in (2) include division points of selected actual $L$-points and may vary with the tuple. The cyclic character count bounds the local contribution to the extension so marked. It gives lower bounds for the class groups, and the same construction on a trivial torsor also works. It does not provide an upper bound for the original usual $p$-primary group.

Serre's open image theorem supplies the single deep representation-theoretic input for the elementary saturation proof above. The relation between rational Mordell–Weil rank and lower bounds for class numbers of elliptic torsion fields has been developed by Sairaiji–Yamauchi, Hiranouchi and others. Here the bounded family of actual markings gives the full stated quotient over each selected root field, and the cycle type of one fixed conjugate orbit controls the number of markings.

* Jean-Pierre Serre, [Propriétés galoisiennes des points d'ordre fini des courbes elliptiques](https://doi.org/10.1007/BF01405086).
* Fumio Sairaiji and Takuya Yamauchi, [On the class numbers of the fields of the $p^n$-torsion points of elliptic curves over $\mathbf Q$](https://doi.org/10.5802/jtnb.1056).
* Flavio Perissinotto, [Kummer theory for abelian varieties](https://hdl.handle.net/10993/61819).
