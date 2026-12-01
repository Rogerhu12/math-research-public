# The actual one-sided Petersson norm and the two omitted Katz Euler factors

**已证明。** 在类数一的分裂辅助素数构造中，对同一个高权目标保留指定的单侧旧标，包含平凡角色。其归一化 Petersson 范数在辅助素数 $q$ 的完整有理质量为 $q/(q+1)$，在 $7,137$ 处另有固定质量。以分裂研究素数处的 $K=\mathbf Q(\sqrt{-7})$ 的 Katz 测度可统一读出目标范数。两条删去的 Euler 因子、两个 $p$ 因子、阶乘及两种体积规范均可明列。固定增广的估值与 $v_p(q-1)$ 无关。这里计算的是目标范数；原曲线 $f_\kappa$ 的全局 Shimizu 归一化与指定带标边的投影仍须另作比较。

### The normalized classical scalar

Use the [two split single-prime rays](R1082-a-split-regular-ring-prime-and-two-single-prime-theta-characters-for-the-class-number-one-input.md). Put $r=137$, $D=7$, $k=\kappa+1$ and $q\mathcal O_K=\mathfrak l\bar{\mathfrak l}$. The order-four character $\nu$ has conductor $r\mathcal O_K$ and $\nu^2=\gamma=\chi_r\circ N$. Let $\chi$ be the classical algebraic character defining the high-weight target, with its unramified weight part of infinity type $(k-1,0)$, finite fixed part $\nu$ and variable single-prime part $\rho_+$. Write $g$ for its theta series with ideals divisible by $\mathfrak l$ excluded, **also at the trivial specialization** of $\rho_+$. It has first Fourier coefficient one. Characters at the two unramified primes above $p$ are included in this series. Let $\delta=\chi/\chi^c$. This ratio is unitary at complex places. Denote by $L_K^{(rq)}(s,\delta)$ the Hecke $L$-function omitting both primes above $q$ and both primes above $r$. Conjugating the sum over ideals interchanges $\delta$ and $\delta^{-1}$.

Choose any determinant-one classical congruence group for $g$ with its usual cusp at infinity of width one; the nebentype is unitary. Take the Petersson product with the classical index normalization
$$
  B(g)=\frac1{[\mathrm{PSL}_2(\mathbf Z):\bar\Gamma]}
           \int_{\bar\Gamma\backslash\mathfrak H}|g(z)|^2y^k\,\frac{dx\,dy}{y^2}.
$$
Use the image group in $\mathrm{PSL}_2$, so no factor is introduced by ineffective central elements. Passing from this normalization to hyperbolic probability integral multiplies by $3/\pi$, and passing to the unnormalized integral multiplies by the displayed index. The following formula holds as an equality of positive real numbers:
$$
 B(g)=\frac{2}{\sqrt7}\,\frac{\Gamma(k)}{4^k\pi^k}
   \frac7{8}\frac{r-1}{r+1}\frac q{q+1}\,
            L_K^{(rq)}(1,\delta).                                      \tag{1}
$$

Indeed put $D_g(s)=\sum |a_n(g)|^2 n^{-(s+k-1)}$. Unfolding the Eisenstein series of the cusp $\infty$ gives $\Gamma(s+k-1)(4\pi)^{-(s+k-1)}D_g(s)$. Its residue at $1$ on the integral side is the probability Petersson integral, since the cusp has width one and the Eisenstein residue is the reciprocal of the hyperbolic volume. Multiply this equality of residues by $\pi/3$. For an unramified prime $v$ the Euler factor of $D_g(s)/\zeta(s)$ is the Euler factor of
$$
 L(s,\chi_K)L_K(s,\delta)/\zeta(2s).
$$
This follows by summing the squares of the complete homogeneous polynomials in the two unitary Satake values. It applies at $p$ in (1).

Write $X=v^{-s}$. At $q$ the true sequence $a_{q^j}/q^{j(k-1)/2}$ is one unitary Satake value raised to $j$. Its square-absolute-value series is $(1-X)^{-1}$ for every specialization, including the $q$-stabilized trivial ray. Thus $D_{g,q}/\zeta_q=1$. The local factor of $L(s,\chi_K)L_K^{(rq)}(s,\delta)/\zeta(2s)$ is $1+X$ because $q$ splits. The correction is $(1+X)^{-1}$.

At $r$ both inducing characters ramify, and the actual theta sum has zero coefficients at every positive power of $r$. Thus the ratio to $\zeta_r$ is $1-X$ and the correction is $(1-X)/(1+X)$. At $7$ the unique prime of $K$ is fixed by $c$ and unramified for $\chi$. The unitary sequence again has square-absolute-value one, whereas $\delta$ has value one at that prime. The factor for $\chi_K$ is absent. The remaining denominator $\zeta_7(2s)$ leaves $1+X$, so the correction is $(1+X)^{-1}$. These exhaust the exceptional primes. Finally $L(1,\chi_K)=\pi/\sqrt7$, from class number one and the two roots of unity, and $\zeta(2)=\pi^2/6$. Substitution gives (1). Normalizing by a varying subgroup index a second time would change the result, in particular on a diamond cover of order divisible by $p$.

### The integral measure and its specified augmentation

