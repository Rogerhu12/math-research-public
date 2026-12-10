# R1603 — The entire original tangent from one opposite isogeny

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-the-complete-native-logarithmic-tangent-at-an-ordinary-prime-from-one-opposite-isogeny.md)。以下保留全部证明正文。

# The complete native logarithmic tangent at an ordinary prime from one opposite isogeny

Let $C=\sigma^d R$ be the original marked numerator on $E_1:y^2=x^3+1$, with $d=90$, $C(0)=0$, $D=d/\omega$ and $\omega=dz$ in the Néron additive parameter. Take a sufficiently large good ordinary study prime $p=\pi\bar\pi$ with $\pi$ inducing arithmetic Frobenius on the special fibre. Put $\phi=[\bar\pi]$ and $\kappa=\eta_{\pi,C}/\bar\pi$. Use the native tame-trivial tangent
$$
                M=\int_{\mathbf Z_p^\times}
                       \frac{\log\langle x\rangle}{\log(1+p)}
                                      \,d\nu_{\pi,C}(x).
$$
At the retained ordinary markings the original reference has unit mass, so the derivative of the bounded ratio differs from $M$ by a unit and the fixed sign of the generator convention.

For $P\in G=E_1[\bar\pi]\setminus\{O\}$ let
$$
    w_P=\sigma_{\bar\pi}(P)^d,\qquad
    B(P)=\frac{D^2\psi_\phi(P)}{2D\psi_\phi(P)},\qquad
    b(P)=\frac{\bar\pi B(P)^{1-p}-1}{p}.
$$
The theta value uses the actual opposite rigidification transported to the study completion. All these points are étale at the study place. Both $w_P$ and $B(P)$ are units there, and $b(P)$ is integral. Define fixed rational functions $H_k$ on the punctured elliptic curve by the derivatives
$$
 H_k(P)=\left.\frac{d^k}{dz^k}\right|_{z=0}
 \left(R(P+z)
         \exp\!\left(-d\int_0^z(z-v)x(P+v)\,dv\right)\right).
                                                                    \tag{1}
$$
In particular $H_0=R$, $H_1=DR$, and $H_2=D^2R-dxR$. The integrals in (1) specify formal Taylor coefficients. Each $H_k$ is independent of the prime. In terms of just this first opposite ray the full equality in the local field is
$$
 \boxed{\displaystyle
 M=\frac{\kappa}{\log(1+p)}\sum_{P\in G} w_P
   \left\{ -\frac{R(P)}{p-1}\log(1+p\,b(P))
           -\sum_{k\ge1}\frac{p^k H_k(P)}{k(dB(P))^k}\right\}.}      \tag{2}
$$
Only logarithms on $1+p\mathcal O$ occur. The finite sum is the unweighted Galois trace on the actual étale kernel, including all six rotations. For precision modulo $p^n$ in $M$ one may discard from either series all terms with $k-v_p(k)\ge n+1$. Thus the geometric point set is the same for every digit.

## The translated germ of each original cylinder

Use the Igusa period $\Omega$ characterized by the equality of formal exponential transforms $\int e^{xz}\,d\mu_{\pi,C}(x)=C(\Omega z)$. It is a unit in the completed unramified Igusa coefficient ring. For $u\ne0\bmod p$ let $P_u=Q'_{1,u}$ be its actual opposite point under the [Weyl transform](../notes/2026-12-10-the-exact-opposite-ray-fourier-transform-of-every-ordinary-cylinder-of-the-original-section.md). Write $C^{P}(z)$ for the translated germ at $P$ in the opposite sigma frame with additive Néron variable $z$. The whole cylinder germ satisfies
$$
         \int_{u+p\mathbf Z_p}e^{xz}\,d\mu_{\pi,C}(x)
                       =\kappa C^{P_u}(Wz),\qquad
                             W=\Omega\frac{\pi}{\bar\pi}
                                      =\frac{p\Omega}{\bar\pi^2}.    \tag{3}
