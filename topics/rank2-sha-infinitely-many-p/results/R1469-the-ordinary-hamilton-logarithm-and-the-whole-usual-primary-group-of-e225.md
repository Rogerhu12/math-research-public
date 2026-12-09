# R1469 — 原Hamilton普通首对数与E225整个通常主部

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-09-the-ordinary-hamilton-logarithm-and-the-usual-primary-group-of-the-curve-with-coefficient-225.md)。以下保留全部证明正文。

# The ordinary Hamilton logarithm and the usual primary group of the curve with coefficient 225

Put $K=\mathbf Q(\delta)$, $\delta^2=-3$. Let $E_d$ denote $y^2=x^3+d$, and use its type $(1,0)$ Hecke character $\phi_d$ in a common CM type. On the Hamilton algebra $B=K+bK$, $b^2=-2$, $b t=\bar t b$, let $f$ be the algebraic class function of the transfer of $\operatorname{AI}_K\phi_{300}$ with full right finite toric marking $\Omega^{-1}$, where $\Omega=\phi_{225}/\phi_{300}$. Then
$$
                   \phi_{300}\Omega=\phi_{225},\qquad
                   \phi_{300}\Omega^{-1}=\phi_{400}.                \tag{1}
$$
We use exactly the normalization of [the global Hamilton product](../notes/2026-12-08-global-norm-one-products-for-every-depth-of-the-principal-hamilton-derivative.md). Thus $R(b^{\mathrm{old}})f=\bar f$ and, after one fixed denominator is cleared, $f=a+\delta w$ with $a,w$ rational integer valued. The local line at the division prime $2$, the ramified torus at the split quaternion place $3$ with its uniformizer value, the quinary line, and the archimedean constant are the ones constructed in [the Hamilton comparison](../notes/2026-12-08-the-hamilton-quaternionic-model-for-the-original-rank-two-signed-derivative-and-its-four-integral-cm-axes.md). In particular $f(1)=0$ by the untwisted toric period and $L(E_{225},1)=0$. The earlier signed comparison of this Hamilton vector treats study primes inert in $K$.

Here take any sufficiently large good $p=\mathfrak p\bar{\mathfrak p}$ split in $K$, with a fixed embedding at $\mathfrak p$. Let $\alpha_d=\phi_d(\bar{\mathfrak p})$ be the unit root of $X^2-a_p(E_d)X+p$. The other root for $d=300$ is $\beta=p/\alpha$ with $\alpha=\alpha_{300}$. In the split coordinates of $B$ let $t=X/Y$ for a column $[X:Y]$. The torus acts by multiplication, and $b$ acts by $t\mapsto-2/t$. Put $U=\mathbf Z_p^\times$. For a vector spherical at $p$, the ordinary boundary measure $\eta_f$ on a depth-$n$ ball with terminal vertex $v$ and parent $\widehat v$ is
$$
      \eta_f(C_v)=\alpha^{-n}\big(f(v)-\alpha^{-1}f(\widehat v)\big).
                                                                    \tag{2}
$$
These values are additive by the spherical eigenvalue $\alpha+p/\alpha$, and bounded since the fixed definite class function has finite range. The same formula with the same $\alpha$ applies to $\bar f$ and $w$ because the Hecke eigenvalues of the lift are rational. Define the physical logarithmic periods $J_f=\int_U\log_p(t)\,d\eta_f(t)$ and $J_w=\int_U\log_p(t)\,d\eta_w(t)$. We prove
$$
       J_w\ne0\quad\Longrightarrow\quad
                  \Sha(E_{225}/\mathbf Q)[p^\infty]\text{ is finite}.       \tag{3}
$$
The criterion applies to all sufficiently large split study primes. An auxiliary field used to evaluate a global product can impose further splitting conditions at these primes.

## The two marked theta measures and the primitive split sphere

