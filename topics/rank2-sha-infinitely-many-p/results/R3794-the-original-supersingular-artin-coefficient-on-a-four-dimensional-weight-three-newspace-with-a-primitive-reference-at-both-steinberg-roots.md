# R3794 — The original supersingular Artin coefficient on a four-dimensional weight-three newspace, with a primitive reference at both Steinberg roots

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-the-original-supersingular-artin-coefficient-on-a-four-dimensional-weight-three-newspace-with-a-primitive-reference-at-both-steinberg-roots.md)。以下保留全部证明正文。

# The original supersingular Artin coefficient on a four-dimensional weight-three newspace, with a primitive reference at both Steinberg roots

Let $q=19$ or $37$, $K=\mathbf Q(\sqrt{-3})$, $\epsilon=\epsilon_K$, and let $\nu$ be the rank-two cubic label of the Fermat curve. Write $f=f_\eta=\theta(D\nu^{-1})$, $W=\theta_K(1)$ and $w=\theta_K(\nu)$. Thus $f$ is a weight-two CM cusp form, $W$ the weight-one Eisenstein series with rational coefficients, and $w$ a normalized rational weight-one cusp form with dihedral Artin representation $\sigma$. We use $N=3q^2$ for the minimal tame level of the Artin representation. All statements are at sufficiently large inert primes $p$. Coefficients at the fixed old level can be put in an unramified $p$-adic integer ring $\mathcal O$, with residue field $k$, enlarged when required. Write $\omega_{\rm cyc}$ for the residual cyclotomic character and $\omega_X$ for the Hodge bundle.

Take precisely the section $\Xi$ in the final section of [the two-transfer comparison](../notes/2026-12-14-the-fixed-cuspidal-weight-one-artin-vector-lies-in-the-reductions-of-the-two-actual-cm-transfers-with-a-nonzero-ordinary-quotient.md). Its definition includes the chosen old translates, their trace adjoints to the minimal Artin level and the good-Hecke primary projector for $\sigma$. In the clean case of [the fixed-weight ordinary cotangent calculation](../notes/2026-12-14-the-fixed-weight-ordinary-cotangent-at-the-two-fermat-artin-refinements-and-an-exact-fourier-coefficient-of-the-supersingular-lift.md) it is $a_p(h)w^p|_Y$ for the genuine cusp lift $h$. Here $Y$ is the reduced supersingular divisor. In formulas for products below, a displayed single product denotes the corresponding bilinear expression with **every one of those same old operations**. More explicitly, one can carry each product to the common fixed fine level, do the calculation on each pure pair and apply the prescribed old trace at the end. Frobenius on coefficients acts on each coefficient of a trace combination. This convention matters if an original flag vector has nonrational Fourier coefficients.

We prove that this particular $a_p(h)$ is the coefficient of $\Theta w$ in an actual, unmodified weight-three $p$-new Rankin product modulo $p$. In the clean case the entire characteristic-zero good-Hecke block for $\omega_{\rm cyc}\sigma$ at level $Np$ and weight three has dimension **four**. Ramified scalar extension splits it into two Steinberg-root spaces of dimension two each. We construct a primitive element at each root using $w$ itself. These assertions control an integral projected vector and the whole size of its ambient characteristic-zero block. They leave its primitivity as a separate arithmetic question.

## Frobenius on the marked supersingular divisor

Let $A$ denote Hasse's section and $B={\rm KS}^{-1}(dA)|_Y$, using the sign in which the Katz $\Theta$ restriction in weight one is $Bw$ up to a fixed sign. It is a nowhere vanishing section of $\omega_X^{p+1}|_Y$. For a prime-to-$p$ isogeny of degree $n$ with differentials normalized by pullback, its target value is $n$ times its source value. The forward sum divided by $\ell$ is the normalized geometric $T_\ell$. These are the conventions and computations of [the absolute reference cell](../notes/2026-12-14-an-absolute-unit-in-the-original-six-period-matrix-from-the-supersingular-residue-pairing-and-two-genuine-weight-one-eisenstein-sections.md).

At the minimal fixed level the primitive first quaternionic input has reduction
$$
                  \bar F_1=u\, f^p/B\quad\hbox{on }Y,\qquad u\ne0.       \tag{1}