$$
Here is the extension of the value identity to all derivatives. In (7) of the Weyl transform proof translate the complex variable by the same lattice period $\lambda$ that induces the Fourier character $u$. In each summand the quasi-period contributes exactly the constant character of (8) and a common exponential $\exp(d\bar\lambda z/A)$ times the common real Gaussian, with $A=\operatorname{area}(\Lambda)/\pi_{\mathbf R}$. On the right the lift of $P_u$ is $v'=(\pi/\bar\pi)\lambda$. It has the same norm as $\lambda$, and $\overline{v'}(\pi/\bar\pi)=\bar\lambda$. Removing the common exponential and Gaussian gives precisely the translated germ (6) at $v'$, with the already determined torsion phase (5). Fourier inversion on the connected ray gives the entire derivative identity in the additive parameter. Passing from that parameter to the exponential transform restores the factor $\Omega$ in (3).

For these opposite division points one has exactly
$$
       \zeta_{\bar\pi}(P)=-B(P)/p,\qquad
       C^P(z)=w_P e^{d\zeta_{\bar\pi}(P)z} R(P+z)
                      \exp\!\left(-d\int_0^z(z-v)x(P+v)\,dv\right).
                                                                    \tag{4}
$$
The first identity is the Laurent constant at a simple zero of $\psi_\phi$ in its division logarithm. The second follows by taking two logarithmic derivatives of sigma and using $\zeta'=-x$. It includes a zero of $R$ by multiplication. In particular the single-ray algebraic factors suffice for all Taylor coefficients. Also $w_P^p=(\bar\pi/D\psi_\phi(P))^d$ follows by differentiating the opposite sigma division identity at a simple kernel zero before transport. The rigidified value itself is in the unramified-at-study ray algebra by the descent in the Weyl transform proof.

## Choosing the center and removing its period

Put $a_{P_u}=Wd\zeta_{\bar\pi}(P_u)=-d\Omega B(P_u)/\bar\pi^2$. This unit satisfies
$$
                             a_{P_u}=u\bmod p.                        \tag{5}
$$
In fact the constant in the true cylinder germ is $\kappa s(P_u)$ with $s(P)=w_P R(P)$. Its first moment is congruent to $u\kappa s(P_u)$ modulo $p$ by the support of that cylinder. By (3)–(4) the first moment also equals $\kappa(a_{P_u}s(P_u)+W w_{P_u}DR(P_u))$. The second term vanishes modulo $p$. At least one $s(P_u)$ is a unit for $p-1>d$, by the degree of the original zero divisor and good étale reduction. For all $u$ the reduction of $B(P_u)$ is $u B(P_1)$ by the additive translation character of the division logarithm, proved in [the first-digit formula](../notes/2026-12-10-the-first-ordinary-logarithmic-digit-as-an-unweighted-trace-on-the-single-opposite-p-isogeny.md). This proves (5) for the entire grid.

On $u+p\mathbf Z_p$ the ratio $x/a_{P_u}$ belongs to $1+p\mathcal O$. The logarithm there is its uniformly convergent elementary series. By (3),
$$
 \int_{u+p\mathbf Z_p}(x/a_{P_u}-1)^k\,d\mu_{\pi,C}(x)
       =\kappa\left[(W a_{P_u}^{-1}\partial_z-1)^k C^{P_u}(z)\right]_{z=0}
       =\kappa w_{P_u}\left(\frac{-p}{dB(P_u)}\right)^k H_k(P_u).
                                                                    \tag{6}
$$
Indeed the scalar $W a_{P_u}^{-1}$ equals $-p/(dB(P_u))$, and applying the operator after removing the single exponential in (4) cancels its constant $-1$ exactly. The integral Hurwitz derivatives in (1) may also be checked directly. The first derivative of the logarithm of that exponential correction is zero, and each derivative of order $j\ge2$ is $-d D^{j-2}x(P)$. The product and exponential rules for derivatives have integer coefficients. All derivatives of $R$ and $x$ are regular away from the origin with integral coefficients at good primes. Hence every $H_k(P)$ is integral uniformly in $k$.

Use the unit logarithm, zero on Teichmüller factors in the unramified completion. On the given cylinder $\log\langle x\rangle=\log(a_{P_u})+\log(x/a_{P_u})$. For the first term in the whole sum, $a_P/B(P)$ is constant. The physical target mass gives the exact equality $\sum_{P\in G}w_PR(P)=0$, so the logarithm of that common scalar drops out. The same zero mass allows subtraction of $\log(\bar\pi)/(p-1)$ from every $\log B(P)$. Thus the center contribution is
$$
 \frac1{p-1}\sum_{P\in G} w_PR(P)\log(B(P)^{p-1}/\bar\pi)
                 =-\frac1{p-1}\sum_{P\in G}w_PR(P)\log(1+p b(P)).
