# R4607 — One radial difference removes a true Fermat denominator prime and preserves the native derivative on a positive-density set with multiplier three

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-one-radial-difference-removes-a-true-fermat-denominator-prime-and-preserves-the-native-derivative-on-a-positive-density-set-with-multiplier-three.md)。以下保留全部证明正文。

# One radial difference removes a true Fermat denominator prime and preserves the native derivative on a positive-density set with multiplier three

Let $q=19$ or $37$, $K=\mathbf Q(\omega)$, and $W_q$ be the [original norm-one sequence](../notes/2026-12-14-one-fixed-norm-one-sequence-for-each-original-fermat-cubic-and-the-all-depth-inert-supercongruences-equivalent-to-vanishing-of-its-rubin-quadratic-coefficient.md). At a good split prime $r=\pi\bar\pi\ne q$ use the primary CM generator of the level-$27$ form $f_0$ and put $\Lambda=\pi/\bar\pi$, $\kappa=\nu_q(\Lambda_1)$. Assume $\kappa\ne1$. Fix $(n,3r)=1$, write $M_j=W_q(r^j n)$, and let $E_j$ retain exactly the original terms at that index with $r\nmid Na\,Nb$ in the two quaternion coordinates. The radius $j$ refers to the exponent of $r$ in the **input**. The total quaternion norm is $qr^jn$.

**Proved.** In $K^\times$, including the roots of unity, for every $j\ge0$,
$$
                    \frac{M_{j+3}}{M_j}=E_{j+3}E_{j+2}.                   \tag{1}
$$
In particular both actual $r$-valuations of the raw product are periodic with period dividing three from $j=0$. The [two-difference identity](../notes/2026-12-14-all-actual-split-denominator-primes-of-the-original-fermat-products-admit-finite-integral-depletion-with-a-nonzero-native-multiplier.md) follows on dividing consecutive instances spaced by three. The exact one-difference law uses the vanishing of the **complete complex cubic mass** before its first derivative is taken.

Let $a=a_r(f_0)$ and $A_j=a_{r^j}(f_0)$. The lattice of integer multipliers on the original foreign marked readings obtained by taking integral combinations of the raw differences (1) is $d_r\mathbf Z$, where
$$
 d_r=\gcd(a^2-r,ar+1)\gcd(r,a^3-1)>0.                                 \tag{2}
$$
The two differences starting at $j=0,1$ suffice. There is a positive density of rational primes $r$ of nontrivial old cubic rotation for which $d_r=3$ exactly. At each of them an integral product of the two differences is an $r$-unit with foreign native multiplier **exactly three at every depth**. In the [old-bi-unit mixed product](../notes/2026-12-14-a-common-norm-one-fermat-product-with-trivial-tame-residues-on-an-entire-interval-of-split-and-inert-primes.md) the [global power theorem](../notes/2026-12-14-prime-hecke-indices-preserving-the-actual-fermat-readings-with-simple-denominator-primes-in-prescribed-cubic-classes.md) gives a canonical cube root in $(K^\times)^{48}$ of this product. Its native logarithmic multiplier at every foreign good prime is one, with the same finite precision as the original reading. At $11$ this root also has residue one. These statements concern the original derivatives at primes distinct from $r$. They supply no bound on the other exterior denominators created by the higher shells.

## A valuation parameter on the complete old row

Write $\delta=\omega-\bar\omega$ and $v=v_{(\pi)}$. On each retained quaternion use the original complex weight $2\phi\,\nu_q(\ker\beta)$, with the same zero extension on the discarded $q$ kernels as in $W_q$. Define
$$
 M(z,Z)=\sum_{j\ge0}Z^j\sum_{\beta}2\phi\,\nu_q(\ker\beta)\,z^{v(\rho_\beta)},
 \qquad \rho_\beta=b\bar a/(\bar b a).
$$
Only finitely many terms occur in each coefficient. For the trivial branch $n\not\equiv1\bmod3$ both sides of (1) are one by definition. For the other branch $M(1,Z)=0$. Indeed the full scalar toric row at $q$ is zero. Good Hecke operators preserve this zero; when $q\mid n$, the full primitive $q$-sphere with its original first-direction character acts through the same old value, as in the old-prime calculation of the [finite depletion formula](../notes/2026-12-14-all-actual-split-denominator-primes-of-the-original-fermat-products-admit-finite-integral-depletion-with-a-nonzero-native-multiplier.md). Let $Y(Z)$ denote the series of the $r$-bi-unit complex masses, starting at $j=1$.

