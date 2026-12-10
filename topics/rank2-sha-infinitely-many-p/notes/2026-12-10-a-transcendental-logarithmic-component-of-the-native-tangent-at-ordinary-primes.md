# A transcendental logarithmic component of the native tangent at ordinary primes

Let $K=\mathbf Q(\sqrt{-3})$ and let $C=\sigma^{90}R$ be the fixed section on $E_1:y^2=x^3+1$ for the target $E_{225}:y^2=x^3+225$. For every sufficiently large $X$ there are $\gg X/(\log X)^2$ ordinary primes $p\in[X,2X]$ for which the following holds at either ordinary marking. Retain the whole native tame-trivial logarithmic tangent from [the formula on one opposite isogeny](2026-12-10-the-complete-native-logarithmic-tangent-at-an-ordinary-prime-from-one-opposite-isogeny.md). Its finite logarithmic component, before adding the Hurwitz series, is a linear form in logarithms of algebraic numbers. It is linearly independent over $\overline{\mathbf Q}$ of $1$ and $\log_p(1+p)$. In particular each approximation obtained by including any finite number of the actual Hurwitz terms and dividing by $\log_p(1+p)$ is transcendental.

Write $p=\pi\bar\pi$, with $[\pi]$ inducing Frobenius at the study place, put $d=90$ and use $D$ for invariant differentiation. For $P\in E_1[\bar\pi]\setminus\{O\}$ define
$$
 w_P=\sigma_{\bar\pi}(P)^d,\qquad s(P)=w_PR(P),\qquad
 B(P)=\frac{D^2\psi_{\bar\pi}(P)}{2D\psi_{\bar\pi}(P)},\qquad
 t(P)=\frac{B(P)^{p-1}}{\bar\pi}.
$$
These are the original algebraic rigidifications. All $t(P)$ are in $1+p\mathcal O$ at the study place. The logarithmic component in the assertion is
$$
                       L_p=\sum_{P\ne O}s(P)\log_p t(P),               \tag{1}
$$
where the sum runs over the indicated whole kernel. A harmless nonzero algebraic factor $(p-1)^{-1}$ occurs in the tangent. The six module rotations preserve $s(P)$: sigma in the linearized torsion frame has rotation multiplier $\varepsilon$, whose $90$th power is one, and $R$ is the original rotation-invariant polynomial in $x^3$. They also preserve $t(P)$ because $B(\varepsilon P)=\varepsilon^{-1}B(P)$. Put $m=(p-1)/6$ and $A=(\mathcal O_K/\bar\pi)^\times/\mu_6$, cyclic of order $m$. The two functions in (1) can therefore be indexed by $A$ after choosing a generator $P_*$ of the ray.

## The faithful rational component of the division-logarithm values

For a prime $\ell\mid m$ denote by $H_\ell$ the subgroup of order $\ell$ of $A$, and by $e_\ell$ its averaging idempotent in $\mathbf Q[A]$. The idempotent
$$
                   e=\prod_{\ell\mid m}(1-e_\ell)
$$
cuts out the summand $\mathbf Q(\zeta_m)$. Consider the $\mathbf Q$-linear map
$$
 T:\mathbf Q[A]\longrightarrow
       (\overline{\mathbf Q}^{\,\times}/\mu_\infty)\otimes_{\mathbf Z}\mathbf Q,
 \qquad [a]\longmapsto [t(aP_*)].
$$
Its kernel is $A$-stable. Indeed at $\bar\pi$ the formal group of $E_1$ has height one and $[\bar\pi]$ is the connected isogeny. Its kernel of order $p$ has full tame inertia character: the quotient of the formal $\bar\pi$-series by its parameter has an Eisenstein Weierstrass factor of degree $p-1$, and all nonzero kernel points are its unit multiples. Thus all of $(\mathcal O_K/\bar\pi)^\times$ occur over $K$. Galois permutes the displayed algebraic numbers by their labels. The fixed choices of old theta sections are unnecessary for this assertion about $T$.

For any fixed $\epsilon>0$, suppose every prime divisor of $m$ is at least $p^\epsilon$. We show that $T$ is injective on $e\mathbf Q[A]$ once $p$ is sufficiently large in terms of $\epsilon$. Make one complex embedding and write $\Lambda=\Omega\mathcal O_K$, $P_*=\Omega/\bar\pi\bmod\Lambda$, and $A_\Lambda=\operatorname{area}(\Lambda)/\pi_{\mathbf R}$. With $\zeta$ the lattice zeta function set
$$
                           Z(v)=\zeta(v)-\bar v/A_\Lambda .
