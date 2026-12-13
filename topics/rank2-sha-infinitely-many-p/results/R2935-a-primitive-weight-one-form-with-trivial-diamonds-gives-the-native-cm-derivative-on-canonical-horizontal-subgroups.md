# R2935 — A primitive weight-one form with trivial diamonds gives the native CM derivative on canonical horizontal subgroups

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-a-primitive-weight-one-form-with-trivial-diamonds-gives-the-native-cm-derivative-on-canonical-horizontal-subgroups.md)。以下保留全部证明正文。

# A primitive weight-one form with trivial diamonds gives the native CM derivative on canonical horizontal subgroups

Use the data and the nonscalar split prime $q$ of [the two integral weight-one lifts](../notes/2026-12-13-two-integral-weight-one-lifts-of-the-old-plane-and-the-single-surviving-cm-period.md). Write $n=p^b\mid q-1$, $\Delta=\langle\sigma\rangle$ of order $n$, $X=\sigma-1$, $d(\mathfrak a)=[\mathfrak a]_+$, $D=d(\bar{\mathfrak q})^2$, $\alpha=\Omega(\mathfrak q)$ and $\beta=\alpha^{-1}$. Put
$$
 \epsilon(\mathfrak a)=
 \frac{\Omega(\mathfrak a)-\Omega(\mathfrak a)^{-1}}{\beta-\alpha}
   \in\{0,-1,1\}
$$
for ideals prime to the fixed old conductor. There is a weight-one cusp form over $\mathbf Z/n$ with trivial diamond character at $q$, represented on the common arithmetic base of the old test, with the following Fourier expansion:
$$
 j_q=\sum_{(\mathfrak a,q)=1}
       \epsilon(\mathfrak a)
       \log_\sigma\!\left(d(\mathfrak a)/d(\bar{\mathfrak a})\right)
                       Q^{N\mathfrak a}.                                  \tag{1}
$$
Throughout the sums also omit ideals meeting the old conductor. The new level needed for this construction is $\Gamma_0(q^2)$. At every allowed $q,b$ the form $j_q$ is primitive modulo $n$. The original first angular CM reading is obtained, up to an explicit Euler half factor, by applying the fixed old toric weights to evaluations of this single scalar form with the canonical horizontal subgroup of order $q^2$. No generator of that subgroup enters the reading.

## A global zero before evaluating any CM point

Write $F,V,G_+,G_-$ for the integral forms of the linked note. At the next level, use the usual degeneracy operator $V_q h(z)=h(qz)$ and put
$$
 J=V-DV_qF=
 \frac{(1-\beta D V_q)G_+-(1-\alpha D V_q)G_-}{\beta-\alpha}.             \tag{2}
$$
For each of the two one-sided ideal sums the additional deletion removes exactly the ideals divisible by $\bar{\mathfrak q}$, since this was the only allowed factor over $q$. This gives the coefficient formula $\sum_{(\mathfrak a,q)=1}\epsilon(\mathfrak a)d(\mathfrak a)^2 Q^{N\mathfrak a}$ for $J$. In particular $U_q J=0$. Its augmentation as an entire modular form is zero, by pairing $\mathfrak a$ with $\bar{\mathfrak a}$, or by $V(1)=V_qF(1)$. Both terms in (2) have the same squared tautological diamond character pulled back from modulus $q$ to $q^2$.

On reducing modulo $(n,X^2)$ the value of $J$ is $Xj_q$. Every change of compatible diamond multiplies by $1+cX$ and therefore fixes $j_q$. The first coefficient descends as an honest cusp section at $\Gamma_0(q^2)$, with the fixed old character. More concretely one can descend on the intermediate $\Delta$-torsor on a fine old level. At an intermediate cusp of the square level, parabolic diamond stabilizers reduce to the identity modulo $q$ up to sign: when the denominator is divisible by $q$ the diagonal displacement is a multiple of $q$, and otherwise the cusp width is a multiple of $q$. The odd quotient kills the sign. On the open modular curve the action is free after fine old level. Thus descent brings no cusp denominator. Alternatively regularity and vanishing orders at cusps can be checked after this finite surjective cover. Expanding $d(\mathfrak a)^2$ gives coefficient $2\log_\sigma d(\mathfrak a)$. Pairing the conjugate ideals with their opposite $\epsilon$ gives (1). Integral sections at $p$ before reduction follow from the integral group-ring forms of the linked note and the prime-to-$p$ degeneracy maps.

## The actual Euler factor in the CM reading

Use the original torus test at all old places. At $q$ lift the horizontal point to the length-two path on the same CM eigenline. In the classical $\Gamma_0(q^2)$ moduli description the subgroup is the corresponding prime-square ideal torsion, or the group on the dual line for the quotient convention. Each such subgroup is defined over the fixed old CM field after defining the old curves, isogenies and CM action there. This follows from the Galois stability of the CM eigensubgroup, at primes excluded from the fixed old conductors. To verify the identity with the original functional, first keep the compatible generator when evaluating the full family (2). The adelic torus and its measure are the original ones. The added degeneracy moves once along the same split diagonal at $q$.

