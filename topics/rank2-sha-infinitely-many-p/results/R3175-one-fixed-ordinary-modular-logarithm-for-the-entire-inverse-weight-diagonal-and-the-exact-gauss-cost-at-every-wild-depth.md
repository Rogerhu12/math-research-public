# R3175 — One fixed ordinary modular logarithm for the entire inverse-weight diagonal and the exact Gauss cost at every wild depth

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-one-fixed-ordinary-modular-logarithm-for-the-entire-inverse-weight-diagonal-and-the-exact-gauss-cost-at-every-wild-depth.md)。以下保留全部证明正文。

# One fixed ordinary modular logarithm for the entire inverse-weight diagonal and the exact Gauss cost at every wild depth

Let $p=\pi\bar\pi$ be a sufficiently large split strong-ray prime for the original $A=E_{225}$, $B=E_{2025}$ and $C=E_{25}$, with the embedding at $\pi$. Use the original Artin row $J_B(X,Y)$ and its original old marked elliptic curves $D_r$, coefficients $c_r$, and isogeny degrees $d_r$. Write $\gamma=1+p$ and $\omega=\omega_p$. There is one normalized ordinary weight-two form $f^+$, fixed as the wild depth varies, such that the original inverse-weight readings on a whole diagonal are explicit finite sums of logarithms on its modular quotient.

Let $\chi$ be a finite wild character, including $1$, extended trivially over the tame units. Write $h$ for its order exponent, $b=h+1$, $M=p^b$, $\theta=\omega\chi$, and choose a primitive $M$-th root $\zeta_M$ compatibly with the Tate expansion and the marked ordinary component. Put
$$
 X_\chi=\gamma^{-1}\chi(\gamma)-1,\qquad
 Y_\chi=\chi(\gamma)-1,\qquad
 G_\chi=\sum_{v\in(\mathbf Z/M)^\times}\theta(v)^{-1}\zeta_M^v .
$$
Let $n(v/M)$ denote the modular correspondence from the common finite level defined by $z\mapsto z+v/M$. In the following formula use the connected generator marking of $D_r$ on that level. Explicitly, one may use a full old refinement and the multiplicative cusp and transport the deeper canonical marking before applying the correspondence; the upper triangular translation needs only the connected generator at the deeper $\Gamma_1$ level as checked below. If $j_+$ is the cusp-based map to the quotient of $f^+$, use the differential $\omega_+$ with expansion $f^+(Q)\,dQ/Q$. Then the actual finite sum
$$
 S_\chi=\sum_r c_r\langle d_r\rangle^{1/2}\chi(d_r)^{-1}
       \sum_{v\in(\mathbf Z/M)^\times}\theta(v)^{-1}
          \log_{\omega_+} j_+\big(n(v/M) D_r\big)
      =G_\chi J_B(X_\chi,Y_\chi).                                      \tag{1}
$$
Here each summand uses the same modular quotient and differential. No isogeny between the different primitive newform quotients at growing conductor is used.

## Matching the two ideal characters

In the geometric ideal convention $\psi_B((\beta))=\epsilon_B(\beta)\beta$ and $\Omega$ is the old cubic character. Set
$$
 \xi^+((\beta))=\Omega^{-1}((\beta))\beta\,\omega(\beta)^{-1},
 \qquad
 \Lambda^+((\beta))=\epsilon_B(\beta)\omega(\bar\beta)^{-1},
 \qquad f^+=\theta_K(\xi^+).
$$
The unique $U_p$ eigenvalue is $\xi^+(\bar{\mathfrak p})$, a unit in the chosen embedding. These are the characters of the [fixed ordinary Heegner construction](../notes/2026-12-13-one-fixed-ordinary-weight-two-quotient-and-a-norm-compatible-heegner-point-for-all-the-genuine-inverse-weight-characters.md). Put $\chi_{\rm ac}((\beta))=\chi(\beta/\bar\beta)$. On taking the opposite finite weight to be $\nu=\chi$, the actual characters from [the holomorphic point formula](../notes/2026-12-13-the-actual-ordinary-point-quotient-is-nonzero-at-every-inverse-weight-wild-character-by-a-holomorphic-rank-one-cm-point.md) satisfy
$$
 \begin{aligned}
  \xi^-_{\chi,\chi}((\beta))
   &=\Omega^{-1}((\beta))\beta\,\omega(\bar\beta)
                                      \chi(\bar\beta)\chi(\beta)
      =\xi^+((\beta))\,\theta(\mathrm N\beta),\\
  \Lambda^-_{\chi,\chi}((\beta))
   &=\epsilon_B(\beta)\omega(\beta)\chi(\beta)^2
      =\Lambda^+((\beta))\,\chi_{\rm ac}((\beta))\theta(\mathrm N\beta).
 \end{aligned}                                                          \tag{2}
$$
The identities are on ideals prime to the old level and $p$ and hence determine the Hecke characters. The toric base-change factors consequently agree exactly with those for the fixed ordinary pair with toric character $\Lambda^+\chi_{\rm ac}$. Its second factor also varies with $\chi$ on this diagonal. The comparison applies at $\chi=1$ with tame Dirichlet twist $\omega$.

## The actual normalized primitive on the marked curves

