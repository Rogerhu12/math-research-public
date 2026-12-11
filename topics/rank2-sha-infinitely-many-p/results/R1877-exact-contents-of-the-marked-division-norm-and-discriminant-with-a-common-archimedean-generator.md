# R1877 — Exact contents of the marked division norm and discriminant with a common archimedean generator

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-exact-contents-of-the-marked-division-norm-and-discriminant-with-a-common-archimedean-generator.md)。以下保留全部证明正文。

# Exact contents of the marked division norm and discriminant with a common archimedean generator

Fix the primitive split $\lambda^n$ orbit modulo rotations for the coefficient-$225$ curve, $q=N\lambda$, $M=(q-1)q^{n-1}/6$. Index its points by $i\in\mathbf Z/M$, with $[a]$ advancing the index by one. Write $h_i=H(P_i)$, $g_i=G(P_i)$ for the original normalized third inverse and marked degree-$648$ rational function. Thus $\Delta^3h=g$ and each vector has zero sum. Use the finite set $D_0$ of [fixed marked generators](../notes/2026-12-11-fixed-marked-generators-with-no-moving-index-and-the-discriminant-support-of-the-actual-inverse.md), containing $1$. Set $D=\{(u,j):u\in D_0,\ 0\le j\le3\}$, retaining repeated maps if necessary, $d=|D|$, and put
$$
 V_i=(H([u a^j]P_i))_{(u,j)\in D},\quad L_i=\sum_{\nu\in D}Z_\nu V_{i,\nu},\quad
 N=\prod_i L_i,\qquad D_H=\prod_{i\ne j}(L_i-L_j).
$$
These two nonzero polynomials have coefficients in $K=\mathbf Q(\sqrt{-3})$. Write $v_G$ for the minimum coefficient valuation. All dimensions and polynomials refer to these same marked rows. In particular we do not choose a different specialized scalar at every finite place.

## Exact contents at all good étale places

Fix a good étale place $v$ outside the finite exclusions of the fixed-generators theorem. Write $\ell>3$ for its residue characteristic, $v(\ell)=1$. Let $s$ be the least nonnegative integer for which $\ell^s h$ is integral. Over a splitting unramified extension, if $s>0$ one has
$$
 u_i=\ell^s h_i=c_0+c_1i+c_2\binom i2\pmod{\ell^s}.
$$
Indeed its third difference is zero modulo $\ell^s$. At least one of these three coefficients is a unit since the scaling is minimal. Define $t=s-\min(s,v(c_1),v(c_2))$; put $t=0$ when $s=0$. This is the denominator exponent after allowing a common additive constant over the splitting ring. It is unaffected by changing the index origin or the unramified splitting. Periodicity implies $t\le v_\ell(M)$: subtract the formula at $i+M$ and $i$ and use two adjacent indices and the invertibility of two.

Then, with $0<j<M$,
$$
 v_G(L_i)=-s,\qquad
 v_G(L_{i+j}-L_i)=-(t-v_\ell j)_+,                               \tag{1}
$$
and hence
$$
 v_G(N)=-Ms,\qquad
 v_G(D_H)=-M\sum_{j=1}^{M-1}(t-v_\ell j)_+.                      \tag{2}
$$
For the first equality at $s>0$, some member of every three consecutive $u_i$ is a unit: their residues are values of a nonzero polynomial of degree at most two at three distinct arguments. These three translates occur among the coordinates. For differences, the truncated valuations of $u_{i+j+k}-u_{i+k}$ for $k=0,1$ have minimum $\min(s,v_\ell(j)+v(c_1),v_\ell(j)+v(c_2))$. This follows by subtracting two consecutive values of $j(c_1+c_2(i+k+(j-1)/2))$. Other translates cannot lower the minimum. To remove the truncation, the marked coordinates $G([u]P)$ separate $P_i$ and $P_{i+j}$ on reduction. Their differences are third differences of the corresponding $H$ coordinates, so at least one unscaled coordinate difference has valuation at most zero. Similarly they distinguish each $P_i$ from the origin, where $G$ vanishes. These facts cover $s=0$ as well. Multiplicativity of the Gauss valuation now proves (2). In contrast to a single specialized power discriminant there are no positive factors here at the good étale places.