Set $w=\kappa z^2$ and $P(w,Z)=(1-Z)(1-wZ)(1-w^{-1}Z)$. We claim in $K(z)[[Z]]$
$$
                 P(w,Z)M(z,Z)=(1+Z)Y(Z)+B(z,Z),
                 \qquad \deg_Z B\le2,                                    \tag{3}
$$
where the coefficients of $B$ are regular at $z=1$. If the smaller of the two $r$-adic norm exponents is $t<j$, both exponents equal $t$. Strip them to get an $r$-bi-unit pair at $j-t$. The independent choices of $\pi$-power in the two coordinates are $s,u\in[0,t]$. They change the color by $\kappa^{u-s}$ and the valuation by $2(u-s)$. The series of their total weights is
$$
 \sum_{t\ge0}\sum_{s,u=0}^t w^{u-s}Z^t=\frac{1+Z}{P(w,Z)}.
$$
The remaining norm shapes at level $j$ are precisely $r^{j+\alpha}Na_*,r^{j+\beta}Nb_*$ with $r\nmid Na_*Nb_*$ and $r^\alpha Na_*+r^\beta Nb_*=qn$. These shapes, their unit labels and all old scalar weights are independent of $j$. At the two coordinates with only $\bar\pi$ powers the argument has valuation $\alpha-\beta$. Common multiplication by $\bar\pi^j$ leaves the argument and the color unchanged. Varying the allocations multiplies the resulting monomial by
$$
       \frac{(1-w^{-j-\alpha-1})(1-w^{j+\beta+1})}
            {(1-w^{-1})(1-w)} .
$$
For fixed $z$ the only terms in $j$ are $1,w^j,w^{-j}$. Thus the generating function of each tail has denominator $P(w,Z)$ and numerator of degree at most two. The denominators $1-w^{\pm1}$ are units at $z=1$ because $\kappa\ne1$. This proves (3), including its constant term.

Differentiate (3) at $z=1$. The derivative of $P$ is multiplied by the identically zero $M(1,Z)$, and $Y(Z)$ is independent of $z$. Consequently $(1-Z^3)\partial_zM(1,Z)$ is a polynomial of degree at most two. Subtract the conjugate cubic reading and divide by $\delta$ to get $v(M_{j+3})=v(M_j)$ for every $j\ge0$. The other valuation is its negative.

To recover the equality in $K^\times$, apply the group homomorphism $\Pi(x)=x\Lambda^{-v(x)}$ on norm-one elements. It fixes every $r$-unit, including the roots of unity. On each stripped shape $\Pi(\rho_\beta)$ is independent of $s,u$. In the strictly smaller exponent case the sum of the signed exponents on its fixed argument uses the real integer $h_t=\sum_{s,u=0}^t\kappa^{u-s}$, periodic as $1,1,0$, whose series is $(1+Z)/(1-Z^3)$. On each tail shape the projected argument is likewise independent of $j,s,u$. The sum of exponents depends only on $j\bmod3$ by the displayed geometric sums at $w=\kappa$. These statements are integer exponent identities after taking the difference of the two cubic colors and dividing by $\delta$. In degree $j+3$ the one radial difference of the full projected product is therefore $E_{j+3}E_{j+2}$. The removed $\Lambda$-exponent of this same difference is zero by (3), proving (1). Old bi-unit masks at other primes survive every stripping operation. In a mixed filtered product one can equivalently apply (1) to complete scalar-zero linear combinations of such rows. At another split marked place the already paired source and terminal conditions act on masses by the good recurrence, so the scalar zero persists, as proved in the [mixed-product calculation](../notes/2026-12-14-a-common-norm-one-fermat-product-with-trivial-tame-residues-on-an-entire-interval-of-split-and-inert-primes.md).

## Integral native multipliers

At each other marked place the left side of (1) is a difference of complete good Hecke shells. Its multiplier on the original marked comparison is $b_j=A_{j+3}-A_j$ when the auxiliary $r$ is prime to the other indices. This also applies at every subsequent study depth. The $b_j$ satisfy the integral good recurrence $b_{j+2}=a b_{j+1}-r b_j$, so their ideal is generated by $b_0=a^3-2ra-1$ and $b_1=a^4-3ra^2+r^2-a$. We have
$$
                 a b_0-b_1=r(a^2-r),\qquad
                 b_0=a(a^2-r)-(ar+1).
$$
If $r\mid b_0$ then $a^3=1\bmod r$, so $r\nmid a^2-r$. These identities give (2) including the factor at $r$. For an inert good $p\ne r$ the precise loss is
$$
                   v_p(d_r)=\min\{v_p(a+1),v_p(r-1)\}.                   \tag{4}
