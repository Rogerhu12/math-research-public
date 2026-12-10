# R1572 — The four ordinary refinements of the fixed cubic diagonal class

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-the-four-ordinary-refinements-of-the-fixed-cubic-diagonal-class-and-its-comparison-with-the-hamilton-first-moment.md)。以下保留全部证明正文。

# The four ordinary refinements of the fixed cubic diagonal class and its comparison with the Hamilton first moment

Let $K=\mathbf Q(\sqrt{-3})$, $H=K(\sqrt[3]{10})$ and $E_d:y^2=x^3+d$. Choose the cubic Hecke character $\xi=\psi_{225}/\psi_{144}$ of $K$, where $\psi_d$ is the CM Grössencharacter of $E_d$ of infinity type $(-1,0)$ in Castella's convention. Then $\xi^c=\xi^{-1}$, $\psi_{22500}=\psi_{144}\xi^{-1}$, and $\theta(\xi)=\theta(\xi^{-1})=g$ is the weight-one form of level $300$ for the standard representation of $\operatorname{Gal}(H/\mathbf Q)=S_3$. Write $f=\theta(\psi_{144})$. The [physical coefficient-144 calculation](../notes/2026-12-10-the-rank-zero-coefficient-144-form-in-the-physical-moment-and-its-rational-winding-symbol.md) proves that this is the weight-two form obtained using the actual reference $E_{22500}$ on the degree-$90$ line. It also establishes nonvanishing of the three central companion factors $L(E_{144},1)^2 L(E_{22500},1)$. The present calculation is at good **ordinary** primes. Its geometric class comes from the fixed triple $(f,g,g)$.