$$
Here $B(P)^{p-1}/\bar\pi=1\bmod p$ on every point by Frobenius on the opposite étale line. Combining this identity with the alternating logarithm series and (6) gives (2). The individual terms have valuation at least $k-v_p(k)$ before division by $\log(1+p)$, proving the uniform cutoff.

For example for $p>3$ the next digit is given without any $p^2$-division point by
$$
 \begin{split}
 M/\kappa\equiv\sum_{P\in G}w_P\bigg(&R b-\frac{H_1}{dB}\\
 &+p\left\{R\left(\frac{3b}{2}-\frac{b^2}{2}\right)
              -\frac{H_1}{2dB}-\frac{H_2}{2d^2B^2}\right\}\bigg)
                       \pmod {p^2},
 \end{split}
$$
with every function evaluated at $P$. In particular reducing to the first digit recovers the trace with $b$, $DR$ and the original rigidification. Equation (2) expresses the full native zero condition as a concrete equality between a linear form in logarithms of algebraic units and a convergent series of traces of rational functions on the same first division scheme. Nonvanishing of either contribution separately does not decide equality.

## 补证：A transcendental logarithmic component of the original tangent

完整补证原稿见 [来源笔记](../notes/2026-12-10-a-transcendental-logarithmic-component-of-the-native-tangent-at-ordinary-primes.md)。以下保留全部证明正文。

# A transcendental logarithmic component of the native tangent at ordinary primes

Let $K=\mathbf Q(\sqrt{-3})$ and let $C=\sigma^{90}R$ be the fixed section on $E_1:y^2=x^3+1$ for the target $E_{225}:y^2=x^3+225$. For every sufficiently large $X$ there are $\gg X/(\log X)^2$ ordinary primes $p\in[X,2X]$ for which the following holds at either ordinary marking. Retain the whole native tame-trivial logarithmic tangent from [the formula on one opposite isogeny](../notes/2026-12-10-the-complete-native-logarithmic-tangent-at-an-ordinary-prime-from-one-opposite-isogeny.md). Its finite logarithmic component, before adding the Hurwitz series, is a linear form in logarithms of algebraic numbers. It is linearly independent over $\overline{\mathbf Q}$ of $1$ and $\log_p(1+p)$. In particular each approximation obtained by including any finite number of the actual Hurwitz terms and dividing by $\log_p(1+p)$ is transcendental.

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

The weight vector $s=\sum_{a\in A}s(aP_*)[a]$ satisfies $es\ne0$ over $\overline{\mathbf Q}$ for all sufficiently large good split $p$. To see this with the correct target, take $g=6$ in [the shifted prime average, (1)](../notes/2026-12-10-a-shifted-prime-average-for-the-actual-negative-tame-derivative-and-both-positive-orbits.md). There is a tame anticyclotomic $\theta$ of exact order $m$ with $L(1,\psi_{225}\theta)\ne0$. At its actual primitive tame specialization the physical square interpolation gives $Z_{U,i}(0)\ne0$, by [the split comparison, (6) and the paragraph following it](../notes/2026-12-10-the-split-prime-support-of-the-original-hankel-ideals-from-tame-central-values.md). The common fixed dilation of the scalar-five section multiplies this Mellin value by a nonzero unit character value and a nonzero normalization constant. Equivalently use the section in the original degree-$90$ frame. The [opposite-ray Fourier identity](../notes/2026-12-10-the-exact-opposite-ray-fourier-transform-of-every-ordinary-cylinder-of-the-original-section.md) identifies its mass on $u+p\mathbf Z_p$ with $\kappa s(P_u)$, where $\kappa=\eta_{\pi,C}/\bar\pi\ne0$ and $u\mapsto P_u$ is the physical additive identification of the ray. Hence a faithful character of $A$ has nonzero coefficient in $s$. Inverting the common character label preserves faithfulness. This uses a nontrivial character to detect a component of the vector of weights; the pairing (1) itself uses the full native, unweighted sum.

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