At any finite specialization the positive branch has normalized diagonal Whittaker values $q^{-k/2}(\beta D)^k$ at valuation $k\geq0$ and zero at negative valuations. This includes the original stabilization at the trivial specialization. The vector $(1-\beta D V_q)G_+$ has diagonal values zero for $k\ne0$ and one for $k=0$. Indeed the $Q$-series operation $V_q$ shifts the coefficients by one valuation and in the normalized diagonal sequence contributes $q^{-1/2}$ times the preceding value. It has the same invariance under $\operatorname{diag}(u,1)$ for units. The original split toric Mellin value is $(1-q^{-1/2}\beta D\chi'(q))^{-1}$, and the new one is $1$, with the same linear functional and same Whittaker normalization. Here $\chi'=\mu_B\eta/(\nu\circ N)$ is the moved toric character on the chosen split coordinate. The local uniqueness of the split toric functional in this principal series identifies this ratio for the actual linear period. Equivalently apply equivariance to the diagonal translate defining $V_q$. If the global period is zero both are zero by the same equivariance. The angle cancels, and the multiplier
$$
              e_C(q)=1-q^{-1/2}\beta D\chi'(q)
                       =1-\frac{\psi_C(\mathfrak r)}{q}                   \tag{3}
$$
uses the fixed half Euler root for the orientation $\mathfrak r\mid q$ specified by the original local Mellin calculation. Reversing its convention conjugates this formula. See [the one-sided local and global identities](../notes/2026-12-13-a-classical-one-sided-artin-theta-series-at-fixed-cm-elliptic-curves-gives-the-exact-native-central-value-product-on-every-tame-face.md). The same global toric test kills the reverse representation because it has the fixed factor $L(\psi_A,1)=0$, including after the added degeneracy. Thus the full period of $J$ is $e_C(q)P_{\{q\}}/(\beta-\alpha)$, by specialization at all characters and Fourier inversion. The comparison uses the linear Mellin functional, so (3) has a single Euler half factor.

At first order all moving factors from the toric weights and the old test compensations multiply the zero augmentation of $J$. The fixed old sum evaluated on $j_q$ at its ungenerated horizontal subgroups, written $\mathcal P_0(j_q)$, therefore satisfies
$$
                   (\beta-\alpha)\mathcal P_0(j_q)=e_C(q)\,h_q
                         \pmod n,\qquad h_q=[X]P_{\{q\}}.                 \tag{4}
$$
The old test may equivalently be incorporated into the fixed finite list of CM curves with differentials. When $e_C(q)$ is a $p$-unit this gives the original valuation with no cost. In general (4) retains the actual multiplier. This is an identity in the fixed unramified-at-$p$ old coefficient field with the reductions and convention of the original period.

## The exact nontrivial Hecke extension

Put $g^{[q]}=\sum_{q\nmid m}a_m(g)Q^m$, the twice-deleted old form. For every prime $\ell$ away from the level and $p$ the usual weight-one Hecke operator satisfies
$$
 (T_\ell-a_\ell(g))j_q = c_\ell g^{[q]},\qquad
 c_\ell=
 \begin{cases}
 2\epsilon(\mathfrak l)\log_\sigma(d(\mathfrak l)/d(\bar{\mathfrak l})),
                       &\ell=\mathfrak l\bar{\mathfrak l},\\
 0,                    &\ell\text{ inert in }K.
 \end{cases}                                                             \tag{5}
$$
To see this, the two doubly depleted families in (2) are still Hecke eigenfamilies at $\ell$. Their augmentations coincide with $g^{[q]}$. Subtract their Hecke equations in $(\mathbf Z/n)[X]/X^2$ and take the $X$ coefficient. The scalar operator induced on the submodule $X$ is the ordinary $T_\ell$ with the augmented diamonds, including the determinant term in its Fourier formula. The differences of the first eigenvalue terms for the split prime give the two conjugate summands in (1). Both eigenvalues are zero at inert primes. This proves (5).

For every $q$ under consideration, the anticyclotomic quotient $\mathfrak a\mapsto d(\mathfrak a)/d(\bar{\mathfrak a})$ has image $\Delta$: by the Chinese remainder theorem choose a generator with arbitrary marked residue and conjugate residue $1$, also avoiding the finite old conductor. The global units present no obstruction since their order divides six. The finite ray class extension for this quotient is linearly disjoint over $K$ from the cubic extension cut out by $\Omega$. Their compositum is stable under conjugation, which inverts the two characters. Chebotarev thus gives a positive density of rational split $\ell$ where $\Omega(\mathfrak l)=\alpha$ and the log in (5) is a generator of $\mathbf Z/n$, up to simultaneous conjugation. At such an $\ell$, $c_\ell$ and the Fourier coefficient $a_\ell(j_q)=c_\ell$ are units. Since $a_1(j_q)=0$ and $a_1(g^{[q]})=1$, the two forms generate a split free rank-two submodule detected by coefficients $1,\ell$. On it the Hecke operators in (5) have a nontrivial length-two action at every depth. The native question is whether the fixed CM functional in (4) sees this primitive form for infinitely many study primes. Its nonzero Fourier coefficient by itself does not imply that assertion.