$$
Indeed at every precision $p^h$, $a^2=r$ and $ar=-1$ give $a^3=-1$. The cube map is an automorphism on $(\mathbf Z/p^h)^\times$ since $p\equiv2\bmod3$ and $p>3$. Conversely $a=-1$, $r=1$ give both congruences. A Bézout combination of $b_0,b_1$ realizes $d_r$ as an actual integer, independently of the study prime and depth.

## Positive density with exactly the multiplier three

Impose the fixed primary ray conditions $\pi=1\bmod18$ and $\kappa\ne1$. They are compatible by CRT and give positive density among split primes. Then $a=2,r=1\bmod9$ and $a$ is even. The first gcd in (2) is odd and has $3$-valuation exactly one. It has no factor $q$. In fact, a common zero at $q$ satisfies $a^3=-1$; the roots of $T^2-aT+r$ are distinct cube roots, namely $(-a)\omega$ and $(-a)\bar\omega$. Since $9\mid q-1$, both are cubes in $\mathbf F_q$, contradicting $\kappa\ne1$.

At any other prime $p\ge5$ the two equations for divisibility of the first gcd are $a^2=r$ and $ar=-1$. There are at most six possible residues of $\pi$ in $(\mathcal O_K/p)^\times$ satisfying them: at most three values of $a$, and at most two assignments of the distinct roots to the two components or conjugate embeddings. There is always an allowed residue, for instance $\pi=1$. For each finite cutoff these local restrictions are independent of each other and of the fixed ray, by CRT on the primary CM generators and the prime ideal theorem for ray classes. Their relative excluded proportions are $O(p^{-2})$. Thus the finite products have a positive limit.

For completeness we bound the omitted large-prime tail uniformly before taking that limit. For $P<p\le(\log X)^2$ each of the at most six residues lifts to at most a fixed number of ray classes modulo the fixed old conductor times $p$. The Brun–Titchmarsh bound of [J. Thorner and A. Zaman, *A Chebotarev variant of the Brun–Titchmarsh theorem and bounds for the Lang–Trotter conjectures* (2018), Theorem 1.1](https://doi.org/10.1093/imrn/rnx031) ([author's full text, (1.10)](https://arxiv.org/pdf/1606.09238)) bounds its prime ideal count by $O(X/(p^2\log X))$ for $r\le X$. Here the base field is the fixed $K$, the extension is the abelian ray class field, its ray group has order $\gg p^2$, and its character conductors have norms $\ll p^2$. In (1.10) the base-field discriminant and degree are fixed and the conductor parameter is $\ll_q p^2$, so it suffices that $X\gg_q p^{370}$. This holds uniformly for $p\le(\log X)^2$ once $X$ is sufficiently large. The resulting tail is $O(X/(P\log X))$.

For larger $p$ write $4r=a^2+3b^2$ with $a,b\in\mathbf Z$, $|a|,|b|\ll\sqrt X$. Then $p\mid (a-b)(a+b)$. Neither factor is zero since $r$ is prime. Thus $p\ll\sqrt X$, and the pairs lie in at most six residue classes $(a,b)\bmod p$. The elementary lattice bound per $p$ is $O((1+\sqrt X/p)^2)$. Summing from $(\log X)^2$ to $O(\sqrt X)$ gives $O(X/\log^2X+\sqrt X\log X)=o(X/\log X)$. Finally the exceptional moving factor $r\mid a^3-1$ affects $O(\sqrt X)$ primes. Either $a=1$ at large $r$, giving $O(\sqrt X)$ choices for $b$, or $a^2+a+1=hr$ with $h$ bounded absolutely. Given $a$ and $h$ the prime $r$ is determined. This proves the asserted positive density and the literal value $d_r=3$.

The mixed raw products entering the Bézout combination are $144$th powers in $K$. Cubing maps $(K^\times)^{48}$ bijectively onto $(K^\times)^{144}$ since $(K^\times)^{48}$ contains no nontrivial cube root of unity. The unique divided product remains a unit at $r$. Its foreign logarithms are the former logarithms divided by three at all depths. At $11$ a norm-one $48$th power has residue one because the residue norm-one group has order $12$. At other places no claim about the tame residual choice of this cube root is needed for the logarithmic assertion. Before extracting roots, any finite collection of these deletion operators commutes on distinct raw indices, giving exact foreign multiplier $3^{\#S}$, a unit simultaneously at every good prime exceeding three.
