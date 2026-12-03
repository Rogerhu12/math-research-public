# R16 supplement — Contact and fixed-place height in the full finite Gaussian orbit

**已证明，中间结果。主目标尚未解决。** See [R16](R16-genuine-gaussian-representatives-and-their-exact-arithmetic-tails.md) for the raw height/tail conventions.

Keep the individual marked numerator $J$, with its true conductor-800 map and quartic target, as in the single-angle construction. Fix $r\ge1$ R43 Gaussian angles $\gamma_i=\alpha_i/\bar\alpha_i$ whose pairwise distinct rational norms $l_i=N\alpha_i$ are good split primes for the original data, and their genuine marked pullbacks $P_i$. Their divisors on the disjoint pairs over the $l_i$ imply multiplicative independence even modulo roots of unity. For a finite Laurent polynomial $Q\in\mathbf Q(i)[z_1^{\pm1},\ldots,z_r^{\pm1}]$ with nonempty support $A\subset\mathbf Z^r$, write $Y=Q(P_1,\ldots,P_r)J$, all CM quasi-endomorphism conventions fixed as in R16. Negative powers can be represented by the conjugate marked Gaussian correspondence locally. The finite algebraic cover and exceptional set for integrality may depend on $Q$. The local heights below, however, are evaluated at the original fixed places over the $l_i$.

Let $w_i=\max_{b\in A}b_i-\min_{b\in A}b_i$. There is a fixed constant $C$, independent of $Q$ and of the nonzero coefficients at its support, such that $Y\ne0$, and
$$
 \rho(Y)\ \ge\ \frac12\sum_{i=1}^r w_i\log l_i-C,\qquad
 1+\operatorname{ord}_tY\ \ll_J\ \#A\ \le\ \prod_i(1+w_i).
                                                                    \tag{1}
$$
Consequently $\rho(Y)\gg_{J,\gamma}(\operatorname{ord}_tY)^{1/r}-O_{J,\gamma}(1)$. R16's exact geometric tail is $\tau(Y)=1/(2\operatorname{ord}_tY)$; thus a sequence in this whole finite orbit with $\tau\to0$ has unbounded $\rho$. This includes its representatives satisfying $Q(1)=1,\ \partial_iQ(1)=0$, which differ from $J$ by genuine second Gaussian differences. No condition on the original primary groups enters (1).

## Consecutive central weights

For the actual numerator $j_m=[X^m]J$, $j_{4h}\ne0$ for all sufficiently large $h$. This invokes the central-value theorem of Greenberg, *Inventiones* 79 (1985), Theorem 1, pp. 79–80, with bounded $|D_I|N\mathfrak f$ and the positive self-dual sign of both adjacent constituents at the supported weights. The exact application to the fixed numerator and the nonzero local test factors is in the [common-800 supplement to R67](../../Astra-TwoSha-421b40c0-20261203/results/R67-supplement-both-original-secondary-periods-on-the-curve-of-conductor-800.md), especially the paragraph following (2); see also [R53](../../Astra-TwoSha-421b40c0-20261203/results/R53-nonzero-signed-theta-coefficients-and-factorial-denominators.md) and #17 R1. It is distinct from the absolute convergence of noncentral mixed values. [Original theorem](https://doi.org/10.1007/BF01388657).

For $Q=\sum_{b\in A}c_b z^b$ the coefficient at $4h$ equals $j_{4h}\sum_{b\in A}c_b(\gamma^{4b})^h$. Distinct $b$ give distinct nonzero bases by multiplicative independence. The Vandermonde determinant at any $\#A$ consecutive $h$'s is nonzero. Taking the first such interval beyond the fixed exceptional weights proves the second pair of inequalities in (1) and proves $Y\ne0$.

## Preservation of the smallest occupied additive shell

At any one of the selected places above a good split prime $l$, keep $X=C_v\log q$ and the bounded measure $\mu$ of $q\partial_qJ$ in the original integral coordinates. Fix the smallest shell $l^e\mathbf Z_l^\times$ on which it has nonzero restriction. Its existence and the exact positive finite $X$-Taylor radius $r_v=l^{e-1/(l-1)}$ were proved by the $m-1$ moment formula in R16.

Suppose $\eta_1,\ldots,\eta_h\in\mathbf Q(i)^\times$ are $l$-adic units whose pairwise quotients are not roots of unity, and $c_j$ are fixed nonzero algebraic scalars. Then $Y_0=\sum_j c_j J(\eta_j X)$ has the same $X$-Taylor radius $r_v$. Indeed $q\partial_qJ(\eta_jX)$ has measure $\eta_j[\eta_j]_*\mu$, where the brackets act by multiplication on the additive variable. On the smallest shell identify $x=l^e u$ with $u\in G=\mathbf Z_l^\times$. In the multiplicative measure algebra the resulting restriction is the convolution of the nonzero restricted measure with $Z=\sum c_j\eta_j[\eta_j]$. It is still nonzero. To check injectivity of $Z$, work over the field of the bounded measure coefficients, or rescale to the associated bounded integral Iwasawa algebra. For each character $\chi$ of $\mu_{l-1}$, the corresponding summand on $G=\mu_{l-1}\times(1+l\mathbf Z_l)$ is an integral-domain power-series algebra (up to fixed denominators). The image of $Z$ is
$$
 \sum_j c_j\eta_j \chi(\eta_j^{\rm tame})(1+T)^{L(\eta_j)},
 \qquad L(\eta)=\log_l(\eta)/\log_l(1+l).