If $H$ is integral at the connected place and the conductor is sufficiently large, its unit linear coefficient in $w=x^{-3}$ gives an isometry on the open disk. All the multipliers in $D$ are connected units and preserve these distances in $w$. Thus $v_G(N)=1$ there, and $v_G(D_H)=nM-1-(q^{n-1}-1)/6$. For the latter, the power basis in $w(P)$ computes the discriminant of the primitive local ray extension; the conductor-discriminant formula sums the exponents of the characters of $(\mathbf Z/q^n)^\times/\mu_6$. The numbers of characters of conductor at most $1,\ldots,n-1$ are $(q-1)q^{j-1}/6$ for $1\le j<n$, in addition to the one unramified character when counting the zeroth level. If the connected inverse fails to be integral, (2) makes no assertion about gluing its different primitive shells at that place.

## The fixed exceptional places

Keep the sifted condition that $M$ is prime to the original fixed exceptional places; finitely many further good places used in constructing $D_0$ can instead be handled by this argument whenever their residue characteristic does not divide $M$. At a fixed such $v$, choose a fixed potential-good extension and smooth model. Normalize the valuation throughout by its value on the rational residue characteristic. Choose a scalar $c_v$ in the extension cancelling the vertical order of $G$ on that model. The reduction of $c_vG$ is nonconstant: its possible poles are reductions of the horizontal marked poles, all of which retain a nontrivial prime-to-residue-characteristic component and avoid the origin. At the origin its value is zero. After removal of the vertical order its reduction is nonzero at the generic point, as required. Its geometric poles are killed by $90$. Scaling does not alter its rotation invariance.

For fixed $\lambda$, all the high primitive $\lambda$-power points have different values modulo rotation under this reduced function. Here are the details in the small residual characteristics as well. Work over a finite residue extension where all CM endomorphisms are defined and the model is good. Frobenius then centralizes the given CM action, hence lies in the CM field, also in the supersingular case since a maximal quadratic subfield is its own centralizer in the quaternion algebra. Its complex absolute value is the square root of the residue cardinality. On the $\lambda$-adic rank-one axis it consequently generates an open subgroup of $\mathbf Z_q^\times$. Choose an integer $u>1$ prime to the residual characteristic in this open subgroup. The polarized-iteration argument of the [torsion separation theorem](../notes/2026-12-11-torsion-separation-and-eventual-integral-power-bases-for-the-original-marked-division-values.md) leaves only elliptic translates and finitely many pairs. The finite pairs cannot involve unbounded $\lambda$-power orders. For the translates, remove the inseparable power of the reduced function, take the quotient by its finite group of geometric translation periods, and use the coincident-projection argument there. The periods have order supported on $90$, by differences of poles. On the quotient the possible graphs have the form $Y=\eta X+D'$, with $\eta$ an automorphism fixing the origin and $D'$ fixed. If infinitely many $\lambda$-primary pairs on such a graph have unbounded order, multiply both sides by the order of $D'$; the $\lambda$-primary points carried into the same axis by $\eta$ then have unbounded order. As they generate the whole rank-one divisible subgroup, $\eta$ acts on it by a scalar in $\mathbf Z_q$. Its commutator with the original CM action kills infinitely many points, hence is zero. Thus $\eta\in K$ and is a sixth root of unity, including in characteristics two and three where the full automorphism group could be larger. The induced quotient function is invariant under those six rotations, with trivial translation period, so $D'=0$. This proves the assertion; comparison with the origin also excludes zero values. In this reasoning the CM endomorphisms of the quotient are obtained via its rotation-invariant kernel and remain faithful.

Since $M$ is a local unit, the normalized zero-sum cycle difference inverse is integral. Hence $c_v H$ is integral on the shell. Its third difference equals $c_vG$ whose values and pairwise differences just proved to be units for sufficiently large $n$. It follows exactly that
$$
                v_G(N)=-M v(c_v),\qquad
                v_G(D_H)=-M(M-1)v(c_v)                             \tag{3}
$$
for those $n$. The right sides are independent of the chosen potential-good extension. For any fixed additional good exceptional $v$, the same separation holds for $G$ without scaling; if $M$ has factors at $v$, this suffices to repeat the good-place argument for (1) over any unramified $v$ of characteristic greater than three on its sufficiently high shells.