Let $p>5$ have Frobenius a three-cycle in $H/\mathbf Q$. These primes have natural density $1/3$ among the rational primes. Such a prime splits as $\mathfrak p\bar{\mathfrak p}$ in $K$, with $\xi(\mathfrak p)$ and $\xi(\bar{\mathfrak p})$ distinct primitive cube roots modulo $p$. Fix the ordinary CM type and the anticyclotomic topological generator. For each choice $\epsilon_i=\pm1$, put $\lambda_0=\psi_{144}$, $\lambda_1=\xi^{\epsilon_1}$, $\lambda_2=\xi^{\epsilon_2}$. They give four refinements of the two weight-one slots of the same primitive triple, with $U_p$ root $\lambda_i(\bar{\mathfrak p})$ in the chosen family. We use [Castella, *Generalised Kato classes on CM elliptic curves of rank 2*, Theorems A, B and §§3–6](https://web.math.ucsb.edu/~castella/Kato-Schoen.pdf), including condition (T) in the author's text.

## The permitted primes, local projections and tame test vectors

The primitive tame levels are $(243,300,300)$. Their greatest common divisor is $3$. Thus the condition (T) on primes whose squares divide the common conductor is vacuous. The three conductors are prime to $p$ and $h_K=1$. The central character condition (1.1) holds: the two order-three anticyclotomic characters have trivial central character and the theta form of $\psi_{144}$ has trivial nebentype. The weight-two character is $p$-distinguished because its two roots at the ordinary prime have valuations zero and one. Both weight-one characters are distinguished by the three-cycle condition. Their inductions are residually absolutely irreducible: the two cubic characters of $G_K$ remain distinct after reduction, and the two CM characters for $E_{144}$ have distinct inertia at the primes above $p$. The four complex root numbers required in Theorem A are the root numbers of $E_{225}$, $E_{22500}$ and twice $E_{144}$, all $+1$. In each of the four refinements the theorem therefore supplies a nontorsion two-variable diagonal class in the balanced compact Selmer group, of rank one. The corresponding equality of characteristic ideals holds after inverting $p$.

Here are the old projections which specify that class. Castella §5.1, in the paragraph defining (5.1), takes the image of the big diagonal cohomology class at the common level under the quotient specified by Hsieh's level-adjusted test vectors. The common level is $\mathrm{lcm}(243,300)=24300$. At $3$ the conductor exponents in order are $(5,1,1)$. In [Hsieh, *Hida families and p-adic triple product L-functions*, (3.3) and Definition 3.3](https://www.math.ntu.edu.tw/~mlhsieh/research/TRIPLE3.pdf#page=27), this puts $3$ in $\Sigma_f^{\max}$: its factor $3^{5-1}=81$ occurs in $d_g$ only. At $2,5$ the exponents are $(0,2,2)$. The last two representations are supercuspidal since the tame cubic character of the unramified quadratic extension there is not fixed by conjugation. The first is spherical. They are of Hsieh's type $\Sigma_f^{(\mathrm{IIa})}$. The inertia characters of either induced factor are the two inverse nontrivial tame cubic characters. The invariant space of their four-dimensional tensor therefore has dimension two and the Swan conductor is zero. The two invariant directions give a nontrivial local tensor Euler factor, as required in the definition of type (IIa). Hsieh's level notation is $c_\ell(gh)=\max(c_\ell(g),c_\ell(h))=2$, so (3.3) puts $\ell^{\lceil 2/2\rceil}$ in $d_f$ at both $2$ and $5$. No other prime contributes to $d_f$. In particular $(d_f,d_g,d_h)=(10,81,1)$. In (3.8) the set $\Sigma^{(\mathrm{IIb})}_{f,0}$ is empty, so the auxiliary product is a nonzero weight scalar times $U_{10}H$ for the deformed product $H$ of (3.5). The defining functional then applies the ordinary projector, the trace from $24300$ to $243$ and the $f$-projection. Before $U_{10}$, the two weight-one factors have odd Fourier indices because the prime above $2$ divides both Hecke conductors. Their product has even indices. The physical supersingular row supported at indices congruent to $c^2$ modulo $4$, $c$ odd, has a different support at this stage. Neither of the last two slots has a prime in the additional set $\Sigma_{?,0}^{(\mathrm{IIb})}$ of Definition 3.3. The actual pair of old tests in the last two slots is consequently
$$
                    (g^\star,h^\star)=(V_{81}g_{\lambda_1},g_{\lambda_2}).
                                                                    \tag{1}
$$
The order of the slots matters even when the two families and refinements coincide. Under their interchange the old vectors become $(g_{\lambda_2},V_{81}g_{\lambda_1})$. The coefficient of $q$ distinguishes $g_{\lambda_i}$ from its dilation. Thus the Koszul sign for transposing two degree-one cohomology classes compares two different test-vector quotients. A diagonal with identical degeneracy maps would discard this distinction. Equation (4) below independently detects the class on the equal-weight line.

For clarity the $E_{225}$ projection at family level refers to the direct summand whose character at the weight-one pair is $\psi_{225}$. These summands over the weight ring are the induced CM characters in Castella (1.2). For fixed weight two the balanced compact group has four summands in Proposition 4.3.2. Only the second one has the reversed local pairing of conditions, strict at $\mathfrak p$ and relaxed at $\bar{\mathfrak p}$. Its character is $\lambda_0\lambda_1^c\lambda_2^c$. The other three have the usual compact local conditions $\mathrm{Sel}_{\varnothing,0}$ over the anticyclotomic tower. They vanish by Castella, Theorem 4.1.4, for these positive-sign CM characters. Here one can first use the theorem for the relevant single variable $W_i$, then extend by the independent formal variable; the decomposition uses those same scalar extensions. Equivalently, flat extension of the continuous finite-coefficient Selmer complexes and the formal change between $(W_1,W_2)$ and $(S_1,S_2)$ give the assertions for the two-variable summands. Inverting the marked anticyclotomic generator preserves the vanishing.

This determines which projection of the family class can reach the original curve.

| $\lambda_1$ | $\lambda_2$ | Character of the reversed summand | Projection of the family class to the summand specializing to $E_{225}$ |
|---|---|---|---|
| $\xi$ | $\xi$ | $\psi_{225}$ | Nontorsion |
| $\xi$ | $\xi^{-1}$ | $\psi_{144}$ | Zero |
| $\xi^{-1}$ | $\xi$ | $\psi_{144}$ | Zero |
| $\xi^{-1}$ | $\xi^{-1}$ | $\psi_{22500}$ | Zero |

For instance the second row has ordinary character $\psi_{225}$ in one of the two mixed slots, hence its compact projection is zero before specialization. The first row retains all of its nontorsion class in the reversed summand. The table concerns the family class; reduction at weight one can annihilate a nontorsion family class.

## The equal-weight line and the usual Selmer group

Keep the first row. The character singled out in Castella (1.5) is $\lambda_0\lambda_1^c\lambda_2^c=\psi_{225}$. Writing $\phi_i=\lambda_i^{1-c}=\xi^{-1}$, the three companions $\psi_{225}\phi_1,\psi_{225}\phi_2,\psi_{225}\phi_1\phi_2$ are respectively $\psi_{144},\psi_{144},\psi_{22500}$. Their nonzero primitive central values verify the full second assertion of (1.5). Here the distinct auxiliary split conductors in the existence construction of Proposition 6.1.1 are unnecessary: Theorem B is stated for every triple satisfying (1.5) and the hypotheses of Theorem A. Their role in that construction is to produce the three nonzero central factors and distinguished branches, all already verified here.

Write $u=1+p$ and use Castella's centered weights
$$
 W_1=u^{-1}(1+S_1)^{1/2}(1+S_2)^{1/2}-1,\qquad
 W_2=(1+S_1)^{1/2}(1+S_2)^{-1/2}-1 .
$$
The line $S_1=S_2$ has $W_2=0$, $S=W_1=u^{-1}(1+S_1)-1$. The arithmetic weight-one pair is $S_1=S_2=u-1$, thus $S=0$. Denote by $\kappa_p^{144}$ the specialization of the second summand of Castella (5.1) on this line, at $S=0$, as in Definition 6.1.2. Lemma 6.1.3 gives
$$
 \kappa_p^{144}\in\mathrm{Sel}(\mathbf Q,V_pE_{225}),\qquad
                        \operatorname{res}_p\kappa_p^{144}=0 .        \tag{2}
$$
Indeed $L(E_{225},1)=0$ and the ordinary reciprocity law gives zero dual exponential in the relaxed component; the local dual exponential there is injective, while the other component already has strict condition. The two rational points $P=(-6,3)$, $Q=(6,21)$ are independent and $E_{225}$ has rational rank exactly two. The localization of a rational nontorsion point is nonzero in $E_{225}(\mathbf Q_p)\otimes\mathbf Q_p$ since the local formal logarithm has torsion kernel. Theorem B and the usual Kummer exact sequence therefore give, at **each** prime under consideration,
$$
 \kappa_p^{144}\ne0\quad\Longleftrightarrow\quad
 \dim_{\mathbf Q_p}\mathrm{Sel}(\mathbf Q,V_pE_{225})=2
 \quad\Longleftrightarrow\quad
                       \#\Sha(E_{225}/\mathbf Q)[p^\infty]<\infty.  \tag{3}
$$
When nonzero this class spans the strict line in the rational Mordell–Weil group. In particular it is a nonzero $\mathbf Q_p$ multiple of $\log_{E,p}(Q)P-\log_{E,p}(P)Q$. When the usual corank exceeds two, (3) gives zero for the actual specialization, although the family class in its second summand remains nontorsion.

## The explicit reciprocity law on this line and the original Hamilton measure

Let $A_d(S)$ denote the ordinary primitive anticyclotomic Katz measure for $\psi_d$, with generator and CM place marked as in the [ordinary Hamilton formula, (6)–(8)](../notes/2026-12-09-the-ordinary-hamilton-logarithm-and-the-usual-primary-group-of-the-curve-with-coefficient-225.md). Put $G^\iota(S)=G((1+S)^{-1}-1)$. Write $\mathscr L^\varphi$ for Hsieh's $\varphi$-dominant three-slot function after fixing the weight-two specialization. The explicit reciprocity law is Castella, Theorem 5.1.1, on the localization at $\bar{\mathfrak p}$ of the reversed summand. Proposition 3.3.1 gives its square. In these coordinates it reads, with consistent orientations and periods,
$$
 \mathscr L^\varphi(W_1,W_2)^2
   =w_p\, A_{22500}^{\iota}(W_1)A_{225}(W_1)
                   A_{144}^{\iota}(W_2)A_{144}(W_2).                 \tag{4}
$$
In Castella's Katz normalization $w_p$ is a nonzero coefficient-field constant. Fixed toric or Gauss markings can introduce group-like units when comparing normalizations. In particular the comparison below allows such a factor. The original ordinary measure uses the $\mathfrak p$-avatar on its positive CM branch; in Castella the value at a finite anticyclotomic $\chi$ is equivalently written with the inverse Hecke character at $s=0$, or the conjugate holomorphic character at $s=1$. Conjugating ideals identifies the two interpolation conventions, with a common inversion of the generator if it was initially chosen oppositely. Ordinary periods for each fixed weight change by a nonzero scalar. At the old primes above $2,3,5$ the prime ideal is fixed by conjugation; Frobenius away from $p$ therefore acts trivially in the torsion-free anticyclotomic $\mathbf Z_p$-quotient. Restoring a deleted Euler polynomial there contributes a fixed nonzero number, since every nonzero unramified local root has complex absolute value $\sqrt\ell$ for the corresponding split degree-one Frobenius, or the analogous square root of the ideal norm over $K$. In particular the Katz measure denoted by $A_d$ can on both sides be chosen as the anticyclotomic image of the twist of Katz's measure by the inverse Hecke character, defined immediately after (3.8) in Castella and in the primitive Katz section of the ordinary Hamilton calculation. At the ordinary prime, the unit root has complex absolute value $\sqrt p$ and the interpolation factor at the trivial character is nonzero. These comparisons hold after a finite fixed exclusion and rational coefficient extension; no integral period ratio is required.

The positive central values give $A_{144}(0),A_{22500}(0)\ne0$. Both Katz series in $W_1$ are nonzero as series, by Theorem 4.1.4 and the positive-sign anticyclotomic nonvanishing, including for the target $225$ whose value at zero vanishes. Thus the restriction of (4) to $W_2=0$ is a nonzero series. The big diagonal class does not acquire a forced $S_1-S_2$ factor on exchanging the equal classical eigenforms: such a factor would annihilate this restriction of its regulator. Vanishing at the individual point $(0,0)$ is compatible with this statement.

Let $\Theta_H$ be the pure ordinary toric measure of $\pi_{300}$ with the original character for the factors $E_{225},E_{400}$. Its square is $c_p[u_p]A_{225}A_{400}^\iota$ by the cited ordinary Hamilton formula. Its mass is zero. Equating the two products *before dividing by the target branch* gives, in a common ordinary parameter,
$$
 \mathscr L^\varphi(S,0)^2 A_{400}^\iota(S)
   =C_p[v_p](S)\, A_{144}(0)^2 A_{22500}^\iota(S)\Theta_H(S)^2,
                              \qquad C_p\ne0 .                        \tag{5}
$$
Here $[v_p]$ is a fixed group-like unit, with augmentation one. One may equivalently retain independent period normalizations on the two sides and first form (5) with the same primitive Katz measure for their common character. No value of $A_{225}(0)$ has been cancelled. The factor $A_{400}(0)$ is also nonzero by the reference calculation in the ordinary Hamilton formula. Taking the quadratic coefficient of (5), both unsquared series having zero constant term, yields the genuine ordinary comparison
$$
 \big(\partial_S\mathscr L^\varphi(0,0)\big)^2 A_{400}(0)
      = C_p A_{144}(0)^2 A_{22500}(0)\big(\Theta_H'(0)\big)^2 ,       \tag{6}
$$
where $\partial_S$ is taken on $W_2=0$. In particular the first Hsieh derivative vanishes exactly when the original ordinary signed Hamilton logarithm $J_w$ vanishes: the latter and $\Theta_H'(0)$ differ by the nonzero fixed normalizer and the logarithm of the marked generator as in (4) of the ordinary Hamilton proof. Its [mixed-height comparison](../notes/2026-12-09-the-mixed-height-of-two-rational-points-and-the-ordinary-hamilton-derivative-of-the-coefficient-225-curve.md) identifies the nonvanishing of $J_w$ with finiteness of the full usual primary group at the stated good primes. Together with (3) this gives the equivalence between nonvanishing of the **specialized class** in (2) and of the **ordinary first derivative** in (6), with all the comparisons at the same prime.

The level $24300$ also contains the $2,3,5$-depleted $f_{144}$ from the earlier winding-symbol calculation. That symbol was obtained from the supersingular moment at an inert study prime. Equations (4)–(6) use ordinary Katz interpolation and the ordinary Hamilton toric measure; the coincidence of tame levels supplies no identification of the two different study-prime constructions. The remaining ordinary nonvanishing question is whether the specialized class in (2) survives for infinitely many primes in this fixed Chebotarev class. Theorem A already supplies its nontorsion antecedent at every one of them.


**记号复核（2026-12-10）：** 此处 Hsieh 的 $c_\ell(gh)$ 是两个导数指数的最大值；惯性不变元计算用于确认 type (IIa) 的局部张量 Euler 因子非平凡。两处数值均为 $2$，原 $(d_f,d_g,d_h)=(10,81,1)$、全部投影和结论保持。已与源稿提交 `911fce9fd16ffbbac3abc489c6a8f166e3cea5ab` 同步。
