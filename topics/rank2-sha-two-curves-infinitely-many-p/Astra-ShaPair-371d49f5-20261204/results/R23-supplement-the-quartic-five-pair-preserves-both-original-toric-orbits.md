# R23 补篇：quartic-five变换保留两条原toric轨道与参考坐标

**状态：已证明（中间结论）。** 这里只识别原两项各自的toric测试和坐标；没有把其乘积识别为BF读数，也没有给原usual上界。

直接引用前会话 [R67共同800补篇](../../Astra-TwoSha-421b40c0-20261203/results/R67-supplement-both-original-secondary-periods-on-the-curve-of-conductor-800.md)、本会话 [R17实际参考整基](R17-supplement-the-actual-reference-orbit-is-an-integral-basis.md)及 [R20权零伴随](R20-ordinary-weight-zero-companion-and-the-derived-angular-beilinson-flach-class.md)。主篇已补齐最后一段所述的primitive中央非零。

Write $a=137$, $b=219$, $I=\mathbf Q(i)$, $\eta=\chi_{ab}$, and $A:y^2=x^3-5x$. Let $\nu$ be the finite quartic character giving the ratio of the homological CM character of $A$ to that of $E_1$ in the same embedding as R20's $\psi$. Then $\nu^c=\nu^{-1}$ and $\nu^2=\chi_5|_{G_I}$. The common-800 supplement to R67 uses the conjugate unitary orientation $\rho=\bar\psi/|\bar\psi|$. Denote its corresponding finite character by $\theta$, so that switching CM orientation sends $\theta$ to $\nu=\theta^{-1}$. The choice of notation keeps the finite and infinite characters together when conjugating.

In the construction using a weight-two first form and the ordinary weight-zero second companion, use the two actual Gaussian inducing characters
$$
      \psi\,\nu\,\chi_a, \qquad \psi^{-1}\nu\,\chi_b .                 \tag{1}
$$
At the classical weight two of the critical stabilization obtained by applying $q\,d/dq$ to the latter, the ideal character is $\bar\psi\nu\chi_b$; equivalently its conjugate inducing character is $\psi\nu^{-1}\chi_b$. This follows at every prime-to-study ideal by multiplying the weight-zero coefficient by its norm; the study $U_p$-root becomes $p/\alpha$ from the ordinary inverse root, as in R20. Accordingly the two classical weight-two representations are exactly
$$
             \pi_A\otimes\chi_a,\qquad \pi_A\otimes\chi_{5b}.           \tag{2}
$$
These are rational Dirichlet quadratic twists of the **same** conductor-800 representation, including the finite primes over five. Before the final projection to the angular component the degree-two representation over $I$ in the horizontal BF norm has the two characters
$$
       (\bar\psi/\psi)\eta ,\qquad \eta\chi_5 .                        \tag{3}
$$
Indeed the first is the product of the conjugate constituent of the first input with the specified constituent of the second. The factor $\nu^c\nu$ is one. The other product has $\nu^2=\chi_5$. On the actual strong R16 prime family, $\eta(Q)=1$, $\chi_5(Q)=-1$ and $Q\equiv1\bmod p$. Thus the second dual-twist Euler factor has augmentation $1-Q^{-1}\eta(Q)\chi_5(Q)\equiv2\bmod p$, invertible at every chosen Gaussian factor of these same primes. The first character remains precisely the one in R15, R19 and R20.

**The actual toric vectors.** Use the two original numerator quasi-maps $F_d$, both in $\pi_A$, and their reference vectors $G_d$ in the original R67 representations. Write $\tau_a=\chi_a$, $\tau_b=\chi_{5b}$. For either numerator or reference vector $f$, twist the entire adelic vector by
$$
        f^{(d)}(g)=\tau_d(\det g)f(g) .
$$
Twist the entire corresponding original toric test $\xi_{f,m}$ by $\tau_d\circ N_{I/\mathbf Q}$. This specifies actual old test vectors at every place, allowing conjugation by the original split embeddings of R67. The numerator tests of the new pair are
$$
   \xi'_{F_a,m}=\rho^{2m}\theta^{-1},\qquad
   \xi'_{F_b,m}=\rho^{2m}\theta ,\qquad 4\mid m .                      \tag{4}
