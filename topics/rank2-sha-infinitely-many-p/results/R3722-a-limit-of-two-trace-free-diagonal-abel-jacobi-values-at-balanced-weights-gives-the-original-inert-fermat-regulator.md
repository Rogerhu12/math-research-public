# R3722 — A limit of two trace-free diagonal Abel–Jacobi values at balanced weights gives the original inert Fermat regulator

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-a-limit-of-two-trace-free-diagonal-abel-jacobi-values-at-balanced-weights-gives-the-original-inert-fermat-regulator.md)。以下保留全部证明正文。

# A limit of two trace-free diagonal Abel–Jacobi values at balanced weights gives the original inert Fermat regulator

Fix $q=19$ or $37$, $K=\mathbf Q(\sqrt{-3})$, $\delta=\sqrt{-3}$ with the earlier orientation, and a sufficiently large inert prime $p$. Put $f=f_0=\eta(3z)^2\eta(9z)^2$. Choose one of its two $p$-roots $\alpha$ and denote the other by $\beta=-\alpha$, so $\beta^2=-p$. Use the ordinary weight-one branches, the one-sided cubic old character $C$, its nonzero logarithmic ratio $L_C$, and the signed Rubin derivative $B'_q(0)$ of the [noncritical projection theorem](../notes/2026-12-14-two-ordinary-weight-one-branches-at-the-inert-study-prime-project-to-the-single-original-fermat-line-throughout-the-noncritical-spectrum.md). Here we take $C=\chi$ with the original marking. For each positive $s=(p-1)p^j$ with $j$ sufficiently large, let $Z^{\rm et}_{\alpha,e}(s)$ be the Bloch–Kato logarithmic evaluations of the genuine Bertolini–Seveso–Venerucci étale diagonal classes of weights $(2,1+s,1+s)$ at the fixed common tame level $N$, retaining the tame test correspondences and the ordinary branches. Set $Z_{\alpha,e}(s)=-N^{1-s}Z^{\rm et}_{\alpha,e}(s)$ by definition. In particular these are evaluations on explicitly rational multiples of the actual diagonal classes. They satisfy
$$
 \lim_{j\to\infty}\frac{Z_{\alpha,+}(s)+Z_{\alpha,-}(s)}
                              {2p^s s!}
   =\frac{L_C\log_p\gamma}{pK_\alpha}\,B'_q(0),\qquad
 K_\alpha=\frac{(\beta/p)(1-\beta/p)^2}{2(1+1/p)}.                   \tag{1}
