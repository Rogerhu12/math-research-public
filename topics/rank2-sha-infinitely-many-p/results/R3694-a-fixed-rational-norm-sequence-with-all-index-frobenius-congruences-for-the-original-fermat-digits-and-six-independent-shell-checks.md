# R3694 — A fixed rational norm sequence with all-index Frobenius congruences for the original Fermat digits and six independent shell checks

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-a-fixed-rational-norm-sequence-with-all-index-frobenius-congruences-for-the-original-fermat-digits-and-six-independent-shell-checks.md)。以下保留全部证明正文。

# A fixed rational norm sequence with all-index Frobenius congruences for the original Fermat digits and six independent shell checks

Put $K=\mathbf Q(\sqrt{-3})$, $\mathcal O=\mathcal O_K+\mathcal O_K J$, $J^2=-1$, $Jz=\bar zJ$. Let $q=19$ or $37$, $f_0=\eta(3z)^2\eta(9z)^2$, and $p$ a sufficiently large prime inert in $K$. Write
$$
 d_{q,p}=a_{p^2}(G_{q,p})/p\bmod p=u_p U_{q,p}/p
$$
with the [actual divided zonal form](../notes/2026-12-14-a-single-integral-weight-twice-the-prime-zonal-theta-series-has-the-full-original-fermat-form-as-its-katz-derivative.md) and the common spectral unit of the [ramified quadratic block](../notes/2026-12-14-two-primitive-quaternion-norm-shells-read-the-original-fermat-first-digit-through-the-ramified-quadratic-hecke-block.md). For a rational $p$-unit $b$ put $Q_p(b)=(b^{p-1}-1)/p\bmod p$. There are two explicit sequences of **positive rational numbers**, with no study prime in their definition, such that for every $n\ge1$
$$
 Q_p\!\left(\frac{B_q(p^2n)}{B_q(n)}\right)
                =-144\,d_{q,p}\,a_n(f_0)\pmod p.                       \tag{1}
$$
Each ratio on the left is a $p$-unit, even if the individual terms have a $p$-factor. Thus vanishing of the one marked digit puts every dilation quotient of its own fixed sequence in $(\mathbf Z_p^\times)^p$. The converse uses $n=1$. The same positive rational at an index divisible by several squares participates in each of the corresponding congruences.

## Fixed sequence and primitive cancellation

At $3\nmid n$ use the original raw quaternions $\beta=a+bJ$, $Na+Nb=qn$. Let $\chi_q(\beta)$ be $1$ on off-axis cubic kernel lines, $-1/2$ on off-axis noncubes and zero on the two horizontal lines or the zero reduction, with real phase as in the [two fixed old packets](../notes/2026-12-14-the-first-unprojected-coefficients-of-the-two-original-fermat-rows-are-the-logarithms-of-two-explicit-independent-rational-numbers.md). Let $\phi(\beta_3^{-1})$ be the normalized conductor-$27$ scalar. For $n\equiv1\bmod3$ it is $1$ if the nonunit coordinate at $3$ lies in $3\mathcal O_{K,3}$ and $-1/2$ otherwise. Set
$$
 B_q(n)=\prod_{\beta:\,\chi_q(\beta)\ne0}
              (Na)^{(2\chi_q(\beta))(2\phi(\beta_3^{-1}))}
       \quad(n\equiv1\bmod3),\qquad
 B_q(n)=1\quad(n\not\equiv1\bmod3).                                   \tag{2}
$$
Both coordinates of an active quaternion are nonzero. If one were zero, the split matrix at $q$ would be monomial and could have only an axial kernel or zero reduction. Exponents in (2) are ordinary signed integers. With $S_{q,n}$ the signed raw sum using $\chi_q\phi/36$, the exponent in (2) is exactly $144$ times that summand's mass. The fixed vectors of the [short eta convolution](../notes/2026-12-14-an-integral-eta-product-undoes-both-integrations-in-the-actual-fermat-digit-and-transfers-every-denominator-to-its-own-norm.md) use the additional factors $Na,Nb$ in the entropy. Equation (2) uses the unweighted exponent of $Na$ instead.

