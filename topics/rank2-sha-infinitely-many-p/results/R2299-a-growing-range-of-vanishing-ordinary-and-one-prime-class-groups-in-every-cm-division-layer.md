# R2299 — A growing range of vanishing ordinary and one-prime class groups in every CM division layer

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-a-growing-range-of-vanishing-ordinary-and-one-prime-class-groups-in-every-cm-division-layer.md)。以下保留全部证明正文。

# A growing range of vanishing ordinary and one-prime class groups in every CM division layer

Let $K=\mathbf Q(\sqrt{-3})$, $E:y^2=x^3+225$, and let $\mathcal P$ be the sufficiently large rational primes splitting completely in $K(E[20])$. Its natural density is positive. For either $\mathfrak p\mid p$ put $\pi=\psi(\mathfrak p)$, where $\psi$ is the Hecke character of $E/K$, and write
$$
 F_n=K(E[\pi^{n+1}]),\qquad \Delta=\operatorname{Gal}(F_0/K),\qquad
 A_n=\mathrm{Cl}(F_n)[p^\infty].
$$
The canonical tame subgroup in the one-prime division tower identifies $\Delta$ with a group of order $p-1$. Write $e_j$ for the idempotent of the $j$-th power of its character on the $\pi$-division line. Write $X_n$ for the Galois group of the maximal abelian pro-$p$ extension of $F_n$ unramified outside the unique prime above $\mathfrak p$. Ramification at that prime is unrestricted.

**Theorem.** Fix a real $a>1/2$. There is a relative-density-one subset of $\mathcal P$ such that for each of its primes, simultaneously for both choices of $\mathfrak p$, every $n\ge0$, and all integers
$$
                 2\le j\le B(p)=\frac{\sqrt p}{(\log p)^a},
$$
one has
$$
                     e_j A_n=e_j X_n=0.                         \tag{1}
$$
Moreover localization of the completed ordinary global unit group of $F_n$ is an isomorphism on $e_j$ onto the full local principal-unit component. Norm-coherent Robert elliptic units generate that component. In particular the assertions concern the integral groups and arbitrarily deep wild layers at the same prime.

There is a second estimate for weights extending further. For each fixed $0<\epsilon<1$, on a relative-density-one subset, among $2\le j\le p^{1-\epsilon}$ the proportion of exceptions to all these simultaneous conclusions is $O_\epsilon(p^{-\epsilon/2}\log p)$. The two relative-density-one conditions can be imposed together. For each fixed $j\ge2$, (1) and the unit assertion in fact hold at every sufficiently large study prime, with no density-zero exceptional set needed.

## Critical values in a fixed number field

Choose a model $y'^2=4x^3-g_2x-g_3$ by putting $y'=2y$. Its lattice for $dx/y'$ is $\Omega\mathcal O_K$. Let $f$ generate the conductor of $\psi$ and take the possibly imprimitive $L$-functions with the Euler factors at $f$ removed, as in Coates and Wiles. Put
$$
       b_j=12(-1)^{j-1}(j-1)!(\Omega/f)^{-j}
                         L_{\mathfrak f}(\bar\psi^j,j).
$$
For $j\ge3$ the Euler product converges absolutely with nonzero value since the unitary parameter is $j/2>1$. We prove that all $b_j$ lie in a fixed number field and that their absolute logarithmic heights satisfy
$$
                             h(b_j)\ll j\log(j+2).               \tag{2}
$$
The constants here depend only on the fixed curve and model.

Write $\psi((\alpha))=\eta(\alpha)\alpha$ with $\eta$ a finite character modulo $f$ on elements coprime to $f$. Its values are in $\mu_6$ since $\psi((\alpha))$ generates $(\alpha)$. The class number of $K$ is one and each ideal has six generators. Consequently $L_{\mathfrak f}(\bar\psi^j,j)$ equals $1/6$ times the sum over invertible residue classes $c\bmod f$ of
$$
           \overline{\eta(c)}^{\,j}\sum_{\gamma\in\mathcal O_K}
                                             (c+f\gamma)^{-j}.
$$
The inner sum is $(\Omega/f)^j(-1)^{j-2}\wp^{(j-2)}(c\Omega/f)/(j-1)!$, by differentiating the lattice expansion of $\wp$ at least once. All points used are fixed nonzero $f$-division points. Thus $b_j$ is, up to a fixed factor and sign, a fixed-length sum of values of $\wp^{(j-2)}$ at these points with root-of-unity coefficients. These values belong to the fixed field of their coordinates.

