# R2977 — A half-unit jump of an absolute height slope detects finiteness of the whole usual primary

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-a-half-unit-jump-of-an-absolute-height-slope-detects-finiteness-of-the-whole-usual-primary.md)。以下保留全部证明正文。

# A half-unit jump of an absolute height slope detects finiteness of the whole usual primary

Fix $A=E_{225}$ and keep the [global mass and its unique trace-zero primitives](../notes/2026-12-13-a-global-trace-compatible-measure-on-the-opposite-wild-ray-with-decaying-complex-mean-square-and-its-unique-trace-zero-first-primitive.md) on the opposite wild tower. Use the same sufficiently large prime $p=\pi\bar\pi$ on the strong old ray. Write $h$ for absolute logarithmic Weil height and define
$$
       H_b=\min_{g\in(\mathbf Z/p^{b-1})^\times} h(N_{b,g}),\qquad
       t_p=v_p Q_0'(0)
$$
with $t_p=\infty$ for a zero derivative. Then, uniformly in $p$ and $b\ge2$,
$$
         H_b-h(M_b(0))=\tfrac12(b-1-t_p)_+\log p+O(\log p).              \tag{1}
$$
In particular these two **absolute** height slopes at every such $p$ are
$$
 \lim_{b\to\infty}\frac{h(M_b(0))}{b\log p}=\frac34,\qquad
 \lim_{b\to\infty}\frac{H_b}{b\log p}=
  \begin{cases}
      3/4&\Sha(A/\mathbf Q)[p^\infty]\text{ infinite},\\
      5/4&\Sha(A/\mathbf Q)[p^\infty]\text{ finite}.
  \end{cases}                                                           \tag{2}
$$
The second limit also holds without minimization along Haar-almost every compatible generator at fixed $p$. The expressions whose heights are taken are formed globally using just one fixed cusp form and cyclotomic roots. The first limit requires accounting for the opposite prime, which contributes even when the original derivative is zero.

## All embeddings on the marked side

Use the true algebraic orbit coordinates $q_b$ in the [fixed old normal field](../notes/2026-12-13-global-descent-of-the-classical-orbit-quotients-and-the-exact-local-index-of-the-genuine-eisenstein-reference-lattice.md), enlarged by fixed old constants. We first justify that, for fixed $p$, all coefficients at all depths belong to a single $K$-line in that field, $K=\mathbf Q(\sqrt{-3})$. In particular the derivative threshold in the mass calculation is the same at every embedding above $\pi$.

For any $\tau_0\in\operatorname{Gal}(J/K)$ extend it to fix all $p$-power roots of unity; this is possible by unramifiedness of the fixed field at $p$. On each nontrivial finite character $\chi$ of the wild group the [two-row square comparison](../notes/2026-12-13-the-exact-external-denominator-of-the-descended-classical-orbit-quotient-and-its-stabilization-at-every-fixed-external-prime.md) expresses $q_b(\chi)^2$ as a fixed algebraic scalar $c$ times the ratio
$$
                      L_K(\psi_A\chi,1)/L_K(\psi_C\chi,1),
                           \qquad C=E_{25},                               \tag{3}
$$
allowing a common inversion of the character convention and a character value for the translation convention. The latter is fixed by $\tau_0$. Here we use the same period in the two Katz rows: the local powers and Gauss sums cancel and the old conductor corrections are constant, since every old prime is nonsplit. In particular the scalar does not vary with the conductor. The denominator does not vanish by the reference unit.

We give the descent of the critical ratio explicitly. Its sixth power is fixed by $\tau_0$. Write the two characters on generators as $\epsilon_D(\alpha)\alpha$, $\epsilon_D$ of order dividing six. Their conductor supports agree (the bad primes are $2,3,5$ for both curves). Choose a common rational modulus $m$ supported on these primes and $p$, divisible by both conductors and that of $\chi$. On summing over generators modulo units, the value at one is the common-period multiple of the finite sum over invertible classes $\alpha\bmod m$ of
$$
            \epsilon_D(\alpha)\chi((\alpha))\,
                 E_1^*(\bar\alpha\Omega/m;\Omega\mathcal O_K),
