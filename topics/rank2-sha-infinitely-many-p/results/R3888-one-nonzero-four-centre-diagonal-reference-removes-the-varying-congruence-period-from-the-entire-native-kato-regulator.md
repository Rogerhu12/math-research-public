# R3888 — One nonzero four-centre diagonal reference removes the varying congruence period from the entire native Kato regulator

**已证明（本文明确陈述的中间结论），主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-one-nonzero-four-centre-diagonal-reference-removes-the-varying-congruence-period-from-the-entire-native-kato-regulator.md)。以下保留全部证明正文。

# One nonzero four-centre diagonal reference removes the varying congruence period from the entire native Kato regulator

Write $\psi=\psi_{225}$, $\psi_C=\psi_{25}$ and $\psi_B=\psi_{2025}$. Use the [crossed diagonal family](../notes/2026-12-14-the-entire-original-cm-point-quotient-is-the-explicit-regulator-of-a-fixed-rank-zero-kato-line-in-a-crossed-diagonal-family.md). Its two finite inducing characters are $g=\theta$ and $h=\eta^{-1}\theta$, where $\eta^2=\psi_C/\psi$ is the fixed cubic direction and $\psi_B=\psi\eta$. The four characters of the specialized triple in the order of Castella's factorization are
$$
          X=\psi\theta^2,\quad Y=\psi_C\theta^{-2},\quad \psi_C,\quad\psi.
$$
Both $X$ and $Y$ have nonzero central value, and only the second slot has the reversed Selmer condition. The weight-two modular form in every triple below is the very same $f_B$. We use the same congruence-ideal generator of its ordinary Hida family in the two triple-product interpolation formulas at each $p$.

**Theorem.** There is a second pair of fixed weight-one CM forms on the same weight-two form, giving a balanced reference diagonal class with the same second CM representation $V_Y$, and a positive-density set of ordinary study primes on the strong old ray, with the following properties. Its explicit reciprocity value $\mathscr L_{\rm ref}(0,0)$ is nonzero. For the two triples put
$$
 e_j=\prod_{v\in\Sigma_{{\rm exc},j}}(1+v^{-1}),\qquad
                 \widetilde{\mathscr L}_j=\mathscr L_j/e_j.
$$
These are exactly the exceptional factors of Hsieh's interpolation as stated in Castella's Theorem 2.2.1. Define $H(T)$ by
$$
 H(T)=\left(\frac{K_C(T)K_C(\iota T)}{K_C(0)^2}\right)^{1/2},
 \qquad H(0)=1,\qquad \iota T=(1+T)^{-1}-1.
$$
Then there is **one fixed nonzero algebraic number** $d$, independent of $p$ and $T$, such that for the chosen coefficient embeddings,
$$
 \frac{\widetilde{\mathscr L}_{\rm orig}(0,T)}
      {\widetilde{\mathscr L}_{\rm ref}(0,0)}
      =\pm\iota_p(d)\,Q(T)H(T).                                      \tag{1}
$$
Here $Q(T)$ is the [actual quotient of the two native old CM periods](../notes/2026-12-13-the-true-inverse-weight-cm-point-logarithms-measure-exactly-half-the-anticyclotomic-katz-lambda-invariant.md), not a quotient defined from the two new diagonal classes. The sign accounts for the two choices of square root in the triple-product interpolation. At each $p$ it is the same for the whole series. Outside the fixed primes dividing $d$ or its denominator, the scale in (1) is an integral unit. In particular the two integral power series on the two sides of (1), with their unit factors removed, have the same zeroth-order ideal, the same first-coefficient ideal (their constant terms vanish), and the same ideals of all initial coefficient lists over the common integral coefficient ring. This conclusion concerns the calibrated ratio and does not assume that $\mathscr L_{\rm ref}(0,0)$ is itself integrally primitive.

## A reference which keeps the full second representation

