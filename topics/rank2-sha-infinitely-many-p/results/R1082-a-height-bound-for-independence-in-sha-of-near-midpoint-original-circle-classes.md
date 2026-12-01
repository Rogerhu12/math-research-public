# A height bound proves independence in the actual Tate–Shafarevich group for near-midpoint original circle classes

**已证明。** 对同一个研究素数 $p$ 的原一标圆，设 $j_i=(p-1)/2-1-r_i$ 为真实增广阶至长轨阈值的距离。若 $1\le j_i\le p^\eta$，则任取至多 $p^\tau$ 条这样的圆，它们的原首存活类在 $\Sha(E_{137}/\mathbf Q)[p]$ 中线性无关，只要 $\tau+2\eta<1/67$ 且 $p$ 充分大。端点 $j_i=0$ 也逐个非零，并有下述完整子集和界。本结论逐个检验所给阶数，不假定每个研究素数都有落在该窗口的圆。

## Points of small height at a common study prime

Use the genuine prime-degree ring fields $L_i/K$, $K=\mathbf Q(\sqrt{-7})$, and signed original Hall points $S_i\in E(L_i)$, $E=E_{137}$, from [the long original orbit](R1082-a-long-residual-orbit-for-the-complete-hall-trace-on-the-original-elliptic-curve.md) and [the positive first surviving class](R1082-the-first-surviving-original-hall-binomial-is-positive-usual-and-strict-at-q.md). Their distinct conductors are primes $q_i$ in the same study-$p$ family, with $p>q_i^{67/100}$, $p\parallel q_i+1$. All the fields are distinct and linearly disjoint in this collection: $L_i/K$ ramifies totally at $q_i$, where every other field is unramified. Their compositum $U/K$ is abelian. Write $s_i$ for each actual generator, $X_i=s_i-1$, $e=p-1$, and
$$
 r_i=\operatorname{ord}_{X_i}S_i<e/2,\qquad
 j_i=e/2-1-r_i.
$$
The normalized nonzero positive socle $Y_i\in\mathrm{Sel}_p(E/K)^+=\mathrm{Sel}_p(E/\mathbf Q)$ will be defined below. It differs from the corresponding first surviving binomial class by a scalar in $\mathbf F_p^\times$.

The point-height estimate of the long orbit gives, uniformly in the present primes,
$$
 \widehat h(S_i)\ll \big((q_i+1)/p\big)^2\log q_i
 \ll p^{66/67}\log p .\tag{1}
$$
For $G_i=\sum_{a\in\mathbf F_p^\times}(\frac{a}{p})s_i^a$ one has $G_i^\#G_i=p-N_i$ by the elementary quadratic Gauss identity and $N_iS_i=0$. Thus $\widehat h(G_iS_i)=p\widehat h(S_i)$. The $X_i$ order of $G_i\bmod p$ is exactly $e/2$. Indeed the coefficient of $X_i^k$ is $\sum_a a^{e/2}\binom ak$; all these sums vanish for $k<e/2$ and the one at $e/2$ is $-1/(e/2)!$. Define $Y_i$ by requiring its restriction to $L_i$ to be the Kummer class of $G_i X_i^{j_i} S_i$. This is a nonzero scalar multiple of the actual first surviving socle because the total multiplier order is $e-1-r_i$. The descent is unique, and its positive sign and all its usual conditions are those of that class.

## Short group-ring multipliers with a prescribed leading digit

Fix $0<\eta<1/2$. For any $1\le j\le p^\eta$ and any prescribed $\lambda\in\mathbf F_p^\times$, there is an integral multiplier
$$
 B=\sum_{\nu=1}^{m}(s^{a_\nu}-s^{b_\nu}),\qquad
 m\le C_\eta(j+1),\qquad
 B(1+X)\equiv\lambda X^j\pmod{p,X^{j+1}}.\tag{2}
$$
Use the vector $v(a)=(\binom a1,\ldots,\binom aj)$ over $\mathbf F_p$. For independent uniform $a_\nu,b_\nu$, finite Fourier inversion gives the probability of any specified value of $\sum_\nu(v(a_\nu)-v(b_\nu))$ as $p^{-j}$ times $1$ plus a relative error bounded by
$$
 (p^j-1)\left((j-1)/\sqrt p\right)^{2m}.
