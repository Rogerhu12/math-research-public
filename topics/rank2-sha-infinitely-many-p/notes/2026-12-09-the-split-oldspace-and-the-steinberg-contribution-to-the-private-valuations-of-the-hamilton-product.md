# The split oldspace and the Steinberg contribution to the private valuations of the Hamilton product

Use the Hurwitz algebra $B=K+bK$, where $K=\mathbf Q(\sqrt{-3})$, $b^2=-2$, and the fixed integral class function $w$ from the Hamilton comparison of $E_{225}$ with $E_{400}$. The corresponding quaternionic representation transfers to the weight-two CM form of $E_{300}$. Write $U_N=V_N^2$ for the original product. We determine which automorphic representations contribute to its integer valuation $v_{\mathfrak l}U_N$ at a large split prime $\ell=\mathfrak l\bar{\mathfrak l}$.

For $(N,30\ell)=1$ and $\ell^2>3N$, the two marked columns in the valuation use only Iwahori level at $\ell$. Write $v^{\rm old}_{\mathfrak l}(N)$ and $v^{\rm new}_{\mathfrak l}(N)$ for the contributions of the orthogonal old and new projections at this prime, retaining the whole fixed level elsewhere. Then
$$
 v_{\mathfrak l}U_N=v^{\rm old}_{\mathfrak l}(N)+v^{\rm new}_{\mathfrak l}(N),\qquad
 |v^{\rm old}_{\mathfrak l}(N)|\ll_w
 \frac{\sqrt N\,\tau(N)}{\ell+1}
       \prod_{r\mid N,\ r\ {\rm prime}}(1+r^{-1}).                 \tag{1}
$$
The two summands in this identity are complex archimedean spectral readings of the integer on the left. Every representation in the second reading has an unramified twist of Steinberg at $\ell$.

In particular the first reading tends uniformly to zero when $\ell>3N/2$ and $N$ tends to infinity. On the private-prime samples with $v_{\mathfrak l}V_N=18D_*\ne0$, the second reading is $36D_*+O_{w,\epsilon}(N^{-1/2+\epsilon})$. There is also a positive-density family of the split private primes for which every fixed $K$-CM packet, including the original packet of $E_{300}$, contributes exactly zero to the reading. The split radius loss of the first rational Euler product still has divergent sum on this family.

## The two endpoints and probability on the class set

Use the finite old unit quotient $H$ and the Hurwitz units $\Gamma$ of order $24$ from [the two marked lines](2026-12-08-the-two-marked-line-bound-and-the-sparse-meromorphic-obstruction-for-the-compressed-product.md). The old subgroup is fixed at $2,3,5$, chosen sufficiently small for $w$ and normal in the old maximal compact. At the other places away from $\ell$ the test is spherical. The scalar central character is trivial. In the inverse-coordinate convention of the cited note the base and directed-edge spaces are
$$
 X=H/\Gamma,\qquad Y_\ell=(H\times\mathbf P^1(\mathbf F_\ell))/\Gamma,
 \qquad(s,t)\longmapsto(s\gamma^{-1},\gamma t).
$$
Their Hilbert norms use the pushforwards of uniform probability. Thus points with different stabilizers have their actual automorphic weights. Write $P_\Gamma$ for the unit average and put
$$
 A=P_\Gamma\big[w(s)({\bf1}_{t=0}-{\bf1}_{t=\infty})\big],\qquad
 \mathcal E(v)=24\big(v(1,\infty)+v(1,0)\big).
$$
For the cyclic sphere operator $T_N$, normalized as the sum over primitive norm-$N$ Hurwitz elements divided by $24$, one has
$$
                       v_{\mathfrak l}U_N=\mathcal E(T_N A).        \tag{2}
