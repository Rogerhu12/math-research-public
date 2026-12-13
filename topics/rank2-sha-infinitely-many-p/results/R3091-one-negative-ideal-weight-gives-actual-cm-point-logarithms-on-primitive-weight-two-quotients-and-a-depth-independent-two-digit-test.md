# R3091 — One negative ideal weight gives actual CM point logarithms on primitive weight-two quotients and a depth-independent two-digit test

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-one-negative-ideal-weight-gives-actual-cm-point-logarithms-on-primitive-weight-two-quotients-and-a-depth-independent-two-digit-test.md)。以下保留全部证明正文。

# One negative ideal weight gives actual CM point logarithms on primitive weight-two quotients and a depth-independent two-digit test

Keep the ordinary study prime $p=\pi\bar\pi$ on the strong old ray of the curves $A=E_{225},B=E_{2025},C=E_{25}$, the embedding at $\pi$, and the genuine bounded Artin period $J(X,Y)$ of [the two independent ideal weights](../notes/2026-12-13-the-two-independent-ideal-weights-of-the-genuine-old-artin-period-have-rank-one-and-preserve-the-original-transverse-vanishing-order.md). Let $\nu$ be any nontrivial finite character of $1+p\mathbf Z_p$, extended trivially across the tame units. Write $p^a$ for its conductor, so $a\ge2$. Let $\omega_p$ denote the Teichmüller character in this embedding. Define the following algebraic Hecke character on ideals prime to the old cubic conductor and $p$:
$$
       \xi_{p,\nu}((\beta))=
          \Omega^{-1}((\beta))\,
                \beta\,\omega_p(\bar\beta)\,\nu(\beta).                 \tag{1}
$$
Its type is $(1,0)$. The two factors in (1) involving $\beta$ and $\omega_p(\bar\beta)$ cancel on any change by a global unit, and $\nu$ kills all six global units. On principal generators equal to one at its finite modulus, (1) is the generator itself. At the connected prime its finite character has exact wild conductor $p^a$; at the conjugate prime it has exact tame conductor $p$. Principal elements with arbitrary prescribed local units prove exactness by approximation. Thus $f_{p,\nu}=\theta(\xi_{p,\nu})$ is a primitive weight-two cuspidal CM form, taken with $a_1=1$. Its $p$-part of level is $p^{a+1}$ and *all* its Fourier coefficients with index divisible by $p$ vanish already on the newform. Its old conductor is that of $\Omega$, with the usual quadratic discriminant factor in the rational level.

Let $D_r$ denote the target of the original fixed old isogeny of degree $d_r$ from the marked old CM base $P$, carrying the transported old level. Lift it to the modular curve of $f_{p,\nu}$ using the connected Igusa marking at depth $p^{a+1}$ transported from the same source. Use a compatible primitive root to read the finite marking. The resulting CM points are algebraic, and we use the cusp on their multiplicative component that is the standard expansion cusp for $f_{p,\nu}$. Write $j_f$ for the Abel–Jacobi map followed by the modular abelian quotient for $f_{p,\nu}$, using that cusp as origin. Normalize its invariant differential $\omega_f$ to pull back to $f_{p,\nu}(Q)\,dQ/Q$ at the width-one cusp. Then
$$
 \begin{split}
     J\big((1+p)^{-1}-1,\,\nu(1+p)-1\big)
       =\sum_r c_r\langle d_r\rangle^{1/2}\nu(d_r)^{-1/2}
                           \log_{\omega_f}\big(j_f(D_r)\big).           \tag{2}
 \end{split}
$$
For old translates requiring a full-level cover this denotes the same points and cusp pulled back along the corresponding fixed modular maps. The square root on the wild roots is the unique odd-order one. The half power of the principal unit is its analytic square root. Formula (2) uses the original old coefficients, the Hecke normalization of the differential, and no varying Gauss denominator.

## The inverse operator and the point logarithm

At $x=-1$ and the indicated $Y$ the genuine coefficient on a $p$-unit ideal is $\Omega((\alpha))\langle\alpha\rangle^{-1}\nu(\bar\alpha)$. Rename the ideal by its conjugate and put $\beta=\bar\alpha$. Since $\bar\beta^{-1}=\beta/\mathrm N\beta$, that coefficient becomes exactly $\xi_{p,\nu}((\beta))/\mathrm N\beta$. Both primes above $p$ divide the conductor in (1), so there are no missing nonzero ideal coefficients. The old input in (2), before the displayed degree calibration, is therefore the ordinary function $\theta^{-1}f_{p,\nu}$ with zero constant term. Here $\theta=Q\,d/dQ$ at width one. Its inverse on these indices is defined by unit-index polynomial limits and has coefficient $a_n(f_{p,\nu})/n$. The calibration is exactly $\langle d_r\rangle^{-(x+y)/2}$ at the indicated characters.