$$
The evaluations pair only with the $f\otimes\operatorname{ad}^0(g_s)$ part of the genuine diagonal tensor, with its central twist understood. In particular, if the original signed derivative is nonzero, the valuation of the numerator in (1) is eventually exactly $s+v_p(s!)+v_p(L_C\log_p\gamma\, B'_q(0)/(pK_\alpha))$. If the derivative is zero, its valuation is at least $s+v_p(s!)+j-O_p(1)$. The cycles and input modular forms vary with $s$. A nonzero limit at infinitely many inert study primes would establish the desired usual finiteness for one of the original curves.

## The matched branches and the tame test

Write $\epsilon_K$ for the quadratic character of $K$, $C_{\mathbf Q}$ for the restriction of the one-sided Hecke character to rational idèles, and $\varpi=\epsilon_K C_{\mathbf Q}$. The primitive theta forms $F_C,F_{\bar C}$ have inverse nebentypen. In fact $F_{\bar C}$ is the primitive twist $F_C\otimes\varpi^{-1}$, by induction from $K$ and conjugation of the inducing variable. For each ordinary root of $F_C$ take the unique ordinary branch $g_e(s)$ through it, normalized at the first coefficient. Match it to the branch $h_e(s)$ through the root multiplied by $\varpi(p)^{-1}$ on $F_{\bar C}$. Then at the crystalline arithmetic weights in this disc, the primitive newforms satisfy
$$
                              h_e^0(s)=g_e^0(s)\otimes\varpi^{-1}.
$$
Indeed twisting the ordinary representation by the fixed tame character gives the indicated system away from the tame level and the indicated ordinary quotient at $p$. At $q$ one inducing line is unramified and the other has the cubic tame character. At $3$ the inertia characters are $1,\epsilon_{K,3}$. These types persist on small branches: the finite tame characters are distinct, the unramified principal-series parameters vary, and a monodromy operator between the lines would have to preserve their inertia characters. The twist interchanges the ramified and unramified labels locally, leaving the conductor exponent one. Taking minimal newvectors thus gives tame level $3q$. Equivalently twist the system in raised tame level and take its primitive system at the classical points, then use ordinary uniqueness at the specified regular weight-one refinement. At a divisor of the twisting conductor the newvector has its true local Euler coefficient; zero extension of a Dirichlet twist of Fourier coefficients there would give a different test.

Let $\mathcal D_9$ keep the Fourier indices divisible by $9$, and set
$$
 M(x,y)=-xy+3\big((\mathcal D_9x)y+x(\mathcal D_9y)\big),\qquad
 \mathcal L(H)=\big(\Pi_1(U_q+1)H\big)^{[3q]}.
$$
Here $\Pi_1$ keeps indices $1\bmod 3$. All are fixed tame tests in the earlier projection theorem. In particular $\mathcal D_9$ is the actual coefficient extraction, realized by a finite sum of additive translates, or by $V_9 U_3^2$; it commutes on expansions with multiplication of the $n$-th coefficient by a function of $n$. A common fixed tame level accommodates every test, including output correspondences. A finite output correspondence can equivalently be moved by adjunction onto the $f$-test.

At this tame level take the projection to the $\alpha$-refinement of the $f$-packet in slopes $<1$ and a linear functional on its tame oldspace with value one on $f_\alpha^{[3q]}$, where $f_\alpha=f-\beta V_pf$. Fix this functional once, for example by using dual oldvectors in the nondegenerate classical Petersson Gram matrix in the tame variables. Apply it following the slope projection and denote the resulting functional by $\lambda_\alpha$. The two $p$-refinements are distinct and noncritical. The value on $f^{[3q]}$ is $1/2$ since $a_p(f)=0$. Equivalently one can use linear combinations of the old tests and normalized eigenfunctionals of [Graham–Pilloni–Rodrigues Jacinto, §§7.1–7.2](https://doi.org/10.1112/S0010437X25102479). On each $e$ define an analytic germ
$$
 A_{\alpha,e}(s)=
 \lambda_\alpha\mathcal L M\big(h_e(s),\nabla^{-s}g_e(s)^{[p]}\big).
                                                                         \tag{2}
$$
Here the power on the $p$-units is $\langle n\rangle^{-s}$, where $\langle n\rangle$ removes the Teichmüller component. The differentiated input of weight $1+s$ becomes holomorphic overconvergent of weight $1-s$ by precisely the reflected Bol argument in the [proper trace theorem](../notes/2026-12-14-a-single-fixed-proper-modular-parametrization-traces-the-true-inert-fermat-differential-to-its-original-rubin-derivative.md), applied separately to each branch with the variable negated. Thus the fixed-weight-two functional in (2) is regular on a small disc. On integral balanced weights the same simplification follows directly from $y-t=1$ in the expansion for the negative Gauss–Manin power in [Huang, §3.1](https://arxiv.org/pdf/2403.18620).

## Moving the derivative onto one input

In the symmetric version of (2) apply $\nabla^{-s/2}$ to each of the two depleted inputs. This keeps their torus weights fixed at $(1;0)$, and their product agrees with the weight convention in (2), up to the same fixed determinant trivialization. The symmetric and one-sided versions give identical noncritical projections at every $s$ in a small disc. Indeed, in a coefficient of degree divisible by $p^a$ write $A+B$ for the sum of the two input indices. If $p\nmid B$, then $p\nmid A$ and $\langle A\rangle/\langle B\rangle\equiv1\bmod p^a$, since $A\equiv-B\bmod p^a$ and the Teichmüller part of $-1$ is $-1$. Replacing the two half powers by the single power on $B$ therefore changes each product coefficient at such an index by $O(p^a)$ in valuation notation, i.e. an element of $p^{a-O(1)}\mathcal O$. Boundedness of the two normalized Hida systems on a smaller affinoid supplies a bound independent of the input indices. The same congruence applies after the tame extractions, dilations and $U_q$. At every such index the undepleted $h_e$ and its depletion give the same sum. The compact spectral cutoff argument at the end of the noncritical projection theorem now kills every slope $<1$ of the difference. Applying this at every point identifies the analytic germs.

For the two opposite old characters the logarithmic multipliers satisfy $L_{\bar C}=-L_C$: take the inverse unit tensor to be the conjugate-character vector $\tau u_\psi$ (the Frobenius transposition squares to one here), interchanging the two logged coordinates. A scalar change of this vector cancels in the ratio. At zero the two refinements of either input have identical depleted rows. Thus the derivative of their matched average is the sum of the two **mean** branch derivatives; it is independent of a choice of ordering of the matching. With $J_C$ as in (5) of the noncritical projection theorem, the unprojected symmetric mean derivative is $L_C J_C/2$. Since $M$ is symmetric, $J_{\bar C}=-J_C$. The true original form is $72\mathcal L J_C/\delta$. Consequently, for $A_\alpha=(A_{\alpha,+}+A_{\alpha,-})/2$,
$$
                 A'_\alpha(0)=-\frac{L_C\log_p\gamma}{p}B'_q(0).      \tag{3}
$$
Each individual $A_{\alpha,e}(0)$ is zero. At zero the test is a classical product of the two genuine weight-one forms with finite translates at $p,3,q$, projected to a classical $f$-packet. Every such trilinear period vanishes by the Harris–Kudla central period theorem: the unitarily centered $L$-value contains the active rank-two Fermat central factor. More explicitly $\operatorname{End}(\operatorname{Ind}C)=1\oplus\epsilon_K\oplus\operatorname{Ind}(C/C^c)$, and since $f$ is itself CM the last tensor with $f$ factors into the two opposite original cubic twists. The active one vanishes at its center. This argument applies directly to the classical Petersson pairings at the specified primes, including the two $p$-old inputs, without placing weight one in the range of a positive-weight interpolation theorem.

## Abel–Jacobi evaluation and the Euler normalization

Let $s=(p-1)p^j>0$ in the disc. At such weights the two inputs in (2) are the ordinary stabilizations of crystalline newforms of weight $1+s$. A $p$-new Steinberg representation of this weight and trivial wild character cannot be ordinary for $s>1$. The triple of weights is balanced. Use the integral class $\kappa_{N,(0,s-1,s-1)}$ of [Bertolini–Seveso–Venerucci, *Diagonal classes and the Bloch–Kato conjecture*, §2, equation (4)](https://www.uni-muenster.de/FB10/mjm/vol_13/mjm_vol_13_09.pdf). It is the Hochschild–Serre image of the diagonal pushforward of the integral invariant tensor. Define $Z^{\rm et}_{\alpha,e}(s)$ as the Bloch–Kato logarithm of its eigenspace image evaluated on $\eta_f^\alpha\otimes\omega_{g_e^0(s)}\otimes\omega_{h_e^0(s)}$ with the specified tame test. More explicitly, expand $M$ and $\mathcal L$ in finite correspondences, move the output tests onto the dual $f$ vector, and evaluate these pure triples linearly with the old Gram normalizations of $\lambda_\alpha$. Additive translates implementing the index extraction commute with the negative power. Tame correspondences on the output act on the dual vector by adjunction. This describes a linear combination of actual evaluations at one common level. The relation of the diagonal class to the étale Abel–Jacobi of a generalized diagonal cycle is [Bertolini–Seveso–Venerucci, *Reciprocity laws for balanced diagonal classes*, Proposition 3.7](https://www.math.mcgill.ca/darmon/pub/Articles/Research/70.DR3/asterisque.pdf); the explicit class in equation (4), rather than an unspecified comparison sign, fixes the orientation here.

Apply the 2020 paper's **Theorem A** directly. Its hypotheses here are $p\nmid N$, three weights at least two with balanced even total, product of nebentypen one, and target slope $1/2<2-1$. It allows arbitrary tame $N\ge 3$, including our level divisible by $27$, and requires Hecke eigenvectors only away from $N$ for the old test data. It takes the Coleman isotypic projection at the chosen root before the normalized Petersson pairing. Its split-unit-root test is precisely $\theta^{-s}g^{[p]}h$: replacing the $p$-stabilized second input by the primitive $h$ changes only terms with $p$ dividing the $h$-index, whose product with the depleted first input is killed by $U$. The coefficient $c$ in that theorem is $s+1$, so its logarithmic numerator is
$$
 (-1)^2 N^{s-1}(s-1)!(1-\beta/\alpha)(1-\beta/(p\alpha)).
$$
The definitions $Z=-N^{1-s}Z^{\rm et}$ and $(-1)^{s-1}=-1$ account for the sign and old-level scale in the display below. Huang's treatment of a family with square-free tame level is not invoked to identify a geometric normalization at our level.

With $u_e(s)=\alpha_{g_e}\alpha_{h_e}$ (the two ordinary eigenvalues), the two mixed products of the roots are both $p^s$, since $h_e^0=g_e^0\otimes\varpi^{-1}$. The product of the two nonordinary roots is $p^{2s}/u_e(s)$. The center is $1+s$ and the negative exponent parameter is $t=s$. Thus
$$
 A_{\alpha,e}(s)=\frac{(-1)^{s-1}}{(s-1)!}\,
  \frac{(1-\beta/p)^2(1-\beta u_e(s)p^{-1-s})
                    (1-\beta u_e(s)^{-1}p^{s-1})}{2(1+1/p)}
                       Z_{\alpha,e}(s).                                \tag{4}
$$
In particular no Euler factor in this formula vanishes. The valuation of the Euler quotient is $-s-1/2$. Multiplication by $p^s$ leaves a coefficient $K_{\alpha,e}(s)$ with common limit $K_\alpha$ in (1): each $u_e(0)=-1$ because the two matched roots at weight one have product $\alpha_g^2/\varpi(p)=-1$. More precisely $K_{\alpha,e}(s)=K_\alpha+O_p(s)$ along this sequence, by analyticity of $u_e$ and the faster decay of $p^s$ than $s$ in the $p$-adic absolute value. Signs use the positive even $s$, so that $(-1)^{s-1}=-1$.

Finally $A_{\alpha,e}(s)=O_p(s)$ for each branch. Dividing (4) by $s$ after removal of the displayed Euler and factorial scales gives
$$
 \frac{Z_{\alpha,+}(s)+Z_{\alpha,-}(s)}{2p^s s!}
              =-\frac{A_\alpha(s)}{sK_\alpha}+O_p(s).
$$
Here $O_p(s)$ is bounded in absolute value by a constant at the fixed $p$ times $|s|_p$. Formula (3) proves (1) and both valuation assertions.

For the unscaled classes $Z^{\rm et}$ themselves, $N^{s-1}\to N^{-1}$ along this sequence since $p\nmid N$ and $p-1\mid s$. The right side of (1) is therefore multiplied by $-1/N$ for these classes. Integrality refers to the original unprojected étale class; no uniform bound for the varying eigenspace projectors is used.

To see the advertised trace-free property, normalize the equal-weight tensor by its central Tate twist. The matching identifies it with the scalar plus the trace-free endomorphisms of $V_{g_e^0}$. Each holomorphic input is in $\operatorname{Fil}^{s}$. Their product in $\operatorname{Fil}^{2s}$ maps to zero in the scalar Tate summand of Hodge degree $s$, since $s>0$. Tame correspondences and finite character twists preserve the filtration. This removes the scalar summand in each actual evaluation, including after old translation. It leaves a genuine adjoint Abel–Jacobi value at every positive weight. A bound that excludes the extra $j-O_p(1)$ of simultaneous signed cancellation for infinitely many $p$ is still needed to deduce horizontal finiteness.
