# R4356 — The first nonzero reference digit is the full cubic Hecke congruence length minus one integral adjoint CM jet

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-the-first-nonzero-reference-digit-is-the-full-cubic-hecke-congruence-length-minus-one-integral-adjoint-cm-jet.md)。以下保留全部证明正文。

# The first nonzero reference digit is the full cubic Hecke congruence length minus one integral adjoint CM jet

Take the two cubic weights $r=i(p+1)/3$, $i=1,2$, the old characters $\nu,\eta=\bar\nu$ with $\eta$ the rank-zero reference, and the primes of the [eight-twist theorem](../notes/2026-12-14-eight-cubic-twist-selmer-groups-vanish-at-the-varying-inert-prime-and-the-same-physical-fermat-angle-has-a-unit-constant.md). The old active $q$ is $19$ or $37$. Use the true old rows $W_\alpha$ of the [primitive Rankin formula](../notes/2026-12-14-the-primitive-depth-two-rankin-trace-of-the-actual-rubin-high-angle-and-its-unit-companion-has-a-single-integral-outer-norm-shell.md) and the common primitive integral functional of the [good-level comparison](../notes/2026-12-14-the-actual-inert-rubin-quotient-is-one-common-old-betti-functional-on-two-entirely-good-level-hecke-rows-at-every-precision.md). Normalize $v_p(p)=1$.

Let $\omega,\eta_0$ be fixed algebraic CM eigenvectors in the de Rham cohomology of the conductor-$27$ Fermat curve $E_0$, in the Hodge line and the opposite line respectively, with unit cup product outside a fixed finite set. The symbol $\eta_0$ denotes a differential class; $\eta$ denotes the old rank-zero color. In a common homology marking the two periods on a cycle $\lambda\in\mathcal O_K$ are $\Omega\lambda$ and $\Omega' \bar\lambda$. Put $c_0=\Omega'/\Omega$. Define
$$
       \mathcal A_r={c_0^{\,r-1}\over\Omega^2}
                      L(\bar D^{\,2r},r+1),\qquad
       d_r=v_p(\mathcal A_r).
$$
This is a nonzero algebraic CM Taylor coefficient up to an algebraic unit at every sufficiently large $p$. In particular $d_r\ge0$. Take the Hecke block of $g=\theta(D^r)$ at its *minimal* tame level, and write its reduced order as $\mathcal O[T_p]=\mathcal O[X]/(XQ_g(X))$ as in the [single-operator theorem](../notes/2026-12-14-the-single-hecke-operator-at-the-study-prime-generates-the-entire-integral-eigenvalue-order-at-both-cubic-fermat-weights.md). Write $c_r=v_p(Q_g(0))$. Then the first nonzero digit of the reference has exact depth
$$
                 v_p\big(\ell_g(p^r W_\eta)\big)=c_r-d_r.             \tag{1}
$$
Both $c_r$ and $d_r$ are independent of $q$ and of the choice of reference color at that cubic weight. In particular $0\le d_r\le c_r$. Whenever the corresponding coefficient of the real cubic fundamental unit is nonzero modulo $p$, the [two integral Hecke tangent criteria](../notes/2026-12-14-the-two-crystalline-fermat-hecke-tangents-read-opposite-coefficients-of-the-same-real-cubic-fundamental-unit.md) give $c_r=0$. At every such weight the entire reference return $U_p^2(\theta(D^{pr-1}\nu)E_N)$ is nonzero modulo $p$ and its specified old $g$-functional is a unit. Its filtration is exactly $r+1$ by the [two weight drops](../notes/2026-12-14-the-first-hecke-extraction-of-the-genuine-rankin-row-has-exact-filtration-p-plus-r-before-the-return-to-the-cubic-hecke-weight.md).

## The scale on the odd isogeny shell