Take the ordinary CM type of $K$ at $p$, choosing the embedding for which the weight type of $\Psi=\delta N$ is $(k,2-k)$; equivalently conjugate $\delta$ throughout if needed. Then $L_K^{(rq)}(0,\Psi^{-1})=L_K^{(rq)}(1,\delta)$ by conjugation. Put $C_q=(7/8)((r-1)/(r+1))(q/(q+1))$. With the fixed CM periods $\Omega,\Omega_p$ and the factors $\mathbf e,\mathbf f$ of the Katz interpolation formula, we obtain
$$
  \mathbf e(\Psi)\mathbf f(\Psi)\,B(g)
      \left(\frac{\pi\Omega_p}{\Omega}\right)^{2k-2}
     =\frac{2 C_q}{4^k\sqrt7}\,\mathcal L_{K,rq}(\Psi).              \tag{2}
$$
Here $\mathcal L_{K,rq}$ uses the imprimitive complex $L$-function of conductor modulus $rq\mathcal O_K$. The identity is in the usual algebraic comparison of periods. Indeed its interpolating archimedean term is precisely $(k-1)!\pi^{k-2}$, and multiplying (1) by $(\pi\Omega_p/\Omega)^{2k-2}$ gives this term times the displayed rational algebraic multiplier. This accounts for the entire factorial. The remaining factor $\mathbf f(\Psi)$ is an explicit power of $2$ and $\sqrt7$ in this normalization and is a $p$-unit. The two $p$ Euler factors have the exact form
$$
 \mathbf e(\Psi)=(1-\delta(\mathfrak p))\,
                     (1-\delta(\mathfrak p)/p).
$$
In the chosen classical branch $\delta(\mathfrak p)$ has valuation $k-1$, so these factors are units at the weights under consideration, where $k>2$. No substitution of the finite weight-one $p$-Euler factors into this high-weight expression is used. A separate ordinary $p$-stabilization of a classical triple uses its actual local test vector; (2) normalizes the underlying $p$-unramified target.

Katz interpolation in the displayed period convention is formula (46) of Darmon--Lauder--Rotger, with the imprimitive ideal and the $p$ factors defined immediately thereafter; see also their (47), Lemmas 3.7--3.8 and the proof of (55). Integrality on the whole tame ray group, before taking the specified finite $p$-quotient, is the measure construction in Hida--Tilouine, Theorem II and section 4, or the imaginary quadratic construction of de Shalit, II.4.14. Use one fixed ordinary CM curve, differential and $p$-level throughout. Push the integral measure forward by the $p$-adic avatar of the fixed norm and anticyclotomic weight character, the fixed $\gamma$ and the group-valued ratio $\rho_+/\rho_+^c$. The resulting element on the finite cyclic quotient and the weight branch evaluates to the right-hand Katz values. This pushforward uses no division by the order of the quotient. The factor $q/(q+1)$ and the remaining tame multipliers in (2) have valuation zero for the prescribed $p>137$ and $q\equiv1\bmod p$.

At trivial ray, changing from conductor modulus $r$ to $rq$ multiplies the fixed-weight Katz value by
$$
    \prod_{\mathfrak v=\mathfrak l,\bar{\mathfrak l}}
       (1-\delta_0^{-1}(\mathfrak v)/q),                            \tag{3}
$$
where $\delta_0$ omits the variable ray. This holds first at every interpolating weight and then on the branch by continuity (the factors at $q\ne p$ are analytic). At the limiting weight one these two factors are both $1+q^{-1}$ because $\delta_0=\gamma$ and $\chi_r(q)=-1$. At large approximating weights both are units, uniformly in the allowed $q$: on split study-prime units the weight power reduces to one modulo $p$ as $\kappa$ is a multiple of $p^2-1$. Thus the full normalized augmentation valuation is exactly that of the fixed Katz value on its weight branch, up to units, even though $p^a\mid q-1$.

At the limiting weight the fixed Katz value is nonzero. The Katz functional equation takes $\gamma N$ to $\gamma$. The $p$-adic Kronecker limit formula has nonzero Euler factors since $\gamma(\mathfrak p)=\gamma(\bar{\mathfrak p})=-1$. Its elliptic-unit factor is a nonzero rational multiple in the one-dimensional $\gamma$-unit space of $K(\sqrt{137})$ of the logarithm of a real quadratic unit of infinite order. To see nontriviality of the unit, the complex second Kronecker limit formula on this nontrivial ray-character line gives a nonzero archimedean logarithm, since
$$ L'_K(0,\gamma)=L'(0,\chi_{137})L(0,\chi_{-959})\ne0.$$
The conductors at $137$ in $K$ are both primitive here. The two Dirichlet factors are nonzero by their functional equations and the nonvanishing at one. The $\gamma$-component of the group of units has rank one by Dirichlet's theorem (the real quadratic subfield already supplies the rank). Nontrivial archimedean logarithm implies nontorsion, and a nontorsion algebraic unit has nonzero $p$-adic logarithm in its fixed local field. Consequently the fixed augmentation has a finite, eventually constant valuation along the approaching weights. On a first jet of exact zero augmentation only that constant coefficient acts. Division of a congruence then costs its actual valuation: for a reading modulo $p^b$ retain that many additional digits both in $a$ and in the comparison precision. This is coefficientwise estimation in the integral, torsion first jet.

The computation concerns the CM target over $K$, which is split at $p$. The Gaussian weight-$\kappa$ input is supersingular there. Its Shimizu scalar, the lifts of the two binary test vectors, the archimedean comparison on the toric output and the actual $p$ stabilization in the global trilinear form are separate. Nonvanishing of the angular first moment does not follow from (1)--(3).

Primary sources: [Darmon--Lauder--Rotger, formulas (46), (47), (53) and Lemmas 3.7--3.8](https://web.mat.upc.edu/victor.rotger/docs/DLR1.pdf); [Hida--Tilouine, Theorem II and section 4](https://www.numdam.org/item/10.24033/asens.1671.pdf).