$$
Indeed the columns of $x+by$ are $(x_+,y_+)$ and $(-2y_-,x_-)$ in the marked splitting. Their primitive slope valuations sum to $v_{\mathfrak l}(x\bar y/(\bar x y))$. The axes have zero old weight. Otherwise the two integral norms of $\sqrt{-3}x,\sqrt{-3}y$ are at most $3N$. The condition $\ell^2>3N$ excludes valuation two or more for any entry, and $\ell\nmid N$ makes the columns primitive. Thus reduction of each column to the ordered difference of the two marked flags gives its full slope valuation. Averaging over $\Gamma$ permutes the complete primitive shell in the Hecke formula and gives (2).

Let $i_0,i_1:L^2(X)\to L^2(Y_\ell)$ pull a function back along the initial and terminal endpoint of a directed edge in the $\ell$-tree. Both are isometries. The initial map forgets the $\ell+1$ flags with equal probability. Reversal of an edge preserves the adelic probability and exchanges the two maps. The adjoint products satisfy
$$
 i_0^*i_1=i_1^*i_0=T_\ell/(\ell+1).
$$
This equality counts all $\ell+1$ neighbors with multiplicities, including repeated points of the finite quotient. It uses the weight-zero quaternionic counting convention $T_\ell$ with weight-two eigenvalue $a_\ell$. All $T_N$ in (2) commute with both endpoint maps and their adjoints since $(N,30\ell)=1$.

The norm characters make no contribution. Their values at fixed $s$ are independent of $t$, since an integral line stabilizer at $\ell$ has all unit determinants. Their pairings with $A$ vanish by the equal flag probabilities. Now choose a simultaneous orthonormal Hecke eigenbasis $g_j$ for the cuspidal part at level $X$, retaining old multiplicities. Such functions and their sup norms are uniformly bounded in terms of the fixed space. For each $j$ the Gram matrix of $i_0g_j,i_1g_j$ has diagonal entries one and both other entries $a_\ell(g_j)/(\ell+1)$. Distinct basis indices give orthogonal blocks, also when the Hecke eigenvalues repeat. Jacquet–Langlands and the weight-two Ramanujan bound give $|a_\ell(g_j)|\le2\sqrt\ell$. Consequently the least eigenvalue of every block is at least $1-2\sqrt\ell/(\ell+1)$, bounded below for all sufficiently large $\ell$.

For each $j$, the pairing $\langle A,i_0g_j\rangle$ is zero. Removing the orthogonal $\Gamma$-projection against the invariant $i_1g_j$ gives
$$
 |\langle A,i_1g_j\rangle|
 \le \frac{2}{\ell+1}\|w\|_\infty\|g_j\|_\infty.                 \tag{3}
$$
Thus the coefficients of the projection of $A$ in the two endpoint vectors of each block are $O_w(1/(\ell+1))$, by the inverse Gram matrix. Evaluation of either endpoint vector in $\mathcal E$ is bounded by $48\|g_j\|_\infty$. These estimates take place on the fixed base eigenspace and use the two individual flags in (3).