$$
In particular the two finite characters at the center are exact inverses, including the dyadic compact torus and both Gaussian components at five. At a split $\ell=137,73$ carrying the original numerator Gauss vector, the old unit Kirillov function is a nonzero quadratic Gauss sum times $(y/\ell)1_{\mathbf Z_\ell^\times}(y)$. Multiplication by $\tau_d(y)$ cancels the old quadratic unit character, leaving the same nonzero Gauss sum on units. The construction at the inert and dyadic places acts on the prescribed entire old torus eigenline; no assumption that a spherical vector gives the toric test at these places is made.

For a torus label $t$ and any genuine local translate $g$, the exact identity is
$$
     f^{(d)}(t g)\,\xi'_{f,m}(t)
        =\tau_d(\det g)\, f(tg)\,\xi_{f,m}(t).                        \tag{5}
$$
The diagonalized torus determinant is $Nt$, and the two quadratic character values at $Nt$ cancel. The same identity holds after any additional unramified-at-the-old-marks ring-class weighting. In particular apply it to the R14 nonhorizontal $Q$-isogeny translates $g_u$. Their determinants at $Q$ differ only by units there, on which $\tau_d$ is trivial. Thus the comparison factor $\tau_d(\det g_u)$ is independent of $u$; at the new norm it is $\tau_d(Q)$ in either consistent lattice convention. This proves the equality for the *individual* marked orbit terms with their finite toric character, hence also for the actual unnormalized sums, all prime-to-$p$ kernel sums and either orientation of the ratio variable. When the two original rows have different auxiliaries the two independent factors occur separately. There is no division by a diagonal or Hall subgroup.

One can retain the elliptic-map interpretation in (5). View the levels on a single sufficiently fine modular curve, including the fixed conductors of the quadratic twists. On each determinant component twist via the actual isomorphism $A^{(\tau_d)}\simeq A$ over the corresponding quadratic field; do the same for the original reference target. Multiplying the old modular map on that component by the determinant sign and composing with the inverse twist isomorphism gives the twisted map. Its descent data agree after twisting: a Galois transport of the determinant component gives the Dirichlet sign, which is also the conjugation sign of the twist isomorphism. Equivalently their pulled-back differentials agree by (5) on the complex uniformization after the fixed algebraic rescaling of the invariant differential. Two such maps differ by constants there, removed by the same cusp normalization modulo fixed torsion. At a transported actual CM label the compensating toric weighting gives (5) on the points as well. Fixed quasi-map and differential denominators can be cleared independently of every good auxiliary. Twisting the reference by the same $\tau_d$ in that row preserves its entire original nonhorizontal orbit with the same factor. Hence, using the transported comparison of targets, the relation $Y_{F,d}=J_dY_{G,d}$ and its original reference-basis coordinates are unchanged. This assertion specifies the two toric test vectors and their values; it does not identify the old test functional in the central normalized Hida Rankin pairing with the product of those toric point evaluations.

**The quartic-five condition on these actual adjacent factors.** For a general quartic twist $A_R$ with finite character $\theta_R$ in R67's orientation, its two base-change constituents, after a toric character $\xi$ at the center, are $\rho\theta_R\xi$ and $\rho^{-1}\theta_R^{-1}\xi$. Their ratio is $\rho^2\chi_R$. Any additional rational Dirichlet twist multiplies both constituents by the same norm-pullback and leaves the ratio unchanged. To give the original positively and negatively oriented adjacent characters $\rho\chi_d,\rho^{-1}\chi_{5d}$ therefore requires $\chi_R=\chi_5$ over $I$. In particular replacing five by 17 or 65 changes the actual companion in this toric factorization. The additional order-four anticyclotomic character $\theta_{13}$ is not the restriction of a rational Dirichlet character, because such a restriction is fixed by conjugation. A marking at 13 within the old representation can change its vector, but cannot change this ratio of unramified Hecke characters.

For the quartic-five choice the central BF nonzero input needs its own check. In the new classical pair (2), $D'=5ab=150015\equiv7\bmod8$. The primitive dyadic Euler factor removed by the newvector imprimitive normalization has inverse polynomial $1-2^{1-s}$ in the degree-one Dirichlet-factor convention at the first center, so the old R22 imprimitive nonzero argument at $s=1$ does not carry over. At $s=2$ that polynomial is $1/2$; a verified primitive specialization there, or a separately verified marked regulator, is needed before using the full horizontal comparison for these new inputs. Formulae (1)–(5) themselves use neither such a central nonvanishing nor a claim about the two usual Tate--Shafarevich groups.