Here it matters to keep the absolute transverse scale that cancels in the original ratio of the two colors. Put $m=r-1$. Take the integral CM and cup-dual horizontal basis at the fixed origin in the [odd first-orbit Taylor comparison](../notes/2026-12-14-every-negative-rubin-weight-on-one-inert-cm-orbit-and-the-first-wrapped-carry-in-its-genuine-high-toric-derivatives.md). Its generators at the origin differ from $\omega,\eta_0$ by fixed algebraic scalars, or by units at $p$ if the integral horizontal gauges are normalized locally. The Frobenius pullback of these two directions has the form
$$
                        \omega_H\longmapsto p u\,\eta_0,\qquad
                    \eta_H\longmapsto v\,\omega,\qquad u,v\text{ units}.     \tag{2}
$$
Indeed Frobenius interchanges the two CM eigenspaces at an inert prime, maps the Hodge generator into $pH^1_{\rm cris}$ at the fixed CM lift, and has determinant $p$ times a unit on the integral rank-two lattice. This proves the individual valuations in (2). Semilinearity uses the Frobenius twist of the target basis; the source is on the original fixed curve.

For an actual first quotient $\phi:E_0\to E_t$, choose an algebraic rational de Rham basis on $E_t$ pulling back exactly to $\omega,\eta_0$. At that point its first vector is Hodge. Extend horizontally in the two formal gauges when taking a jet. The transported vectors have complex periods $\Omega\lambda/p,\Omega'\bar\lambda/p$ on the line lattice $L_t$ of the first-orbit comparison: in the marking $\mathbf C/\mathcal O_K\to\mathbf C/L_t$, the isogeny is $z\mapsto pz$. Measuring the ratio of the two horizontal coordinates in this *pullback-normalized* basis therefore gives the weight-one lattice expression with factor $p/\Omega$ and deforming denominator $\lambda+c_0 z\bar\lambda$.

On the crystalline side the horizontal target Hodge vector has coordinates $a,b$ with $a=0$ on the odd shell. The evaluated weight-one section used there is $bH_\eta$, i.e. the section in the Hodge frame divided by $b$. Thus (2) gives its pullback as
$$
             v\,\omega+p u\, w\,\eta_0,\qquad w=a/b .
$$
The equality of transports at these actual isogenies is the one in the odd first-orbit comparison: they reduce to the same relative Frobenius, and the comparison on the rational horizontal crystal identifies their pullback matrices in the fixed frames. Consequently the analytic parameter $z$ just defined, when expressed in the physical $w$ gauge, is $(pu/v)w$; the remaining weight-one frame scalar is a unit. This is a change of two algebraic de Rham jet framings after embedding at $p$. It does not compare the absolute values of a complex period and a $p$-adic period separately.

Take the $m$th Taylor coefficient and the genuine cubic angular sum on that shell. The algebraic reading in the pullback-normalized gauge is, up to the constant old labeling units,
$$
        {p\over\Omega}(-c_0)^m
               L_{Np}(\bar D^{\,2r-1}\eta\bar\kappa_p^i,r).
$$
This follows from the lattice expansion in the first-orbit comparison, since the divided Taylor coefficient of a reciprocal linear denominator is its $m$th power coefficient, with no factorial. The physical reading has the additional scalar $(pu/v)^m$ times a unit. The angular sum versus its average costs $p+1$, a unit, and the old primitive corrections are units by the same comparison. Its exact valuation is $r/(p+1)=i/3$ on the reference. In particular, using the primitive high value,
$$
      v_p\left({p^r c_0^m\over\Omega}
                 L(\bar D^{\,2r-1}\eta\bar\kappa_p^i,r)\right)=i/3.       \tag{3}
$$
The numbers inside the valuations are algebraic after the prescribed CM period normalization. For the other factor of the Rankin product the exponent of $p$ in the actual Fermat twist is $i$:
$$
              v_p\left(L(D\eta\bar\kappa_p^i,1)/\Omega\right)=-i/3.       \tag{4}
$$
Indeed its real period is the fixed Fermat period times $(q^a p^i)^{-1/3}$, and its normalized central value is a unit. The reference normalization in (3) depends on a first-shell isogeny of degree $p$; the curve in (4) is the low partner of the Rankin factorization. This accounts for the two opposite fractional parts.