At our pair of coordinates the coefficient of the Artin source on a good unit ideal, after replacing the ideal by its conjugate, is $\xi^-_{\chi,\chi}((\beta))/\mathrm N\beta$. All indices divisible by $p$ are deleted. The true differential is therefore the unit-index twist
$$
          \sum_{(n,p)=1} a_n(f^+)\theta(n) Q^n\,dQ/Q.                   \tag{3}
$$
This follows term by term from (2), also at old Euler factors: the fixed old conductor on the inducing character is unchanged under the rational twist unramified there. At $h>0$ both inducing primes at $p$ are ramified on the left of (2), whereas at $h=0$ one of them is unramified. Formula (3) in the latter case retains the original deletion.

Pull the fixed form back through the finite translations. Their normalized sum as differentials is (3), since
$$
 \sum_{v\in(\mathbf Z/M)^\times}\theta(v)^{-1}\zeta_M^{vn}
 =\begin{cases}G_\chi\theta(n)&(n,p)=1,\\0&p\mid n.\end{cases}
$$
The character $\theta$ has exact conductor $M$, including when $M=p$. The equality of the differentials holds on a common modular curve by the expansion principle. One can take $\Gamma_1(Np^{2b+1})$ with fixed old refinement $N$ large enough. Indeed conjugation of a source matrix by $n(v/M)$ changes the diagonal entries by multiples of its lower-left entry divided by $M$; the upper-right entry has in addition the terms $(v/M)(d-a)$ and $-(v/M)^2 c$. All the needed entries are integral and the new lower-right entry is $1\bmod p$. For old full markings one can choose $v$ in its residue class modulo $M$ divisible by $N$, keeping the target old level. Changing the lift by $M$ gives an integral upper translation, and with the old congruence imposed the target marking is the same. At the width-one cusp the translation sends $Q$ to $\zeta_M^v Q$, with unchanged $dQ/Q$. Its pullback of the modular abelian logarithm is the Coleman primitive of the translated differential vanishing at this cusp. Changing a cusp used for a modular parametrization changes its image by torsion.

The original unit-index primitive with zero constant term is rigid on the ordinary marked component. Its differential is (3) there. Equality with the sum of these Coleman primitives follows on the entire connected ordinary component by uniqueness from the cusp; one can equally use the abelian logarithm of the sum of the pulled back Abel–Jacobi maps. This is the same potentially good CM case of Coleman uniqueness used in the [original inverse-operator formula](../notes/2026-12-13-one-negative-ideal-weight-gives-actual-cm-point-logarithms-on-primitive-weight-two-quotients-and-a-depth-independent-two-digit-test.md). The deeper canonical generator required for this comparison is supplied by the same connected Igusa marking. Evaluating on $D_r$ and restoring the old degree factor $\langle d_r\rangle^{1/2}(\chi^2)(d_r)^{-1/2}$ proves (1). The square root of an odd-order character identifies the last factor with $\chi(d_r)^{-1}$.

## Exact valuations of the raw sums of ordinary logarithms

For $h=0$,
$$
                   v_p(G_1)=\frac{1}{p-1}.
$$
In fact the constant term in expanding $\sum_v\omega(v)^{-1}(1+(\zeta_p-1))^v$ vanishes, and the coefficient of $\zeta_p-1$ reduces modulo $p$ to $p-1$. For $h>0$,
$$
                          v_p(G_\chi)=\frac b2 .                         \tag{4}
$$
To see this without a phase convention for quadratic Gauss sums, group terms under units $1+p^{b-1}t$. Primitivity forces just one nonzero class of $v\bmod p$ to survive, determined by the restriction of $\chi$ to these last units. On that class the tame factor $\omega(v)^{-1}$ is constant. Removing it changes the Gauss sum only by a root of unity. The remaining pure wild character and the additive phase take values in $\mathbf Q_p(\mu_{p^b})$; the local automorphism acting by inversion on these roots carries the Gauss sum to that for the inverse wild character up to the unit value at $-1$. The product of the inverse-character Gauss sums is $p^b$ up to that value. Their valuations coincide, giving (4).

Let $\lambda_p$ denote the degree of the original unary angular series. The [actual Artin quotient and Katz equality](../notes/2026-12-13-the-true-inverse-weight-cm-point-logarithms-measure-exactly-half-the-anticyclotomic-katz-lambda-invariant.md) and the [degree comparison on the original angular coordinate](../notes/2026-12-12-the-exact-global-weight-scale-and-the-full-ordinary-angular-convolution-square.md) give, whenever $\varphi(p^h)>\lambda_p$ and $h>0$,
$$
              v_p(S_\chi)=\frac{h+1}{2}+
                                   \frac{\lambda_p}{\varphi(p^h)}.       \tag{5}
$$
The [endpoint sieve](../notes/2026-12-12-nonvanishing-at-conductor-p-cubed-on-the-original-pure-wild-orbit-by-sieving-the-critical-angular-shell.md) ensures this holds for every $h\ge2$ at all sufficiently large primes on the ray. Write $Q=J_B(X,0)/J_C(X,0)$ with the unit reference row. At the unramified wild character one has the separate exact formula
$$
       v_p(S_1)=\frac1{p-1}+v_p Q(\gamma^{-1}-1).                       \tag{6}
$$
Thus $v_p(S_1)<2+1/(p-1)$ would suffice for finiteness of the entire original usual primary at this prime. The rank-one point theorem makes this fixed-quotient sum nonzero at every such prime. A bound below the displayed threshold for infinitely many primes is still needed.