Let $\Gamma=\mathbf Z_p^\times/\mu_{p-1}$. Write $\Theta_f$ for the pushforward of $\eta_f|_U$ to $\Gamma$. For a continuous character $\chi$ of $\Gamma$ write $\Theta_f(\chi)$ for its integral. Write $\iota$ for inversion on the Iwasawa algebra, and $[u]$ for the group-like element of a unit $u$, so $[u](\chi)=\chi(u)$. The two neighbors on the original $K_p$ axis, and likewise every vertex on this axis, have value zero. Indeed these vertices are represented by powers of a principal generator of $\mathfrak p$ or its inverse. Rational left translation moves this torus element onto the full old markings, where it acts by a scalar, while all other good coordinates are integral spherical stabilizers. The scalar multiplies $f(1)=0$. The sum of (2) over the remaining $p-1$ first neighbors is therefore zero by the Hecke relation at the root, giving $\Theta_f(1)=0$. Rational left invariance under $b$, with all good components of $b$ outside $p$ units, gives
$$
    \Theta_{\bar f}(\chi^{-1})=\chi(-2)^{-1}\Theta_f(\chi),\qquad
    J_{\bar f}=(\log_p(-2))\Theta_f(1)-J_f=-J_f,\qquad
    J_w=J_f/\delta.                                                  \tag{4}
$$
Here $b_p$ fixes the spherical root and hence carries complete marked balls, including their parent terms, to the corresponding balls under $-2/t$. In particular (4) identifies the first derivatives only after the mass has been taken into account. We will square the pure toric measure $\Theta_f$.

Let $\chi$ be a nontrivial finite wild character of conductor $p^n$, $n\ge2$. Put $v_{n,c}$ for $\mathbf Z_p(c,1)+p^n\mathbf Z_p^2$, $c\in(\mathbf Z/p^n)^\times$. On each parent the sum of $\chi$ on its $p$ children is zero. Consequently
$$
       \Theta_f(\chi)=\alpha^{-n}
                 \sum_{c\in(\mathbf Z/p^n)^\times}\chi(c) f(v_{n,c}).
                                                                    \tag{5}
$$
As in [the complete split wild distributions](../notes/2026-12-09-the-complete-split-ordinary-wild-distributions-of-the-two-rank-one-ternary-components.md), the counting sum divided by $\varphi(p^n)$ is the probability toric period of the translate at $v_{n,1}$, up to the fixed Haar normalization. Class number one reduces the finite ideles to local units, and $\chi$ is trivial on the diagonal $\mu_6$. At $2$ and $5$ the unramified anticyclotomic component is trivial on a rational uniformizer. At the place above $3$ its value on $\delta$ has square one, hence is one for odd $p$-power order. All old local factors, including the character on that uniformizer, are therefore independent of $\chi$.

For completeness, take a spherical Whittaker vector $W^0$ with $W^0(1)=1$, an additive character $\psi$ of conductor $\mathbf Z_p$ and unit multiplicative Haar mass one. The matrix $g_n=\left(\begin{smallmatrix}p^n&1\\0&1\end{smallmatrix}\right)$ carries the spherical root to $v_{n,1}$. Writing $a(u)=\operatorname{diag}(u,1)$ gives
$$
               W^0(a(u)g_n)=\psi(u)\,W^0(a(p^n u)).
$$
In the split-torus Mellin functional for $\Omega_p\chi_p$ the unit integral of $\chi_p(v)\psi(p^k v)$ vanishes except for $k=-n$. On this shell the spherical value is one. The finite unit Gauss integral and its Hermitian dual have product $p^n/\varphi(p^n)^2$. Indeed a primitive Gauss sum and its complex conjugate have product $p^n$, and a constant value on the shell arising from the uniformizer of the full torus character cancels with its inverse. The global toric formula uses the normalized local pairing, which is proportional to this product by a nonzero factor independent of $\chi$ and $n$: the local base-change factors at $p$ are one for these ramified characters, and the spherical vector norm, the local adjoint value, the zeta factors and the Haar measures are fixed. At each bad place the chosen vector belongs to the full prescribed toric line. Its compact Hermitian pairing with itself, with the matching character, is nonzero. All remaining good unramified local pairings have the usual spherical normalization. The weight at infinity is fixed.

