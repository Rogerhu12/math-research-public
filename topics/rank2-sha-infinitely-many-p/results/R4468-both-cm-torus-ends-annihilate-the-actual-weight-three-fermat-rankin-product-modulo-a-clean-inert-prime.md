# R4468 — Both CM torus ends annihilate the actual weight-three Fermat Rankin product modulo a clean inert prime

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-both-cm-torus-ends-annihilate-the-actual-weight-three-fermat-rankin-product-modulo-a-clean-inert-prime.md)。以下保留全部证明正文。

# Both CM torus ends annihilate the actual weight-three Fermat Rankin product modulo a clean inert prime

Let $K=\mathbf Q(\sqrt{-3})$, $q=19$ or $37$, and let $p$ be a sufficiently large inert prime. Use the fixed CM character $D$ of the conductor-$27$ curve, the cubic character $\nu$ giving the rank-two Fermat curve, and the quadratic character $\epsilon$ of $K$. Put
$$
 f=\theta(D\nu^{-1}),\qquad w=\theta(\nu),\qquad W=\theta_K(1),\qquad \sigma=\operatorname{Ind}_K^{\mathbf Q}\nu .
$$
The first coefficients of these forms are one, and $W$ has constant $1/6$. Work at the indicated old markings. The clean hypothesis is the unit condition in [the fixed-weight ordinary cotangent theorem](../notes/2026-12-14-the-fixed-weight-ordinary-cotangent-at-the-two-fermat-artin-refinements-and-an-exact-fourier-coefficient-of-the-supersingular-lift.md). Its consequence used here is that the entire tame-minimal, good-$\sigma$-primary weight-$p$ cusp space has dimension two. For a tame integer $k$ write $V_kF(Q)=F(Q^k)$.

**Theorem.** Let $u$ be a fixed nonzero Eisenstein integer supported at $3,q$. On the actual integral Fourier expansion, the good-$\omega_{\mathrm{cyc}}\sigma$-primary projection of
$$
                             H_u=f\,V_{pN u}W
$$
vanishes modulo $p$ under the clean hypothesis. The level is the fixed common old level supported at $3,q$ for this product, with its indicated Iwahori level at $p$, and with the good operators taken away from $3qp$. This applies in particular to
$$
 W^\#=\frac{V_9(V_{q^2}W-q^{-1}V_qW)}{1-q^{-1}},\qquad H^\#=f V_pW^\# .
$$
Indeed $9q^2=N(3q)$ and $9q=N(3\lambda)$ for a generator $\lambda$ of either prime over $q$. The result holds before passing to the individual Steinberg eigenlines. All tame traces of this already projected vector have the same vanishing. The integral old comparison in the final section then gives $\Xi=0$ on the actual original clean first-residue test.

### The fixed two-sided toric phase

Write $D((a))\nu^{-1}((a))=s(a)a$ on integral generators prime to the old conductor, extending $s$ by zero at nonunits there. Thus $s$ is a finite character, with values in $\mu_6$ on units. It includes the old part of $D$ at $3$. On an ordinary ideal generator the unitary Hecke character is $d\nu^{-1}$, $d=D/\sqrt N$. Its finite idelic character on old local units is $s^{-1}$. This reciprocal convention follows by applying the product of its local characters to a diagonal generator; its archimedean factor there is the inverse of $a/|a|$.

Let $X$ be a sufficiently fine fixed full old modular curve with components, using the Hodge bundle $\omega_X$. At the CM curve take a full old frame, an invariant algebraic differential $\alpha$ on which $a\in\mathcal O_K$ acts as $a$, and any fixed finite adelic translate of the old frame. At an integral old translate $g$, consider evaluation of a modular form of weight one by the finite sum
$$
             D_g(v)=\sum_t s(t)^{-1} v(E,tg,\alpha).                    \tag{1}
$$
Here $t$ ranges through old local CM units modulo a common principal open; taking a finer common marking and normalized Haar measure only changes the displayed sum by the explicit index. The same formula with changed CM lattice and transported differential is used for a nonintegral finite translate. Its vanishing is unaffected by the normalization. The cube colors at $q$ occur in (1) even though the elliptic curve used for evaluation is the same across the integral markings.