$$
where $E_1^*$ is the completed Weierstrass zeta function for a fixed full CM curve over $K$ with period lattice $\Omega\mathcal O_K$ in an algebraic differential. Indeed sum $1/\bar\alpha$ along each residue class with the usual Hecke continuation: the completed lattice sum is obtained by continuing $\sum_{\lambda}(z+\lambda)^{-1}|z+\lambda|^{-2s}$ to $s=0$, giving $\zeta(z)-\bar z/\operatorname{area}(\Lambda)$ with the area normalized by $\pi$ and no weight-two constant by sixth-root symmetry. Equivalently this is the marked torsion-zeta formula of [the original elliptic function](../notes/2026-12-09-two-fixed-integrality-tests-at-all-ordinary-primes-and-the-inert-radii-of-the-marked-elliptic-function.md) with the additional finite residue weights. The common factor, including $\Omega/(6m)$, cancels.

These completed zeta values at torsion are algebraic and transported equivariantly: apply the zeta addition law to the successive multiples up to $(m-1)P=-P$ and use oddness. The correction terms are rational functions in the Weierstrass coordinates over the base, with the tangent formula for doubling, and $m$ is invertible in characteristic zero. The Galois action on this torsion is a single scalar in $(\mathcal O_K/m)^\times$ by full CM. Reindexing the sum therefore multiplies each row by its finite character on the same residue scalar, or its inverse. The $\chi$ factors cancel. The residual multiplier is a sixth root of unity, as asserted. This argument also covers a zero numerator.

Consequently
$$
           (\tau_0 q_b)^{12}=(\tau_0 c/c)^6 q_b^{12}
$$
as a group-ring identity, by all characters including the trivial one where both sides vanish. By [integrality at every study embedding](../notes/2026-12-13-an-augmentation-one-integral-polynomial-removes-all-external-denominators-of-the-true-orbit-quotient-at-polynomial-height.md) and compatibility, pass to the completed group ring at the marked place. It is a power-series domain. The ratio of the two nonzero series has twelfth power a scalar and therefore is a constant, of valuation zero. Nonzero follows for example from the nonzero primitive values at sufficiently deep layers. Hence $\tau_0 q_b$ is the same unit multiple of $q_b$ at every depth. Ratios of nonzero coefficients, even across depths, are fixed by $\operatorname{Gal}(J/K)$, proving the line assertion. This does not require a choice of signs for the individual roots in (3).

At any embedding over $\pi$ the local reference measure is a unit and the orbit quotient equals the corresponding ratio. Thus the valuation of the first coefficient of the cusp measure equals $t_p$ at all these places. The common old differential conversion is a unit. A compatible translation of the masses has no effect on this valuation because the total mass is zero. Applying the primitive formula at these embeddings shows that $N_{b,g}$ has denominator exponent $(b-1-t_p)_+$ at each of them.

## The height difference

At places over $\bar\pi$ the integral denominator exponents of the mass and primitive differ by at most one by the opposite local calculation. In actual valuation the discrepancy is bounded by two, allowing fractional valuations. At other finite places outside $p$ both are integral. The places over each of the two study primes have total normalized weight $1/2$. At infinity the mass has bounded mean $\log^+$ by (3) of the mass calculation. By (6) there, some generator gives mean $\log^+$ at most $\tfrac12\log(1+O(p))$ for the primitive, by concavity. The lower bound uses simply nonnegativity of its archimedean contribution. This proves (1). At fixed $p$, the same argument gives an $O_p(1+\log b)$ error for almost every compatible generator, by the final assertion of the mass calculation.

## Exact asymptotics at the opposite prime

It remains to show that at any fixed embedding over $\bar\pi$,
$$
                         v_p(M_b(0))=-3b/2+O_p(1)                       \tag{4}