## The integral denominator and the self-pairing

The old character $\bar\epsilon^{2r}$ is nontrivial of order three, since $r\not\equiv0\bmod3$. Form the weight-two Eisenstein row on the full old level by weighting the nonzero residue classes prime to $(3)$ by this character of the specified class. Its value and its deformation can be written as the corresponding sums of Weierstrass $\wp$-values at the old marked points: the common weight-two regularization term cancels because the sum of the character is zero. Thus this fixed choice among two rows is regular and integral at the fixed CM elliptic curve for every sufficiently large $p$. In the pullback-free original CM frame with deformation periods $\Omega(\lambda+c_0 z\bar\lambda)$, its $m$th Taylor coefficient is
$$
        (-1)^m(m+1){c_0^m\over\Omega^2}
            \sum_{\lambda}^{\mathrm{reg}}
                     {\bar\epsilon(\lambda)^{2r}\bar\lambda^{m}
                                  \over 6\lambda^{m+2}}
          =(-1)^m r\,\mathcal A_r.                                     \tag{5}
$$
In this display the scalar $c_0^m/\Omega^2$ multiplies the unscaled lattice sum; the latter is exactly $L(\bar D^{2r},r+1)$. The regularization can equivalently be taken by inserting $|N\lambda|^{-s}$ and continuing to zero, or by differentiating the algebraic old $\wp$ combination. The continued angular series is regular there. The factor $6$ counts ideal generators.

The divided coefficients of this horizontal Taylor expansion are integral through degree $m<p$. To verify it, on the smooth fine old curve at $E_0$ choose an integral étale parameter and a local integral de Rham frame. The Gauss–Manin connection is regular there; recursively solving for the two horizontal vectors to degree $m$ divides only by $1,\ldots,m$. The change to the Hodge-ratio coordinate in this frame has unit linear term by Kodaira–Spencer and the integral cup basis. Its inverse and the accompanying Hodge rescaling are integral to the same degree. This proves $d_r\ge0$, since $r$ is a $p$-unit. Nonvanishing also follows from the self-pairing of $g$ below.

Write $\lambda_g(H)=\langle g,H\rangle_N/\langle g,g\rangle_N$ for the *unscaled* functional. For fixed $N$ the unfolding of the weight-zero Eisenstein series at infinity against $|g|^2$ gives
$$
 {\langle g,g\rangle_N\over {\rm vol}(\Gamma_0(N)\backslash\mathfrak h)}
   ={\Gamma(r+1)\over (4\pi)^{r+1}}
           {\rm Res}_{s=1}\sum_{n\ge1}{|a_n(g)|^2\over n^{r+s}} .
$$
The volume comes from the residue of the Eisenstein series with incoming constant one. The unramified factor of the latter Dirichlet series is that of
$\zeta(s)L(\epsilon_K,s)L((\bar D/D)^r,s)/\zeta(2s)$. At $3$ the inducing characters of $g$ have nontrivial opposite cubic restrictions, so the local standard and induced ratio factors are trivial, and the residue needs only a fixed rational correction at $3$ for the zeta factors. At $s=1$ the induced ratio value is $L(\bar D^{2r},r+1)$.

Likewise the primitive form $h$ in the Rankin row has no $p$-local factor, and the tensor product with the spherical $g$ has none. The good Dirichlet-factor correction when solving for the single-index Rankin series in terms of the two true primitive values is
$$
            L^{(p)}(\epsilon_K,1)^{-1}
                     ={p\over p+1}L(\epsilon_K,1)^{-1}.