## Archimedean estimates on the same marked rows

With the probability measure on the complex unit sphere in $d$ coordinates one has exactly
$$
 \int\log |N(Z)|=\sum_i\log\|V_i\|_2-\tfrac12 M H_{d-1},\qquad
 \int\log |D_H(Z)|=\sum_{i\ne j}\log\|V_i-V_j\|_2
                                -\tfrac12 M(M-1)H_{d-1},            \tag{4}
$$
where $H_{d-1}$ is the harmonic number, by the beta distribution of the first absolute coordinate squared. The negative parts of the logarithms in the respective right-hand sums total $O(M)$ and $O(M^2)$, uniformly in the sifted $\lambda$, the level, and the generator. Indeed the fixed projective tuple of $G([u]P)$ has coincidence locus comprised of the six rotation graphs and finitely many torsion pairs. On the compact product, the real algebraic Łojasiewicz inequality bounds the maximum chordal difference of this tuple from below by a constant times a fixed power of the distance to that locus. A smooth projective metric is uniformly equivalent locally to the fixed flat metric on the complex torus. Chordal differences are bounded by the affine differences at the sampled finite values, and each affine difference is a linear combination, with absolute bounded coefficients, of the corresponding differences of $V_i$.

For the $\lambda^n$ grid a disk of radius $r$ contains $O(1+q^n r^2)$ points, as the mesh is comparable to $q^{-n/2}$. Distinct rotations are omitted from the pairs, and distances of the marked points to the fixed exceptional torsion coordinates, when nonzero, are at least a fixed constant times $q^{-n/2}$ by their common denominator. Choose sufficiently large conductors to avoid the fixed nonzero torsion orders. Integrating the disk count in logarithmic radius bounds the sum of negative logarithms of distance to each graph by $O(M^2)$, since $q^n\asymp M$; the same argument in one coordinate works for the finite pairs. Comparison with $O$ gives the $O(M)$ one-point bound.

The simple old poles and the same disk count give $\sum_i|g_i|\ll M$ and $\sum_i|g_i|^2\ll M\log(2M)$, including the innermost disks. For any fixed generator one zero-mean inverse has sup norm at most twice the $\ell^1$ norm of its input. Two more inversions therefore give $\|h\|_\infty\ll M^3$.

There is a choice **at each layer** improving the archimedean upper bound while preserving both denominator exponents in (2). Replace $[a]$ with $[a]^e$, $(e,M)=1$. On the zero-sum lattice $U_e(\sigma)=1+\sigma+\cdots+\sigma^{e-1}$ has determinant one since its complex eigenvalues are $(1-\zeta_M^{ej})/(1-\zeta_M^j)$ for $1\le j<M$. Its action preserves every integral $\sigma$-stable lattice and hence is invertible over it. The new normalized third inverse is $U_e(\sigma)^{-3}h$ and has the same denominator on every primitive lattice, even at the connected place. On the quotient of the integral split shell lattice by constants, $U_e$ has the same determinant one. This preserves the oscillatory exponent $t$ as well. The same reasoning applies on the intersection of the full-kernel integral lattice with the rational subspace of vectors having zero shell sums and zero origin, since on each constituent smaller zero-sum shell $e$ is again prime to its size.

Write $\widehat g(j)$ for the unnormalized cyclic Fourier transform. Parseval gives $\sum_j|\widehat g(j)|^2\ll M^2\log(2M)$. As $e$ runs over units, $ej$ is uniform on a class of size $\varphi(M/(j,M))$. Cauchy–Schwarz and the usual elementary totient bound give
$$
 \mathbb E_e|\widehat g(ej)|\ll M^{1/2}
     \sqrt{(j,M)\log(2M)\log\log(3M)} .
$$
In the inverse Fourier formula for the generator $[a]^e$ the absolute weight at frequency $j$ after permutation is $1/(M|1-\zeta_M^j|^3)$; averaging over the inverse units gives the same bound. Sum over $1\le j\le M/2$ using $(j,M)^{1/2}\le j^{1/2}$ and $\sum j^{-5/2}<\infty$, and reflect the other half. Thus there is one generator giving, simultaneously on the whole shell,
$$
        \max_i |H_e(P_i)|\ll M^{5/2}
                 \sqrt{\log(2M)\log\log(3M)} .                      \tag{5}
