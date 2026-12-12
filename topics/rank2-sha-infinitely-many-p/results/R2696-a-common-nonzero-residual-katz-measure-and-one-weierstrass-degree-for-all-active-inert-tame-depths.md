# R2696 — A common nonzero residual Katz measure and one Weierstrass degree for all active inert tame depths

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-a-common-nonzero-residual-katz-measure-and-one-weierstrass-degree-for-all-active-inert-tame-depths.md)。以下保留全部证明正文。

# A common nonzero residual Katz measure and one Weierstrass degree for all active inert tame depths

Take $K=\mathbf Q(\sqrt{-3})$, $A:y^2=x^3+225$ and an ordinary prime $p\equiv1\bmod360$ sufficiently large for the [opposite-sign comparison](../notes/2026-12-10-the-opposite-weight-two-companion-and-the-toric-derivative-on-the-original-curve-at-split-and-inert-primes.md). Let $\psi$ be the arithmetic CM character of $A$, $\tau$ the Teichmüller lift of its reduction in one ordinary CM slot, and $b=\tau^c/\tau$. Write $\alpha=\psi$ or $\psi b$, of elliptic global sign $+1$ or $-1$ respectively. One may twist $\alpha$ throughout by a fixed odd $p$-power anticyclotomic character of good split conductor away from $p$. Allow its values in the fixed coefficient ring. Let $\Gamma$ be the anticyclotomic $\mathbf Z_p$-extension of $K$.

Choose distinct good inert rational primes $s_i$, $1\le i\le t$, and integers $a_i\ge1$ with $p^{a_i}\mid s_i+1$. Use a cyclic ring class quotient $H_i=\langle \sigma_i\rangle$ of order $m_i=p^{a_i}$ at $s_i$. The product of these quotients is available independently of $\Gamma$. This follows from the class-number-one ray class description and the fact that the unit group has order prime to $p$. Assume $W(\alpha)(-1)^t=+1$.

**Theorem.** There is a nonzero residue measure
$$
             D_{s_1,\ldots,s_t}\ \in\ k[[\Gamma]]
$$
with the following property. Fix the CM periods and the Katz interpolation conventions. For every tuple $\boldsymbol\eta=(\eta_i)$ of characters of $H_i$ with *each* $\eta_i\ne1$, let $F_{\boldsymbol\eta}$ be the primitive integral anticyclotomic Katz measure for the elliptic character $\alpha\prod_i\eta_i$, in critical-at-zero normalization. Then
$$
 \frac{F_{\boldsymbol\eta}}{\prod_i(\eta_i(\sigma_i)-1)}
       \text{ is integral, and its reduction equals }D_{s_1,\ldots,s_t}
                         \text{ in }k[[\Gamma]].                          \tag{1}
$$
Use the same Artin convention for both the finite-character evaluation and the denominator. The field $k$ is the residue field after fixed unramified base extension; adjoining the $p$-power character values does not enlarge it. In particular, after removing their respective contents, all these genuine Katz measures have *the same* Weierstrass degree $d_S$. The equality includes characters of different orders on each coordinate, down to order $p$. Replacing a tame generator multiplies $D_S$ by the corresponding inverse residue unit.

For a wild anticyclotomic character $\rho$ of order $p^n$ write $|\eta_i|=p^{e_i}$. For all sufficiently large $n$, simultaneously for every all-active tuple, one has
$$
 v_p(F_{\boldsymbol\eta}(\rho))
    =\sum_i\frac1{\varphi(p^{e_i})}+\frac{d_S}{\varphi(p^n)}.             \tag{2}
$$
There is an arithmetic threshold for the original branch, with no initial fixed twist. Put $r_p=\dim_{\mathbf F_p}\operatorname{Sel}_p(A/\mathbf Q)$. If $d_S=0$, then
$
                                 r_p\le t.                                \tag{3a}
$
In particular at any pair of the stated inert primes, $d_{\{s_1,s_2\}}=0$ proves $\Sha(A/\mathbf Q)[p^\infty]=0$.