Take a second odd split prime $\ell'$ away from the old levels, the conductor of $\theta$ and the defining modulus of the old splitting ray. Choose a fixed anticyclotomic character $\epsilon$ of $\ell'$-power order in its ring class tower such that $\psi_C\epsilon^2$ and $\psi\epsilon^{-2}$ have nonzero central values. Existence follows by simultaneous application of the one-variable Greenberg--Rohrlich theorem to $\psi_C$ and $\psi$, by the argument of [Castella, Proposition 6.1.1](https://web.math.ucsb.edu/~castella/Kato-Schoen.pdf). Write
$$
 g'=g\epsilon,\qquad h'=h\epsilon^{-1}.
$$
The products $g'h'$ and $(g')^c(h')^c$ agree exactly with $gh$ and $g^ch^c$. Thus the reference list is
$$
             X,\quad Y,\quad C'=\psi_C\epsilon^2,\quad E'=\psi\epsilon^{-2}.
$$
All four signs are positive and all four central values are nonzero. The full second induced representation and its chosen ordinary CM line remain the same as Galois representations. At $\ell'$ only the two Artin factors ramify, just as at the first external prime. At old primes the first Artin inducing character is unramified. Hence the common tame gcd is square-free, so both triples obey Castella's (T). Each finite character giving an Artin form is nontrivial and different from its conjugate.

Restrict the study primes from the crossed theorem by complete splitting in the $\epsilon$-field. It is disjoint from the compositum of the old ray field and the $\theta$-field over $K$: every nontrivial subextension in the $\epsilon$-field ramifies at $\ell'$ while that compositum is unramified there. This follows from class number one and equality of the two conjugate inertia subgroups in the cyclic anticyclotomic group. The restriction therefore preserves positive density. At a retained prime $\epsilon(\mathfrak p)=\epsilon(\bar{\mathfrak p})=1$, the two pairs of Artin refinements in the two triples have identical local characters, and residual distinction holds for both. The reversed-class argument and rank-zero control in the crossed theorem apply to the reference as well. Its specialization at $(0,0)$ is a nonzero multiple of the original Kato zeta element for $Y$: explicit reciprocity gives a nonzero local value by the four nonzero centers. The entire reference family on $W_1=0$ and the original family on that slice take values in this same global line over the characteristic-zero formal neighborhood.

## Cancellation of the Hida periods

Use the same arithmetic generator in the two $W_2$ coordinates, the same pair of CM periods and the primitive Katz convention for each Hecke character. Denote its series by $K_\nu$. For the exceptional-factor-normalized functions we claim that the following single $b_p\ne0$ works in both lines:
$$
 \begin{aligned}
 \widetilde{\mathscr L}_{\rm orig}(0,T)^2
      &=b_p K_X(0)K_Y(0)K_C(\iota T)K_E(T),\\
 \widetilde{\mathscr L}_{\rm ref}(0,0)^2
      &=b_p K_X(0)K_Y(0)K_{C'}(0)K_{E'}(0).
 \end{aligned}                                                       \tag{2}
$$
This needs a comparison of the constants in the proof of factorization, since two unrelated unspecified elements of $\mathcal W[1/p]^\times$ would not imply (2). At the pairs of finite-order characters tested in [Castella, Proposition 3.3.1 and its proof, equations (3.9)--(3.12)](https://web.math.ucsb.edu/~castella/Kato-Schoen.pdf), the completed complex factor is the product of the four ordinary Hecke $L$-values times $\pi^{-4}$, and the local factor at $p$ is the product of the four corresponding Katz local factors. Hsieh's remaining tame multiplier is precisely $e_j^2$, divided out above. Formula (3.11) for the interpolation period contains only the Petersson norm of $\varphi$, the chosen congruence generator $\eta_\varphi$ at its fixed weight-two specialization, and the two ordinary-root multipliers for $\lambda_0$. Formula (3.12) expresses its square with the common CM period pair. All these data are identical in the two lines. With the primitive interpolation of Theorem 2.1.1 at each character's own prime-to-$p$ conductor, the remaining discriminant, class number and unit-index factors are the same for both quadruples. This gives the same $b_p$ at the finite-order tests, hence in the two bounded-series factorizations. Equivalently one can divide the two cross-multiplied interpolation identities before replacing the common period by (3.12). No division at a possibly zero twist is needed.

On the strong old ray $K_C$ is an integral unit and the proved original comparison supplies a fixed $c\in\overline{\mathbf Q}^{\,\times}$ with $Q(T)^2K_C(T)=cK_E(T)$. It remains to compare three rank-zero central factors in (2). There is a fixed nonzero algebraic number $b$ such that
$$
                   \frac{K_C(0)^2}{K_{C'}(0)K_{E'}(0)}=\iota_p(b).     \tag{3}
$$
Indeed all three infinity types are the same. The two CM period powers in the numerator and denominator cancel. At each retained $p$, $\psi_C,\psi$ have the same marked prime-to-principal-unit factor since the old cubic direction is split, and $\epsilon$ is locally trivial at both places over $p$. Thus the three local factors in Katz's interpolation are identical, including the same unramified Euler corrections. With primitive conductor normalization the remaining factors involve only the fixed Hecke characters and the old complex centers. Their ratio is algebraic by the algebraicity of CM critical values with common infinity type and periods. The factors are nonzero; in particular the good Frobenius roots of weight two have complex absolute value $\sqrt p$. This proves (3), with its fixed coefficient embeddings, rather than merely equality of valuations at the varying primes.

Dividing the two lines of (2), applying (3), and substituting (1) of the native Katz comparison gives
$$
 \left(\frac{\widetilde{\mathscr L}_{\rm orig}(0,T)}
                 {\widetilde{\mathscr L}_{\rm ref}(0,0)}\right)^2
      =\iota_p(b/c)Q(T)^2H(T)^2 .
$$
Take $d$ to be one algebraic square root of $b/c$. In the fraction field of the common coefficient series any two square roots differ by one sign. This proves (1). Since $H(0)=1$ and $H$ and $H^{-1}$ are integral, multiplication by $H$ preserves the ideal generated by each initial coefficient list. Thus (1) compares the genuine arithmetic reciprocity readings integrally at all but finitely many retained study primes even if the two individual congruence periods have varying valuations.

In particular the absolute valuation of the relative first derivative is exactly $v_p(Q'(0))$, allowing infinity on both sides. The earlier [two-point mixed ordinary height identity, equation (4)](../notes/2026-12-11-the-ordinary-physical-first-derivative-detects-finiteness-in-both-directions-and-its-mixed-point-height-fixes-the-scale.md) includes the additional original signed scalar $c(p)$ multiplying the Mordell--Weil height. Formula (1) removes the independent congruence and reference scales, while preserving this native arithmetic scalar inside $Q'(0)$. The two actual global classes lie in the same line; the two explicit reciprocity maps are attached to their respective Hida triples. Obtaining the same integral constant for a ratio of their raw cohomology coordinates would in addition require control of the corresponding local period maps on the common line.
