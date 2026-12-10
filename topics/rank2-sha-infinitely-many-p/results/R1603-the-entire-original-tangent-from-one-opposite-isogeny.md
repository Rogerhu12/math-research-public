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


## 补证：The original doubling changes of center

完整补证原稿见 [来源笔记](../notes/2026-12-10-independent-changes-of-center-in-the-native-ordinary-hurwitz-series-under-doubling.md)。以下保留全部证明正文。

# Independent changes of center in the native ordinary Hurwitz series under doubling

Retain the primes, fixed degree-$90$ section and torsion marks of [the logarithmic component of the native tangent](../notes/2026-12-10-a-transcendental-logarithmic-component-of-the-native-tangent-at-ordinary-primes.md). Let $m=(p-1)/6$, $A=\mathbf F_p^\times/\mu_6$ and let $q$ be the order of $2$ in $A$. At the primes of that result, the actual native Hurwitz series can be centered on the same residue disks using the successive applications of the single fixed isogeny $[2]$. Write $U_j$ for the resulting full Hurwitz contribution at the $j$th center, with the sign and normalization below. The differences $U_j-U_0$, $1\le j\le\varphi(q)$, are linearly independent over $\overline{\mathbf Q}$ modulo the span of $1,\log_p(1+p)$. For $p$ in the exhibited family, $q\ge p^{1/13}$ and $\varphi(q)=(1-o(1))q$. Thus the conclusion also holds for any fixed number of consecutive doublings, at all sufficiently large primes of the family.

## The translations of the actual algebraic factors

Use the notation $B(P),w_P,s(P),t(P),H_k(P),\kappa$ of the preceding source and its [complete single-ray formula](../notes/2026-12-10-the-complete-native-logarithmic-tangent-at-an-ordinary-prime-from-one-opposite-isogeny.md). The physical weight has *every* faithful Mellin component over $\overline{\mathbf Q}$. Indeed the shifted-prime theorem there applies separately on each Galois orbit of the faithful characters over the fixed old coefficient field $F$ containing $K$. In each orbit at least one coefficient is nonzero. All $s(P)$ belong to $F(E[\bar\pi])$: the actual rigidification $\sigma_{\bar\pi}(P)$ belongs to $K(P)$ by the Bézout formulas in the [opposite-ray Weyl identity](../notes/2026-12-10-the-exact-opposite-ray-fourier-transform-of-every-ordinary-cylinder-of-the-original-section.md). For sufficiently large $p$ the field $F(\mu_m)$ is unramified over $K$ at $\bar\pi$, whereas $K(E[\bar\pi])/K$ is Galois of degree $p-1$ and totally ramified at $\bar\pi$. After unramified base change to $F$ it is still totally ramified of the same degree there. Hence $F(E[\bar\pi])$ and $F(\mu_m)$ are disjoint over $F$. Every automorphism on the roots of unity over $F$ extends fixing the actual theta values pointwise. This proves the assertion for every character in each orbit, with either reciprocity orientation.

Let $a_P=-d\Omega_\pi B(P)/\bar\pi^2$ be the original center for $P=P_u$ in the disk $u+p\mathbf Z_p$. For any positive integer $b$ prime to $p$, its replacement
$$
                  a_P^{(b)}=b^{-1}a_{[b]P}
$$
has the same reduction $u$. Multiplication by $b$ on the étale kernel is the ordinary scalar action. Write $z_P^{(b)}=bB(P)/B([b]P)-1\in p\mathcal O$ and $\lambda_P^{(b)}=-bp/(d B([b]P))$. The exact $k$th centered moment in that disk is
$$
 \int_{u+p\mathbf Z_p}\left(\frac{x}{a_P^{(b)}}-1\right)^k d\nu(x)
   =\kappa w_P\sum_{i=0}^k\binom{k}{i}
              (z_P^{(b)})^{k-i}(\lambda_P^{(b)})^iH_i(P).
                                                                    \tag{1}
$$
This follows by conjugating $(\lambda_P^{(b)}D-1)^k$ by the exponential of slope $-dB(P)/p$ in the actual translated germ. The constant after conjugation is exactly $z_P^{(b)}$. All quantities on the right are algebraic and each moment divided by $\kappa$ has valuation at least $k$. This proves convergence of the centered logarithmic series for every $b$.