$$
Here each nonzero Fourier vector gives a nonconstant polynomial of degree at most $j<p$, so the complete additive polynomial sum satisfies the Weil bound; degree one gives zero exactly. Choose $m>(j+1)/(1-2\eta)$. The relative error is then less than one. Prescribing zeros followed by $\lambda$ gives (2), with augmentation already zero over the integers. [T. Lai, A. Marino, A. Robinson and D. Wan, Moment subset sums over finite fields (2020), Theorem 4 (Weil's bound)](https://escholarship.org/content/qt3qb1v3vw/qt3qb1v3vw.pdf).

For $j_i>0$, equation (2) supplies an actual point
$$
 R_i=G_iB_i S_i,\qquad
 \kappa_{L_i}(R_i)=\lambda_i\operatorname{res}_{L_i}Y_i,\qquad
 \widehat h(R_i)\ll_\eta (j_i+1)^2p\,\widehat h(S_i),\tag{3}
$$
for *every* nonzero $\lambda_i$. Higher multiplier terms annihilate $S_i$ modulo $p$. The height bound is the triangle inequality for the square root of the canonical height, followed by the Gauss identity. For $j_i=0$ use the actual point $G_i S_i$ defining the chosen normalization. No ability to prescribe an arbitrary scalar by a short multiplier at $j_i=0$ is assumed.

## Orthogonality and the global denominator

Let $0<\tau$ and $\tau+2\eta<1/67$. Take any $m\le p^\tau$ distinct circles with $0\le j_i\le p^\eta$. Partition them into $m_1$ with $j_i>0$ and $m_0$ with $j_i=0$. We claim that the $p^{m_1}2^{m_0}$ sums
$$
 \sum_{j_i>0} a_i[Y_i]+\sum_{j_i=0}\delta_i[Y_i],\qquad
 a_i\in\mathbf F_p,\ \delta_i\in\{0,1\}, \tag{4}
$$
are pairwise distinct in $\Sha(E/\mathbf Q)[p]$. Here square brackets mean the actual Weil–Châtelet image. A collision gives a nonzero coefficient pattern with arbitrary coefficients at the first set and coefficients in $\{0,\pm1\}$ at the second set. The Kummer exact sequence over $\mathbf Q$ gives an actual $P\in E(\mathbf Q)$ whose residual Kummer class is the corresponding combination of the $Y_i$.

Choose a small fixed $\beta>0$ with $\tau+2\max(\eta,\beta)<1/67$. If the fixed rank of $E(\mathbf Q)$ is $R$, there is $1\le b\le p^\beta$ and a representative $P'$ of $bP\bmod pE(\mathbf Q)$ satisfying
$$
 \widehat h(P')\ll_E p^{2-2\beta/R}.
$$
In a fixed integral Mordell–Weil basis partition $[0,p)^R$ into fewer than $p^\beta$ boxes of side $O_R(p^{1-\beta/R})$. Two distinct multiples $0,\ldots,\lfloor p^\beta\rfloor$ of the residue vector belong to one box. Their difference gives the assertion by the fixed height pairing. Torsion has order prime to $p$ here.

At each nonzero positive-$j_i$ coefficient use (3) with the prescribed digit equal to $b$ times that coefficient. At each nonzero endpoint coefficient use $\pm bG_iS_i$. Restrict the relation to $U$ and apply Kummer injectivity on $E(U)/pE(U)$. There is an actual global point $D\in E(U)$ with
$$
 pD=\sum R_i-P'
$$
where endpoint points are understood as just specified. The different norm-zero point components are pairwise orthogonal under the canonical height and orthogonal to the rational point $P'$. For two distinct conductors average over $\operatorname{Gal}(U/K)$ on one of the two cyclic factors, which fixes the other component and has zero norm on the first. This also proves the individual points with a nonzero digit cannot cancel to torsion. Thus $D$ is non-torsion and (1), (3) give
$$
 0<\widehat h(D)\ll_{E,\eta}
 p^{-2\beta/R} + p^{\tau+2\max(\eta,\beta)-1/67}\log p=o(1).
$$
The field $U$ is contained in the fixed $K^{\mathrm{ab}}$. The uniform positive lower bound for the canonical height of non-torsion points of this fixed elliptic curve in $K^{\mathrm{ab}}$, Baker–Silverman Theorem 0.1, contradicts this estimate for all sufficiently large $p$. This proves (4). [M. Baker and J. H. Silverman, A lower bound for the canonical height on abelian varieties over abelian extensions (2003 preprint), Theorem 0.1](https://arxiv.org/pdf/math/0312393).

In particular every circle in this window has $[Y_i]\ne0$, and
$$
 \dim_{\mathbf F_p}\Sha(E/\mathbf Q)[p]\ge m_1+m_0\log_p 2 .
$$
Together with the same-$p$ multiplicity result this bounds the number of near-midpoint branches whenever the fixed-prime residual group is small. It gives no unconditional lower count of branches in this particular window, and does not distinguish finite from divisible parts of the surviving Tate–Shafarevich classes.