For completeness, apply the invariant derivation $D$ on the affine coordinate ring, with $Dx=y'$ and $Dy'=6x^2-g_2/2$. Before reducing by the cubic equation, $D^m x$ is a polynomial of total degree at most $m+1$. The sum of the absolute values of its coefficients is multiplied at each step by at most a fixed constant times the current degree, after clearing a fixed denominator in $D$. An integral multiple by a fixed integer to the $m$-th power therefore has coefficient sum at most $C^{m+1}(m+1)!$. The finitely many fixed algebraic coordinates introduce a further fixed denominator to the power $O(m)$ and increase all archimedean logarithms by $O(m)$. Their sum over the residue classes has fixed length. This proves (2) and gives a fixed finite set containing all prime divisors of all denominators. For the single value $j=2$ the classical nonvanishing of a nonprincipal unitary Hecke $L$-function on $\Re(s)=1$ gives $b_2\ne0$, and the algebraicity recalled by Coates and Wiles on page 3 gives $b_2\in K$. This step does not differentiate a conditionally convergent lattice sum.

## Counting bad primes and using the correct interpolation factor

After omitting a fixed finite set, for $X<p\le2X$ the number of pairs $(p,j)$ with $2\le j\le H$ and $b_j$ nonunit at some place above $p$ is
$$
                         \ll \frac{H^2\log(H+2)}{\log X}.        \tag{3}
$$
Indeed the sum of the logarithms of all numerator prime-ideal norms with multiplicity is at most the fixed field degree times $\sum_{j\le H}h(b_j)$. Each counted pair costs at least $\log X$. This counts both orientations at once. With $H=\sqrt{2X}/(\log X)^a$, (3) is $O(X/(\log X)^{2a})=o(X/\log X)$. The prime number theorem for the fixed Chebotarev class and dyadic summation give the first relative-density assertion. With $H=(2X)^{1-\epsilon}$, (3) is $O_\epsilon(X^{2-2\epsilon})$. The number of primes with more than $X^{1-3\epsilon/2}\log X$ failures is $O_\epsilon(X^{1-\epsilon/2}/\log X)$ when that threshold is at least one. If it is smaller, the number of primes with any failure is already $O_\epsilon(X^{2-2\epsilon})=o(X/\log X)$. This proves the second estimate.

Every sufficiently large study prime is non-anomalous: complete splitting on $E[20]$ implies $a_p\equiv2\bmod20$, while the Hasse bound makes $a_p\equiv1\bmod p$ equivalent to $a_p=1$. The hypotheses of Coates and Wiles, Theorem 1, therefore hold. Write $\Gamma=\operatorname{Gal}(F_\infty/F_0)$, take $u\in1+p\mathbf Z_p$ to be the division character of a generator, and let $G_i(T)$ be their interpolating series for $i\not\equiv0\bmod p-1$. Their formula (3) on page 3 at $j\equiv i\bmod p-1$ gives
$$
          G_i(u^j-1)=\gamma^{1-j} b_j
                         \left(1-\frac{\pi^j}{p}\right),         \tag{4}