Define $U^{(b)}$ as the sum over $k\ge1$ and all disks of the right side of (1), multiplied by $(-1)^k/(k\kappa)$. Thus $U^{(1)}$ is the genuine infinite Hurwitz sum with the positive sign of its definition in the preceding source, which occurs subtracted from the pure logarithm. The contribution of the new center is the same formula using $t([b]P)$ in place of $t(P)$: the scalar $1/b$ has logarithm independent of $P$ and $\sum_P s(P)=0$. The original integral consequently gives the exact identities
$$
 \frac{\log_p(1+p)}{\kappa} M
   = \frac1{p-1}\sum_P s(P)\log_p t([b]P)-U^{(b)},\qquad
 U^{(b)}-U^{(1)}
   = \frac1{p-1}\sum_P s(P)\log_p\frac{t([b]P)}{t(P)}.              \tag{2}
$$
In particular one has not replaced the measure by translated sections or changed its tame projection. No new fiber outside the first opposite isogeny occurs.

## Independence for consecutive iterations of one isogeny

Put $U_j=U^{(2^j)}$. Use the rational multiplicative map $T$ and the faithful idempotent $e$ of the preceding source, and write $s$ for its vector of weights on $A$. On $e\overline{\mathbf Q}[A]$ the coordinates of $s$ at all the faithful characters are nonzero, as proved above. Let $b_0$ be the residue class of $2$ in $A$. As $\chi$ ranges over these characters, $\chi(b_0)$ ranges over all primitive $q$th roots of unity, since the reduction map $(\mathbf Z/m)^\times\to(\mathbf Z/q)^\times$ is onto. A linear combination of the vectors $e([b_0]^j-1)s$, $1\le j\le\varphi(q)$, can vanish only if the polynomial $\sum_{j=1}^{\varphi(q)}c_j(X^j-1)$ vanishes on all those roots. It is then a scalar multiple of $\Phi_q(X)$, by its degree. Its value at $1$ is zero while $\Phi_q(1)\ne0$ for $q>1$. Therefore every $c_j$ is zero.

The faithful summand maps injectively under $T$, also after adjoining the invariant multiplicative generator $1+p$ and extending scalars to $\overline{\mathbf Q}$. The additive and multiplicative analytic subgroup argument in the preceding source preserves this independence after taking $p$-adic logarithms modulo the span of $1,\log_p(1+p)$. Equation (2) proves the assertion for the full convergent corrections, including the six equal rotations in each orbit. For $p>7$ the residue of $2$ does not lie in $\mu_6$ because $p$ does not divide $2^6-1$. The roughness condition on $m$ gives $q\ge p^{1/13}$ and $\varphi(q)/q\ge(1-p^{-1/13})^{13}$. The result concerns differences of full corrections to one and the same tangent. Their high rank is compatible with cancellation in the single center-invariant quantity $M$.


## 补证：Faithful energy at every large split prime

完整补证原稿见 [来源笔记](../notes/2026-12-10-the-faithful-energy-of-the-actual-division-logarithms-at-every-large-ordinary-prime.md)。以下保留全部证明正文。

# The faithful energy of the actual division logarithms at every large ordinary prime

Let $p=\pi\bar\pi$ be an ordinary prime of $K=\mathbf Q(\sqrt{-3})$. At **every sufficiently large such prime**, and for either marking, the three numbers
$$
             1,\qquad\log_p(1+p),\qquad
             \sum_{P\in E_1[\bar\pi]\setminus\{O\}}s(P)
                              \log_p(B(P)^{p-1}/\bar\pi)
                                                                    \tag{1}
$$
are linearly independent over $\overline{\mathbf Q}$. The algebraic weights $s(P)$ come from the original degree-$90$ section for $E_{225}$ and $B(P)=D^2\psi_{\bar\pi}(P)/(2D\psi_{\bar\pi}(P))$. Thus the finite logarithmic component of the native tame-trivial tangent and every one of its normalized finite Hurwitz approximations are transcendental at each of these study primes. The [previous primitive-component proof](../notes/2026-12-10-a-transcendental-logarithmic-component-of-the-native-tangent-at-ordinary-primes.md) had required the prime divisors of $(p-1)/6$ to be large. Here the full additive Fourier transform on the actual opposite isogeny replaces that hypothesis.

## The norm of the faithful projection