The integer $d_S$ may depend on the chosen set of inert primes and the original branch. It is unchanged if the $a_i$ are enlarged within $v_p(s_i+1)$ with compatible generators. For the original curve the theorem applies for every even $t$, including $t=2$.

## One integral projection at all tame levels

Write $\mathcal O$ for the complete unramified coefficient integers enlarged by the fixed old character values. Its valuation group is discrete. Work in $\mathcal R_I=\mathcal O[\prod_{i\in I} H_i][[\Gamma]]$ for subsets $I$ of $\{1,\ldots,t\}$. Let $F_I\in\mathcal R_I$ be the Katz measure of the branch of $\alpha$ at the modulus with the primes of $I$ added, retaining the stated angular quotient. Twisting by the fixed old $p$-adic avatar before projecting gives this element as a bounded measure. Use the same CM periods, type and other Euler conventions for all $I$. At a completely active character of the tame variables this is the primitive measure with precisely those conductors. At an inactive variable the imprimitive relation is
$$
       \pi_i F_I=u_i F_{I\setminus\{i\}},
       \qquad u_i=1+s_i^{-1},                                           \tag{3}
$$
where $\pi_i$ is augmentation in the $i$th coordinate. In critical-at-zero ideal notation the character is $\alpha/N$ or its conjugate, and the Euler value of the inert ideal $(s_i)$ is $-s_i^{-1}$. All the other angular characters, including wild $\Gamma$ characters, are unramified at $s_i$ and trivial on its rational uniformizer. There is no modified split-prime factor at $s_i$. These assertions follow directly from the [Katz interpolation formula and its modified local factors, (4.16) and Proposition 4.8](https://arxiv.org/pdf/1112.1574#page=16). The equality of bounded measures in (3) follows by Fourier evaluation at finite characters. At $p$ the local character of an away-from-$p$ twist may vary among the other coordinates; for $\pi_i$ the $i$th character has been set equal to one, so the $p$ factors on both sides of (3) agree. The same argument works with the inverse CM Tate marking after conjugating all characters.

Set $N_i=\sum_{h\in H_i}h$, $c_i=u_i/m_i\in\mathbf Z_p$ and view a measure at the smaller product as a measure supported on the identity in every missing coordinate. Integrality uses the actual congruence $m_i\mid s_i+1$. Define
$$
 V_I=\sum_{J\subseteq I}(-1)^{|I|-|J|}
         \left(\prod_{i\in I\setminus J}c_iN_i\right)F_J\quad\in\mathcal R_I .
                                                                            \tag{4}
$$
For each $i\in I$ the paired terms with and without $i$ cancel under $\pi_i$ by (3). Thus $V_I$ belongs to every kernel $(\sigma_i-1)$. Their intersection equals their product: over $\mathcal O$ each $\mathcal O[H_i]$ splits additively into $\mathcal O\cdot1$ plus its augmentation ideal, and their tensor products give a direct sum over support subsets. This decomposition persists coefficientwise over $\mathcal O[[\Gamma]]$. Consequently
$$
             V_I=\left(\prod_{i\in I}(\sigma_i-1)\right) Q_I,
                         \qquad Q_I\in\mathcal R_I.                       \tag{5}
$$
At every completely active tuple the correction terms vanish and $V_I$ specializes to $F_{\boldsymbol\eta}$. In particular, if $W(\alpha)(-1)^{|I|}=-1$ then $V_I=0$: all its fully active character evaluations vanish by sign and Katz interpolation, and all the other evaluations vanish by augmentation. This uses integral group rings embedded in their characteristic-zero Fourier algebras. The result is asserted as a measure in $\Gamma$.

Although $Q_I$ need not be unique, its augmentation in all tame variables reduced to the residue field is unique. Take any all-active tuple and specialize (5). The scalar product in front of $Q_I$ is nonzero, so every possible $Q_I$ has the same specialization. Reduction at that tuple coincides with augmentation followed by reduction, since all $\eta_i(\sigma_i)$ reduce to one. This proves uniqueness whenever $I$ is nonempty; for $I=\varnothing$ the quotient is the original measure.

## Exact content proves nonvanishing of the common reduction

For fully active tuples the new inert conductor exponents are all one. The local sign rule gives $W(\alpha)(-1)^{|I|}$. At every other nonsplit place the new characters are unramified anticyclotomic characters of odd order and hence trivial there. A new split conductor preserves sign. In the positive-sign case the ordinary self-dual [Finis–Hsieh content formula, Theorem A](https://arxiv.org/pdf/1112.1574#page=2) applies to the primitive critical-at-zero character. Its nonsplit old conductor places have nontrivial prime-to-$p$ finite inertia and give local minimum zero. At $s_i$ the local unit image has order $p^{e_i}$, and the rational uniformizer value $-s_i^{-1}$ is congruent to one modulo $p^{a_i}$. Since $e_i\le a_i$, the local minimum is exactly $1/\varphi(p^{e_i})$. Therefore
$$
            \mu(F_{\boldsymbol\eta})=\sum_{i\in I}\frac1{\varphi(p^{e_i})}.
$$
Dividing by the scalar in (1) leaves measure content zero. Its reduction is nonzero and by (5) is the reduction at tame augmentation of $Q_I$, independent of the tuple. This proves (1). The minimum index of a nonzero coefficient in this common reduction is its Weierstrass degree in a wild generator coordinate. Evaluating at $\rho$ of sufficiently high order makes this index the unique term of least valuation, as follows from discreteness of the coefficient valuation group and $v_p(\rho(\gamma)-1)=1/\varphi(p^n)$. This gives (2) simultaneously, since there are only finitely many tame tuples at the fixed $s_i$. Formula (1) for a tuple of order $p$ at every place already identifies the reduction when the tame depths increase.

In particular $D_S(1)\ne0$ at the trivial wild character is equivalent to normalized valuation $\sum_i1/\varphi(p^{e_i})$ for the Katz value at that character at **every** fully active tuple. Here $D_S(1)$ means augmentation in $\Gamma$, or $T=0$ in the power-series coordinate. It is equivalent to $d_S=0$. To prove (3a), select order-$p$ characters in all the tame variables and put $\eta=\prod_i\eta_i$. This character has order $p$, conductor prime to $30p$, and is ramified at every $s_i$. If $d_S=0$, (1) at wild augmentation makes the Katz value have normalized $v_{\zeta_p-1}$ exactly $t$. For this specialization its $p$-ordinary factors differ from units by no valuation in the standard interpolation of the *primitive* elliptic value. Explicitly the two ordinary factors at weight two are, up to $p$-adic unit periods and reciprocity conventions, each of the form $1-\alpha_p^{-1}z_i$ for the ordinary root $\alpha_p$, with $z_i$ an unramified $p$-power root of unity. The two study embeddings equivalently use the conjugate CM marking. Both factors are units because $\alpha_p\not\equiv1\bmod p$: rational three-torsion excludes $a_p=1$ at these large split primes. This is also seen directly in (4.16): restoring the omitted unramified local $p$ factor at the selected slot cancels its $L(0,\lambda_w)$ and the remaining two reciprocals of local factors have these unit roots, with the unramified epsilon a unit. The old split factors are absent for the untwisted $A$ branch. The old nonsplit factors and the $s_i$ are already ramified in the primitive $L$-function. The chosen ordinary and complex CM periods agree with the marked good differential up to a $p$-adic unit normalization. Thus the primitive algebraic central value $L(\psi\eta,1)/\Omega_A$ has $v_{\zeta_p-1}=t$. The proved [ordinary all-character bound](../notes/2026-12-10-the-ordinary-coefficient-primes-and-the-simultaneous-horizontal-readings.md) gives valuation at least $r_p$ for every such character, proving (3a). For $t=2$ the rank-two point subgroup accounts for the whole residual Selmer group, so the usual primary vanishes. What follows for every pair here is the nonzero measure $D_S$; determining its augmentation for an appropriate pair at infinitely many different $p$ remains the arithmetic problem.