$$
Indeed $f^p/B$ is nonzero because the weight-two restriction is injective for $p>3$. Its bare forward eigenvalue is $a_\ell(f)$: raising the bare sum for $f$ to the $p$th power multiplies its normalized eigenvalue by $\ell$, and the transformation of $B$ cancels this factor. The weight-$p-1$ space at the minimal level has no such projective residual inertia, as proved in the absolute reference calculation. The localized supersingular space in weight $p-1$ therefore injects into the fixed dual weight-two space through its Hasse boundary. The simple minimal-conductor system there is one-dimensional for all sufficiently large $p$. This proves (1) on the actual function lattice. The identity is compatible with moving the two inputs to the common old level, including the degree scalars of $B$.

For any supersingular $E$ the unique isomorphism $I_E:E^{(p^2)}\to E$ satisfying $I_E{\rm Fr}^2=[-p]$ exists because $[-p]$ is purely inseparable of degree $p^2$. It is functorial for isogenies. In a differential $\alpha$ put $I_E^*\alpha=d_E\alpha^{(p^2)}$. Both $d_E$ and $B(E,\alpha)^{p-1}$ scale by $a^{1-p^2}$ on changing $\alpha$ to $a\alpha$. With differentials normalized by prime-to-$p$ pullback both are unchanged, by functoriality and $n^{p-1}=1$ in the residue field. Their ratio is consequently a nonzero constant $c_p$ on the unmarked supersingular locus, since prime-to-$p$ isogenies connect it. It pulls back to the same constant at the marked levels. In particular on the supersingular divisor, for a classical weight-$j$ form $g$ over $\mathbf F_p$,
$$
      g^{p^2}=c_p^j B^{j(p-1)}\langle-p\rangle g.                       \tag{2}
$$
If coefficients are extended, take their $p^2$-Frobenius conjugates on the right. This formula follows by transporting the full tame marking under $I_E{\rm Fr}^2$. For $f$ the central diamond is trivial. For $w$ it is $\epsilon(-p)=1$. One can also start with the rational minimal vectors and then translate them, retaining the coefficient operation on translated combinations. Determinants of prime-to-$p$ translations in $B^{p-1}$ give one. This argument avoids assuming that each full tame frame is defined over $\mathbf F_{p^2}$.

The map of supersingular fibers
$$
              {\cal C}(s)=B^{2-p}s^p:
     H^0(Y,\omega_X^p)\longrightarrow H^0(Y,\omega_X^{p+2})             \tag{3}
$$
is a semilinear isomorphism over a perfect field. It sends a good normalized $T_\ell$ eigensystem to the twist by $\ell$ of its coefficient-Frobenius conjugate. The same statement holds for primary subspaces: the bare forward sum commutes with $p$th powers, and $B^{2-p}$ acquires the factor $\ell^{2-p}=\ell$. It also transports the tame operations individually. On expressions with trace through an old isogeny one uses the same multiplier $n^{2-p}$ for its normalized degree, including the inverse multiplier on pullback through its inverse. Thus the transformed old expression is the termwise application of (3), not an independent choice of an old test.

By (1) and (2), the unprojected section $f^pW/B$ maps, up to the single nonzero normalization, to $fW^p$; the line $kw^p|_Y$ maps to $kBw|_Y$. The arithmetic twist is $\bar\rho'=\omega_{\rm cyc}\sigma$, since the fixed Artin traces and its old tame character are rational. The restriction
$$
 S_{p+2}(N,\epsilon;k)\longrightarrow H^0(Y,\omega_X^{p+2})
$$
is injective on its $\bar\rho'$ primary component. Its kernel is $A S_3(N,\epsilon;k)$. An eigensystem here would have projectively unramified inertia at $p$. In fixed weight three, Fontaine's ordinary case gives the nontrivial projective exponent $2$ on niveau one, and the nonordinary case gives exponent $2$ on the group of order $p+1$. Both exclude that inertia for sufficiently large $p$. This also excludes the whole corresponding weight-three old system in characteristic zero at all levels dividing $N$, by passing to an integral eigenvector.

The fixed cusp form $w$ satisfies
$$
                      (\Theta w)|_Y=Bw|_Y