$$
The division-logarithm formula gives $B(P)=-pZ(v)$ at every nonzero kernel point represented by $v$. In fact $D\log\psi_{\bar\pi}=\bar\pi\zeta(\bar\pi z)-p\zeta(z)$, by the normalized sigma quotient on the hexagonal lattice. Here the quasi-period of a lattice element $\lambda$ is $\bar\lambda/A_\Lambda$. Taking the constant term at $v$ gives $\bar\pi\,\overline{\bar\pi v}/A_\Lambda-p\zeta(v)$ as claimed. In particular $\log|Z(P_*)|=\tfrac12\log p+O(1)$.

If $H$ is any subgroup of $(\mathcal O_K/\bar\pi)^\times$ of size at least $p^\epsilon$, then, uniformly over its cosets,
$$
       \frac1{|H|}\sum_{a\in bH} \big|\log|Z(aP_*)|\big|=O_\epsilon(1).
                                                                    \tag{2}
$$
Here is the needed estimate at the singularities. The poles or zeros of $Z$ consist of $O$, the three nonzero half-periods and the two nonzero $\sqrt{-3}$-division points. The Green-gradient formula, five-critical-point bound and equianharmonic example giving these zeros are in [Lin and Wang, Theorem 1.3, Lemma 2.3 and Example 2.6](https://arxiv.org/pdf/math/0608358). At an isolated zero the real analytic Łojasiewicz inequality bounds $|\log|Z||$ by $O(1+|\log\operatorname{dist}|)$; the simple pole satisfies the same estimate. All six singularities are killed by six. The nonzero ray points have distance $\gg p^{-1/2}$ from them, by multiplication by six and the shortest length in $\bar\pi^{-1}\Lambda$.

The characters of the real two-dimensional torus restrict to additive characters of the ray. Their annihilator lattice is the metric dual of $\bar\pi^{-1}\Lambda$, whose shortest nonzero frequency is $\gg\sqrt p$. Every nonzero frequency below this length therefore has average $O_\epsilon(p^{-c_\epsilon})$ on $bH$ by the exponential-sum theorem of [Bourgain and Konyagin](https://doi.org/10.1016/S1631-073X(03)00281-4). To count a ball of radius $r$ about a singularity, majorize it by the periodization of a translated smooth bump of radius $2r$. Its constant coefficient is $O(r^2)$, the sum of absolute values of its Fourier coefficients is $O(1)$, and the tail at frequencies $\gg\sqrt p$ is $O_j((r\sqrt p)^{-j})$ for every fixed $j$ when $r\sqrt p\ge1$. Thus, for $p^{-1/8}\le r\ll1$, its probability is $O_\epsilon(r^2+p^{-c'_\epsilon})$. At smaller dyadic radii use the bound at $p^{-1/8}$. There are only $O(\log p)$ radii down to the minimum separation. Summing these ball probabilities proves (2).

Apply $e$ to the function $\log|Z|$ at $P_*$. Every nonidentity term in the expansion averages over a product of nontrivial $H_\ell$; its preimage in the full unit group has size at least $p^\epsilon$. There are at most $2^{1/\epsilon}$ terms, and (2) gives
$$
                  (e\log|Z|)(P_*)=\tfrac12\log p+O_\epsilon(1).
                                                                    \tag{3}
$$
The idempotent kills constants. Since $\log|t(P)|$ differs from $(p-1)\log|Z(P)|$ by a constant, the archimedean absolute-value logarithm is nonzero on $T(e[1])$. Simplicity of the rational cyclotomic summand proves injectivity there. The same argument applies after interchanging the two split primes.

## The original theta weights and the additive coordinate

The weight vector $s=\sum_{a\in A}s(aP_*)[a]$ satisfies $es\ne0$ over $\overline{\mathbf Q}$ for all sufficiently large good split $p$. To see this with the correct target, take $g=6$ in [the shifted prime average, (1)](2026-12-10-a-shifted-prime-average-for-the-actual-negative-tame-derivative-and-both-positive-orbits.md). There is a tame anticyclotomic $\theta$ of exact order $m$ with $L(1,\psi_{225}\theta)\ne0$. At its actual primitive tame specialization the physical square interpolation gives $Z_{U,i}(0)\ne0$, by [the split comparison, (6) and the paragraph following it](2026-12-10-the-split-prime-support-of-the-original-hankel-ideals-from-tame-central-values.md). The common fixed dilation of the scalar-five section multiplies this Mellin value by a nonzero unit character value and a nonzero normalization constant. Equivalently use the section in the original degree-$90$ frame. The [opposite-ray Fourier identity](2026-12-10-the-exact-opposite-ray-fourier-transform-of-every-ordinary-cylinder-of-the-original-section.md) identifies its mass on $u+p\mathbf Z_p$ with $\kappa s(P_u)$, where $\kappa=\eta_{\pi,C}/\bar\pi\ne0$ and $u\mapsto P_u$ is the physical additive identification of the ray. Hence a faithful character of $A$ has nonzero coefficient in $s$. Inverting the common character label preserves faithfulness. This uses a nontrivial character to detect a component of the vector of weights; the pairing (1) itself uses the full native, unweighted sum.

Adjoin a trivial rational module $\mathbf Q[1+p]$ to the domain of $T$, sending its generator to the multiplicative class of $1+p$. The enlarged kernel is $A$-stable. Its projection onto the faithful cyclotomic summand is zero by (3). In particular the image of $s$ after extension of scalars to $\overline{\mathbf Q}$ is outside the span of $[1+p]$. Choose a multiplicatively independent subset $g_1,\ldots,g_r$ of our finitely many generators giving a rational basis modulo roots of unity. They are all principal units at the chosen study place. Their logarithms together with $1$ are linearly independent over $\overline{\mathbf Q}$ by the [$p$-adic analytic subgroup theorem, Fuchs and Pham, Theorem 1.1](https://hrcak.srce.hr/en/file/250856). Indeed $(1,g_1,\ldots,g_r)$ is in the logarithm domain of $\mathbf G_a\times\mathbf G_m^r$, and its cyclic subgroup is Zariski dense there. Its multiplicative projection is dense by independence and its additive projection is dense in characteristic zero. A connected algebraic subgroup with these projections is the full product, since a torus and an additive group have no common nontrivial algebraic quotient. Thus a proper algebraic logarithmic hyperplane would contradict the cited theorem. Applied to the actual vector $s$, including the factor six for its rotations, this proves the linear independence of $1,\log_p(1+p),L_p$.

## Size of the family and the remaining term

Take primes $p\in[X,2X]$ with $p\equiv7\bmod36$; then $(m,6)=1$. Sieve $m=(p-1)/6$ by primes $5\le\ell<X^{1/12}$. For squarefree $d$ supported on these primes the two congruences $p\equiv7\bmod36$, $p\equiv1\bmod d$ give one reduced class modulo $36d$. The relative density is $1/\varphi(d)$. The Bombieri–Vinogradov theorem gives the required summed error $O_A(X/(\log X)^A)$ for $d\le X^{1/3}$, for each fixed $A$. The dimension-one lower linear sieve at $s=4$, with positive lower function, then gives $\gg X/(\log X)^2$ remaining primes, since $\prod_{5\le\ell<X^{1/12}}(1-1/(\ell-1))\asymp1/\log X$. For example see Friedlander and Iwaniec, *Opera de Cribro*, (12.12)–(12.13), for the linear sieve inequalities. Every prime divisor of $m$ now exceeds $p^{1/13}$ for large $X$. These primes split in $K$ and satisfy (3).

If $H_k$ denotes the rational Hurwitz function in (1) of the single-isogeny formula, put
$$
 T_{p,N}=\sum_{1\le k\le N}\frac{p^k}{k d^k}
               \sum_{P\ne O} \frac{w_P H_k(P)}{B(P)^k}.
$$
Every $T_{p,N}$ is algebraic, and the exact tangent equals
$$
       M=\frac{\kappa}{\log_p(1+p)}
                     \left(\frac{L_p}{p-1}-\lim_{N\to\infty}T_{p,N}\right).
$$
Linear independence proves that each expression with $T_{p,N}$ in place of its limit is transcendental. If $M=0$ then the convergent Hurwitz sum is transcendental and equals exactly $L_p/(p-1)$. Controlling the difference at the limit is still required to deduce the nonvanishing of $M$ for infinitely many primes.