The cuspidal oldspace is the sum of these two-dimensional blocks. Locally an unramified infinite-dimensional principal series has a two-dimensional space of Iwahori invariants, spanned by its two endpoint vectors. A nonspherical cuspidal-system constituent with an Iwahori-fixed vector has conductor exponent one. With trivial central character this is an unramified Steinberg twist. A principal series with a ramified inducing character has its inverse ramified as well, and a supercuspidal has conductor exponent at least two. The local conductors and dimensions are in [R. Schmidt, *Some remarks on local newforms for GL(2)*, §§1–2](https://math.ou.edu/~rschmidt/papers/gl2.pdf).

For $r^a\parallel N$, the eigenvalue of the primitive sphere on the base cusp forms is bounded by $(a+1)r^{a/2}(1+r^{-1})$. The spherical recurrence gives this directly from the two Satake roots of absolute value $\sqrt r$, by subtracting the imprimitive term for $a\ge2$. All primes $r\mid N$ here are outside the old level and distinct from $\ell$. Multiplying the estimates, summing over the fixed number of $j$, and using (3) in (2) proves (1). The newspace description follows from the local conductor computation. In particular a CM form induced from a character has zero Weil–Deligne monodromy and cannot supply one of these Steinberg constituents.

## Exact disappearance of the fixed CM contributions on a split prime ray

Fix the two old coordinate classes and the nonzero integer $D_*$ of [the private-prime construction](2026-12-08-a-private-split-prime-in-the-principal-hamilton-product-on-every-prescribed-progression-of-even-depths.md). In that construction one fixes $Y_0$ of norm $k$, and chooses a split prime ideal with generator $\lambda$ in a fixed ray at the old primes. Its norm is $\ell$, and $N=(\ell+2k)/3$ is integral and prime to $30$. The original two groups of $18$ generators give $v_{(\lambda)}V_N=18D_*$ for sufficiently large such $\ell$. This keeps the same fixed old tuple and the same sign convention.

Choose once a good rational prime $r$ inert in $K$ outside $30k$. Append at $r$ the residue class of a unit $\lambda_r\in\mathcal O_{K,r}^\times$ satisfying
$$
             N_{K_r/\mathbf Q_r}\lambda_r\equiv-2k+3r\pmod{r^2}.
$$
The target is a unit and the unramified quadratic norm surjects on units. Combine this condition with the fixed old classes by the Chinese remainder theorem. The resulting single ray class over $K$ contains a positive density of prime ideals. Degree-two prime ideals have zero density, and rational primes beneath degree-one ideals have fibers of size at most two. Equivalently one can take the conjugacy class over $\mathbf Q$ in the ray class field for a conjugation-stable modulus. The class number of $K$ is one, so the selected prime over each such $\ell$ has a generator satisfying these residues. Hence the private split primes with these conditions have positive density, and every corresponding $N$ has $v_rN=1$. The earlier $18D_*$ computation is preserved by the added ray condition.

For any base cuspidal representation with CM by $K$, induction from $K$ gives $a_r=0$ at this good inert prime. The actual Hecke operator is $T_N=T_rT_{N/r}$ since $r\parallel N$. Therefore it annihilates the entire such representation in the $\ell$-oldspace, including both endpoint vectors and every old multiplicity. In particular the fixed Hamilton representation of $E_{300}$ contributes zero exactly. The other base cusp forms satisfy (1), so that the nonzero integer reading is accounted for to $o(1)$ by the $\ell$-new sum. For each such prime $\ell$ some genuine $\ell$-Steinberg constituent has a nonzero marked reading.

Finally recall $t_N=2-\operatorname{Tr}_{K/\mathbf Q}U_N$, $a_N=u_N/N^2$ and $F(z)=\prod(1-z^N)^{a_N}$ from [the inert and split radii](2026-12-08-exact-inert-radii-of-two-rational-euler-products-and-the-loss-at-split-primes.md). Here $\ell>N$ for all large samples, and $v_{(\lambda)}U_N=36D_*$ gives $v_\ell(t_N)=-36|D_*|$. The numerator factors from $N$ in $u_N$ are $\ell$-units, so $v_\ell(a_N)\le-36|D_*|$. The zero-free split-disk and Möbius coefficient argument there gives $\log^+(1/R_\ell(F))\ge36|D_*|\log\ell/N$. Its sum diverges even on the restricted ray above. For the compressed product $G$, the separate prime-diagonal samples have $N=p^2$ and $\ell>3p^2/2$. Equation (1) there is $O_w(p/(\ell+1))$ by the prime-square sphere bound, hence $O_w(1/p)$. On the marked samples from that theorem the full $36d_0$ reading again differs from the Steinberg reading by this error. The imposed condition $r\parallel N$ was used only for $F$.

The split valuations are read at finite flags of the Hamilton class table. The ordinary derivative at a split study prime uses the original toric distribution and its logarithmic test. Identifying an arithmetically normalized value in the varying Steinberg sum with that derivative would require an additional comparison. The estimates above isolate the constituents to which such a comparison would have to apply, and the exact vanishing on the specified ray rules out obtaining its divergent radius loss from the old $K$-CM summand alone.