$$
All the marked rows for this generator are formed from the same values. Its conjugate complex embedding has the conjugate estimate. If desired one can take $e$ additionally prime to $q$ at the tame first layer, by lifting its residue class; at higher layers this is automatic. This construction does not require a single $e$ for all layers.

## Three independent steps with the same local denominators

There is a stronger simultaneous bound if the three differences are allowed different generators of the same primitive cycle. This change preserves the denominators of the actual inverse. For units $e_1,e_2,e_3$ modulo $M$ put
$$
 h^*=\prod_{j=1}^3 U_{e_j}(\sigma)^{-1}h,\qquad
 (\sigma^{e_1}-1)(\sigma^{e_2}-1)(\sigma^{e_3}-1)h^*=g .
$$
All factors and their inverses are integral on the zero-sum lattice and on the lattice modulo constants, by the same determinant argument. Thus the least exponent $s$ for clearing the actual entries and the least exponent $t$ allowing an additive constant both remain unchanged. The same holds on the full-kernel integral lattice intersected with the normalized subspace, on each lower shell separately and jointly. The values $h^*$ themselves may differ from $h$.

For the new row use, for each $u\in D_0$, all eight translates with exponents $\sum_{j\in I}e_j$, $I\subset\{1,2,3\}$, and the three translates of exponents $0,1,2$. Repeated coordinates are harmless. The eight entries recover $G([u]P)$ with coefficients $\pm1$. The three successive entries read the residual degree-two polynomial and its differences. Indeed $\Delta^3 h^*=\prod_j U_{e_j}^{-1}g$ is integral wherever the old vector $g$ is integral, since it has zero sum. This proves (1) and (2) for the mixed row with precisely the same $s,t$. At the finitely many vertical places the scaling and eight-term recovery give exactly (3). When the full inverse is connected-integral, $h^*$ is integral there too. Its linear coefficient in the parameter $w$ is the coefficient of $G$ divided by $\prod_j(a^{6e_j}-1)$, a unit for sufficiently large connected conductor. Equivalently, this coefficient can be read on the connected special fibre in the full finite group scheme, where the linear term of each $[a]^{e_j}$ in $w$ is $a^{6e_j}$. Each multiplier used in the row is a unit there. Its norm and discriminant contents are therefore unchanged.

Take the three units independently and uniformly. At a fixed nontrivial frequency $k$, write $d_k=M/(k,M)$. The mean of the absolute value of one inverse multiplier is
$$
 \frac1{\varphi(d_k)}\sum_{(b,d_k)=1}|1-\zeta_{d_k}^b|^{-1}
  \ \ll\ \frac{d_k}{\varphi(d_k)}\log(2d_k)
  \ \ll\ \log(2M)\log\log(3M).
$$
Pair $b,d_k-b$ and bound $\sin(\pi b/d_k)$ from below by $2b/d_k$ in the first half; only the elementary totient bound remains. Independence cubes this upper bound. The same three units apply to every frequency and every complex conjugate. Fourier inversion followed by Parseval and the simple-pole bound above gives
$$
 \mathbb E\max_i|h^*_i|\ \le\
 \frac1M\sum_{k\ne0}|\widehat g(k)|
    \mathbb E\prod_{j=1}^3|1-\zeta_M^{e_jk}|^{-1}
 \ \ll\ M^{1/2}\bigl(\log(2M)\bigr)^{7/2}
                       \bigl(\log\log(3M)\bigr)^3 .                \tag{6}
$$
In particular one triple at each layer attains this estimate. The fixed old multipliers act by permutations, so the very same estimate holds for every entry of every marked row. Both the number of coordinates in a row and the coefficients of the recovery differences are absolutely bounded, independently of the layer. The lower geometric estimates in (4) continue to use the fixed $G$-tuple and hold unchanged. Thus the upper coefficient of $M(M-1)\log M$ in the complex spherical average of the discriminant is at most $1/2+o(1)$, with all the finite Gauss contents of the original inverse preserved.

For example $D_H/N^{M-1}$ cancels the old vertical terms in (3) exactly. Evaluation at a fixed complex vector need not realize the Gauss minima at every finite place. A strict global inequality using the original inverse remains open.