We explain the logarithm at the ramified level. On the multiplicative ordinary component this primitive has weight zero with a finite diamond character, so it descends from the Igusa tower to a finite ordinary component with its generator marking. Concretely the action on the trivialization of the weight-two form is its algebraic weight-two action times its finite level character. Applying $\theta^{-1}$ subtracts two from the algebraic weight and retains the finite character. Hence the subgroup fixing the depth-$p^{a+1}$ generator fixes the primitive. The ordinary component over a field containing the chosen roots is modeled, away from the supersingular points, by the ordinary Igusa cover: the trivialization of the connected subgroup is a trivialization of its étale Cartier dual. With fine old level this gives a smooth integral model on the ordinary locus and at the multiplicative Tate cusp. Work on the geometrically connected component of the chosen marking. The descended function is rigid there, and $d(\theta^{-1}f_{p,\nu})=f_{p,\nu}\,dQ/Q$ by the differential expansion principle, including the pullback on any old full-level cover.

The quotient for a weight-two CM theta series has potentially good reduction. On each good-reduction ordinary domain the pullback by $j_f$ of its abelian logarithm is a Coleman primitive of the same differential. This is the potentially good case of Liu–Zhang–Zhang, Appendix A, Proposition A.1, also stated with the ordinary primitive argument in [Kriz and Li, Theorem 2.8 and section 2.6](https://www.math.columbia.edu/~chaoli/Congruence.pdf). A rigid primitive is a Coleman primitive. Uniqueness up to a single constant on the connected ordinary Igusa component identifies the two after evaluating at the Tate cusp. There the series has zero constant term and the divisor class is zero. Equivalently use connected smooth ordinary domains and glue by uniqueness, starting at the cusp. This uses potentially good reduction of the CM quotient; it imposes no good-reduction assertion on the whole modular curve at conductor $p^{a+1}$. The old maps transport the finite Igusa generator by the corresponding prime-to-$p$ isogeny. In weight zero their remaining effect is evaluation at the specified points. Summing with the original weights proves (2).

## A uniform arithmetic consequence

If the whole usual $\Sha(A/\mathbf Q)[p^\infty]$ is infinite, the genuine bounded series $J(X,Y)$ is divisible by $X^2$ from [the transverse order theorem](../notes/2026-12-13-the-two-independent-ideal-weights-of-the-genuine-old-artin-period-have-rank-one-and-preserve-the-original-transverse-vanishing-order.md). This divisibility is integral: once the constant and linear rows vanish over the fraction field, the remaining coefficients of the original series are still integral at the chosen large $p$. Since $v_p((1+p)^{-1}-1)=1$, every sum of actual abelian logarithms on the right of (2) then has valuation at least two, at every wild depth. In particular a valuation strictly below two in any one such sum suffices for finiteness of the original usual primary. The differential normalization in (2) is essential when using this valuation test.

Finally the two rank-one central characters along this specialization should be distinguished from the coefficients of the weight-two differential (1). In the convention for the positive arithmetic weights used in the transverse order theorem, the meromorphically continued character labels of the two central slots are
$$
       \psi_A\langle\psi_B/\bar\psi_B\rangle^{-1}
               =\bar\psi_C\,\omega_p(\psi_B/\bar\psi_B),
             \qquad
       \psi_C\,\nu\big(\langle\alpha/\bar\alpha\rangle\big) .
$$
The identity on the left uses $\psi_A(\psi_B/\bar\psi_B)^{-1}=\bar\psi_C$ on good ideals. Its Teichmüller twist is ramified at both split primes to depth one. The opposite wild angular twist is ramified at both to depth $a$. These labels describe the two character directions, without asserting a critical-value interpolation formula at the negative weight. The finite conductor exponents of the single newform in (1) are instead $(a,1)$. An estimate for a single mixed-conductor elliptic-unit measure needs a separate identification with the normalized point logarithm before it can imply the strict inequality in this test.