$$
where $v_p(p)=1$. Use the local orientation with $\bar\pi$ connected. At this embedding the primitive column $P_a$ is a unit times an integral measure acting on $S_a(w)$, with the inverse slope action relative to the explicit roots of unity in $H_a(0)$. Here $S_a(w)=\sum_{t\in\mu_{p-1}}\zeta_{p^a}^{tw}$. More precisely the scalar includes $\pi^a$, now a unit, and the power series of the conjugate old row is fixed, allowing translations of $w$ and inversion of the generator. This is the primitive Fourier calculation used at all embeddings in the [one-integer formula](../notes/2026-12-13-a-single-integral-opposite-ray-congruence-for-every-digit-of-the-ordinary-derivative-using-only-the-fixed-cusp-form.md). That series cannot be identically zero: $P_a$ is nonzero as an algebraic number for every sufficiently large $a$ at the marked place, hence at the present embedding. Write $p^c$ for its content and $m$ for the initial degree after division by its content and reduction. These are fixed at the given place.

The opposite convolution of the two pure sums is
$$
                \sum_{t\in\mu_{p-1}}\sum_{v\bmod p^a}^{*}
                           \zeta_{p^a}^{v y+t w/v} .                     \tag{5}
$$
It is a scalar of valuation $a/2$ times
$$
                    \sum_{r\in\mu_{p-1}}\eta(r)\zeta_{p^a}^{2r z_0},
       \qquad z_0=\langle w y\rangle^{1/2},
$$
where $\eta$ is trivial for even $a$ and quadratic for odd $a$. To see this, solve $v^2 y=t w$ in units. For $a=2k$ the sum over each fiber modulo $p^k$ vanishes unless the derivative vanishes modulo $p^k$, and each lifted critical point contributes $p^k$ times its phase. For $a=2k+1\ge3$ first take fibers modulo $p^{k+1}$, retaining the critical classes modulo $p^k$. Around an exact root $v_0$ the remaining change $p^k h$ gives a quadratic Gauss sum with coefficient $y^2/(v_0 y)$ modulo $p$, times $p^k$. The omitted cubic term is zero modulo $p^{2k+1}$. As $t$ varies, the quantities $v_0y$ run exactly once over $r z_0$, giving (5)'s stated form including the quadratic factor. The Gauss scalar is fixed under principal-unit translations.

In particular a principal-unit translation on $w$ induces that translation to the half power on the resulting sum. Thus the same measure now acts with an invertible change of generator (exponent $1/2$ or $-1/2$). Its action after dividing out its content has valuation $o(1)$ on this sum as $a$ tends to infinity, for **either** choice of $\eta$. Here are details. Put $\sigma\zeta=\zeta^\gamma$. Modulo $p$ the measure after this change is $(\sigma-1)^m$ times a unit, whose unit factor preserves valuations since $\sigma$ acts trivially on every associated graded piece of the valued field. For fixed $m$, the result of the $m$th difference has valuation tending to zero. One can discard $2z_0$ by an automorphism of the cyclotomic field, then take the formal expression
$$
      \sum_{i=0}^m(-1)^{m-i}\binom mi
                     \sum_{r\in\mu_{p-1}}\eta(r)(1+X)^{r\gamma^i}.
$$
Its reduction is nonzero: all exponents in $\mathbf Z_p$ are distinct, and modulo $X^{p^j}$ for large $j$ their reductions modulo $p^j$ are distinct group basis elements. Its first nonzero degree is fixed. Evaluating at $X=\zeta_{p^a}-1$ gives that degree divided by $\varphi(p^a)$ for large $a$, since lower coefficients have valuation at least one. The terms of the measure divisible by $p$ cannot change this conclusion.

We have proved $v_p(H_a(0))=a/2+c+o(1)$. In the mass sum (1) of the mass calculation this gives the $a$th term valuation $-b-a/2+c+o(1)$, using $v_p(\bar\pi)=1$ here. Eventually the last term alone is minimal, including against the finitely many initial terms. This proves (4). Summing at all opposite places gives the mass slope $3/4$, since there are only finitely many base embeddings and the opposite prime is totally ramified in the tower. The other height contributions were already bounded. This proves (2) by the original ordinary derivative criterion.

The two slopes are attached to absolute heights, with no choice of a valuation in their definitions. Showing that the larger slope occurs at infinitely many different study primes remains necessary.
