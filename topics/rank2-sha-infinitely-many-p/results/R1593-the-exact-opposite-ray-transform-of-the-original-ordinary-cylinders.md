# R1593 — The exact opposite-ray transform of all ordinary cylinders

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-the-exact-opposite-ray-fourier-transform-of-every-ordinary-cylinder-of-the-original-section.md)。以下保留全部证明正文。

# The exact opposite-ray Fourier transform of each ordinary cylinder

Let $E_1:y^2=x^3+1$, $\mathcal O=\mathbf Z[(1+\delta)/2]$, $\delta^2=-3$ with $\Im\delta>0$. Choose a complex uniformization $\mathbf C/\Lambda$ with Néron differential $dz$, $\Lambda=\Omega_\infty\mathcal O$, and $A=\operatorname{area}(\Lambda)/\pi_{\mathbf R}$. Here $\pi_{\mathbf R}$ is the real constant. The holomorphic reduced sigma has quasi-period $\bar\lambda/A$. Write
$$
 S=\sigma^dR_S,\qquad d=90,\quad
 S=C=s_{225}\quad\text{or}\quad S=V=a_{5625}/a_{5625}(0).
$$
Both are actual holomorphic sections of $\mathcal O(d[O])$, in the same reduced frame; $R_S$ is an elliptic function over the fixed field of their old marks. In particular $C(z)=35z^6+\cdots$ and $V(0)=1$. Fix a sufficiently large ordinary split prime $p=\pi\bar\pi$. Use the completion at $(\pi)$, so $\bar\pi$ is a local unit. Let $\mu_S$ be the bounded measure of the physical ordinary Amice series. With $\iota:\widehat E_1\simeq\widehat{\mathbf G}_m$ the chosen Igusa marking, write $\iota(P)$ multiplicatively. We use the true ordinary connected Euler identity
$$
 \mu_S|_{p\mathbf Z_p}
   =(\eta_S/\bar\pi)\,[\pi/\bar\pi]_*\mu_S,                         \tag{1}
$$
where $\eta_S$ is the unit scalar of the corresponding marked norm-one operator. For the original sections its finite old character has finite image. [Ordinary connected Euler formula](../notes/2026-12-10-ordinary-euler-separation-algebraic-independence-and-full-support-of-the-physical-inert-ratio.md).

