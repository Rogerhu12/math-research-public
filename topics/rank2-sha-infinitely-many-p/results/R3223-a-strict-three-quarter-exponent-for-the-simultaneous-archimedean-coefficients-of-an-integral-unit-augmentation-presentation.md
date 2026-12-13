# R3223 — A strict three-quarter exponent for the simultaneous archimedean coefficients of an integral unit-augmentation presentation

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-a-strict-three-quarter-exponent-for-the-simultaneous-archimedean-coefficients-of-an-integral-unit-augmentation-presentation.md)。以下保留全部证明正文。

# A strict three-quarter exponent for the simultaneous archimedean coefficients of an integral unit-augmentation presentation

Let $q_b\in J[G_b]$ be the genuine descended orbit quotient for the original $A=E_{225}$ and the reference $C=E_{25}$ on the large split strong ray. The fixed field $J$ contains the old data, $h=b-1\ge1$ and $N=|G_b|=p^h$. There exist
$$
 D,P\in\mathcal O_J[G_b],\qquad D\in J[G_b]^\times,\qquad
 \operatorname{aug}D=1,\qquad \operatorname{aug}P=0,\qquad P=Dq_b
$$
such that
$$
 \max_{\iota:J\hookrightarrow\mathbf C,\ 0\le k<N}
                       (|\iota D_k|,|\iota P_k|)
             \ll_J p^{3b/4}(1+b\log p).                                \tag{1}
$$
In particular the coefficient bound has strictly smaller leading depth exponent than the full first-derivative precision $p^{b-1}$. This concerns individual coefficients in all embeddings simultaneously. The ordinary weighted first moment of these coefficients has an additional cost. The proof uses the projective height of the genuine primitive quotient and performs simultaneous rounding *after* accounting for the finite Fourier transform.

## Joint height of a genuine primitive component

For $1\le j\le h$, $a=j+1$ and $n=p^j$, set $M=J(\zeta_n)$, and let $q$ be the primitive evaluation of $q_b$ at a fixed character of that order. Its absolute logarithmic Weil height satisfies
$$
                  h(q)\le \frac a4\log p+
                             \frac12\log\big(C_Jp(1+a\log p)\big).      \tag{2}
$$
This includes $q=0$. For a nonzero component, the [primitive common-period comparison](../notes/2026-12-13-the-exact-external-denominator-of-the-descended-classical-orbit-quotient-and-its-stabilization-at-every-fixed-external-prime.md) gives $q^2$ as a fixed old constant times the ratio of the normalized central values for $\psi_A\chi$ and $\psi_C\chi$, allowing simultaneous inversion of the label. Root-of-unity frame changes are harmless for height. Use the same algebraic CM differential period for both values.

Here are the finite-place bounds in the projective height of the pair of central values. Outside $p$ they are integral after one fixed denominator. In the [marked elliptic-function formula](../notes/2026-12-13-two-forbidden-intervals-for-the-full-original-katz-lambda-from-the-first-two-pure-wild-orbits.md) the value is a constant times $p^{-a}$ times a root-of-unity weighted sum of the old rational elliptic function at $p^a$-torsion primitive at both CM factors. The same construction applies to the reference CM elliptic curve: the old unit character compensates the differential weight, the sum of its old multipliers is zero, and the zeta addition formula makes the sum an elliptic function with poles only at the fixed old divisor. Away from $p$ the full order of the torsion survives reduction on a good model, so it cannot reduce to the old pole divisor. At the fixed bad places use a fixed potentially good extension and clear the vertical divisor as in that formula. Outside a fixed finite set the bound has zero cost. At the places over $p$, bounded integral Katz interpolation gives valuation at least $-a/2$ for both normalized $L$-values. Indeed the elliptic-function sum, which equals $p^a$ times the normalized value up to fixed units, has valuation equal to the Katz valuation plus $a/2$ by the local interpolation computation in that formula: the conductor power and the Gauss valuation must both be retained. This yields the stated lower bound. The primitive Gauss valuation for arbitrary $a\ge2$ follows from inversion on the pure-wild cyclotomic phases, as in the [all-depth Gauss calculation](../notes/2026-12-13-one-fixed-ordinary-modular-logarithm-for-the-entire-inverse-weight-diagonal-and-the-exact-gauss-cost-at-every-wild-depth.md). All $p$-embeddings give conjugate labels of the same order and the conjugate split orientation. Thus the total finite-place contribution to the projective height of this pair is at most $(a/2)\log p+O_J(1)$.