Suppose first $n\equiv1\bmod3$. The nonprimitive quaternions of norm $qp^2 n$ are exactly $p\beta'$ with $N\beta'=qn$. The kernel weight at $q$ and old scalar at $3$ are unchanged by the central $p$. Their total contribution to the product equals $B_q(n)$, since $N(pa')=p^2 Na'$ and $S_{q,n}(1)=0$ in characteristic zero. Consequently the quotient in (1) is exactly the product over the primitive part. Every one of these remaining $Na$ is a $p$-unit: otherwise inertness forces $p\mid a$, and then also $p\mid b$. This argument includes arbitrarily high $v_p(n)$. If $n\not\equiv1\bmod3$, both numbers in (1) are one. Also $a_n(f_0)=0$ there, as follows directly from the eta product $f_0(Q)=Q\prod_{k\ge1}(1-Q^{3k})^2(1-Q^{9k})^2$.

The homogeneous formula for $G$ at index $p^2n$, after its two divisions, gives
$$
 \frac{a_{p^2n}(G)}p=-S^*_{q,p^2n}(Q_p(Na))\pmod p .
$$
Indeed write $c_i=(-1)^i{p-1\choose i}{p-1+i\choose i}$. The constant monomial cancels by zero mass. Every monomial $1\le i<p-1$ is divisible by $p^3$ before division since $p\mid c_i$ and $p^2\mid qp^2n$. The last factor $q^{1-p}c_{p-1}/p$ is $-1\bmod p$. The primitive mass vanishes by subtraction and the imprimitive $(Na)^{p-1}$ terms vanish to the required precision. The Fermat quotient of the product in (2) is therefore $-144\,a_{p^2n}(G)/p$.

On the entire integral Fourier lattice the ramified-block identity gives $(T_p^2-T_p^4)G/p=d_{q,p} A_{\rm H}^2 f_0\bmod p$, where $A_{\rm H}(Q)=1$. The [two-step forward cancellation on every old sphere](../notes/2026-12-14-one-inert-sphere-and-fixed-rational-functions-with-disjoint-divisors-read-both-original-fermat-digits.md) gives $T_p^4 G\in p^2 V$. As $T_p$ and coefficient extraction $U_p$ agree modulo $p^2$ in weight $2p$, every coefficient yields (1). In particular $p\mid n$ makes the right side zero modulo $p$: unramified Hecke recurrence and $a_p(f_0)=0$ give $a_{pn'}(f_0)=-p\,a_{n'/p}(f_0)$, interpreting the latter as zero for nonintegral index.

For two distinct inert primes $p,r$ with $r\nmid n$, put $D_pB(n)=B(p^2n)/B(n)$. Already without a vanishing assumption,
$$
 Q_p\!\left(D_pB_q(r^2n)\,D_pB_q(n)^r\right)=0
$$
because $a_{r^2n}(f_0)=-r a_n(f_0)$. If the digits vanish at every prime of a finite set $S$, the actual rational $\prod_{T\subset S}B_q(n\prod_{s\in T}s^2)^{(-1)^{|S|-|T|}}$ is a unit and a local $p$th power at every $p\in S$. For each such $p$, pair terms indexed by $T$ and $T\cup\{p\}$ and apply (1). These are identities among values of the same sequence. They do not supply an additive translation law on an interval of length $O(p)$.

## An archimedean bound for the signed product

For every $n\ge1$ one also has the absolute signed logarithm bound
$$
               |\log B_q(n)|\ll_q d(n)\sqrt n\log(2n).                 \tag{3}
$$
Here $d(n)$ is the divisor function. This concerns the real logarithm of the ratio; the separate heights of the numerator and denominator may be larger.

For $n\equiv1\bmod3$ put $H=qn$, $x_\beta=1-2Na/H$. All active $|x_\beta|<1$, and $S_{q,n}(1)=0$. The Legendre expansion of the Green function is
$$
 \log((1-x)/2)=-1-\sum_{k\ge1}\frac{2k+1}{k(k+1)}P_k(x)\qquad(-1<x<1).
$$
Indeed the average is $-1$. Integrate the Legendre differential equation against the logarithm to get $\int_{-1}^1P_k(x)\log((1-x)/2)\,dx=-2/(k(k+1))$ for $k\ge1$. The displayed series converges absolutely locally on the open interval, and completeness identifies its sum. With the finite signed shell, the change $\beta\mapsto J\beta$ kills the odd terms, so $\log B_q(n)$ is exactly $-144$ times the positive even-degree series applied to $S_{q,n}(P_k(x_\beta))$.

Uniformly in even $k\ge2$ one has $|S_{q,n}(P_k(x_\beta))|\ll_q d(n)\sqrt n$. To see the uniform constant, use the genuine definite Hecke realization of the homogeneous zonal form, with its normalized torus-fixed vector of norm one in the archimedean representation of degree $k$. At both ends the old finite type and number of endpoints are fixed. Averaging over finite stabilizers has operator norm at most one. In the class-number-one model the norms of the two resulting vectors are bounded in terms of the fixed endpoint masses alone, independently of $k$. The degree-$n$ correspondence at $(n,3)=1$ with the unitary archimedean normalization gives exactly the signed matrix coefficient $S_{q,n}(P_k)$, including all integral elementary divisors as above. Its cuspidal eigenvalues are $a_n(f)/n^k$ for weight $2k+2$. [Deligne's Theorem 8.2](https://www.numdam.org/item/PMIHES_1974__43__273_0/) and the unramified Hecke relations give the bound $d(n)\sqrt n$, and only cuspidal transfers can occur for these positive archimedean degrees. This proves the uniform estimate even when $q\mid n$.

Truncate the Legendre sum at $L=(2qn)^4$. The partial sum is bounded by the right side of (3). For the tail a simpler integral bound suffices: Laplace's representation at $x=\cos\theta$ is the average of $(\cos\theta+i\sin\theta\cos t)^k$ over $0\le t\le\pi$. Its absolute value is $\ll (\sqrt{k}\sin\theta)^{-1}$ by integrating $\exp(-k\sin^2\theta\sin^2 t/2)$. For active endpoints $\sin\theta=2\sqrt{Na\,Nb}/H\gg H^{-1/2}$. The raw shell count is $O(\sigma_1(H))$: left-unit classes of principal integral quaternions correspond to integral left ideals of norm $H$; at all its prime factors the order is split since $3\nmid H$, giving $\sigma_1(H)$ such ideals. Each has twelve generators. The entire omitted contribution is $O(\sigma_1(H)\sqrt H/\sqrt L)$, which is smaller than the bound in (3). This proves the assertion.

## Independent finite calculation

The [verification script](../scripts/verify_fermat_original_shell_and_first_sphere.py) ran on the public repository in [Actions run 49306089271](https://github.com/Rogerhu12/math-research-public/actions/runs/49306089271) at commit d8ab04becdfa4a7d83e8e6df8cdcc319a6e343e0. The parameters are precisely $p=11,17,23$ and $q=19,37$. In the order $q=19,37$, the two independent readings of $a_{p^2}(G)/p$ agree at $(5,6)$, $(13,5)$ and $(22,2)$ respectively.

The first implementation enumerates the complete lattice $Na+Nb=qp^2$ and solves the split two-row matrix kernel at $q$. It takes the old weight by divisibility of a coordinate norm by nine, then evaluates every monomial of the original homogeneous polynomial modulo $p^3$ before the division by $p^2$. The check counts all $12(q+1)(p^2+p+1)$ raw quaternions, including $12(q+1)$ imprimitive points and $24(p^2+p+1)$ horizontal ones, and verifies primitive and imprimitive signed masses separately.

The second implementation enumerates only norms $p$ and $q$ by discriminant equations, quotients by actual left units, uses the proven norm-shape color table at $q$, and tests the local Gram entry by reduction of the transported quaternion modulo $3\mathcal O$. It computes the Teichmüller lift, the excluded reverse label, the inverse-endpoint interpolating derivative and the full formula (4) of the [first-sphere identity](../notes/2026-12-14-the-original-fermat-wild-digit-on-the-first-inert-sphere-and-a-transverse-derivative-of-its-three-color-polynomials.md). It checks the trace-zero transported moment before summing. At $p=23,q=37$ the fixed term $-2a_1(F)$ vanishes and the transverse contribution is $2$. There is no exceptional denominator in either finite evaluation: $144q$ and the positive coordinate norms of every active fixed norm-$q$ class are units at all three primes; all moving inverses are checked in the residue rings.

The script SHA-256 is b3dcef36bd88078834c302a0b8c912ef157c5caab0b880d23e03bf9e7c77db1f. The six-line stdout SHA-256 is bbd7e5f5f4d747e92d6125da1f30d23c0cb5214bbe2b92047024bcd3413cc3b8. This verifies the finite shell comparisons; the argument for infinitely many distinct primes requires a further bound or nonvanishing theorem.