$$
up to the boundary sign: use the Serre derivative formula $\Theta w=A(Dw-E_2w/12)+E_{p+1}w/12$ in characteristic $p$, with $D=Q\,d/dQ$. The good eigenvalues of $\Theta w$ are $\ell a_\ell(w)$. Thus in the clean case the complete holomorphic projection at tame level satisfies
$$
       e_{\bar\rho'}(fW^p)=u_p\,a_p(h)^p\Theta w
                         \quad\text{in } S_{p+2}(N,\epsilon;k),         \tag{4}
$$
with $u_p$ a unit in the residue field for the specified integral normalizations. Here and in (4) the Frobenius-conjugate old operations and their degree factors are those in (3). Without the clean condition, (3) still identifies its restriction exactly with the transformed original $\Xi$.

## Characteristic zero at the study prime

Write $V_pg(Q)=g(Q^p)$ and let $U$ retain coefficients at indices $pn$. Choose the coefficient-Frobenius conjugate of each fixed tame translate when required. Write $f,W$ for those actual lifts and form the characteristic-zero weight-three cusp forms
$$
             H=f\,(V_pW),\qquad K_1=(V_pf)\,W.                         \tag{5}
$$
On the fixed common tame level these denote the termwise products with the old operations of (4); apply the prescribed trace to $N$ at the end. All such operations commute with $U$. The degree multipliers in (3) are units. The $Q$-series of $H$ modulo $p$ agrees with that of the weight-$p+2$ form in (4) before projection. The good Hecke operations on the two series agree modulo $p$ since $\ell^{p+1}=\ell^2$ in $k$. Hence primary projection agrees on the two cyclic good-Hecke modules. The integral idempotent $e$ for $\bar\rho'$ on the complete weight-three cusp lattice exists by decomposition of its finite Hecke algebra over the complete DVR. We obtain
$$
                 \overline{eH}=u_p a_p(h)^p\,\Theta w                  \tag{6}
$$
in the clean case. Here the lattice is defined by the classical integral Fourier coefficients in the tame-character space. The identification uses entire $Q$-series; it requires no comparison of two integral sheaves at bad reduction.

The forms (5) themselves are already $p$-new in characteristic zero. Indeed $a_p(f)=a_p(W)=0$ and $\epsilon(p)=-1$. The good Hecke recurrences give $Uf=-p V_p f$ and $UW=V_p W$, including the Eisenstein constant. Since $U((V_pg)h)=g(Uh)$,
$$
                    UH=-pK_1,\qquad UK_1=H.                           \tag{7}
$$
On the $p$-old space at weight three with nebentypus $\epsilon$, each root $\alpha$ of $U$ satisfies $\alpha^2-a_p(g)\alpha-p^2=0$ for a level-prime-to-$p$ cusp eigenform $g$. If $\alpha^2=-p$, this gives $a_p(g)=(1+p)\alpha$, of complex absolute value greater than the weight-three Ramanujan bound $2p$. Thus $U^2+p$ is invertible on the entire $p$-old space.

A primitive comparison is available in both Steinberg roots of the same block. On the minimal curve put
$$
 \begin{split}
 P&=Dw-\tfrac p{12}(V_p E_2)w,\\
 P^*&=pV_p(Dw)-\tfrac1{12}E_2 V_p w,\qquad
 D_1w=Dw-\tfrac1{12}E_2w .
 \end{split}                                                          \tag{8}
$$
In fact $P=D_1w+(E_2-pV_pE_2)w/12$ and $P^*=D_1(V_p w)$, so both are holomorphic cuspidal weight-three forms at level $Np$. Their Fourier coefficients are integral, and $P$ reduces to $\Theta w$, with first coefficient one modulo $p$. The fixed tame weight-three form $D_1w$ has zero $e$-projection by the above inertia exclusion. At all Fourier coefficients use $Uw=V_p w$, $U(Dw)=pD(Uw)$ and $UE_2=(1+p)E_2-pV_pE_2$. They give
$$
 UP=pP^*,\qquad UP^*=(p+1)D_1w-P,\qquad
 U(eP)=p\,eP^*,\qquad U(eP^*)=-eP.                                   \tag{9}
$$
Both $eP,eP^*$ are primitive. Their reductions are independent because $U$ kills the first and sends the second to the nonzero negative of the first. They span a saturated rank-two integral submodule. For either root $\alpha^2=-p$ the vectors
$$
                 e(P-\alpha P^*),\qquad e(H+\alpha K_1)                \tag{10}
$$
have $U$-eigenvalue $\alpha$. The first remains primitive modulo $\alpha$; in the clean case the second does so precisely when $a_p(h)\ne0$. This uses the extended integral Fourier-coefficient lattice without division by the eigenvalue difference $2\alpha$.

## Dimension of the full relevant newspace

In the clean case one has
$$
          \dim_{\operatorname{Frac}\mathcal O} e S_3(Np,\epsilon)=4.    \tag{11}
$$
Here the level condition at $p$ is $\Gamma_0(p)$ with no $p$-nebentypus. Work with tame $\Gamma_1(N)$ and take the fixed tame diamond component, whose projector has prime-to-$p$ denominator for sufficiently large $p$. The group at this fine level is torsion-free. Use the open modular curve with the polynomial coefficient system $\mathrm{Sym}^{k-2}$ in the convention of classical Hecke eigenvalues. Boundary cohomology has Eisenstein eigenvalues and disappears at our absolutely irreducible system. Degree zero also disappears at the localizations in question, and the torsion-free open curve has no degree-two cohomology. Localized cohomology in degree one is therefore exact on the coefficient filtrations below. The integral-to-residue comparison in degree one introduces no localized torsion: by the coefficient sequence possible torsion comes from degree-zero invariants mod $p$, which vanish after this localization. Consequently the characteristic-zero localized rank is computed by the dimension after reduction. Eichler–Shimura in characteristic zero counts each cusp eigenpacket twice in degree one, equivalently once for each sign of the modular symbols. The two halves belong to the same residual primary block here: complex conjugation twists the good traces by the real character $\epsilon$, and $\epsilon\otimes\sigma\simeq\sigma$, also after the common cyclotomic twist. Their dimensions are therefore equal in this localization.

Shapiro's lemma identifies the weight-three residual coefficients on the tame curve with
$$
                 V\otimes k[\mathbf P^1(\mathbf F_p)],\qquad V=k^2 .
$$
It respects the good Hecke operators. The constant summand splits since $p+1$ is a unit. Its complement is $\mathrm{Sym}^{p-1}V$: evaluating homogeneous polynomials of degree $p-1$ on the projective lines gives zero sum, and no nonzero polynomial of that degree vanishes on all $p+1$ lines. In this description dualization does not alter the representation since $\det^{p-1}=1$ on the finite matrix group. Multiplication gives
$$
 0\to(\det V)\mathrm{Sym}^{p-2}V
   \to V\otimes\mathrm{Sym}^{p-1}V\to\mathrm{Sym}^p V\to0 .
$$
The two pure $p$th powers in $\mathrm{Sym}^p V$ span the Frobenius copy of $V$, isomorphic to $V$ on finite rational matrices. The quotient is $(\det V)\mathrm{Sym}^{p-2}V$. Indeed the homogeneous differential kills exactly the two pure powers, and its image is the kernel of contraction by the Euler vector field, formed by multiples of $X\,dY-Y\,dX$. All maps are equivariant on matrices of determinant prime to $p$. The coefficient filtration thus has two factors $V$ and two factors $(\det V)\mathrm{Sym}^{p-2}V$.

The $V$ factors give zero on our block by the level-$N$ weight-three inertia comparison. Each remaining factor gives the full good-Artin-primary weight-$p$ cohomology at level $N$, since the determinant shifts the Hecke eigenvalue at $\ell$ by $\ell$. In the clean case the characteristic-zero space of such weight-$p$ forms has dimension two: after reduction the two ordinary refinements each have dimension one by the fixed-weight cotangent calculation, and at the fixed tame level weight-$p$ base change follows from Serre duality. The finite full Hecke primary decomposition is compatible with reduction. Each cohomology factor thus has dimension four; the total in degree one has dimension eight. This proves (11). The entire block is $p$-new by the old inertia exclusion. The Steinberg $U$-eigenvalues satisfy $U^2=\epsilon(p)p=-p$. This quadratic polynomial is irreducible over the unramified coefficient field, so each root has multiplicity two after adjoining it.

[Ash–Stevens, cohomology, induced coefficients and good Hecke operators, §§1–3](https://math.bu.edu/people/ghs/papers/Mod_fms_char_ell.pdf)  
[Howe, geometric Hecke normalization on supersingular fibers](https://doi.org/10.1112/S0010437X22007308)  
[Katz, the theta operator and its Fourier expansion](https://web.math.princeton.edu/~nmk/old/modformcharp.pdf)

Formula (11) controls the entire space even when the tested projection has zero reduction. The identification (6) and the saturated reference plane (9) still require a nonvanishing or an index bound for the projected Rankin vector to bound the active original period.