Bilinearizing the explicit Waldspurger formula now gives the following interpolation for $\Theta_f(\chi)\Theta_{\bar f}(\chi^{-1})$. It contains the complex primitive central values
$$
             L_K(\phi_{225}\chi,1)L_K(\phi_{400}\chi^{-1},1)           \tag{6}
$$
with one fixed product of periods and a fixed nonzero global constant. Here conjugation of ideals in the second base-change factor gives the inverse wild character. The common scalar choices of (1) fix an orientation of the Artin label; simultaneously replacing $\chi$ by $\chi^{-1}$ in every series gives the same order and implication (3). Relative to the normalized primitive complex product the conductor-dependent local multiplier is precisely
$$
                             p^n\alpha^{-2n}.                        \tag{7}
$$
The two counting indices in (5) exactly remove the two probability denominators. The Hermitian conjugate in Waldspurger is taken on the algebraic global class functions and on the finite character. Both ordinary transforms on the left have the chosen physical unit root, including the one for $\bar f$; we apply this normalization to the two raw algebraic counting sums after the Hermitian formula.

## The primitive Katz branches and their local factors

Write $A_d$ for the primitive two-variable Katz measure, twisted by the $\mathfrak p$-avatar of $\phi_d$ and restricted to the anticyclotomic line in this same embedding. The convention is the one of [the ordinary Selmer comparison](../notes/2026-12-08-the-split-ordinary-selmer-bound-on-the-same-diagonal-central-values.md). Evaluating at $\chi$ interpolates $L_K(\phi_d\chi,1)$: the expression $L_K((\phi_d\chi)^{-1},0)$ can be written $L_K(\bar\phi_d\chi^{-1},1)$ and one conjugates ideals, using $\chi^c=\chi^{-1}$. The choice of a common Artin inversion or generator replaces $\Gamma$ throughout by the correspondingly marked generator. The two variables $\chi,\chi^{-1}$ in (6) are opposite.