$$
The exponents here are distinct: equality of two local logarithms makes the quotient a local root of unity, which, for the embedded algebraic arguments, is also a global root of unity. The power series with these finitely many exponents are linearly independent in characteristic zero by differentiation at $T=0$ and the falling-factorial Vandermonde. Thus $Z$ is nonzero in every character component and its convolution kills no nonzero measure. Multiplication by the units $\eta_j$ preserves individual valuation shells, so there are no newly occupied smaller shells. The exact moment/radius proof applies without alteration to $Y_0$.

## The two places over each angle norm

Fix $i$ and a place $v\mid l_i$ with $|\gamma_i|_v=l_i$ in the convention $v(l_i)=1$. Group the terms of $Q(P)J$ by $a=b_i$. For fixed $a$ the other multipliers $\eta_b=\prod_{j\ne i}\gamma_j^{b_j}$ are $l_i$-adic units with distinct classes modulo roots of unity. The preceding argument shows that the group of terms with this $a$ has exact $X$-radius $r_v l_i^{-a}$, independent of the number and coefficients of those terms. Distinct nonempty groups have distinct radii; subtraction of all the others shows that the unique smallest-radius group determines the sum. Thus the exact $X$-radius is $r_v l_i^{-\max b_i}$. At every conjugate place with $|\gamma_i|_v=l_i^{-1}$, the analogous radius is $r_v l_i^{\min b_i}$. The constant $r_v$ is allowed to depend on the embedding and on the original $J$, not on $Q$.

On a fixed small $v$-disk the changes between $X$ and $t$ are mutually inverse analytic isometries. Whenever the computed $X$-radius falls inside that fixed disk, it is the exact $t$-radius as well. In the complementary case the relevant signed exponent is already bounded by a fixed constant. Hence, with constants depending only on the original fixed local data, the raw coefficient-growth contribution to $\rho(Y)$ on $|\gamma_i|_v=l_i$ is at least $n_v(\max b_i)\log l_i-O_v(1)$, and on $|\gamma_i|_v=l_i^{-1}$ it is at least $-n_v(\min b_i)\log l_i-O_v(1)$. Here $n_v=[K_v:\mathbf Q_{l_i}]/[K:\mathbf Q]$. Since the fixed coefficient field contains $\mathbf Q(i)$, the weights above each one of its two split places sum to $1/2$. Summing them gives $w_i\log l_i/2-O(1)$. The $l_i$ are distinct, so adding over $i$ proves the first inequality in (1). Finally AM–GM bounds $\prod(1+w_i)$ by $(1+r^{-1}\sum w_i)^r$. These are bounds on raw $\rho$ and ordinary Taylor radii, not upper bounds for simultaneous meromorphic uniformization.

## A family realizing the optimal exponent inside the same class

For each positive integer $T$, take $A_T=\{0,\ldots,T\}^r$ and $H=(T+1)^r$. The points $t_b=\gamma^b$, $b\in A_T$, are distinct. Solve the nonsingular Vandermonde system
$$
  \sum_{b\in A_T}c_b t_b^m=\mathbf1_{m=0}\qquad(0\le m<H)
$$
over the Gaussian field, and set $B(z)=\sum_{b\in A_T}c_b z^b$. Define $Q_T=2B-B^2=1-(B-1)^2$. Then $Q_T(1,\ldots,1)=1$, every first partial at $(1,\ldots,1)$ vanishes, and its support lies in $\{0,\ldots,2T\}^r$. In fact $B(1)=1$ puts $B-1$ in the augmentation ideal $(z_1-1,\ldots,z_r-1)$, so $Y_T=Q_T(P)J$ belongs to the same genuine second-difference class as the fixed $J$. The Vandermonde conditions give $Q_T(\gamma_1^m,\ldots,\gamma_r^m)=0$ for $1\le m<H$. Using (1) and the support bound,
$$
                  H\le a_T=\operatorname{ord}_tY_T\ll_J (2T+1)^r.
$$
No bound on the heights of the Vandermonde coefficients is asserted.

There is a complementary upper estimate $\rho(Y_T)\le C(T+1)$, with $C$ independent of $T$. At every good place outside a fixed finite set (including the $l_i$), all the positive powers of the marked branches preserve the open integral $t$-disk, on which $J$ is analytic. Thus each finite linear combination is analytic on that disk even at a prime of the denominator of its fixed scalar coefficients. Its corresponding coefficient-growth contribution to $\rho$ is zero. At a fixed exceptional place the $X$-expansion of $J$ has positive radius. Every argument $\gamma^bX$ with $0\le b_i\le2T$ stays in that radius for $|X|<\exp(-O_v(T+1))$; the centered locally invertible changes $t\leftrightarrow X$ preserve a sufficiently small disk there (up to fixed constants at a complex place). Hence each exceptional contribution to raw $\rho$ is $O_v(T+1)$. At archimedean places the angles have modulus one, giving even a common positive radius independent of $T$. Multiplicative prefactors depending on $T$ affect norms at fixed degree, but not the asymptotic coefficient-growth invariant of that fixed $Y_T$. Summing proves the estimate.

The lower estimate (1) and the exact geometric tail of R16 now give
$$
                   a_T\asymp T^r,\qquad
                   \rho(Y_T)\asymp T,\qquad
                   \tau(Y_T)\asymp T^{-r}.
$$
This is the exact order of the tail/height tradeoff on this fixed finite Hecke orbit of genuine representatives. Its existence is independent of the original usual primary groups. It does not imply that an individual representative satisfies the zero-tail criterion or provide a positive product of meromorphic uniformization radii.