Fix $\Lambda=\Omega\mathcal O_K$ for $E_1:y^2=x^3+1$, and write $T_{\mathbf C}=\mathbf C/\Lambda$. Let $A=(\mathcal O_K/\bar\pi)^\times/\mu_6$, $m=|A|=(p-1)/6$, $\rho_m=\varphi(m)/m$. Denote by $e_m$ the orthogonal rational idempotent for all faithful characters of $A$. On a rotation-invariant function on the ray $G=\bar\pi^{-1}\Lambda/\Lambda$, it acts by dilation of the variable. Normalize the squared norm on the full additive ray by $p^{-1}$ and use Haar probability on $T_{\mathbf C}$. Define
$$
   f(z)=\log|\zeta(z)-\bar z/A_\Lambda|,\qquad
   A_\Lambda=\operatorname{area}(\Lambda)/\pi_{\mathbf R}.
$$
Use $f_p$ for the restriction to $G$, assigning value zero at the origin. Then
$$
       \lim_{p\to\infty,\ p\ {\rm split}}
       \frac{\|e_m f_p\|_{2,G}^2}{\rho_m}
       =
       \int_{T_{\mathbf C}} \left|f-\int_{T_{\mathbf C}} f\right|^2>0 .
                                                                    \tag{2}
$$
Both numerator and denominator in (2) refer to the same finite cyclic multiplicative dilation action. The norm probes all points of the one ray, including all six rotations. The variance is positive since $f$ has a logarithmic pole at the origin.