Here is the ordinary local-factor check, including away from a ray on which all finite parts on $\lambda$ might be one. In [Burungale and Disegni, AIF **70** (2020), §§2.3–2.5, equations (2.8)–(2.13) and the proof of Lemma 2.4](https://numdam.org/item/10.5802/aif.3381.pdf), the two complementary CM types give precisely the two Rankin factors after the conjugate place is relabeled. The argument for the local interpolation applies to our central product using (1); its comparison uses the two inverse local epsilon factors in the Katz normalization and the functional equation of Tate's local epsilon factor. For the two sufficiently ramified characters at a split prime, equation (2.13) expresses their product in the Rankin normalization as
$$
 \epsilon(0,\alpha^{-1}\Omega_{\mathfrak p}\chi_{\mathfrak p})
 \ \epsilon(0,\alpha^{-1}\Omega_{\bar{\mathfrak p}}
                          \chi_{\bar{\mathfrak p}}).
$$
Here $\alpha$ denotes the unramified character with uniformizer value $\alpha_{300}$ in the convention of (2.13); equation (2.13) is used with $\chi_0=\Omega$ and $\chi'=\chi$. Indeed the factor for $\phi_{300}(\Omega\chi)^{-1}$ is $\phi_{400}\chi^{-1}$, and conjugating the companion gives $\phi_{225}\chi$. The $\Omega$ values on the two uniformizers are inverse, and the two ramified unit characters are inverse. For additive conductor $\mathbf Z_p$, a common unramified multiplier of uniformizer value $\alpha^{-1}$ contributes $\alpha^{-n}$ to each epsilon at conductor $n$. The two unnormalized Gauss sums of the inverse unit characters have product $p^n\chi_{\mathfrak p}(-1)=p^n$. In particular this gives (7); any fixed change of self-dual Haar measure is constant and a change in the additive character by a unit contributes the character of a fixed element. Equivalently the two individual unramified unit roots of the CM factors satisfy
$$
               \alpha_{225}\alpha_{400}=\alpha_{300}^2
$$
by (1), for each split $p$. No comparison of the two individual finite characters at $\lambda$ is required. At infinity both weights are fixed. The algebraic period comparison is the last paragraph of the proof of Lemma 2.4: the adjoint period of the induced form is algebraically proportional to the product of the two CM periods. Changes to the chosen Néron and ordinary formal periods give constants in this fixed weight. This argument uses the interpolation and period comparison; it does not use a Gross–Zagier conclusion for a negative-sign family. The local factors removed in an imprimitive Katz normalization are restored before comparing (6). At the finitely many old places here every wild $\chi$ is trivial, as just proved, and the removed Euler factors are fixed and nonzero at the central point. The smoothing in an elliptic-unit construction can either be omitted as in the primitive measure or explicitly removed.

It follows from (5)–(7), (4) and the Katz interpolation that there exist $c_p\ne0$ and a fixed group-like unit $[u_p]$ with
$$
         \boxed{\ \Theta_f^2=c_p[u_p]\,A_{225}\,(\iota A_{400})\ }.   \tag{8}
$$
The constant can depend on the study prime; its size is immaterial for the order at the augmentation. Fixed shifts of the toric, conductor or Gauss markings are included in $[u_p]$. One can read the constant by taking any sufficiently deep primitive character at which both CM factors are nonzero. Such characters exist without assuming anything about the finiteness of the usual primary group: both positive-sign CM Katz series are nonzero by Agboola–Howard, Theorem 2.4.17(1), and, in the discretely valued ordinary period ring, a nonzero bounded integral one-variable series has only finitely many zeros in the open unit disk by preparation. Alternatively the nonzero Hermitian old pairings and the period comparison above already supply the constant.

The passage from deep characters to (8) uses *bounded* measures. For instance, if a bounded measure on $\Gamma$ vanishes at all finite characters above some fixed conductor, Fourier inversion on $\Gamma/\Gamma^{p^j}$ says that the mass of each deep coset is the mass of its fixed shallower ancestor divided by the number of its descendants. Boundedness forces each such ancestor mass to be zero; all higher and lower masses then vanish. Apply this to the difference of the two sides after (4), allowing products by convolution and fixed scalar denominators. No accumulation in the open $p$-adic unit disk of the numbers $\zeta_{p^j}-1$ is needed.

## The usual Selmer inequality and the comparison on the old ray

In the above normalization $A_{400}(1)$ is the nonzero algebraic central value times the ordinary period and $(1-\alpha_{400}^{-1})^2$. The complex central value is nonzero by the Fermat-cubic comparison in the cited Hamilton proof, also independently by the [54-curve certificate](../notes/2026-12-08-actions-certificate-for-the-fifty-four-fixed-cubic-twists.md). The Euler factor is nonzero since each Frobenius root has complex absolute value $\sqrt p$. In fact the Euler factor is a unit outside a finite set: $(0,20)$ is a rational point of order three; if the ordinary trace were $1\bmod p$ at a sufficiently large split prime, the Hasse bound would give $a_p=1$, incompatible with $3\mid\#E_{400}(\mathbf F_p)$ and $p\equiv1\bmod3$.

For $E_{225}$ the sign is $+$ and its exact rational rank is two. Apply [Agboola–Howard, *Anticyclotomic Iwasawa theory of CM elliptic curves*, Theorem 2.4.17(1), in particular (b)–(c), and (2.4)](https://web.math.ucsb.edu/~agboola/papers/bisi_aif_2006.pdf), labeling the physical prime by their $\mathfrak p^*$. The dual $X^*(D_\infty)$ of the usual $\mathfrak p^*$-primary Selmer group over the anticyclotomic extension is torsion and its characteristic ideal after coefficient extension is generated by this Katz specialization. These assertions in positive sign hold without a hypothesis of finite Tate–Shafarevich group over the base. The finite order period and Artin normalizations in (8) multiply the series by units near the augmentation or a nonzero scalar. Omitting the finitely many primes dividing the old ray class degree also allows their integral coefficient version.

For clarity, restriction and corestriction from $\mathbf Q$ to $K$ identify the usual rational Selmer group with the conjugation invariants over $K$, since $p>2$. Projection to the physical CM idempotent identifies these invariants with the one CM-primary Selmer group over $K$, the other idempotent being its conjugate. Restriction from $K$ to $D_\infty$ is injective there because residual connected inertia of order $p-1$ stays nontrivial in a pro-$p$ extension. Usual Kummer conditions survive restriction. On duals the quotient by augmentation of $X^*(D_\infty)$ consequently surjects onto the dual of the base group. Localizing at the augmentation DVR shows, as in the cited ordinary Selmer comparison, that
$$
  2\,\operatorname{ord}_{1}\Theta_f
      =\operatorname{ord}_{1}A_{225}
      \ \ge\ \operatorname{corank}_{\mathbf Z_p}
                     \operatorname{Sel}_{p^\infty}(E_{225}/\mathbf Q).      \tag{9}
$$
If $J_w\ne0$, (4) gives $J_f\ne0$; in the parameter $\gamma-1$ the derivative is $J_f/\log_p\gamma$ for a generator of the unit part of $\Gamma$. Since $\Theta_f(1)=0$, (9) bounds the usual corank by two. Subtracting the rational rank gives corank zero for the cofinitely generated $p$-primary Tate–Shafarevich group, which proves (3). In particular its infinitude forces $J_w=0$, at every sufficiently large good ordinary split prime without a restriction on the finite part of the Frobenius.

There is an additional direct check on the fixed split ray of the degree-$360$ Hermite rows. In [the corrected norm-sixteen comparison](../notes/2026-12-09-the-complete-norm-sixteen-operator-on-the-two-reference-periods-of-the-curve-with-coefficient-750.md) the marked line of $\pi_{750}$ in the order $(2500,225)$ is calibrated as a nonzero whole projective lift by a separate positive angular coefficient at the auxiliary prime seven. Reverse it by the global normalizer to obtain the order $(225,2500)$, including the associated inversion of the study character. Write $\Theta_{750}$ for this latter transfer. The same primitive split calculation gives an identity of bounded measures
$$
 \Theta_f^2\,c_{750,p}[u_{750,p}]\,(\iota A_{2500})
 =
 \Theta_{750}^2\,c_{300,p}[u_{300,p}]\,(\iota A_{400}).             \tag{10}
$$
Indeed for each nontrivial wild character with sufficiently large conductor the two sides contain the same common factor (6) for $E_{225}$ and both reference factors, times the same conductorial and period multipliers. This is cross multiplication and needs no division by the central value on the rank-two curve or by any of its twists. The multiplicity-one and seven-adic calibration on this original ray ensure that $\Theta_{750}$ refers to the physical section. Both theta measures have zero augmentation and both reference Katz measures have nonzero augmentation, in accord with the exact rank-zero central values. At order two, (10) equates the squares of the two native logarithms times nonzero scalars. Thus on the ray the ordinary implication also agrees with the original Hermite line. Equation (8), rather than an assertion of a common ray for both class tables, gives the extension to every sufficiently large good split $p$. Together with [the second-endpoint congruences](../notes/2026-12-09-the-ordinary-hamilton-logarithm-from-a-second-endpoint-and-a-rational-frobenius-test-at-both-reduction-types.md), criterion (3) applies to the ordinary prime set selected by the auxiliary totally real field. Proving that its original logarithm is nonzero for infinitely many primes remains an arithmetic requirement.