$$
It cancels the factor $(p+1)/p$ from the Eisenstein trace formula. At the active split $q$ the representation of $h$ has both inducing characters ramified, so the correction there is only a fixed rational factor from $L_q(\epsilon_K,1)$. At $3$ all required high and low factors are trivial and the Rankin single-index factor is one since $a_{3n}(g)=0$. These statements use primitive values; the previously depleted versions cost only units. Combining the two unfoldings leaves
$$
 \lambda_g(p^r W_\eta)
  =C_{N,q,r}\,p^r\,{ L(\bar D^{\,2r-1}\eta\bar\kappa_p^i,r)
                           L(D\eta\bar\kappa_p^i,1)
                         \over L(\bar D^{2r},r+1)},                      \tag{6}
$$
where $C_{N,q,r}$ is a $p$-unit rational scalar for all sufficiently large study primes. Indeed the archimedean ratio is
$4\pi\zeta(2)/(r\,{\rm vol}(\Gamma_0(N)\backslash\mathfrak h)L(\epsilon_K,1)^2)$, up to the just-listed old rational factors; the volume is a fixed rational times $\pi$, $L(\epsilon_K,1)=\pi/(3\sqrt3)$ and $r<p$. This calculation keeps the incomplete Dirichlet factor at $p$, where losing a single power would give an incorrect reference digit. Equations (3)–(6) prove
$$
                       v_p(\lambda_g(p^r W_\eta))=-d_r.                 \tag{7}
$$

## The primitive coefficient lattice

At these two weights the conductor of $D^r$ at $3$ is $(3)$: its finite cubic restriction is nontrivial on the order-three subgroup modulo $(3)$, and is trivial on $1+(3)$. The rational primitive level of $g$ is therefore $N_g=3N_{K/\mathbf Q}(3)=27$. Its inertia restriction at $3$ is absolutely irreducible. Over $K_3$ the two characters have distinct inverse cubic restrictions; an element of rational inertia mapping nontrivially to the ramified quadratic extension interchanges them. Their finite inertia image has order prime to every sufficiently large study prime. Hence reduction preserves absolute irreducibility on inertia and its Artin conductor (the ranks of invariants in every ramification subgroup are preserved by averaging). In particular the residual local conductor exponent is three.

All characteristic-zero competitors with this residual system at level $27$ have full new level there, since reduction cannot increase Artin conductor. One can also see this locally: residual inertia irreducibility forces irreducible inertial type in characteristic zero and zero monodromy; all can be compared on a finite inertia quotient for the conductor inequality. Their standard local factor at $3$ is one, so $U_3=0$ on the whole block. Thus the complete Hecke order of this minimal-level block equals the reduced good order together with $T_p$ of the single-operator theorem; there are no repeated old copies. Use the theorem with old set $\{3\}$.

On the usual $p$-integral Fourier lattice, the full Hecke algebra is in perfect duality with cusp forms by $H\mapsto[t\mapsto a_1(tH)]$. For completeness this is an isomorphism over the fraction field by the independent normalized eigenforms of the block, and over the DVR by $a_1(T_nH)=a_n(H)$ and the defining integral Fourier lattice. The integral Hecke idempotent projecting to this entire local block causes no denominator. In its monogenic presentation the projector to the characteristic-zero $g$-line is $Q_g(X)/Q_g(0)$. The coefficient at $g$ there is precisely $\lambda_g$ on the minimal level by Hecke orthogonality. The element $Q_g(X)$ is primitive in the integral order: it is monic of degree one less than the monic defining polynomial. Full Hecke duality now shows that $Q_g(0)\lambda_g$ is integral and primitive. On the common old level $N$, pull back and divide the adjoint trace by the level index to obtain the same normalization up to a unit. That index is fixed and a $p$-unit for large $p$, the trace preserves the integral lattices by the good integral models, and the old inclusion sections the normalized trace. This proves (1) from (7).

In particular the original and reference raw readings have the same *known* lower normalization: an original central order of at least four forces
$$
     v_p\big(\ell_g(p^rW_\nu)\big)\ \ge\ c_r-d_r+4 .
$$
There is no unconditional assertion here that $c_r=0$ at infinitely many study primes, nor that the original functional has valuation less than this bound when $c_r=0$. Formula (1) determines the offset at which that arithmetic comparison must be made.