For every vector of the complex automorphic representation of $w$ with a holomorphic weight-one vector at infinity, (1) is zero. Indeed this is the CM toric period with character $d\nu^{-1}$ on the split quaternion algebra. Class number one allows finite ideles to be represented by local units modulo $K^\times$. The archimedean torus integral reads the holomorphic weight-one coefficient with the chosen CM embedding. For a unit $e\in\mu_6$ changing the marking by $e$ multiplies the evaluation by $e^{-1}$ and $s(e)^{-1}=e$. The central unit factor also agrees since the restriction of the Hecke character to rational ideles is $\epsilon$. Equivalently one obtains (1) by transporting each CM differential from the marked lattice in the adelic period. Dividing by its common nonzero CM period gives its algebraic form. Waldspurger's global toric period identity factors the central value here as
$$
 L_K(1/2,d\nu^{-1}\nu)\ L_K(1/2,d\nu^{-1}\nu^{-1})
                       =L_K(1/2,d)L_K(1/2,d\nu)=0.                    \tag{2}
$$
The last factor is the original zero central value of the rank-two Fermat twist. The zero holds for every tame translate, including a vector on a finer level. The general period identity is [Cai–Shu–Tian, §2, (2-1), p. 2543](https://msp.org/ant/2014/8-10/ant-v8-n10-p05-p.pdf). It applies to a cuspidal representation and an arbitrary compatible torus character. The inference of zero does not need a nonvanishing local test-vector assertion. At an inert place the relevant weights on old units satisfy $s(t)^p=s(t)^{-1}$. In particular the reduction of the opposite endpoint has the further identity
$$
        \sum_t s(t)\,\bar v(E,tg,\alpha)^p = D_g(\bar v)^p.            \tag{3}
$$
All evaluations here have their actual old marking. One can pass to an unramified extension to accommodate their residue fields.

There is also a fixed meromorphic realization of (1). On one fixed fine $X$, choose a polynomial in good Hecke operators which is one on the characteristic-zero $\sigma$-isotypic space of $M_1(X)$ and zero on every other isotypic space, including the Eisenstein space. Such operators exist away from any fixed set: the good operators on cuspidal forms at fixed weight and level are semisimple in characteristic zero, and the Eisenstein eigenpackets are distinguished from $\sigma$ by irreducibility. If needed, powers of separating factors remove generalized Eisenstein eigenspaces. Moving the operator by transpose to (1) leaves a finite distribution $D_g^0$ on CM points, possibly with finitely many new CM isogeny translates. It agrees with (1) on its Artin-primary geometric section after reduction only on those vectors on which the chosen fixed polynomial acts as one. In particular it agrees on the classical Artin socle. For a generalized primary space, take the polynomial congruent to one to order at least its nilpotence length at the Artin eigenvalues. In the clean geometric space used below the length is at most two. This choice works for all the sufficiently large clean primes by the Chinese remainder theorem on the finite list of characteristic-zero eigensystems; one can equally use a polynomial in one good Hecke combination separating the fixed systems. Remove finitely many denominator primes. By (2) the corrected distribution kills the entire $M_1(X)$.

Kodaira–Spencer identifies $\Omega_X^1$ with $\omega_X^2(-{\rm cusps})$. At its finite support $\mathcal D$ the prescription
$$
             \sum_{P\in\mathcal D}\operatorname{res}_P(m\,v)=D_g^0(v)
$$
therefore specifies simple principal parts for a weight-one form $m$ vanishing at all cusps. The obstruction belongs to $H^1(X,\omega_X(-{\rm cusps}))$, with Serre dual the full $M_1(X)$. It is zero. Linear algebra over a fixed number field gives one
$m\in H^0(X,\omega_X(\mathcal D)(-{\rm cusps}))$. Spread out the curve, the finitely many points and their frames, the principal parts, and this section. Only finitely many denominator and collision primes are removed. At every remaining inert $p$ all points in $\mathcal D$ are supersingular, Hasse's form $A$ has a simple zero there, and $A\bar m$ belongs to the weight-$p$ cusp space. Its entire Fourier expansion at the normalized cusp is that of $\bar m$. With $Y$ the supersingular divisor and $B={\rm KS}^{-1}(dA)|_Y$ the actual residue functional is
$$
               D_g^0(v)=\sum_{P\in Y}v(P)(A\bar m)(P)/B(P),
$$
in compatible frames, or equivalently the stack residue with the usual stabilizer weight downstairs. This fixed section and its possible addition by a holomorphic cusp form introduce no bound on a higher $p$-adic digit.

### The actual integral degree shell

Take $E$ to be the reduction of the original $j=0$ CM curve $E_0$ over $\mathbf F_p$, with Frobenius $\varpi$. It has trace zero, $\varpi^2=-p$ and $\varpi a=\bar a\varpi$. Inside its maximal endomorphism order the suborder
$$
                    R=\mathcal O_K+\mathcal O_K\varpi
$$
has index $3$: the two rank-two summands are orthogonal for the reduced trace pairing, giving reduced discriminant $3p$, whereas the maximal order has reduced discriminant $p$. Consequently the condition $\beta\in R$ and, on it, congruences on the two coordinates at $3,q$ to any prescribed fixed precision are detected on $E[M]$ for a fixed sufficiently divisible old $M$ supported on $3,q$. For example $3\,\operatorname{End}(E)\subset R$, so it suffices to multiply the needed old coordinate modulus by $3$. Use the marking on $E[M]$ given by reduction of a fixed full old frame. On $\beta=a+b\varpi$ the reduced norm and the invariant-differential pullback scalar are respectively $Na+pNb$ and $\bar a_{\mathfrak p}$, where $\bar a_{\mathfrak p}$ denotes the reduction of $a$ in the chosen CM embedding, without conjugating $a$.

The normalization of the two classical Fourier expansions now gives exactly, including the axis $b=0$,
$$
          a_n(H_u)=\frac1{36}
               \sum_{\substack{a,b\in\mathcal O_K\\Na+pNb=n\\u\mid b}}
                               s(a)a.                                  \tag{4}
$$
Here the weight-two sum on $a=0$ is zero. Both factors count six associates per nonzero ideal, and the weight-one constant is $1/6$. For a fixed $p$ define the old, compactly supported matrix test on integral old endomorphisms by
$$
        \Phi(\beta)=\mathbf1_R\,\mathbf1_{u\mid b}\,s(a).
$$
In this formula $\mathbf1_R$ is the old local condition at $3$, with integrality in the maximal orders at the remaining places understood. The full test factors into old local functions. It is invariant under a sufficiently small principal group on both sides. For old CM units $t_1,t_2$,
$$
                 \Phi(t_1\beta t_2)=s(t_1)s(t_2)\Phi(\beta).           \tag{5}
$$
Indeed the coordinates become $t_1 a t_2$ and $t_1 b\bar t_2$. This proves the formula even on noninvertible old residue matrices, including the test with $u=3\lambda$. No reciprocal norm, eigenline norm or division by $p$ appears in (4).

Here are details identifying the reduced shell with actual good correspondences at every old index. Write $n=n_0 l$ with $n_0$ supported at $3,q$ and $(l,3qp)=1$. Restrict the old test to matrices with determinant valuations those of $n_0$. This is a compact union of old double cosets inside the invertible local matrix groups, including when their reductions modulo $M$ are singular. Use counting measure on right cosets, with the principal old compact of level $M$ of volume one. At the other good primes use all integral lattices of index specified by $l$. At $p$ use maximal units with their positive Lie weight. The resulting geometric matrix coefficient is the degree-$l$ good Brandt correspondence between marked supersingular objects, composed with the fixed old double-coset test, evaluated at the marked $E$ against its delta section. For clarity, a term closing at $E$ is an endomorphism whose prescribed elementary divisors satisfy precisely these old local tests, is integral at all good places with norm valuations those of $l$, and is a unit at $p$. Its reduced norm is the positive rational integer $n_0l$. Conversely each endomorphism in (4) at this degree provides a term. An isogeny with a specified full frame has exactly one compatible identification of its target; on forgetting that frame each stabilizer multiplicity is the fixed automorphism factor. With a chosen differential, the target evaluation of a weight-one section contributes the scalar on the differential pullback. Thus the matrix coefficient is (4) modulo $p$ up to a fixed old frame and stabilizer normalization, independent of $l$. This description can also be obtained directly by summing over the subgroups of the old order $n_0$ followed by all subgroups of order $l$. In the double-coset description no level growing with $n_0$ is needed; an arbitrarily large determinant valuation is compatible with invariance on both sides under the same principal old group.

The good forward isogeny sum $\mathcal T_l$ here is the bare operator. At a prime $\ell$ it is $\ell T_\ell$ on geometric weight one. Its recursion is the weight-three good Hecke recursion: the scalar isogeny $[\ell]$ contributes an additional $\ell$ on the differential and its central diamond. Equivalently the bare sum counts all sublattices, including the imprimitive ones in square degree. Therefore for a polynomial good-Hecke projector applied to $H_u$, its coefficient at $n_0$ is evaluated by exactly that polynomial in the bare Brandt operators inside this same matrix coefficient. Inserting another good $\mathcal T_l$ gives all coefficients at $n_0l$. This follows first for good primes coprime to $l$ by composition, and for repeated primes by the same recursion.

For the two endpoints of this coefficient, average the old test over the finite old CM units using (5). Their order on the fixed old level is prime to $p$ for sufficiently large $p$. Index compatibility at larger old-determinant double cosets follows equivalently from the convolution identity with the same two old idempotents on the original level. If the source frame is $g_{\rm in}$ and the target frame $g_{\rm out}$, its matrix is read as $g_{\rm out}g_{\rm in}^{-1}$. The source evaluation is consequently the $s^{-1}$ average (1). The target delta section is the $s$ average on the output frames. In the weight-one Hasse sequence its boundary paired with a test $h$ of weight $p$ reads, up to the fixed frame multiplicity,
$$
                   \frac1{B(E,\alpha)}
                         \sum_t s(t)h(E,tg,\alpha).                    \tag{6}
$$
One can place the remaining old Hecke correspondence between these two averages instead of changing their base elliptic curve. This gives the same two idempotents even if $n_0$ is not an old unit. A translated evaluation on a complex weight-one vector still vanishes by (2).

### The complete marked geometric space

We record why enlarging the fixed level for (4) does not introduce another Artin-primary quotient. At the finitely many old places $3,q$ the inertia of $\sigma$ has two distinct characters: $1,\epsilon$ at $3$ and the two nontrivial cubic characters at $q$. At a fixed old level, for all sufficiently large $p$ the finite part of the characteristic-zero inertial type reduces with its characters and their multiplicities preserved. One way to see the possible $p$-part issue explicitly is that wild inertia is pro-$\ell$ at $\ell=3,q$, and a two-dimensional tame inertial character with a Frobenius orbit of size at most two has prime-to-$\ell$ order dividing $\ell^2-1$. More generally first pass to the kernel of the fixed finite wild image at a fixed level and then use its bounded index; this still removes only finitely many $p$. Since the residual wild part is trivial it cannot lift to a nontrivial finite $\ell$-group reducing trivially. The monodromy operator commutes with inertia, so on the two distinct inertial lines it is diagonal and nilpotent, hence zero. The same conclusion concerning inertia follows by writing its two distinct prime-to-$p$ eigenvalues and applying the tame relation with Frobenius to each line. The characteristic-zero conductor and number of old vectors are therefore exactly the minimal ones and their usual translates. No auxiliary old primes are required for the fine cover. All its fixed compact-index and diamond denominators can be removed once.

Write $m_0$ for the multiplicity of the fixed weight-one automorphic system on this full fixed principal old level (retaining the components). The good-$\sigma$ primary in weight one consists of its $m_0$ classical old vectors for all sufficiently large $p$, by fixed-level coherent base change and separation of the other characteristic-zero eigensystems. In characteristic zero every weight-$p$ system reducing to it is ordinary: in the Fontaine–Edixhoven range $2\le k\le p$ the nonordinary system of weight $p$ has the nontrivial niveau-two inertial exponents $p-1,p(p-1)$, whereas $\sigma$ is unramified at $p$. The clean cotangent result at minimal level, the old conductor calculation and the usual fixed-vector multiplicities give dimension $2m_0$ in characteristic-zero weight $p$. Smooth prime-to-$p$ base change at this weight and decomposition of the finite Hecke algebra give the same dimension on reduction. In particular on the full level it is spanned by
$$
                   A w_j,\quad w_j^p\qquad(1\le j\le m_0),             \tag{7}
$$
where the $w_j$ range over a basis of the entire old Artin space; their Frobenius-conjugate translates are allowed. These two summands are independent: at the cusps the second has positive coefficients only at multiples of $p$. A weight-one cuspidal linear combination whose expansions have that property is zero for sufficiently large $p$, by fixed-level Sturm bounds (use all components). The powers themselves are independent. This also explains directly why the statement concerns the whole characteristic-$p$ primary space.

Let $Y$ be the supersingular divisor. The primary part of the weight-one Hasse sequence on $Y$ has the old Artin space as its kernel and the dual of $S_p/(A S_1)$ on this system as its boundary image; this follows from the divisor sequence and the same Kodaira–Spencer duality. The transpose good operators on the dual contain the usual diamond, which fixes $\sigma$ up to its quadratic self-twist (equivalently use the contragredient old vector throughout). By (6), (7) and (3) the projected target delta has zero boundary: it evaluates to zero on every $w_j^p$, and the Hasse multiples already vanish on $Y$. It therefore belongs to the old weight-one Artin space on $Y$. Moving any surviving good or old translates of this space into the source evaluation leaves vectors of that same automorphic representation. Equation (2) kills them all, now at the other endpoint. This proves that the projected coefficients at $n_0l$ are zero. The primary projector can be taken simultaneously on the finite-dimensional modular and geometric spaces by good Hecke polynomials; the normalized eigenvalues on the modular side are exactly those of the bare operators above. Finally $UH_u=-p(V_pf)V_{Nu}W$ shows that the coefficients at all $p$-divisible indices of the reduction are zero, also after any of these good operations. The $Q$-expansion principle proves the theorem.

### What the vanishing tests

The conclusion is linear in the actual integral vector $H_u$. In particular it holds after integral trace to the minimal Artin level. For other independently translated old factors, [the fixed-tame integral Hecke transfer, first theorem and (2)](../notes/2026-12-14-a-fixed-integral-hecke-transfer-to-the-original-artin-block-and-a-stable-native-moment-on-each-steinberg-root.md) proves $eH_s=A_s eH^\#$ after the indicated old traces, with $A_s$ in the actual integral good-Hecke algebra. This is needed on the whole lattice: branchwise integral multipliers on congruent eigenforms would be insufficient. In the transfer the ordered parameter of an old inertia line is the integral pseudotrace of its tame idempotent times Frobenius, divided by the old prime. The two old inertia characters are distinct. The translated Whittaker tails at $3$ are finite and at $q$ have denominators with ratios of complex absolute value $q^{-1/2}$ at the fixed Artin parameters. The comparison consequently has a unit denominator in the local Hecke ring away from finitely many $p$. It includes the specified old trace adjoints and both Steinberg roots. Thus all the original marked vectors $eH_s$ vanish on reduction in the clean case.

By the formula $\overline {eH}=u_p a_p(h)^p\Theta w$, $u_p$ a unit, in [the weight-three newspace comparison](../notes/2026-12-14-the-original-supersingular-artin-coefficient-on-a-four-dimensional-weight-three-newspace-with-a-primitive-reference-at-both-steinberg-roots.md), the genuine original weight-$p$ lift has $a_p(h)=0$ in the residue field. Its section $\Xi=a_p(h)w^p|_Y$ vanishes. This establishes an automatic first-digit cancellation in the indicated Artin test. Higher integral digits of the original period and finiteness of the entire usual primary group remain open.