To prove (2), let $L=\log\log p$ and $\eta=L^{-2}$. The singular set consists of the origin, the three nonzero two-division points, and the two nonzero $\sqrt{-3}$-division points. This is [Lin and Wang, Theorem 1.3, Lemma 2.3 and Example 2.6](https://arxiv.org/pdf/math/0608358). As in the preceding source, the logarithm has size $O(1+|\log r|)$ at distance $r$ from this set. By the isolated-zero real analytic Łojasiewicz inequality, away from its $\eta$-neighborhood the derivatives of orders at most four are bounded by $O(\eta^{-C_0})$ for some fixed $C_0$. Indeed the gradient and its derivatives before taking the logarithm are bounded near its zeros and it is bounded below by a fixed power of the distance. At the origin the Laurent expansion gives the bound directly.

Multiply $f$ by a smooth $\mu_6$-invariant cutoff which is zero within distance $\eta$ and one beyond $2\eta$; use the value zero at each singularity. The fourth derivatives of the resulting function $f_\eta$ are $O(\eta^{-C_1})$ for a fixed $C_1$. Its continuous $L^2$ error is $O(\eta(1+|\log\eta|))$. For the discrete error, the rotated homothetic lattice $\bar\pi^{-1}\Lambda$ has spacing $\asymp p^{-1/2}$, so a disk of radius $r$ contains $O(1+pr^2)$ sample points. The nonzero ray avoids all singularities by distance $\gg p^{-1/2}$ since multiplying the singularities by six gives zero and $p>3$. Summing dyadic annuli gives
$$
 \|(f_p-f_\eta|_G)\|_{2,G}^2
       \ll \eta^2(1+|\log\eta|)^2+(\log p)^3/p .
$$
The value assigned at the origin is consistent with the cutoff. In particular the error in norm is $o(\sqrt{\rho_m})$, by the elementary lower bound $\varphi(m)/m\gg1/\log\log(3m)$.

Form the trigonometric polynomial $F$ by retaining the Fourier series of $f_\eta$ on the disk $|n|\le R=L^{C_2}$ in the fixed dual lattice $\Lambda^*$. Integration by parts four times bounds the sup-norm error by $O(\eta^{-C_1} R^{-2})$. Choose the absolute $C_2$ large enough that this is $o(L^{-1/2})$. We obtain
$$
             \|F|_G-f_p\|_{2,G}=o(\sqrt{\rho_m}),\qquad
             \|F-f\|_{2,T_{\mathbf C}}=o(1).                            \tag{3}
$$
The disk cutoff preserves rotation invariance. The restriction of its frequencies to the additive ray is injective for large $p$, because the annihilator of the ray in $\Lambda^*$ is a homothety of norm $p$ with shortest length $\gg\sqrt p$. It follows that these distinct frequencies are orthonormal in the discrete norm.

Group nonzero frequencies into six-element rotation orbits. The normalized sum of their six characters is a unit vector. On the full nonzero dual ray the vectors of this kind form the usual orthonormal basis of a regular representation of $A$, permuted by dilation (up to common inversion). The zero frequency is killed by $e_m$. On the orbit basis the diagonal entries of this idempotent are $\rho_m$, and the entry between two distinct orbits divided by $\rho_m$ is
$$
                      \frac{\mu(o)}{\varphi(o)},                       \tag{4}
$$
where $o$ is the multiplicative order of their ratio in $A$. Indeed the orthogonal projector averages over the $\varphi(m)$ faithful characters after division by $m$. In a generator of $A$ this is the Ramanujan sum formula, also following by Möbius inversion on the divisors of $m$.

For frequencies of size $\le R$ in different rotation orbits one has $o\gg \log p/\log(2R)$. To verify it, identify the hexagonal trace-dual lattice with a fixed scalar multiple of $\mathcal O_K$. The annihilator corresponds to a prime ideal of norm $p$. If the order is $o$, then $a^o-\varepsilon b^o$ lies in that ideal for some $\varepsilon\in\mu_6$, where $a,b$ are the integral representatives of the two frequencies with $|a|,|b|\ll R$. This element is nonzero because the only roots of unity in $K$ are $\mu_6$ and the orbits are distinct. Its norm is at least $p$ and is bounded above by $4(CR)^{2o}$. This proves the order bound without any assumption on primitive roots. Since $\varphi(o)\gg\sqrt o$, the ratios (4) have absolute values $O(\sqrt{\log(2R)/\log p})$ off the diagonal.

Write $v$ for the vector of the nonconstant coefficients of $F$ in the normalized orbit basis. Its squared norm is $\|F-\int F\|_{2,T_{\mathbf C}}^2$ and $\|v\|_1^2\ll R^2\|v\|_2^2$. Therefore
$$
 \frac{\|e_m F|_G\|_{2,G}^2}{\rho_m}
   =\|v\|_2^2 + O\!\left(R^2\sqrt{\frac{\log(2R)}{\log p}}\|v\|_2^2\right).
$$
For the fixed choice of $C_2$ the error is $o(1)$. Orthogonal projection has norm at most one, so both estimates in (3) now give (2).

## Consequences for the native arithmetic component

On $G\setminus\{O\}$ the true division logarithm satisfies $B(P)=-p(\zeta(z)-\bar z/A_\Lambda)$. Consequently (2) proves that $e_m$ is nonzero on the archimedean logarithms of the multiplicative classes $t(P)=B(P)^{p-1}/\bar\pi$. The constant summand disappears, and the arbitrary value at $O$ also disappears, since $O$ is fixed. Nonzero at any one ray point suffices: full opposite-ray Galois action implies that the map $[a]\mapsto[t(aP_*)]$ from $\mathbf Q[A]$ is injective on its simple faithful summand. Adjoining $1+p$ keeps this injectivity. The earlier proof that the faithful component of $s(P)$ is nonzero used the primitive tame positive-sign average at every sufficiently large split prime; it made no roughness assumption. Applying the additive and multiplicative $p$-adic analytic subgroup theorem as there gives (1).

The [doubling identities for the full centered Hurwitz series](../notes/2026-12-10-independent-changes-of-center-in-the-native-ordinary-hurwitz-series-under-doubling.md) likewise apply to every sufficiently large split prime. If $q=\operatorname{ord}_A(2)$, then $q\gg\log p$ by the norm bound just used with $a=2,b=1$. The first $\varphi(q)\gg\log p/\log\log p$ changes of center therefore give linearly independent differences of the genuine infinite Hurwitz series modulo $\overline{\mathbf Q}+\overline{\mathbf Q}\log_p(1+p)$. All these decompositions share one original tangent. The faithful energy and the independence theorem determine its finite logarithmic component; the value of its full difference from the infinite Hurwitz sum remains open.


## 补证：The least field and torus dimension for the actual number

完整补证原稿见 [来源笔记](../notes/2026-12-10-the-least-parameter-field-and-a-linear-torus-dimension-for-one-native-ordinary-period.md)。以下保留全部证明正文。

# The least parameter field and a linear torus dimension for one native ordinary period

Write $K=\mathbf Q(\sqrt{-3})$, $p=\pi\bar\pi$, $G=E_1[\bar\pi]$, $A=(\mathcal O_K/\bar\pi)^\times/\mu_6$ and $m=(p-1)/6$. At every sufficiently large ordinary prime, consider the one number
$$
          L_p=\sum_{P\in G\setminus\{O\}}s(P)\log_p t(P),\qquad
          t(P)=B(P)^{p-1}/\bar\pi .                                   \tag{1}
$$
The factors are the actual logarithmic part of the $E_{225}$ tangent from [the complete native formula](../notes/2026-12-10-the-complete-native-logarithmic-tangent-at-an-ordinary-prime-from-one-opposite-isogeny.md). Use $\log_p p=0$ on multiplicative arguments. Coefficients of linear combinations in this note can be arbitrary elements of $\overline{\mathbf Q}$. They and the arguments can vary with $p$.

* The least field over $K$ of multiplicative arguments in a representation of (1) by logarithms of algebraic numbers is exactly $K(G)^{\mu_6}$. This stays true after allowing additive constants and arbitrary logarithmic coordinates of algebraic points on abelian varieties and their extensions by vector groups. The points on those groups may be defined over arbitrary number fields.
* There is an absolute $c>0$ such that every such representation requires at least $c p$ rationally independent multiplicative classes modulo $\mu_\infty p^{\mathbf Q}$. On a relative density-one set of split primes the bound is $(1-o(1))m$. The given expression uses at most $m-1$ multiplicative directions, by the zero mass of the original theta section.
* More generally, permit logarithmic coordinates of an algebraic point $v$ on any commutative algebraic group, in the domain of the $p$-adic logarithm. Let $J$ be the connected component of the Zariski closure of its cyclic group. The number of independent external multiplicative arguments plus $\operatorname{rank} X^*(J)$ is at least the same bound, where $X^*(J)$ is the group of geometric algebraic characters. Several groups and points are covered by their product. This counts torus directions for the single scalar (1), without adjoining its Galois translates to the desired outputs.

## Many rational character components of both physical factors

For $d\mid m$ denote by $e_d\in\mathbf Q[A]$ the idempotent projecting onto characters of exact order $d$, and put $V_d=e_d\mathbf Q[A]\simeq\mathbf Q(\zeta_d)$. Choose a generator $P_*$ of the additive ray and define rational linear maps
$$
       S([a])=s(aP_*)\in\overline{\mathbf Q},\qquad
       T([a])=[t(aP_*)]\in
       \big(\overline{\mathbf Q}^{\,\times}/(\mu_\infty p^{\mathbf Q})\big)
                                  \otimes_{\mathbf Z}\mathbf Q .
$$
Quotienting by the rational powers of $p$ leaves all rational relations on the $t(aP_*)$ unchanged because these numbers are units at the study place. The opposite ray is totally ramified at $\bar\pi$ with full unit action, also after compositum with the fixed old field, which is unramified there. The actual theta rigidifications belong to the respective division fields. The two kernels are consequently $A$-stable, acting on the codomains through the Galois action on the two ray orbits. See [the opposite-ray descent](../notes/2026-12-10-the-exact-opposite-ray-fourier-transform-of-every-ordinary-cylinder-of-the-original-section.md).

There exists an absolute $\gamma>0$ such that both maps are injective on $V_{m/h}$ for every $h\mid m$, $h\le(\log p)^\gamma$. For $S$, apply the [primitive tame positive-sign average, (1)](../notes/2026-12-10-a-shifted-prime-average-for-the-actual-negative-tame-derivative-and-both-positive-orbits.md) with $g=6h$. This is within its range for every such $h$. The [physical square and nonzero epsilon factor](../notes/2026-12-10-the-split-prime-support-of-the-original-hankel-ideals-from-tame-central-values.md) identify a nonzero $s$-Mellin coefficient of exact order $m/h$, with the same fixed old target. If $S$ vanished on this rational component all such coefficients would vanish; simplicity gives injectivity.

For $T$ we give the required uniformity in the [additive Fourier estimate for the Green gradient](../notes/2026-12-10-the-faithful-energy-of-the-actual-division-logarithms-at-every-large-ordinary-prime.md). Use its rotation-invariant $f=\log|\zeta(z)-\bar z/A_\Lambda|$, which satisfies $\log|t(P)|=(p-1)f(P)+\mathrm{constant}$ off the origin. The order-$d$ projector has diagonal $\rho_d=\varphi(d)/m$ in the nonzero rotation-orbit frequency basis. When $d=m/h$, its off-diagonal entries divided by $\rho_d$ are $\mu(o')/\varphi(o')$, where $o'$ is the order of the frequency ratio in the quotient of $A$ by its subgroup of size $h$. This follows by averaging the primitive characters of that quotient. For distinct rotation orbits with frequencies of size at most $R$, the full order is $\gg\log p/\log(2R)$ by the norm comparison in the Fourier estimate. Thus $o'\gg \log p/(h\log(2R))$.

Choose $R=(\log p)^{1/16}$. Let $C_1\ge1$ bound the growth of the fourth derivatives of the cutoff at distance $\eta$ by $O(\eta^{-C_1})$, as in the Fourier estimate. Set $a=1/(100(1+C_1))$, $\eta=(\log p)^{-a}$ and $\gamma=a/2$. The discrete norm error from cutting off and truncating is
$$
 O\big(\eta(1+|\log\eta|)+(\log p)^{3/2}/\sqrt p+
                          R^{-2}\eta^{-C_1}\big)=o(\sqrt{\rho_d})
$$
uniformly over the claimed range, since $\rho_d\gg 1/(h\log\log p)$. The continuous norm error also tends to zero. The relative off-diagonal error for the trigonometric polynomial is
$$
           O\!\left(R^2\sqrt{h\log(2R)/\log p}\right)=o(1).
$$
In particular $\|e_d f_p\|_2^2/\rho_d$ tends to the same strictly positive torus variance, uniformly in $h$. Hence $T$ is nonzero and therefore injective on each indicated simple summand.

## The dimension of the one tensor

In $\overline{\mathbf Q}\otimes_{\mathbf Q}(\overline{\mathbf Q}^{\,\times}/(\mu_\infty p^{\mathbf Q})\otimes_{\mathbf Z}\mathbf Q)$ form the tensor
$$
                           \tau=6\sum_{a\in A} S([a])\otimes T([a]).
$$
Its value under multiplication of the coefficients by $p$-adic logarithms is (1). The direct sum of the summands just proved injective remains injective under each map: the summands are nonisomorphic simple $\mathbf Q[A]$-modules, and the kernel is a submodule. In the standard rational orthonormal group basis the tensor $\sum_a[a]\otimes[a]$ represents the identity. The projections $e_d$ are self-adjoint since their character sets are invariant under inversion. Applying them splits this identity into mutually orthogonal summands, the $d$th of rank $\varphi(d)$. The images of distinct surviving summands are direct on each side. Equivalently choose a rational projection on the image of $T$ to discard the unwanted summands, followed by the analogous projection on the image of $S$. Thus the rational tensor rank of $\tau$ is at least
$$
                     D_p=\sum_{\substack{h\mid m\\h\le(\log p)^\gamma}}
                                                        \varphi(m/h). \tag{2}
$$
The actual expression also bounds it above by $m-1$: by zero mass $\sum_as(aP_*)=0$, so a common base argument can be divided out of every $t(aP_*)$.

Here are uniform and typical estimates for (2). For uniform $k$ modulo $m$, $D_p/m$ is the probability that $\gcd(k,m)\le Y=(\log p)^\gamma$. Choose $y=(\log p)^{c_1\gamma}$ for a sufficiently small absolute $c_1>0$. The probability of avoiding every prime $\ell\mid m$ with $\ell>y$ is $\gg_\gamma1$: Mertens' product between $y$ and $(\log p)^2$ has a positive lower bound depending on $\gamma$, while the reciprocal sum of prime divisors above $(\log p)^2$ is $O(1/\log p)$. Conditional on that avoidance the primary coordinates for $\ell\le y$ retain their original uniform distributions by CRT. The expected logarithm of their gcd contribution is at most $\sum_{\ell\le y}\log\ell/(\ell-1)\ll\log y$. Choose $c_1$ to make this less than $(\log Y)/2$; Markov's inequality gives $D_p\gg_\gamma m$. Since $\gamma$ is fixed, this is an absolute linear bound.

For the typical refinement, average $\sum_{\ell\mid m}\log\ell/(\ell-1)$ over split primes in $[X,2X]$. Its mean is bounded uniformly. Indeed $\ell\mid m$ implies $p\equiv1\bmod\ell$. Brun–Titchmarsh for $\ell\le\sqrt X$ bounds the mean by a constant times $\sum_{\ell}\log\ell/(\ell-1)^2<\infty$, using the prime number theorem modulo three for the size of the split family. The prime divisors $\ell>\sqrt X$ contribute $O(\log X/\sqrt X)$ per $p$. Consequently the mean of the proportion of $k$ with $\log\gcd(k,m)>\gamma\log\log p$ is $O_\gamma(1/\log\log X)$. A second application of Markov, with threshold $(\log\log X)^{-1/2}$, gives the density-one assertion.

## Passing to numerical periods

For algebraic multiplicative arguments the branch $\log_p p=0$ kills precisely $\mu_\infty p^{\mathbf Q}$: raise to a common power to make the valuation integral, remove that power of $p$, and raise the residue unit to a power in $1+\mathfrak m$; on algebraic principal units the logarithm kernel is torsion. For any finite rationally independent classes choose representatives of powers normalized to principal units without altering their rational directions. By the multiplicative $p$-adic analytic subgroup theorem their logarithms are linearly independent over $\overline{\mathbf Q}$. Thus equality of algebraic linear forms in these logarithms is exactly equality of rational tensors with algebraic coefficients. In particular (2) bounds the number of independent arguments in an expression for the *number* $L_p$.

For clarity, allow an arbitrary commutative algebraic group and point $v$ as in the statement, including a factor $\mathbf G_a$ at $1$ for additive constants. Take a basis of the multiplicative input classes from both sides of a proposed equality and let $g$ be the point in the resulting split torus $T_0$ with those independent coordinates, normalizing as above. Subtract the proposed external multiplicative terms from the left. The resulting toric vector of coefficients is the linear form $\lambda$ on $\operatorname{Lie}T_0$. The equality of numerical periods is a hyperplane equation $\lambda(\log g)=\ell(\log v)$ with algebraic coefficients. Raise both points to the same power if needed to ensure their joint cyclic closure is connected. Its projections onto $T_0$ and $J$ are surjective. The [$p$-adic analytic subgroup theorem, Fuchs and Pham, Theorem 1.1](https://hrcak.srce.hr/en/file/250856) puts the Lie algebra of this smallest algebraic subgroup inside the same hyperplane. A zero joint logarithm gives only zero multiplicative directions.

Let $T_1$ be the identity component of the kernel of projection of the joint closure onto $J$, regarded as a subtorus of $T_0$. Then $\lambda$ vanishes on $\operatorname{Lie}T_1$. The joint closure is a subdirect product, so $T_0/T_1$ up to finite isogeny is a torus quotient of $J$. Explicitly, after further dividing by the whole finite component of the kernel, projecting the joint group to that quotient of $T_0$ factors through $J$ and is surjective. Thus $\lambda$ belongs to the $\overline{\mathbf Q}$-span of at most $\operatorname{rank}X^*(J)$ rational character forms. Adding back the external multiplicative terms proves the dimension bound. Any connected subgroup of an extension of an abelian variety by a vector group has no nontrivial algebraic characters: its connected linear part is unipotent and its proper quotient has no characters. Such elliptic or second-kind logarithmic coordinates make no contribution to the required torus dimension. This assertion concerns algebraic linear combinations of Lie logarithms of algebraic points. Products of periods, arbitrary iterated integrals and arbitrary transcendental coefficients are outside it.

Finally, with only abelian and vector-group contributions allowed in addition to multiplicative logarithms, the same argument gives exact equality of the multiplicative tensor $\tau$ with a tensor supported on the classes of the proposed arguments. Write $F$ for $K$ adjoined all those algebraic arguments. For $\sigma\in\operatorname{Gal}(\overline{\mathbf Q}/F)$, act on the multiplicative factor of this tensor while keeping its coefficient factor fixed. This is a well-defined rational linear operation and fixes the proposed tensor, regardless of the field of its coefficients. On the opposite ray module it acts by the residue class $b_\sigma\in A$ on the right factor $T([a])$. Since $T$ is injective on the faithful summand and $s$ has a nonzero faithful-character coefficient, invariance of $\tau$ implies $\chi(b_\sigma)=1$ for a faithful $\chi$. Hence $b_\sigma=1$. This proves $K(G)^{\mu_6}\subset F$. Conversely all arguments $t(P)$ lie in precisely this allowed field collectively, by Galois covariance and six-fold invariance. It gives a representation by (1), proving minimality.

If the native tangent vanishes, its entire Hurwitz correction equals $L_p/(p-1)$. In that event this **same single correction** must carry the field and dimension just established. A representation of it by single logarithms whose available torus dimension is $o(p)$ along an infinite set of ordinary primes would prove nonvanishing of the original tangent there. An expression of this kind for the convergent correction is still needed.