For the archimedean contribution the absolute conjugates are the corresponding primitive central values, up to fixed period scales and phases, by the CM torsion expansion. The first absolute mean for each row is $\ll_J p(1+a\log p)$. To spell out a bound uniform in $a$, the weight-two CM twists have trivial central character, sign plus, and nonnegative real central values by [Guo's positivity theorem](https://doi.org/10.4153/CJM-1996-005-3). Apply the degree-two approximate functional equation with fixed archimedean type and length $O_J(p^a)$ in ideal norm; its smooth weights are bounded and decay rapidly after that scale. The conjugate half has the same estimate, since the root number is the common positive sign. Primitive-character averaging is a bounded linear combination of the full averages at wild depths $j$ and $j-1$. For $j=1$ the latter just retains the unrestricted angular condition modulo $p$. In either average, on its allowed ideals the ratio of the two split coordinates of a principal generator is in the Teichmüller group modulo $p^u$ with $u=a$ or $a-1$. For a fixed tame value this is a lattice of index $p^u$ in $\mathcal O_K$, by the surjection on the two residue coordinates. The absolute ideal coefficient of the central series is at most $1/|z|$ for a generator $z$. In a disk of radius $R\ge1$ a lattice of this type contains $O_J(R+R^2/p^u)$ nonzero points: use its two successive minima, whose product is comparable to $p^u$ and whose smaller one is bounded below by the fixed source spacing. Partial summation bounds the weighted sum by $O_J(1+\log R+R/p^u)$. Take $R\asymp p^{a/2}$, and sum the dyadic tail with the smooth weight; $a-1\ge a/2$. Summing the at most $p-1$ tame values gives the asserted mean. The $j-1=0$ angular condition is equivalently the union of these tame lines at $u=1$.

Concavity of the logarithm bounds the average archimedean log of the maximum of the two central values by the log of the sum of their absolute means, up to fixed constants. Apply the projective height formula to the pair, and divide the result by two because it gives $q^2$. This proves (2), including control of the old finite places independent of the growing depth.

## A short simultaneous integral pair in each primitive field

For the primitive $q\in M$ put $\mathfrak d=\{z\in\mathcal O_M:zq\in\mathcal O_M\}$. This ideal is prime to $p$ by the [all-study-place integrality](../notes/2026-12-13-an-augmentation-one-integral-polynomial-removes-all-external-denominators-of-the-true-orbit-quotient-at-polynomial-height.md). There exists $0\ne c\in\mathfrak d$ such that in all complex embeddings simultaneously
$$
                         |c|,\ |cq|\le B_j,\quad
                B_j=C_J p^{3a/4}\sqrt{1+a\log p}.                      \tag{3}
$$
Indeed in the Minkowski embedding take the product of centered real intervals and complex disks with radii $R/\max(1,|\iota q|)$. The covolume of $\mathfrak d$ is $2^{-r_2}|\operatorname{disc}M|^{1/2}\mathrm N\mathfrak d$. The product of the radius weights, with complex multiplicities, times $\mathrm N\mathfrak d$ is $\exp([M:\mathbf Q]h(q))$. Minkowski's convex body theorem gives the desired pair with $R\ll \operatorname{rd}(M)^{1/2}\exp h(q)$. The discriminant of the product power basis for $J$ and the cyclotomic field bounds $\operatorname{rd}(M)\ll_J p^j$; they are disjoint for large good $p$. Substituting (2), $j=a-1$, proves (3).

## Rounding in the Fourier coefficients

Write $s_j=p^{h-j}(1-\zeta_p)\in M$ using $\zeta_p=\zeta_n^{p^{j-1}}$. The conductor calculation by the [exact cyclotomic different](../notes/2026-12-13-reciprocal-gauss-cancellation-and-the-local-different-reduce-the-height-of-integral-augmentation-one-denominators-to-linear-depth.md) shows that perturbations by $s_j\mathcal O_M$ on each primitive orbit, with zero trivial perturbation, have integral inverse Fourier transform at $p$. Choose $z\in\mathfrak d$ with $z=1\bmod s_j\mathcal O_M$. Expand $z/(s_jc)$ in the products of a fixed integral basis $e_l$ of $J$ and powers $\zeta_n^i$, $0\le i<\varphi(n)$. Round each real rational coordinate independently to either of its two adjacent integers with mean equal to that coordinate. If $y$ is the resulting integral element, the difference
$$
               w_j=z-s_j c y=s_j c\sum_{l,i}r_{jli} e_l\zeta_n^i
$$
has independent centered rounding errors $|r_{jli}|\le1$. Choose independently across levels as well. Then $w_j,qw_j$ are integral; $w_j\equiv1\bmod s_j$ ensures it is nonzero. Assign $w_j$ to the primitive component of $D$ and $1$ to its trivial component. By the different, $D$ is integral at $p$. Away from $p$ Fourier inversion is integral. The same argument as in the augmentation-one construction gives $P=Dq_b$ integral at every finite place and the required augmentations.

For each fixed output coefficient $k$, embedding of $J$, and either row, the centered part of the Fourier inverse is a sum of the independent errors. With $z_\chi$ denoting the corresponding embeddings of $s_j c$ or $s_jcq$, the squared coefficients of these errors at fixed $j,l$ have sum at most
$$
 \frac{|\iota e_l|^2}{N^2}
    \sum_{i=0}^{n-1}
        \left|\sum_{\chi\ {\rm primitive}}z_\chi\,\chi(\sigma)^{i-k}\right|^2
 \le \frac{|\iota e_l|^2 n}{N^2}
                  \sum_{\chi\ {\rm primitive}}|z_\chi|^2
 \ll_J B_j^2 .
$$
We enlarged the actual range $i<\varphi(n)$; the equality for the complete range is ordinary Parseval. The bound follows since $|z_\chi|\le2p^{h-j}B_j$, $n=p^j$ and $N=p^h$. The term of the trivial component is $1/N$ for $D$ and zero for $P$. Summing over $j,l$ gives $O_J(\sum_j B_j^2)=O_J(p^{3b/2}(1+b\log p))$. Apply the elementary Hoeffding inequality to real and imaginary parts and take a union bound over both rows, all $N$ coefficients and the fixed embeddings of $J$. Some choice satisfies (1). This final estimate uses cancellation of independent rounding errors inside the individual inverse Fourier coefficients. A bound for all primitive evaluations before Fourier inversion would pay an extra degree factor.

For large $b$ this gives a strict saving against $p^{b-1}$ in coefficient size while preserving all finite-place integrality and the original derivative digit. It does not force the corresponding weighted sum of coefficients to be nonzero or smaller than that modulus.