For $N=p^h$, $\rho=\pi^h$, and $j\in\mathbf Z/N$, the exact answer for the individual cylinder is
$$
 \boxed{\quad
       \mu_S(j+N\mathbf Z_p)
       =\frac{\eta_S^h}{\bar\rho}\,
                       S_{\bar\pi}(Q'_{h,j}),\qquad Q'_{h,j}\in E_1[\bar\rho].
       \quad}                                                        \tag{2}
$$
On the right $S_{\bar\pi}$ uses the ordinary sigma frame at the conjugate prime, then the algebraic value is transported to the given completion. Put $S_{\bar\pi}(O)=S(0)$. For units $j$ the points $Q'_{h,j}$ run bijectively through the points of exact order $p^h$ in this opposite ray. We give the sign and its compatibility in $h$ below. The geometric point set and $S$ retain the original CM marking.

## Algebraic connected values with their precise phase

At either split completion the $p$-adic sigma in the Néron parameter has first coefficient one and is integral. The hexagonal order-three symmetry makes the possible scalar quadratic correction to reduced sigma zero. For a nonzero point $Q$ of order $N$ in the connected line at $(\pi)$, its value $\sigma_\pi(Q)$ belongs to $K(Q)$ for $K=\mathbf Q(\delta)$. We prove descent without choosing any unspecified algebraic root. For the positive integers $m_1=1+N$, $m_2=1+2N$ the rational division functions $\psi_m=\sigma(mz)/\sigma(z)^{m^2}$ satisfy
$$
             \sigma_\pi(Q)^{m_i^2-1}=\psi_{m_i}(Q)^{-1}.
$$
This identity also holds for the even multiplier: if $m$ is even both sigma sign multipliers in the ratio are trivial. The gcd of the two exponents is $N$, since $\gcd(N+2,4(N+1))=1$ for odd $N$. Choose an integer $o\ge h$ such that $b=\bar\pi^o\equiv1\bmod\rho$. The CM division function $\psi_b=\sigma(bz)/\sigma(z)^{p^o}$ has divisor $[b]^*[O]-p^o[O]$ and leading term $b$ in pole order $p^o-1$. It is defined over $K$: its two exponential multipliers cancel and its sign multipliers agree since $b$ acts invertibly on $\Lambda/2\Lambda$. Then $\sigma_\pi(Q)^{p^o-1}=\psi_b(Q)^{-1}$, where this exponent is prime to $N$. Bézout gives a rational expression in the three division values of the displayed exponents for $\sigma_\pi(Q)$ itself. These division values are finite and nonzero as all three multipliers fix the nonzero point. The same expression works on the whole connected ray with $NQ=0$, excluding $O$. This proves full Galois equivariance over $K$. Interchanging $\pi$ and $\bar\pi$ proves the opposite-ray statement as well.

Let $v$ be any complex lift of $Q$. Put $\Theta(v)=e^{-|v|^2/(2A)}\sigma(v)$, $S^*(v)=e^{-d|v|^2/(2A)}S(v)$. The quotient $d_Q=\sigma_\pi(Q)/\Theta(v)$ is here taken after the fixed complex embedding of its algebraic numerator. For the integer multipliers above, $(m_i-1)v$ is a lattice point and is a real multiple of $v$. The quasi-period computation gives $d_Q^{m_i^2-1}=\epsilon((m_i-1)v)$, where $\epsilon$ is the sigma sign on $\Lambda$. Consequently $d_Q^{2N}=1$. For $b=\bar\pi^o$ as above the computation gives
$$
 (d_Q^d)^{p^o-1}
     =\exp\!\left[-\frac{d(\bar b-b)|v|^2}{2A}\right],
 \qquad d_Q^d\in\mu_N,                                              \tag{3}
$$
as $d$ is even. Thus $S_\pi(Q)=d_Q^d S^*(v)$ is exact, including phase. For the lift $v=t\Omega_\infty/\rho$ with $t$ a rational integer, write $\xi=e^{2\pi_{\mathbf R}i/N}$. Since $A=\sqrt3|\Omega_\infty|^2/(2\pi_{\mathbf R})$ and $p^o-1\equiv-1\bmod N$, equation (3) becomes
$$
 S_\pi(t\Omega_\infty/\rho)=\xi^{c_ht^2}S^*(t\Omega_\infty/\rho),
 \qquad
 c_h=\frac d2\frac{\bar b-b}{\delta}\pmod N,\qquad
 c_h\equiv-\frac{d}{2\delta}\pmod\rho.                              \tag{4}
$$
The map $\mathbf Z/N\to\mathcal O/\rho$ is an isomorphism, so the last congruence specifies a compatible unit for $p\nmid2d$. At an opposite-ray point whose lift has the form $v'=\rho\lambda/\bar\rho$, $\lambda\in\Lambda$, one has $|v'|^2/|\Omega_\infty|^2\in\mathbf Z$. Applying (3) with the primes exchanged makes its right hand side one. The two exponents $N,p^o-1$ are coprime. For this particular lift,
$$
                        S_{\bar\pi}(v')=S^*(v').                     \tag{5}
$$

## Fourier inversion by a true period translation

Iterating (1) restricts the original measure to $N\mathbf Z_p$ with scalar $\eta_S^h/\bar\rho$ and pushforward by $\rho/\bar\rho$. Its Amice transform is equivalently the average over the connected $N$-torsion shifts. Transfer this identity of Taylor series to the complex variable $z$ in the Néron differential. For a shift $Q\ne O$ with complex lift $v$ the true translated germ is
$$
 S_\pi(Q+z)=d_Q^d
  \exp\!\left[-\frac{d(\bar v z+|v|^2/2)}{A}\right]S(z+v).          \tag{6}
$$
To verify the entire Taylor series, its sigma constant was proved in (3). The first logarithmic derivative of its sigma factor in the algebraic direction is
$$
 \zeta_\pi(Q)=\frac{D_z\log\psi_b(Q)}{b-p^o}
             =\zeta(v)-\bar v/A .
$$
Indeed $bv=v+(b-1)v$ with $(b-1)v\in\Lambda$, and the quasi-period of $\zeta$ is the conjugate lattice increment divided by $A$. All higher derivatives agree by $\zeta'=-x$ and the ordinary elliptic addition law. Multiplying by $R_S(Q+z)$ proves (6), including at a zero of the section by meromorphic continuation of the rational factor. At zero shift we use $S(z)$ directly. This construction uses only Taylor coefficients algebraic in the Néron parameter around the marked point; the Igusa period cancels on passing from the Amice germ to $z$ on both sides.

Take for $v$ the $N$ lifts $t\Omega_\infty/\rho$, $0\le t<N$, and $\gamma_v=d_Q^d$ for $Q\ne O$, $\gamma_0=1$. Equation (1) thus gives the entire identity
$$
 \frac1N\sum_v\gamma_v
       e^{-d(\bar v z+|v|^2/2)/A} S(z+v)
            =\frac{\eta_S^h}{\bar\rho}S((\rho/\bar\rho)z).           \tag{7}
$$
The scalar on the left and the denominator $\bar\rho$ on the right come from the original Euler normalization at every iteration. Evaluation at a lattice period $z=\lambda$ is legitimate on these entire functions. The common real Gaussian $e^{d|\lambda|^2/(2A)}$ cancels since $|\rho/\bar\rho|=1$. The remaining identity is
$$
 \frac1N\sum_{Q\in E_1[\rho]}
       \exp\!\left(\frac{d(\bar\lambda v-\lambda\bar v)}A\right)
          S_\pi(Q)
       =\frac{\eta_S^h}{\bar\rho}S^*(\rho\lambda/\bar\rho).          \tag{8}
$$
Its left-hand character is independent of the lift $v$ of $Q$. As $\lambda=\Omega_\infty m$ ranges through $\Lambda$, the exponent character evaluated at the generator $v=\Omega_\infty/\rho$ is $\xi^{d(\bar m\bar\rho-m\rho)/\delta}$. These exponents give all residues modulo $N$, by reducing modulo $\rho$ and using $p\nmid d$. Choose $\lambda$ to give $\iota(Q)^{-j}$, the character of the original Amice inversion. The right hand side is (5), proving (2) as an equality of algebraic numbers.

More intrinsically use the pairing
$$
 e_N(v,Y)=\exp\!\left(N(\bar vY-v\bar Y)/A\right)
$$
on the uniformized torsion. Let $Y_{h,j}$ be the unique point of the complementary subgroup with $e_N(Q,Y_{h,j})=\iota(Q)^{-j}$ on the connected subgroup. For a choice of $\lambda$ as in (8), $Y_{h,j}$ is the complementary projection of $-d\lambda/N$. Multiplication by $\rho^2$ kills the connected component, giving the orientation and transition laws
$$
 [d]Q'_{h,j}=-[\rho^2]Y_{h,j},\qquad
 [\bar\pi]Q'_{h+1,j}=[\pi]Q'_{h,j}.                                \tag{9}
$$
The second identity follows from $[p]Y_{h+1,j}=Y_{h,j}$ and the fact that $\pi$ is invertible on the complementary group. It avoids identifying an arbitrary complex generator with a prescribed Igusa generator.

## Complex size, integral denominators and the number of nonunits

The functions $|S^*|$ are bounded on the compact complex torus, for each of the finitely many old conjugates. Formula (8) yields the square-root bound
$$
          \big|\mu_S(j+N\mathbf Z_p)\big|
                          \ \le\ C_S N^{-1/2}                       \tag{10}
$$
at every complex embedding, with $C_S$ independent of $p,h,j$. For conjugates over $K$, the algebraic expression in division values makes the right-hand side run over the same opposite ray with its conjugate section. Complex conjugation over $\mathbf Q$ interchanges the two split places and preserves the bound. The factor $\bar\rho\,\eta_S^{-h}$ in (2) gives an algebraic integer outside a fixed set in the old coefficient field extended by the opposite ray. In fact its absolute Weil height is bounded independently of the chosen ray and all three indices.

Here are finite-place details of the last assertions. On a good integral model with unit invariant differential, rigidify $\mathcal O([O])$ at the zero section using that differential. For every positive integer $m$ the unique rigidified isomorphism $[m]^*\mathcal O([O])\simeq\mathcal O(m^2[O])$ is defined integrally by the theorem of the cube. On the generic fibre its ratio of canonical sections is $\psi_m$ with leading coefficient $m$. The associated model norms therefore satisfy the exact multiplication identity at all geometric points, including at places dividing $m$. At a torsion point $P\ne O$ fixed by $m$, taking absolute values in $\sigma_{\bar\pi}(P)^{m^2-1}=\psi_m(P)^{-1}$ identifies $|\sigma_{\bar\pi}(P)|$ with the model norm of the canonical section of $\mathcal O([O])$ at $P$. Multiplying by $R_S(P)$ gives the norm of the holomorphic section, extending across any removable zero or pole. In particular it is bounded by one at all places of good integral data and is a unit where the reduced section is nonzero. At the finitely many other primes of the fixed model, $E_1$ has potential good reduction. Make a fixed local extension to acquire good reduction, compare the Néron differentials by their fixed scalar, and clear a fixed denominator of the section in its model line. The change in the rigidification is solely this fixed scalar to degree $d$, independent of the torsion order. This bounds the local norms there as well. These model norms and (10) give the height assertion. [The theorem of the cube and rigidified line bundles, Mumford, Abelian Varieties](https://bookstore.ams.org/tifr-5).

At the study place $(\pi)$, $\bar\rho$ is a unit and $E_1[\bar\rho]$ is finite étale. Its $N$ geometric points have distinct reductions. The reduction of the nonzero holomorphic section has a zero divisor of degree $d$. Thus among the $N$ actual additive cylinder masses in (2), **at most $90$ are nonunits** at any fixed good study place, for every $h$. This holds separately for the target and the reference. For the target at least one exceptional cylinder is forced by $C(0)=0$. All cylinders indexed by units are also true cylinders of the unit restriction $\nu_C$. Summing their values with the weights of a multiplicative tame projector or of the native logarithm can still cancel; none of (2), (9) or (10) asserts nonvanishing of that projected tangent. [Original unit measure and tangent](../notes/2026-12-10-the-independent-period-translates-of-the-original-euler-primitive-and-its-exact-ordinary-residue-transform.md).


## 补证：The two local denominator ideals on a single ordinary ray

完整补证原稿见 [来源笔记](../notes/2026-12-10-the-two-local-denominator-ideals-of-the-same-cyclic-primitive-on-one-ordinary-ray.md)。以下保留全部证明正文。

# The two local denominator ideals of the same cyclic primitive on one ordinary ray

**Proved.** Work with $C=s_{225}$ on $E_1$, and use the [ordinary opposite-ray transform](../notes/2026-12-10-the-exact-opposite-ray-fourier-transform-of-every-ordinary-cylinder-of-the-original-section.md) for this section, including its actual unit and its choice of pairing. Write $p=\pi a$ for a sufficiently large split study prime. At the marked place $(\pi)$ the $\pi$ direction is connected. We use only points of the **other** ray $E_1[a^h]$ for the following algebraic numbers. Put
$$
 D=p^{h-1},\qquad g=1+p,\qquad
 b_{h,j}=\sum_{\epsilon\in\mu_{p-1}} C_a([\epsilon g^j]Q_h),
 \qquad x_{h,j}=\frac1D\sum_{k=0}^{D-1}k\,b_{h,j+k} .              \tag{1}
$$
Here $Q_h$ is any primitive generator of that ray, $C_a$ is the actual rigidified value for the $a$ direction, the tame indices are reduced modulo $p^h$, and $j$ is taken modulo $D$. These are algebraic numbers over $K$, without a choice of a radical extension. The $x_{h,j}$ are the unique zero-mean cyclic primitive
$$
                 x_{h,j+1}-x_{h,j}=b_{h,j}.
$$

Let $A=\int_{\mathbf Z_p^\times}\log_p(u)/\log_p(g)\,d\nu_\pi(u)$ be the ordinary tangent of the original section, with $s=v_p(A)$, allowing infinity. At **every** place over the indicated prime ideal, normalized by $v(p)=1$,
$$
       v_{a}(x_{h,j})\ge0,\qquad
       \max(0,-v_\pi(x_{h,j}))=(h-1-s)_+.                         \tag{2}
$$

In particular the original whole usual primary group is **infinite** precisely if all these algebraic primitives are integral at both primes in every layer. When it is finite the first denominator occurs in layer $s+2$; after that the denominator grows by exactly one power of $\pi$ per layer, for every $j$. There is no growing denominator elsewhere: a fixed rational integer coprime to all sufficiently large study primes clears the prime-to-$p$ denominators simultaneously, by the integral model bound for the original division values.

## The unramified side

At $(\pi)$ write
$$
  m_{h,j}=\nu_\pi\Big(\coprod_{\epsilon\in\mu_{p-1}}
                      (\epsilon g^j+p^h\mathbf Z_p)\Big).
$$
The opposite-ray identity says $m_{h,j}=\eta_C^h b_{h,j}/a^h$ when $Q_h$ is the generator corresponding to frequency $1$. The scalar is a unit here. Any other generator shifts the index, and applying an embedding over $K$ likewise changes only the generator by the algebraic formula for $C_a$. In particular $\sum_j b_{h,j}=0$. Subtract the two consecutive sums in (1) to get the difference equation; its kernel consists of constants and its displayed solution has mean zero. Finally
$$
        \sum_{k=0}^{D-1} k\,m_{h,j+k}
                   \equiv A-j\!\int d\nu_\pi=A\pmod {D\mathcal O}.
$$
Indeed the discrete logarithm of the unit in the indicated class is $j+k$ modulo $D$. Division by $D$ proves the second formula of (2) with equality even for the exact fractional ideal when $s<h-1$.

## The connected side

Here identify $Q_h$ with $\xi-1$ by the local Igusa parameter for $a$. Decompose the actual Amice measure of $C$ into shells using the [connected trace identity](../notes/2026-12-10-ordinary-euler-separation-algebraic-independence-and-full-support-of-the-physical-inert-ratio.md) for this marking. Each shell has mass zero and is integral. For each valuation $l<h$, push its unit part to the exponent $t$ of $g$ after taking out the tame part, modulo $D$. Call this vector $n_l(t)$; its sum is zero. The inner ball of valuation at least $h$ has zero mass as well. Thus
$$
 b_{h,j}=\sum_{0\le l<h}\sum_{t\bmod D} n_l(t) B_l(j+t),\qquad
 B_l(i)=\sum_{\epsilon\in\mu_{p-1}}\xi^{p^l\epsilon g^i}.
$$
Since $\sum_t n_l(t)=0$ we may choose integral vectors $u_l$ with $n_l(t)=u_l(t-1)-u_l(t)$ by successive summation. It follows by uniqueness that
$$
 x_{h,j}=\sum_{0\le l<h}\sum_t u_l(t)
                        (B_l(j+t)-\operatorname{av} B_l).
$$
The subtracted mean is $-1$ when $l=h-1$ and zero otherwise, by the sum of the primitive roots, with multiplicity. Thus no denominator remains. This is precisely where connectedness is used. No first moment has been set to zero in the argument.


The equivalence with the full usual primary group follows from the [ordinary comparison](../notes/2026-12-10-one-rational-ordinary-lattice-with-an-exact-global-logarithmic-denominator.md), whose reading is $(p-1)A$. Finally (1) introduces no non-$p$ denominator beyond the fixed one from the opposite-ray theorem. This proves all assertions.

A useful geometric distinction is that a denominator in (2) is supported at the **unramified** side of the field generated by the single ray. Indeed at $(\pi)$ the kernels $E_1[a^h]$ extend to finite étale groups over the good local model. No height growth from the different at $(a)$ has to be included in the denominator formula.


## 补证：Every sufficiently deep tame cylinder of the actual section

完整补证原稿见 [来源笔记](../notes/2026-12-10-every-sufficiently-deep-ordinary-tame-cylinder-of-the-original-section-is-a-unit.md)。以下保留全部证明正文。

# Every sufficiently deep ordinary tame cylinder of the original section is a unit

Fix a sufficiently large good ordinary split prime of the marked original degree-ninety sections $C=s_{225}$ and $V=a_{5625}/a_{5625}(0)$ on $E_1:y^2=x^3+1$. Let $p=\pi\bar\pi$ with $\pi$ the connected prime, and work at a fixed coefficient place above $\pi$. Write $\mu_S$ for the physical ordinary measure and $\nu_S$ for its unit restriction, for $S=C,V$. Write $\Delta=\mu_{p-1}\subset\mathbf Z_p^\times$. For each allowed tame character $\chi$ (trivial on $\mu_6$) and every sufficiently large $h$, **every** marked mass
$$
     \sum_{t\in\Delta}\chi(t)\nu_S(tj+p^h\mathbf Z_p),
                      \qquad  j\in(\mathbf Z/p^h)^\times,             \tag{1}
$$
is a unit at the study place. The depth threshold may depend on $p$, the coefficient place and the section, and can be chosen simultaneously for its finitely many tame characters. Haar normalization by $p-1$ gives the same unit criterion. This includes the trivial character of the true target measure whose first logarithmic moment gives the original tangent. The result concerns the actual measures in (1). It does not require a unit-value assertion about their quotient under multiplicative convolution.

Use the [opposite-ray Fourier identity](../notes/2026-12-10-the-exact-opposite-ray-fourier-transform-of-every-ordinary-cylinder-of-the-original-section.md). For $\rho=\pi^h$ it gives
$$
       \nu_S(j+p^h\mathbf Z_p)
          =\frac{\eta_S^h}{\bar\rho}S_{\bar\pi}([j]Q'_h),            \tag{2}
$$
where $Q'_h$ generates $E_1[\bar\rho]$ and the factor is a unit. All the values on the right are algebraic with integral reduction at the study place. Reduction identifies the opposite $p$-primary group with the geometric étale $p$-primary points of the ordinary special fibre. Write $E$ for that fibre over $k=\overline{\mathbf F}_p$, $\mathcal T=E(k)[p^\infty]\simeq\mathbf Q_p/\mathbf Z_p$, and $s(P)$ for the reduction of the actual opposite-ray value at $P\in\mathcal T$. The model norm in the Fourier identity shows that $s(P)=0$ precisely when $P$ lies on the reduced zero divisor $D_S$ of the section. This is a fixed divisor of degree $d=90$ on $E$. The values at the origin are included. Frobenius acts on these values just as on their arguments after passing to a fixed finite field of definition of the old data. This follows from the global division-function expression for $S_{\bar\pi}(P)$ in that identity, valid on the whole ray at each level.

## Translation ratios on the perfect function field

For any fixed $T\in\mathcal T$ of order dividing $n=p^l$, the ratio $s(P+T)/s(P)$ on its domain in $\mathcal T$ is the restriction of a function in $k(E)^{\rm perf}$. We include the construction since no algebraic endomorphism of $E$ is being assigned to an arbitrary $p$-adic multiplier.

Lift $T$ to the opposite ray in characteristic zero. The $n$th power of the quotient $S_{\bar\pi}(T+z)/S_{\bar\pi}(z)$, in the formal neighbourhood at the opposite completion, is an elliptic function. Indeed the precise translated germ of the Fourier identity, for a complex lift $v$ of $T$, is a constant times
$$
                 e^{-d\bar v z/A}S(z+v)/S(z).
$$
Under $z\mapsto z+\lambda$ its multiplier is $\exp(d(\bar\lambda v-\lambda\bar v)/A)$, whose $n$th power is one. The elliptic function thus obtained is defined over the algebraic old torsion field: its divisor is $n(\tau_T^*D_S-D_S)$ in characteristic zero and its leading Laurent coefficient in a Néron parameter is algebraic by the division-function value and its algebraic derivatives at $T$. Its identity on the opposite formal disk gives the quotient at every other opposite-ray torsion point where the denominator is nonzero. At the study place its vertical valuation is zero. To see this take an étale $p$-primary test point where neither the reduced section nor its translate vanishes. Both values there are units by the integral model norm; the chosen point also avoids the support of the horizontal divisor in reduction. After reducing the function, take its unique $n$th root in the perfect function field. The resulting function $g_T$ has divisor $\tau_T^*D_S-D_S$, viewed in rational divisors with $p$ inverted, and agrees with the specified ratios wherever the two values are units. Roots in a perfect field of characteristic $p$ introduce no phases.

## Distinct old line bundles and a finite set of translations

Take representatives $t_1,\ldots,t_s$ for $\Delta/\mu_6$, viewed in $\mathbf Z_p^\times$ acting on $\mathcal T$ at the complementary embedding. Let $\beta_1,\ldots,\beta_r$ be an $\mathcal O_K$-basis of their $\mathcal O_K$-span inside $\mathbf Q_p$ for this embedding. Such a basis exists because $\mathcal O_K$ is a principal ideal ring and the finite module is torsion-free; its elements act integrally on $\mathcal T$. Define the subgroup
$$
 \Gamma=\big\{(\beta_1P,\ldots,\beta_rP):P\in\mathcal T\big\}
                          \subset X=E^r
$$
and let $\varphi_i:X\to E$ be the homomorphism given by the integral coordinates of $t_i$ in the chosen basis. The subgroup $\Gamma$ is Zariski dense. A proper abelian subvariety of the power $E^r$ is annihilated by some nonzero homomorphism $E^r\to E$, by complete reducibility. The closure of our divisible subgroup has trivial image in its finite component group, so a proper closure would yield a linear relation on the $\beta_j$ over $\operatorname{End}^0(E)=K$. The latter endomorphism algebra is $K$ because the curve is ordinary and retains its full CM by $\mathcal O_K$. The scalar action on $\mathcal T$ detects such a relation exactly.

The classes of $D_i=\varphi_i^*D_S$ in $\mathrm{NS}(X)\otimes\mathbf Q$ are pairwise distinct. Namely the pullback polarization divided by $d$ is the nonzero rank-one Hermitian form given by the conjugate outer product of the coefficient row of $\varphi_i$ with that row. Equality of two such matrices implies their rows are proportional by a scalar of $K$ of norm one. In particular $t_i/t_j\in K$; this quotient is a root of unity, hence belongs to $\mu_6$ and the representatives coincide.

For $T\in\Gamma$ and $i\le s$, let $g_{T,i}=\varphi_i^*g_{\varphi_i(T)}$ in the perfect function field $L=k(X)^{\rm perf}$. On the open part of the dense subgroup where all relevant values are units these are the translation ratios of $s(\varphi_i(P))$. Thus, writing $\tau_T f(P)=f(P+T)$, they obey $g_{T+U,i}=g_{T,i}\tau_Tg_{U,i}$, and have divisor $\tau_T^*D_i-D_i$. The ratios for distinct $i,j$ are inequivalent multiplicative cocycles. Otherwise there would be some $f\in L^\times$ with $g_{T,i}/g_{T,j}=(\tau_T f)/f$ for every $T$. Then $\operatorname{div}f-(D_i-D_j)$ would be a divisor invariant under $\Gamma$. A nonzero divisor supported on a proper closed subset of an abelian variety cannot be invariant under a Zariski-dense translation subgroup. It follows $D_i-D_j$ would be principal after multiplying by a power of $p$, contrary to the distinct rational Néron–Severi classes.

Consequently there are finitely many translations $T_1,\dots,T_s\in\Gamma$ such that
$$
                        \det(g_{T_j,i})_{j,i}\ne0\quad\text{in }L.    \tag{3}
$$
For completeness, if the columns indexed by $i$ in all translation rows were dependent over $L$, take a relation with minimal nonempty support and normalize its first nonzero coefficient to one. For any $U\in\Gamma$ the translated relation, evaluated in the rows $T+U$ and then pulled back by $\tau_{-U}$, gives another relation on the same support. They must be proportional because subtracting after normalization would otherwise shorten the support. For coefficients $c_i$ this forces the ratio cocycle of any two supported columns to be the coboundary of $c_i/c_j$ or its inverse (depending on the translation convention), contradicting the preceding paragraph. A single nonzero column cannot give a relation. Ordinary linear algebra now supplies a finite nonzero minor. All evaluations of (3) can be taken after a common $p$-power to work with rational functions on $X$.

## Why failures cannot recur at unbounded order

The following stronger statement proves (1). Fix any nonzero coefficients $w_1,\ldots,w_s$ in a finite subfield of $k$, allowing a subset of columns by omission. Then
$$
                            \sum_i w_i s(t_iP)                       \tag{4}
$$
is nonzero for every $P$ of sufficiently large $p$-power order. Indeed suppose there is a sequence of zeros $P_j$ of orders $p^{h_j}$ with $h_j\to\infty$. Choose a common finite field over which all the coefficients and old data are fixed. Its arithmetic Frobenius acts on $\mathcal T$ by a scalar $u\in\mathbf Z_p^\times$. This is the complementary local component of a CM Frobenius power of complex absolute value greater than one. In particular $u$ is not a root of unity, so the closure of its powers contains $1+p^e\mathbf Z_p$ for some $e=e(p)$. Frobenius equivariance of the actual opposite-ray values shows the whole finite Frobenius orbit of $P_j$ is again a zero set for (4). It contains the coset $P_j+\mathcal T[p^{h_j-e}]$. 

Use these cosets, or their full Frobenius orbits, in $X$ via the map defining $\Gamma$. For each threshold take the Zariski closure of the union of the remaining orbits. The descending chain stabilizes. Any fixed $T\in\Gamma$ translates each sufficiently late orbit to itself: on its source of order $p^{h_j}$ the additive increment is a multiple of $p^e$ times a generator. Thus the stable nonempty closure is invariant under the dense subgroup $\Gamma$ and is all of $X$. The same holds after deleting any finite prefix. Choose a point in the late orbits where every $s(\varphi_iP)$ and its required translates are units and the determinant (3) is nonzero. The existence follows by density since these are finitely many proper excluded loci. The orbit can be taken late enough to be invariant under all the $T_j$. Translating its assumed zero (4) by these $T_j$ gives a homogeneous system with the invertible matrix (3) and column vector $(w_i s(\varphi_iP))_i$ of nonzero entries. This contradiction proves the claim. For an allowed $\chi$ the six rotations contribute equally because both original sections are invariant under $\mu_6$. Their factor $6$ is a unit. Applying (4) to the reduced character coefficients in (2) proves the assertion for the entire tame projection.

The threshold is asserted for each fixed $p$. The argument keeps the geometrically different tame inputs and uses the opposite Frobenius orbit before summing them. It does not assert a bound on the depth independent of $p$, or a unit for the particular first logarithmic moment $\int\log\langle x\rangle/\log(1+p)\,d\nu_C(x)$. Nor does it divide the two tame projections in convolution to draw the same cylinder conclusion about that quotient.


## 补证：All higher cyclic primitive denominators on the ordinary ray

完整补证原稿见 [来源笔记](../notes/2026-12-10-the-exact-denominator-laws-of-all-higher-cyclic-primitives-on-the-ordinary-ray.md)。以下保留全部证明正文。

# Denominators of all higher cyclic primitives on the ordinary ray

Use the [single-ray normalization](../notes/2026-12-10-the-two-local-denominator-ideals-of-the-same-cyclic-primitive-on-one-ordinary-ray.md), taking the coherent generators specified by the opposite-ray transform for frequency $1$. Thus $p=\pi a$, $D=p^{h-1}$, $g=1+p$ and $b_{h,j}$ is the actual sum of the original $C_a$ over the tame part of the class $g^j$. Put $\sigma b(j)=b(j+1)$, and on the mean-zero subspace define
$$
            x^{(r)}_h=(\sigma-1)^{-r} b_h,\qquad r\ge1.
$$
Use the original bounded series at $(\pi)$, $\ell(u)=\log_p(u)/\log_p(g)$ and
$$
  F(X)=\int_{\mathbf Z_p^\times}(1+X)^{-\ell(u)}\,d\nu_\pi(u),\qquad
  t=\operatorname{ord}_{X=0} F,\qquad c_t=[X^t]F.
$$
Here $1\le t<\infty$ by mass zero and the [deep wild nonvanishing](../notes/2026-12-10-the-exact-algebraic-rank-of-the-primitive-connected-trace-values-and-the-one-missing-direction.md). In particular $t=1$ is the full usual finiteness criterion. With $v(p)=1$ set $e_\pi(x)=\max(0,-v_\pi(x))$ at the chosen embedding.

**Proved.** At the unramified side $(\pi)$, for every layer and every index,
$$
  e_\pi(x^{(r)}_{h,j})=
    \begin{cases}
       0&r<t,\\
       (h-1-v_\pi(c_t))_+&r=t.
    \end{cases}                                                     \tag{1}
$$

For $r\ge t$ the polynomial
$$
 P_r(J)=-[X^r]\frac{X}{\log(1+X)}(1+X)^{J-1} F(X)                    \tag{2}
$$
has degree $r-t$ and **no root in $\mathbf Z_p$**. At every sufficiently deep layer, uniformly in the index,
$$
   e_\pi(x^{(r)}_{h,j})=h-1-v_\pi(P_r(j)),                           \tag{3}
$$
where any integer lifting $j$ can be used once $h$ is sufficiently large. These valuations of the polynomial are bounded and locally constant on $\mathbf Z_p$. At a different embedding above $(\pi)$ one permutes the indices. On the connected side $(a)$ there is the simultaneous bound
$$
             v_a(x^{(r)}_{h,j})\ \ge\
                      -\left\lceil\frac{(r-t_a)_+}{p-1}\right\rceil, \tag{4}
$$
where $t_a$ denotes the order at the other marking, defined as for $t$. In particular the connected loss is bounded independently of $h$. Thus the first growing denominator detects the exact order and all subsequent fixed primitives have the *same* linear rate. This concerns the same algebraic integers up to denominators as in the first primitive, without passing to their convolution quotient by a reference.

## The exact order threshold

At $(\pi)$ the vector $m_{h,j}=(\eta_C/a)^h b_{h,j}$ consists of the actual cylinder masses. Identify a vector $w$ with $\sum_j w_j Z^{-j}$, $Z^D=1$. Then $\sigma$ acts by $Z$. The vector $m_h$ is $F(Z-1)$, by continuity in the finite group ring over the completed unramified integers. Indeed $Z-1$ is topologically nilpotent and the exponent reduces modulo $D$.

For $1\le r\le t$ specialize $F(X)/X^r$ in this group ring and then subtract the constant vector of its mean. This gives the unique mean-zero inverse. Before subtraction the coefficients are integral, and the subtracted entries are zero if $r<t$, or $c_t/D$ if $r=t$. This proves (1).

## A uniform Laurent coefficient, including the conjugacy obstruction

On vectors of sum zero, $(\sigma-1-X)^{-1}=\sum_{r\ge1}X^{r-1}(\sigma-1)^{-r}$. The finite geometric sum expression for the same resolvent gives
$$
 D(\eta_C/a)^h x^{(r)}_{h,j}
   =-[X^r]\frac{DX}{(1+X)^D-1}
                  \sum_{k=0}^{D-1}(1+X)^{D-1-k}m_{h,j+k}.           \tag{5}
$$
For fixed $r$ the difference of (5) from $P_r(j)$ is in $p^{h-1-O_r(1)}\mathcal O$ uniformly in $j$. Indeed the coefficients through degree $r$ of the inverse factor $((1+X)^D-1)/(DX)$ are the polynomials $\binom{D-1}{n}/(n+1)$ in $D$ for $0\le n\le r$. At $D=0$ these are those of $\log(1+X)/X$, and power series inversion to fixed order preserves the bound since the constant term is one. In the sum, $D-1-k$ is congruent to $j-1-\ell(u)$ modulo $D$ on its cylinder. Binomial polynomials of each fixed degree lose at most the valuation of the factorial, uniformly on $\mathbf Z_p$. The mass measure is integral. This proves the estimate, and in particular realizes (2) on the entire index space as the uniform limit of the left side of (5).

For $r\ge t$ the leading coefficient is $-c_t/(r-t)!$. Take a fixed positive power $\phi$ of arithmetic Frobenius at $(\pi)$ fixing all finite old scalars including $\eta_C$. On the étale $a$-tower it acts by a fixed unit $u_0$ with $\ell(u_0)\ne0$. Indeed the reduction Frobenius is a CM element of norm $p$ on the ordinary curve (up to the corresponding power for $\phi$); no positive power is one, as seen by its complex absolute value. The action on the étale Tate module is the associated embedding into $\mathbf Z_p^\times$, so it is not torsion. Equivalently this is the open Frobenius action in the [deep tame cylinder argument](../notes/2026-12-10-every-sufficiently-deep-ordinary-tame-cylinder-of-the-original-section-is-a-unit.md). The algebraic formula for the points and their values therefore sends (5) at $j$ to (5) at $j+\ell(u_0)$, reducing indices in each layer. Passing to the limit gives
$$
                  \phi(P_r(j))=P_r(j+\ell(u_0)).
$$
A single root in $\mathbf Z_p$ would give infinitely many distinct roots, impossible. Compactness proves the valuation assertion and (3).

## All connected layers

Now take the $a$-adic Igusa description as in the connected-side proof for the first primitive. The valuation-$l$ shell with $l<h$ has unit-part measure a unit multiple and a unit dilation of $\nu_a$, by the connected trace identity. Its tame projection in the exponent therefore has a series divisible by $X^{t_a}$: a dilation multiplies the series by $(1+X)^c$ with $c\in\mathbf Z_p$. Reversing the exponent also preserves this order. Its contribution to $b_h$ is accordingly
$$
                  (\sigma-1)^{t_a} U_l(\sigma-1) B_l
$$
for an integral series $U_l$, where $B_l(j)=\sum_\epsilon \xi^{p^l\epsilon g^j}$ as in that proof. All these series converge by the same group ring argument, and the innermost ball contributes zero.

For $l=h-1$ this vector $B_l$ is constant, so the contribution vanishes identically. Otherwise $B_l$ is killed by $\Phi_{p^{h-l-1}}(\sigma)$: the sum along the last group of order $p$ is zero by summing a nontrivial additive character of that group. Hence on that term the operator factors through the cyclotomic integer ring $\mathbf Z_p[Z]/\Phi_{p^{h-l-1}}(Z)$. In this ring $Z-1$ is a uniformizer with ramification index $\varphi(p^{h-l-1})\ge p-1$, by Eisenstein after translation. Consequently multiplication by
$p^{\lceil(r-t_a)_+/(p-1)\rceil}$ clears the inverse power still needed, as an integral polynomial operator on $B_l$. All these terms have mean zero. Summing proves (4).

These estimates do not exclude $t>1$ for all but finitely many split primes. They identify why raising the number of integrations beyond the order cannot multiply the slope of the denominators in the depth variable.


## 补证：An integral normal basis and exact opposite Fourier law

完整补证原稿见 [来源笔记](../notes/2026-12-10-the-integral-opposite-ray-normal-basis-and-the-exact-dual-fourier-law-for-the-physical-ordinary-ratio.md)。以下保留全部证明正文。

# The integral opposite-ray normal basis and the dual Fourier law for the physical ordinary ratio

Fix a retained ordinary split marking $p=\pi\bar\pi$ of the original $C=s_{225}$ and $V=a_{5625}/a_{5625}(0)$. Use a fixed coefficient field $F\supset K=\mathbf Q(\sqrt{-3})$ containing the old data and their finite characters. Increase the fixed finite set of exceptions so $F$ is unramified at the study primes. Work first at a chosen place of $F$ over $\pi$, with integer ring $R$. Write $\mu_{\pi,S}$ for the original measure and $\nu_{\pi,S}$ for its restriction to the units, for $S=C,V$. We use the native tame-trivial pushforward (summing over $\Delta=\mu_{p-1}$). Assume the true reference mass $\nu_{\pi,V}(1)=1-\eta_{\pi,V}/\bar\pi$ is a unit in $R$, as in the physical bounded ratio. Here $\nu(1)$ denotes the integral of the constant function. The target mass is zero.

The variable is the genuine principal-unit group $\Gamma=\mathbf Z_p^\times/\Delta$, with generator $1+p$. For $N=p^h$, $\rho=\pi^h$, and $G_h=(\mathbf Z/N)^\times/\Delta$, let
$$
 L_h=F(E_1[\bar\rho])^\Delta,\qquad
 \mathcal A_h=\mathcal O_{L_h}\otimes_{\mathcal O_F}R .
$$
The $\Delta$-invariants mean the fixed field of the geometric scalar action on the opposite ray over $F$. This abelian ray has the entire group $(\mathcal O_K/\bar\rho)^\times=(\mathbf Z/N)^\times$: inertia at the opposite prime acts through the full character of the height-one CM formal group, and the fixed old field is unramified there. Equivalently one may use CM reciprocity and CRT for the full old ray and the modulus $\bar\rho$. At the chosen place above $\pi$ the opposite line is finite étale and $\mathcal A_h/R$ is the full finite étale $G_h$-algebra. It keeps all primes over the marking; the decomposition group need not equal $G_h$.

## The genuine integral trace-dual basis

Use the opposite-ray point $Q'_h=Q'_{h,1}$ with [the orientation of the Fourier formula](../notes/2026-12-10-the-exact-opposite-ray-fourier-transform-of-every-ordinary-cylinder-of-the-original-section.md). For each $S$ put
$$
   D_{h,S}=\frac{\eta_{\pi,S}^h}{\bar\rho}
                  \sum_{t\in\Delta} S_{\bar\pi}([t]Q'_h)\in L_h.
$$
All its conjugates are integral at the study place. For $u\in G_h$ write $\sigma_u$ for the action induced by scalar $u$ on the opposite points. The physical masses in the group algebra are
$$
       A_{h,S}(u)=\sigma_uD_{h,S}
          =\sum_{t\in\Delta}\nu_{\pi,S}(tu+N\mathbf Z_p).
                                                                    \tag{1}
$$
The $D_{h,S}$ are trace compatible under $L_{h+1}/L_h$ because the actual cylinders in (1) refine by summation. This also accounts for the transition between the oriented opposite generators: $[\bar\pi]Q'_{h+1}=[\pi]Q'_h$.

The vector $(\sigma_uD_{h,V})_{u\in G_h}$ is an integral normal basis of $\mathcal A_h$ over $R$. Indeed the map $R[G_h]\to\mathcal A_h$ sending $1$ to $D_{h,V}$ is equivariant. After reduction, its kernel is an ideal of $k[G_h]=k[B]/(B^{p^{h-1}})$ at a generator $1+B$ of the cyclic group. Every nonzero ideal contains the socle generated by $\sum_u u$. The image of this socle is $\operatorname{Tr}D_{h,V}=\nu_{\pi,V}(1)$, a unit. Thus the map modulo the maximal ideal is injective, hence an isomorphism by equality of dimensions. The integral conclusion follows by Nakayama or by the determinant. This argument also covers $h=1$. The finite étale algebra has a perfect integral trace pairing. There is consequently an element $B_h\in\mathcal A_h$ uniquely specified by
$$
              \operatorname{Tr}_{\mathcal A_h/R}
                      ((\sigma_uD_{h,V})B_h)=\mathbf1_{u=1}.          \tag{2}
$$
Everything in (2) is defined over the global old field in the appropriate ray. Indeed its unique solution over the fraction field is obtained from the conjugate basis over $F$ and the field trace. It is integral at every marked place where the reference mass is a unit.

Let $F_{\pi,h}$ be the finite image of the actual bounded multiplicative convolution quotient $\nu_{\pi,C}^{\,0}/\nu_{\pi,V}^{\,0}$, where the superscript denotes projection to $\Gamma$. Equations (1) and (2) give exactly
$$
        F_{\pi,h}(u)=\operatorname{Tr}_{L_h/F}
                    ((\sigma_uD_{h,C})B_h)\in F\cap R.              \tag{3}
$$
Indeed convolution at the identity says $D_{h,C}=\sum_u F_{\pi,h}(u)\sigma_{u^{-1}}D_{h,V}$. Uniqueness, or duality after applying $\sigma_u$, gives (3). To justify the coefficient-field assertion independently, the two full group arrays are translated by the same scalar permutation under each Galois automorphism of the opposite ray. This common group element cancels on taking the convolution quotient. The inverse of $A_{h,V}$ exists over the fraction field since its augmentation is a unit in the local group algebra. Thus the coefficients are in $F$ before completion. There is no loss of a factor $p^{h-1}$ in the integral dual basis.

Put $I_h=(\sigma_{1+p}-1)$. At every level the native target has trace zero. The original derivative of the bounded ratio is zero if and only if
$$
                   D_{h,C}\in I_h^2\mathcal A_h
                             \quad\text{for every }h.                \tag{4}
$$
Indeed the equivariant normal basis identifies (4) with $F_{\pi,h}\in I_h^2R[G_h]$, including the antipode on the coefficients, which preserves $I_h^2$. If $P$ is an integral polynomial representing a mass-zero row, then in the quotient by $(\sigma-1)^2$ its linear term is determined modulo $p^{h-1}R$, because $(1+B)^{p^{h-1}}-1\equiv p^{h-1}B\bmod B^2$. Hence the condition at each $h$ is precisely that the linear term of the original bounded series lies in $p^{h-1}R$. Taking all $h$ proves the equivalence. This is a test on the opposite-ray integral lattices with their actual reference and the actual target.

## All primitive eigenvalues at the conjugate place

For the following dual identity assume also that the opposite reference mass is a unit at $\bar\pi$. Write $\widehat F(\chi)=\sum_u\chi(u)F(u)$, and use an algebraic primitive additive root $\xi_c$ of order $p^c$. For a primitive tame-trivial multiplicative character $\chi$ of conductor $p^c$, $c\ge2$, set $\tau_c(\chi)=\sum_{u\bmod p^c}^{\times}\chi(u)\xi_c^u$. At the opposite Igusa marking the point $Q'_c$ has coordinate $\xi_c^{e_c}$ with $e_c\in(\mathbf Z/p^c)^\times$. Applying the elementary additive Gauss transform to (1) gives
$$
 \widehat A_{\pi,S}(\chi)
    =\frac{\eta_{\pi,S}^{c}}{\bar\pi^{c}}\,
       \chi(e_c)^{-1}\tau_c(\chi)
                             \widehat A_{\bar\pi,S}(\chi^{-1}).       \tag{5}
$$
For an explicit check, the inner sum after the opposite Amice integral is $\sum_{u}^{\times}\chi(u)\xi_c^{e_cux}$, equal to $\chi(e_cx)^{-1}\tau_c(\chi)$ on units and zero on nonunits by primitivity. At any higher level the actual Fourier evaluation pushes down to the same conductor. The numerical root, $e_c$ and the Gauss sum are identical for the two original sections. Consequently as algebraic values
$$
       \widehat F_\pi(\chi)=
           \left(\frac{\eta_{\pi,C}}{\eta_{\pi,V}}\right)^c
                                      \widehat F_{\bar\pi}(\chi^{-1}).\tag{6}
$$
The trivial-character evaluations of both ratios vanish. In particular if the two old multipliers at $\bar\pi$ coincide, finite Fourier inversion over the fraction field gives $F_{\pi,h}(u)=F_{\bar\pi,h}(u^{-1})$ for the actual global coefficients at every level. These coefficients are then integral at both corresponding study places. For a general old phase $\epsilon=\eta_{\pi,C}/\eta_{\pi,V}$ one must keep the conductor multiplier in (6). For example the integral rational conductor projections multiplied by $p^{h-1}$ are bounded operators on the group algebra: each lower-conductor averaging idempotent has denominator at most $p^{h-1}$, and a conductor projector is a difference of consecutive such averages. Hence (6) gives the opposite denominator bound $p^{h-1}$ at the finite level without inverting the whole reference determinant there. It gives exact information before this bound by retaining each primitive conductor projector individually.

For clarity the reference normal matrix has determinant in $F$, up to the row-order sign. Take the multiplicative circulant $M_h=(\sigma_{uv^{-1}}D_{h,V})_{u,v\in G_h}$. Its determinant is the product of the finite eigenvalues. At the study place the normal basis gives an integral unit determinant, also clear from the fact that each character at this $p$-power group is congruent to one and its evaluation has unit augmentation. At the opposite place every primitive factor on the right of (5) has the valuation
$$
                     v_{\bar\pi}(\widehat A_{\pi,V}(\chi))=-c/2 .
$$
The reference factor in the opposite disk is a unit, and $v_{\bar\pi}(\tau_c(\chi))=c/2$: the cyclotomic $p$-power field has a unique $p$-adic valuation, complex conjugation preserves it, and $\tau_c(\chi)\tau_c(\chi^{-1})=\chi(-1)p^c$. The constant eigenvalue on the original side is $1-\eta_{\pi,V}/\bar\pi$, of valuation $-1$ at $\bar\pi$. Thus, in the normalization $v_{\bar\pi}(\bar\pi)=1$,
$$
 v_{\bar\pi}(\det M_h)=-1-
       \frac12\sum_{c=2}^h c\,\varphi(p^{c-1}).                     \tag{7}
$$
In characteristic zero the square-root Fourier estimate gives $|\sigma_uD_{h,V}|\le C_V(p-1)/p^{h/2}$ at every complex embedding. Each circulant row then has Euclidean norm at most $C_V(p-1)/\sqrt p$, since $|G_h|=p^{h-1}$. Hadamard bounds $|\det M_h|$ by the $|G_h|$th power of this last quantity. Formula (7) accounts for the true opposite-place denominator while keeping all old constants. Other finite primes in the inverse normal basis, and possible cancellation in the native derivative in (4), are not determined by (7).


## 补证：An unweighted trace on just the opposite p-isogeny

完整补证原稿见 [来源笔记](../notes/2026-12-10-the-first-ordinary-logarithmic-digit-as-an-unweighted-trace-on-the-single-opposite-p-isogeny.md)。以下保留全部证明正文。

# The first ordinary logarithmic digit as an unweighted trace on one opposite isogeny

Use the original $C=\sigma^d R$, $d=90$, $R=R_C$ on $E_1:y^2=x^3+1$, with rational Néron differential $\omega=dz$, $D=d/\omega$ and $C(0)=0$. Fix a sufficiently large good split prime $p$. Choose the generator $\pi$ at the study place to be the actual arithmetic Frobenius endomorphism of $E_1$ on its reduction over $\mathbf F_p$; $p=\pi\bar\pi$. The finite old multiplier in the ordinary Euler formula is taken with this same generator and $\kappa=\eta_{\pi,C}/\bar\pi$. All reductions and congruences below are at the study place over $\pi$, with $v(p)=1$. Put $\phi=[\bar\pi]$, of degree $p$ and étale there. Let $\psi_\phi$ be the algebraic division function with leading term $\bar\pi z^{1-p}$ and divisor $\phi^*[O]-p[O]$.

For $P\in E_1[\bar\pi]\setminus\{O\}$ put
$$
 s(P)=C_{\bar\pi}(P),\qquad
 B(P)=\frac{D^2\psi_\phi(P)}{2D\psi_\phi(P)} .
$$
These are in the unramified-at-study-place algebra of the opposite ray; $s(P)$ is the algebraic value with the physical conjugate-prime sigma frame. Write $M=\int_{\mathbf Z_p^\times}\log\langle x\rangle/\log(1+p)\,d\nu_{\pi,C}(x)$ for the original normalized logarithmic tangent. Then
$$
 M^p\equiv\kappa^p
 \sum_{P\in E_1[\bar\pi]\setminus\{O\}}
     s(P)\left\{\frac{\bar\pi B(P)^{1-p}-1}{p}
        -\frac{\bar\pi}{d B(P)^p}\frac{DR(P)}{R(P)}\right\}\pmod p .
 \tag{1}
$$
The sum is the full, unweighted finite étale trace. Each first quotient by $p$ is integral on its own. In the second term $s(P)DR(P)/R(P)$ means $\sigma_{\bar\pi}(P)^dDR(P)$, which includes every possible zero on reduction. No choice of generator, Teichmüller representatives, or point on the $p^2$-ray occurs in (1). The formula supplies a necessary congruence for a vanishing tangent and an exact test for a unit tangent.

## The translation character of the étale kernel

Write $J=D\log\psi_\phi$ in the special fibre $E/k$, $k=\overline{\mathbf F}_p$. For a nonzero $T\in\ker\phi$ its translation difference is a constant
$$
                     J(P+T)-J(P)=c_T\ne0.                           \tag{2}
$$
Indeed the divisor of $\tau_T^*\psi_\phi/\psi_\phi$ is $p([O]-[-T])$. This function is not a $p$th power since $[O]-[-T]$ is not principal. Its logarithmic differential has no pole and is nonzero, hence equals $c_T\omega$. The constants are additive in $T$, giving an injective $\mathbf F_p$-linear map on the order-$p$ geometric kernel. The Laurent constant of $J$ at $O$ is zero by parity. At a nonzero simple root of the division function the Laurent constant in the translated odd Néron parameter equals $B(T)$. The simple poles at $O$ and $T$ have equal residues after reduction since $1-p\equiv1$. Thus
$$
              B(T)\equiv c_T\pmod p,\qquad
              B([u]T)\equiv uB(T)\pmod p.                            \tag{3}
$$
The lifts and these quotients are integral: the opposite kernel has good étale reduction and the division function has unit leading coefficient and distinct simple roots there. Arithmetic Frobenius acts on its points by $[\pi]$. Since $J$ is over the residue field of $K$ and $\pi$ acts on the opposite kernel by the integer $\pi\bmod\bar\pi$, equations (2)–(3) imply
$$
                         B(P)^p\equiv\bar\pi B(P)\pmod p.             \tag{4}
$$
Here $\pi\bmod\bar\pi$ equals $\bar\pi\bmod\pi$ in the common prime field. This proves the individual integrality asserted under (1).

## The true relative translation sums

Temporarily work entirely in the special fibre. Use also $s(P)$ for the reduction of the opposite-ray value at any geometric étale $p$-power point. Put
$$
                          r(P)=R(P)^p/\psi_\phi(P)^d\in k(E).
$$
The opposite sigma division and [the exact opposite-ray cylinder identity](../notes/2026-12-10-the-exact-opposite-ray-fourier-transform-of-every-ordinary-cylinder-of-the-original-section.md) yield
$$
 \begin{split}
        s(P)^p&=\sigma_{\bar\pi}(\phi P)^d\,r(P),\\
        \sum_{i\in\mathbf F_p}s(P+iT)&=\kappa^{-1}
                     s\big(([\bar\pi]/[\pi])P\big),\\
        \sum_{i\in\mathbf F_p}r(P+iT)&=\kappa^{-p}R(\phi P).
 \end{split}                                                        \tag{5}
$$
The quotient endomorphism in the middle line is on the geometric étale $p$-primary points, where $[\pi]$ is invertible. For a point of order at least $p^2$ the right generator is the actual parent of the original cylinders. These points suffice: use $[\bar\pi]Q'_{h+1}=[\pi]Q'_h$ and sum the masses over the $p$ children. Opposite-ray Galois equivariance and the rational section $C$ give $s(P)^p=s([\pi]P)$ in the reduction. Raise the middle identity to its $p$th power, cancel $\sigma_{\bar\pi}(\phi P)^d$ by the first identity, and use density of the infinite étale torsion to obtain the last identity of rational functions. The cancellation is made away from finitely many points and then extends as an identity.

Since $Dr=-dJr$, equations (2) and (5) give the exact weighted formula
$$
 \frac{\sum_i i r(P+iT)}{\sum_i r(P+iT)}
     =-\frac{1}{c_T}\left(J(P)+\frac{\bar\pi}{d}
                                        \frac{DR}{R}(\phi P)\right). \tag{6}
$$
Indeed summing $(J(P)+ic_T)r(P+iT)$ differentiates the last sum in (5) with the factor $-1/d$. After multiplication by the denominator this holds at a zero of the parent as well. All the other relative powers can equally be retained. In the truncated invariant Taylor variable $z$ through degree $p-1$ one has
$$
 \sum_{i\in\mathbf F_p}\exp(-dc_T i z)\,r(P+iT)
    =\kappa^{-p}R(\phi P+\bar\pi z)
                   \left(\frac{\psi_\phi(P+z)}{\psi_\phi(P)}\right)^d
                    \pmod {z^p}.                                    \tag{7}
$$
Here $f(P+z)$ denotes $\sum_{j<p} D^jf(P)z^j/j!$. The exponential is truncated at the same degree. Its sign follows from the logarithmic derivative of $r(P+iT+z)$ relative to $r(P+z)$, equal to $-dc_T i$. Coefficient comparison through $p-1$ integrates this constant with no denominator divisible by $p$. The $p$th-power numerator of $r$ contributes only its constant in this truncation. Equation (7) yields the moments of $i^j$ for every $j<p$; only its linear term is used for (1).

## Removing the wild division and the discrete logarithms

Take the true generator $P_2=Q'_2$ of the opposite $p^2$-ray temporarily and put $A=\phi P_2$, $T=[p]P_2=[\pi]A$. Every unit modulo $p^2$ is $n_u(1+p)^i$ with $u\in\mathbf F_p^\times$, $i\in\mathbf F_p$, where $n_u$ is an integral lift of the Teichmüller representative of $u$ modulo $p^2$. Since the reduced normalized logarithm on this class is $i$, the physical measure gives
$$
                M\equiv\kappa^2\sum_{u,i} i\,
                           s([n_u]P_2+[ui]T)\pmod p.                \tag{8}
$$
Reindex $ui$ in each inner sum, take the $p$th power and apply (5)–(6). This gives
$$
 M^p\equiv-\frac{\kappa^p}{c_T}
 \sum_{u\ne0}\frac{s([u]A)}u
     \left(J([n_u]P_2)+\frac{\bar\pi}{d}\frac{DR}{R}([u]A)\right).
 \tag{9}
$$
These equations can be used after multiplying by $s([u]A)$ exactly as specified under (1). For $p\nmid n$ the commutation of $[n]$ and $\phi$ in the two normalized sigma division identities gives
$$
 J([n]P)=n J(P)+\frac{\bar\pi}{n}D\log\psi_n(\phi P)
                                                 \quad\text{in }k(E).
$$
In (9) the term $J(P_2)$ is common to all $u$. Its coefficient vanishes even before reduction:
$$
                 \sum_{u\ne0} s([u]A)=0.
$$
Indeed this is the first-layer mass of all units divided by $\kappa$, using (2) of the Fourier comparison and the fact that $A$ is a generator of the same cyclic group as $Q'_1$. We obtain
$$
 M^p\equiv-\frac{\kappa^p\bar\pi}{c_T}
   \sum_{u\ne0}s([u]A)\left(
       \frac{D\log\psi_{n_u}(A)}{n_u^2}
                +\frac{1}{d n_u}\frac{DR}{R}([u]A)\right)\pmod p.    \tag{10}
$$
The division logarithms in (10) are integral at $A$ because the unit multipliers $n_u$ are prime to $p$ and $A$ remains a nonzero $p$-point on reduction.

There is a mixed-characteristic identity at the simple division roots which removes $n_u$ completely. In the opposite ordinary frame,
$$
        B(P)=-p\zeta_{\bar\pi}(P),\qquad
 \frac{D\log\psi_n(A)}{n^2}=
             \frac{B(A)-n^{-1}B([n]A)}p .                            \tag{11}
$$
For the first identity take the Laurent constant at $P$ of $D\log\psi_\phi=\bar\pi\,\zeta_{\bar\pi}\circ\phi-p\zeta_{\bar\pi}$. The constant at the identity of the first term in its translated parameter is zero. The second identity follows from $D\log\psi_n=n\zeta_{\bar\pi}\circ[n]-n^2\zeta_{\bar\pi}$. Both are algebraic identities, by the torsion division formulas. The term $B(A)/p$ in (10) multiplies the exact zero mass and can be removed before reduction. By (3) and the unramified integral structure,
$$
        n_u^{-1}\equiv B(A)^p/B([u]A)^p \pmod{p^2}.
$$
In fact $B([u]A)/B(A)$ has residue $u$ and its $p$th power agrees with the Teichmüller $n_u$ modulo $p^2$. Thus (10) equals
$$
 \frac{\kappa^p\bar\pi B(A)^p}{p\,c_T}
 \sum_{P\in E_1[\bar\pi]\setminus\{O\}}
    s(P)\left(B(P)^{1-p}
            -\frac{p}{d B(P)^p}\frac{DR(P)}{R(P)}\right)\pmod p.
$$
Use any unit lift of $c_T$ in this expression. By (3)–(4), $B(A)^p\equiv c_T$ as $T=[\pi]A$. The sum in the numerator is divisible by $p$: by (4) its first term is the fixed scalar $\bar\pi^{-1}$ times the zero mass modulo $p$, and the second is integral after removing its displayed factor $p$. Finally subtract the same constant mass before the division by $p$. This proves (1). In particular no regular value of a different theta section at a new auxiliary mark was substituted for the original finite trace. Infinitely many primes with nonzero (1), or a higher nonzero digit when its first digit vanishes, remain to be proved.


## 补证：The native first digit from special-fibre data alone

完整补证原稿见 [来源笔记](../notes/2026-12-10-the-ordinary-native-digit-from-special-fibre-data-and-two-cm-divisions-of-square-root-degree.md)。以下保留全部证明正文。

# The ordinary native digit from special-fibre data and two CM divisions of square-root degree

Fix a sufficiently large ordinary split prime in the notation of [the single opposite-isogeny trace](../notes/2026-12-10-the-first-ordinary-logarithmic-digit-as-an-unweighted-trace-on-the-single-opposite-p-isogeny.md). In particular $p=\pi\bar\pi$ with $[\pi]$ equal to geometric $p$-power Frobenius on the reduction of $E_1:y^2=x^3+1$ (the endomorphism inducing arithmetic Frobenius on its geometric points), $\phi=[\bar\pi]$, and $C=\sigma^{90} R$ is the original coefficient-225 section. Write $d=90$, $D=d/\omega$, $s(P)=C_{\bar\pi}(P)$ for the true opposite-ray value, $B(P)=D^2\psi_\phi(P)/(2D\psi_\phi(P))$, and $\kappa=\eta_{\pi,C}/\bar\pi$. All operations in the final formula below are in characteristic $p$. The earlier trace uses the integral Fermat quotient of $B(P)$. Here a finite integration by parts removes that quotient completely.

The opposite kernel with its zero removed is a single orbit under $\mathbf F_p^\times$. Its quotient $\mathcal A$ by the geometric $\mu_6$ has size $m=(p-1)/6$. Let $G=\mathbf F_p^\times/\mu_6$ act by the scalar group of the opposite kernel. For two CM endomorphisms $a,b\in\mathcal O_K$ of norms prime to $p$ assume the residue of $a/b$ in $G$ is a generator $u$. For a point $P$ representing an element of $\mathcal A$, put
$$
              Y(P)=\frac1m\sum_{i=0}^{m-1} i\,s([u]^iP).
                                                                        \tag{1}
$$
Both $s$ and $Y$ are invariant under $\mu_6$. Since $\sum_{\mathcal A} s=0$ by the zero mass of the original target on the units, one has $Y([u]P)-Y(P)=s(P)$ and $\sum_{\mathcal A}Y=0$. There is no division by $p$.

The true normalized first logarithmic moment $M=\int\log\langle x\rangle/\log(1+p)\,d\nu_{\pi,C}(x)$ satisfies
$$
 M^p=6\kappa^p\sum_{P\in\mathcal A}
   \left[
    \frac{Y([a]P)}{B(P)}
       \left(\frac{D\log\psi_a(P)}{N a}
                           -\frac{D\log\psi_b(P)}{N b}\right)
            -\frac{s(P)}{d B(P)}\frac{DR(P)}{R(P)}
   \right]\quad\text{in the residue field}.                          \tag{2}
$$
The second product is evaluated by cancellation at a zero of the section as in the isogeny trace. The choice of $a,b$ can be made so that $N a,N b\ll\sqrt p$ for every study prime, with an absolute constant. On any set of primes where a fixed scalar $g$ generates $G$ one can take $a=g,b=1$, using a single fixed auxiliary division differential. Formula (2) detects exactly the same unit tangent as the mixed-characteristic trace. It does not compute any Fermat quotient of an integer or of a varying algebraic number.

## Proof of (2)

For any nonzero CM element $a$ used here, $\psi_a(z)=\sigma(az)/\sigma(z)^{Na}$ is an elliptic function with divisor $[a]^*[O]-Na[O]$. If its norm is even then $a$ is divisible by $2$ in this inert quadratic ring and both sigma signs in the quotient are trivial; for odd norm the action on the lattice modulo $2$ is invertible. The exponential multipliers cancel in either case. The leading coefficient $a$ fixes the normalization. In particular $\psi_a$ has nonzero finite value at every nonzero opposite $p$-point after good reduction for $p\nmid Na$.

From $B(P)=-p\zeta_{\bar\pi}(P)$ and the sigma identity one has in characteristic zero
$$
 B([a]P)=\bar a B(P)-\frac p a D\log\psi_a(P).
$$
Write $W(P)=(\bar\pi B(P)^{1-p}-1)/p$ at the study place; its integrality follows from $B(P)^p=\bar\pi B(P)$ in the special fibre. Since $\bar a$ is a unit with residue in the prime field, expansion of the preceding equality gives
$$
 W([a]P)-W(P)\equiv
      \frac{\bar a^{1-p}-1}{p}
            -\frac{D\log\psi_a(P)}{Na\,B(P)}
                                      \pmod p.                        \tag{3}
$$
Here $\bar\pi B(P)^{1-p}=1\bmod p$ and $(1-px)^{1-p}=1-px\bmod p^2$. Formula (3) is used only as a difference of weights. The function $W$ itself is invariant under the six rotations: the division function $\psi_\phi$ is invariant, $B([\epsilon]P)=\epsilon^{-1}B(P)$ in characteristic zero for $\epsilon\in\mu_6$, and $6\mid p-1$. The differential quotients divided by $B$ in (2) likewise descend to $\mathcal A$. On this quotient sum,
$$
 \sum_P s(P)W(P)=
              \sum_P Y([a]P)\big(W([b]P)-W([a]P)\big).
$$
Each constant from (3) multiplies the zero sum of $Y$. In the fixed old term of the previous isogeny trace, $\bar\pi/B(P)^p=1/B(P)$ after reduction. The six representatives in the full kernel make identical contributions. These give (2).

## Actual special-fibre and degree bounds

The opposite values in (1) and (2) need only their reductions. At a nonzero root $P$ of $\psi_\phi$ differentiate $\sigma_{\bar\pi}(\phi(P+z))=\psi_\phi(P+z)\sigma_{\bar\pi}(P+z)^p$ at zero in mixed characteristic. It gives the exact identity
$$
                      \sigma_{\bar\pi}(P)^p
                             =\frac{\bar\pi}{D\psi_\phi(P)} .
$$
The denominator is a unit at the study place. Thus in the finite étale kernel algebra the reductions of $s$ are the unique $p$th roots of $(\bar\pi/D\psi_\phi)^dR^p$. This finite algebra over the perfect residue field is perfect. Every occurrence of $\psi_\phi$ in (2) now needs only its reduction modulo $p$.

Explicitly set $X=x^3$, $H=x^2y$, $L(X)=X^4(X+1)^3=H^6$. Write $\psi_\phi=\bar\pi D_\phi(X)$, with $D_\phi$ monic of degree $m$. Indeed the $p-1$ nonzero simple roots form free orbits of $\mu_6$, their divisor is that of the function up to its pole at $O$, and $X$ has pole order six. All roots avoid $E[2]\cup E[\sqrt{-3}]$. Then in the degree-$m$ reduced étale algebra one computes
$$
 b(X)=3\,\frac{D_\phi''}{D_\phi'}+\frac{7X+4}{2X(X+1)},\qquad
 B(P)=H(P)b(X),\qquad
 s(P)^p=\frac{R(X)^p}{6^{90}L(X)^{15}D_\phi'(X)^{90}}.              \tag{4}
$$
The expression for $B$ follows from $DX=6H$ and $D^2X=6x(7X+4)$. For each auxiliary multiplier $a$, $(D\log\psi_a)/H$ is rational in $X$ by the six rotations, and $DR/(HR)=6R'(X)/R(X)$. Thus every entry of (2) is obtained on this one reduced degree-$m$ algebra, including the reindexing in (1).

To obtain the uniform auxiliary degree bound, prescribe any generator $\bar u$ of $G$ and lift it to a nonzero class in $\mathcal O_K/(\bar\pi)$. In $\mathcal O_K^2$ the subgroup $a-\bar u b\in(\bar\pi)$ has index $p$. Viewed in $\mathbf C^2$, its covolume is a fixed constant times $p$. Minkowski's convex body theorem on a product of complex disks yields a nonzero pair with $|a|,|b|\le C p^{1/4}$. If one entry vanished, the other would be a nonzero multiple of $\bar\pi$ and have absolute value at least $\sqrt p$, impossible for large $p$. Neither is divisible by a prime over $p$ for the same reason. Hence the prescribed residue is represented by $a/b$, with both isogeny degrees at most $C^2\sqrt p$. The poles of each logarithmic division differential are supported on the corresponding kernel, whose degree is exactly the indicated norm. This does not assume a fixed integer is a primitive root for infinitely many primes.

There is also a version for a collection of fixed multipliers $g_i$ whose residues jointly generate $G$ at a particular $p$. Over the residue field, the group algebra of $G$ is semisimple as $p\nmid m$. Its augmentation ideal is the sum of the ideals $(\sigma_{g_i}-1)$. The trace-zero function $s$ on the $G$-torsor can therefore be written $\sum_i (\sigma_{g_i}-1)Y_i$, with each $Y_i$ having mean zero (subtract its constant mean). These are finite linear equations over the residue field of the marked points. Substitution in the proof of (2) replaces its auxiliary term by the sum of $Y_i([g_i]P)\,D\log\psi_{g_i}(P)/(Ng_i B(P))$. This alternative keeps the actual shifts and all their old multipliers without postulating joint generation on an unspecified prime set.

## The fixed correspondence when an integer generates the quotient

For $u=g$ a fixed positive integer, the iteration in (1) uses only the reductions of fixed algebraic maps. In the original $E_1$ variable let $U=s(P)$, $L_0=B(P)$ modulo $p$ and let $Y$ have mean zero on the orbit. The updates are
$$
  P\longmapsto[g]P,\qquad L_0\longmapsto g L_0,\qquad
  U\longmapsto U^{g^2}\frac{\psi_g(P)^d R([g]P)}{R(P)^{g^2}},
       \qquad Y\longmapsto Y+U .
$$
The third identity is the genuine sigma multiplication law, with the section values understood in their line frames at their zeros. Summing the increments $(Y+U)D\log\psi_g(P)/(g^2L_0)-U D\log R(P)/(dL_0)$ gives the scalar in (2). The sum of $U$ is zero; this is what makes the $Y$ update periodic. When tracking the base point itself and $L_0$ one can run the full $p-1$ steps, which repeats each invariant contribution six times. This representation keeps the prescribed opposite $p$-torsion initial data. The remaining assertion needed for infinitely many primes is a nonzero return of this particular marked sum, or detection by a later native logarithmic digit.