$$
where $\gamma$ is a local unit. At the chosen place $v_{\mathfrak p}(\pi)=1$. The Euler factor in (4) is therefore a unit for every $j\ge2$. Both ranges above have $j<p-1$ for large $p$. If $b_j$ is a unit, (4) makes $G_i$ a unit in the integral power series ring since $u^j-1$ belongs to its maximal ideal. In particular no hypothesis on the multiplicative order of the trace $a_p\bmod p$ is necessary. The analytic input and its integral module statement are in [Coates and Wiles, *On $p$-adic $L$-functions and elliptic units*, Theorems 1 and 18, formula (3)](https://doi.org/10.1017/S1446788700011459).

Let $U_n$ denote principal units in the completion of $F_n$ at the unique prime above $\mathfrak p$, and let $C_n$ be the Robert group of global elliptic units used by Coates and Wiles. Localize using the pro-$p$ completion, which discards the prime-to-$p$ residue units. The finite level assertion in their Theorem 1 gives
$$
                         e_j(U_n/\overline{C_n})=0
                              \quad\text{for every }n.           \tag{5}
$$
Their Lemma 9 supplies actual norm-compatible elliptic units. The $\mathbf Z_p$-ranks of $e_j U_n$ and $e_j(\mathcal O_{F_n}^{\times}\otimes\mathbf Z_p)$ both equal $p^n$. For the local group use the rational normal basis of the completion and the logarithm on a principal open subgroup; for global units use the regular permutation representation on the archimedean places over the single complex place of $K$, with the trivial representation removed. Neither group has $p$-torsion since the completion contains no $\mu_p$ at a non-anomalous prime (Coates and Wiles, page 5). Thus (5) gives an isomorphism on completed global units and proves that their $e_j$ part is generated by elliptic units.

At $F_0$, $p\nmid6[F_0:K]$ and $K$ is its own Hilbert class field. Rubin's characterwise elliptic-unit index theorem now gives $e_jA_0=0$: the full group of elliptic units contains the Robert unit generators, and its index on this component is one. One can equivalently use its characterwise Euler-system divisibility. See [Rubin, *Global units and ideal class groups*, Theorem 3.3](https://doi.org/10.1007/BF01388983) and [Rubin, *Elliptic curves with complex multiplication*, §9, Corollary 9.6 and Remark 9.7](https://swc-math.github.io/aws/1999/99RubinCM.pdf).

## Passing the class bound to all wild layers

The cyclic extension $L=F_n$ over $F_0$ is totally ramified at the one prime above $\mathfrak p$ and unramified everywhere else. At a bad prime of $E$ away from $p$, inertia acts on the division line through roots of unity of order dividing six, so it contributes no wild relative degree. At the other place above $p$ the line is unramified by ordinary CM reduction. Let $H/L$ be the ordinary Hilbert $p$-class field and let $G=\operatorname{Gal}(H/F_0)$, $C=\operatorname{Gal}(L/F_0)$. The abelianization gives an exact sequence
$$
                  0\longrightarrow (A_n)_C\longrightarrow
                         G^{\mathrm{ab}}\longrightarrow C\longrightarrow0.
$$
Indeed $H_2(C,\mathbf Z)=0$ for cyclic $C$. Equivalently the commutator of an extension of a cyclic group by an abelian group is generated by the conjugation differences in the kernel. The inertia group above $\mathfrak p$ maps isomorphically onto $C$ before abelianization, since $H/L$ is unramified. Its image still maps isomorphically onto $C$ in $G^{\mathrm{ab}}$. All inertia groups over this one prime have the same image there. Quotienting by it recovers exactly $A_0$; the Hilbert $p$-class field of $F_0$ is contained in $H$ by unramified base change and abelianness over $L$. This gives the canonical, $\Delta$-equivariant norm isomorphism $(A_n)_C\simeq A_0$. Nakayama for the finite $p$-group $C$ now gives $e_jA_n=0$ whenever $e_jA_0=0$. Global class field theory gives the exact sequence
$$
 \mathcal O_{F_n}^{\times}\otimes\mathbf Z_p\longrightarrow U_n
                  \longrightarrow X_n\longrightarrow A_n\longrightarrow0.
$$
Equation (5) proves (1) for $X_n$ as well.

## A bound on full quotients in the original joint unramified extension

Let $Y/F_0$ be the joint elementary unramified extension attached to a strict subspace $D$ as in R2279, set $V=\operatorname{Gal}(Y/F_0)$, $P=\mathrm{Cl}(Y)[p^\infty]$, and write $I$ for the augmentation ideal in $\mathbf Z_p[V]$. At every prime in the first density-one set, for $3\le j\le B(p)$ one has
$$
              e_j(P/I^{j-1}P)
                    = e_j(I^{j-2}P/I^{j-1}P).                  \tag{6}
$$
Indeed the kernel of $P_V\to A_0$ is a quotient of $\bigwedge^2V$ by the five-term sequence of the ordinary unramified extension, so has only tame weight two. In the coinvariants exact sequence the image in $A_0$ is $\ker(A_0\to V)$. Formula (1) makes $e_tP_V=0$ for all $3\le t\le B(p)$. For $0<m<j-2$ the $e_j$ part of $I^mP/I^{m+1}P$ is generated by products of $m$ differences on $e_{j-m}P_V$; each first-order difference has weight one. These groups vanish, as does $e_j P_V$. The augmentation filtration proves (6).

In particular suppose $\dim D=3$, the square pairing has rank two and the genuine cubic norm conic $h$ is nonzero. R2284 and (6) give the integral order bound
$$
                     \#e_j(P/I^{j-1}P)\le p^{2(j-1)}.
$$
If the projective conic defined by $h$ is smooth and the genuine quartic unit section $s_4$ of R2288 is nonzero, the sharper bound is
$$
                     \#e_j(P/I^{j-1}P)\le p^5
                     \qquad(4\le j\le B(p)).                    \tag{7}
$$
To see the sharper bound already in low degrees, let $S=k[x,y,z]$, $k=\mathbf F_p$, and $R=S/(h)$. The two-generator graded module $M_0$ in R2288 identifies with the ideal of the marked point on the conic shifted by one, and has degree-$m$ dimension $2(m+1)$. The class $s_4\in(M_0)_2$ is nonzero, and this ideal is torsion-free over the domain $R$. Its multiples therefore contain an isomorphic copy of $R(-2)$. For $m\ge2$ that copy has dimension $2(m-2)+1$ in degree $m$. The entire aligned ordinary layer is a quotient of $M_0/Ss_4$ and thus has dimension at most five. Take $m=j-2$ in (6). The layer is killed by $p$ because $pI\subseteq I^2$ for an elementary abelian $V$. This proves (7). The module presentations and the genuine quartic unit section are established in [R2284](../notes/2026-12-12-the-cubic-norm-conic-bounds-every-aligned-ordinary-class-layer-and-controls-a-fixed-power-of-the-square-quotient.md) and [R2288](../notes/2026-12-12-a-degree-five-divisor-from-the-quartic-unit-and-ordinary-class-number-growth-on-a-smooth-conic.md).

The original obstruction to finiteness lies in tame weight one. The $j=1$ interpolation uses $L(\bar\psi,1)$, which vanishes for the fixed rank-two curve, and none of the counting arguments bounds that weight. The bounds above give genuine horizontal nonvanishing in growing families of adjacent weights and leave the original usual-primary finiteness requirement open.
