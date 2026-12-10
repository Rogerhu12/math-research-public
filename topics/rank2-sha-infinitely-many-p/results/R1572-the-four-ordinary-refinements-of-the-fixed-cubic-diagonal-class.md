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


**记号复核（2026-12-10）：** 此处 Hsieh 的 $c_\ell(gh)$ 是两个导子指数的最大值；惯性不变元计算用于确认 type (IIa) 的局部张量 Euler 因子非平凡。两处数值均为 $2$，原 $(d_f,d_g,d_h)=(10,81,1)$、全部投影和结论保持。已与源稿提交 `911fce9fd16ffbbac3abc489c6a8f166e3cea5ab` 同步。


## 补证：The transverse diagonal class on the fixed coefficient-144 Beilinson–Kato line

完整补证原稿见 [来源笔记](../notes/2026-12-10-the-transverse-diagonal-class-on-the-fixed-beilinson-kato-line-of-the-coefficient-144-curve.md)。以下保留全部证明正文。

# The transverse diagonal class on the fixed Beilinson–Kato line of the coefficient-144 curve

Use the triple and ordinary prime of [the four refinements](../notes/2026-12-10-the-four-ordinary-refinements-of-the-fixed-cubic-diagonal-class-and-its-comparison-with-the-hamilton-first-moment.md). Thus $K=\mathbf Q(\sqrt{-3})$, $p>5$ has Frobenius a three-cycle in $K(\sqrt[3]{10})/\mathbf Q$, $f=f_{144}$, and $g=\theta(\xi)$ is the level-$300$ cubic theta series. We keep the same ordinary CM place, the same anticyclotomic generator and Hsieh's same tame adjustments $(d_f,d_g,d_h)=(10,81,1)$. All vector spaces and Taylor expansions below are in characteristic zero. Use a common coefficient field $L$ containing the periods used for the regulator, enlarging the completed unramified coefficient field if necessary. The variables $X=W_1$ and $Y=W_2$ are centered at the pair of weight-one points. Write $\mathcal L_{ij}(X,Y)$ and $\mathcal K_{ij}(X,Y)$ for Hsieh's scalar and Castella's family class for $\lambda_1=\xi^i,\lambda_2=\xi^j$, with $i,j\in\{+1,-1\}$. The class is viewed in the second CM summand of the balanced group, by the vanishing of the other three compact summands proved in the four-refinement calculation.

There is a fixed rational representation in the mixed refinement on the transverse slice $X=0$. We identify its full geometric class as a multiple of the ordinary Beilinson–Kato class of $E_{144}/\mathbf Q$. In particular the order of this multiple at $Y=0$ equals the order of the original Hamilton toric measure on $E_{225}$, although the two classes belong to different Galois representations.

## A coefficient-independent Selmer line

For $(i,j)=(+,-)$ the character in the second summand of Castella (4.3) is $\psi_{144}$, with Galois deformation $\Psi_X^{c-1}$ in his convention $T_\nu$ for the inverse avatar of $\nu$. At $X=0$ this is exactly $V=V_{\psi_{144}}$, with trivial action on the entire $L[[Y]]$ coefficient ring. The condition at $\mathfrak p$ remains strict and that at $\bar{\mathfrak p}$ relaxed. These assertions are at the level of the representation and local restriction maps, independently of any interpolation identity.

Choose the rational base-field Beilinson–Kato class $z_{144,p}$ for $E_{144}$, using the Néron differential to fix its dual exponential. Its normalization is the one in [Burns–Kurihara–Sano, (2.1.5) and Remark 2.1](https://kurihara.math.keio.ac.jp/bks4.pdf#page=11), obtained by Kato's explicit reciprocity. Thus
$$
 \exp_\omega^*(\operatorname{res}_p z_{144,p})
   =\frac{L^{\{p\}}(E_{144},1)}{\Omega_{144}^{+}}
   =\frac{\#E_{144}(\mathbf F_p)}p
                       \frac{L(E_{144},1)}{\Omega_{144}^{+}}\ne0 .       \tag{1}
$$
This uses only the rational normalization; possible denominators of the integral zeta element play no role. Under the CM induction isomorphism from $K$ to $\mathbf Q$ we use the same symbol for its preimage in $H^1(K,V)$. The class satisfies the finite conditions away from $p$. Indeed it is unramified outside the original finite set, and at the remaining rational primes $\ell\ne p$ the rational local $H^1(\mathbf Q_\ell,V_pE_{144})$ vanishes. For the latter assertion, both the local invariants and the local invariants of the Cartier dual vanish because the local $p$-primary torsion on an elliptic curve over $\mathbf Q_\ell$ is finite. Apply the local Euler characteristic formula and Tate duality.

The nonzero central value of $E_{144}$ and the rank-zero theorem give zero rational usual Selmer group. In particular its localization to Mordell–Weil at $p$ is zero. In the proof of [Castella, Lemma 6.2.2 and (6.3)](https://web.math.ucsb.edu/~castella/Kato-Schoen.pdf#page=24) the relaxed group in both places then has dimension one, and the reversed group has dimension one as well. Since the latter is a subspace of the former, they agree. Equation (1) now specifies an actual generator:
$$
 \mathrm{Sel}_{0,\varnothing}(K,V)
   =\mathrm{Sel}_{\mathrm{rel}}(K,V)
   = L z_{144,p}.                                                       \tag{2}
$$
We understand scalar extension to $L$ in this formula. At $\bar{\mathfrak p}$ localization followed by the dual exponential identifies this line with the one-dimensional de Rham coordinate. The local Bloch–Kato finite subspace of this CM character there is zero, the dual exponential is injective by Castella (5.2) and Lemma 6.1.3, and the rational class in (1) has zero component at the strict prime.

Reduction at $X=0$ of the two-variable family produces a well-defined class
$$
              \mathcal K_{+,-}(0,Y)=k_p(Y)\,z_{144,p}.                \tag{3}
$$
To justify this statement for all coefficients, first project its cocycle modulo $(X,Y^{m+1})$. The resulting representation is a direct sum of $m+1$ copies of $V$, with the group acting coefficientwise. Unramified restriction away from $p$ and strict restriction at $\mathfrak p$ commute with each of these finite direct-sum projections. Thus every coefficient of this class is in the line (2). Passing to the compatible truncations proves (3) and uniquely determines the scalar series $k_p\in L[[Y]]$. This argument only specializes a given global class. It requires no assumption about Hodge-theoretic control or a specialization isomorphism for the entire global Selmer group.

## Switching the slice and the refinement

Let $A_d$ be the primitive ordinary Katz branch in the normalization of Castella, immediately after (3.8); an iota denotes inversion of the anticyclotomic generator. His Proposition 3.3.1, applied with the two indicated choices of $\lambda_2$, gives
$$
 \begin{aligned}
 \mathcal L_{++}(Y,0)^2
   &=w_{++}\, A_{22500}^{\iota}(Y) A_{225}(Y)\, A_{144}(0)^2,\\
 \mathcal L_{+,-}(0,Y)^2
   &=w_{+,-}\, A_{144}(0)^2\, A_{22500}^{\iota}(Y) A_{225}(Y).
 \end{aligned}                                                        \tag{4}
$$
Here each $w$ is a nonzero scalar in the period field. For the second line the first two algebraic characters are both $\psi_{144}$; the third and fourth are $\psi_{144}\xi^2=\psi_{22500}$ and $\psi_{144}\xi^{-2}=\psi_{225}$. Therefore the orientation of the wild variable agrees in these two formulas. In particular $\mathcal L_{+,-}(0,Y)=b_p\mathcal L_{++}(Y,0)$ for a *constant* $b_p\ne0$ with $b_p^2=w_{+,-}/w_{++}$. Indeed both series are nonzero by the positive signs and Greenberg's anticyclotomic nonvanishing used in Castella's proof of Theorem A. The ratio of their first nonzero coefficients is $b_p$, and the identity of their squares in the integral domain then gives this assertion for the entire series. Its constant term vanishes since $A_{225}(0)=0$.

For the mixed refinement specialize its local regulator of Theorem 5.1.1 to $X=0$. Applying it to the constant local class $\operatorname{res}_{\bar{\mathfrak p}}z_{144,p}$ gives a series $u_p(Y)$ with $u_p(0)\ne0$. Here is the local base-change justification. Work in the completed local ring at the characteristic-zero origin. At the closed point, the unramified CM component has $H^0=0$ because its Frobenius unit root is different from one, while $H^2=0$ by local duality since its dual twist has nontrivial cyclotomic inertia. The local Euler characteristic gives a one-dimensional $H^1$. The perfect complex of local Galois cochains consequently has a free rank-one $H^1$ in a neighborhood of this point, with cohomology commuting with specialization there. Equivalently, in a minimal free complex over the complete local ring the dimensions of the terms are the dimensions of the cohomology of the residual complex. Only the term in degree one occurs. On $X=0$ the cochains have constant coefficients in the sense used for (3), so the constant vector in question is in the domain of the specialized regulator. Its value at $Y=0$ is a nonzero scalar times (1) by the $(1,1)$ interpolation in Theorem 5.1.1. This proves the assertion about $u_p$. It includes the actual period of that regulator; no equality of the periods for the two refinements is necessary.

Applying the explicit reciprocity law to (3) gives the full identity
$$
       u_p(Y)\,k_p(Y)=b_p\,\mathcal L_{++}(Y,0).                       \tag{5}
$$
In particular the mixed geometric specialization at $Y=0$ vanishes and its transverse first coefficient is
$$
 \left.\partial_Y \mathcal K_{+,-}(0,Y)\right|_{Y=0}
    =\frac{b_p}{u_p(0)}\,\left.\partial_X
                    \mathcal L_{++}(X,0)\right|_{X=0}\,z_{144,p}.    \tag{6}
$$
Unlike an arbitrary derivative in a varying Galois representation, the left side of (6) is itself a global cohomology class with coefficients in the fixed representation of the rank-zero curve. No choice of a connection or a splitting of the coefficient deformation enters the differentiation.

Let $\Theta_H$ be the pure ordinary Hamilton toric measure for the marked pair $E_{225},E_{400}$. The two companion factors on the right and left of (5) of the four-refinement calculation are units in the local ring at zero, and the change between the marked anticyclotomic generators has a nonzero linear term. Thus (5) here gives
$$
          \operatorname{ord}_Y k_p(Y)
             =\operatorname{ord}_Y\Theta_H(Y)\ \ge 1.                 \tag{7}
$$
In particular (6) is nonzero exactly when the original ordinary Hamilton logarithm $J_w$ is nonzero. By the four-refinement comparison and the mixed-height theorem this is also equivalent, for the stated sufficiently large ordinary primes, to finiteness of $\Sha(E_{225}/\mathbf Q)[p^\infty]$. Equation (1) supplies a nonzero rationally normalized generator on the right for every such $p$. The remaining cross-prime question is whether the *coefficient* in (6) is nonzero for infinitely many of them.

## 补证：Equality of the two ordinary cubic kernels at every Fourier index

完整补证原稿见 [来源笔记](../notes/2026-12-10-an-equality-of-the-two-ordinary-cubic-kernels-at-every-fourier-index.md)。以下保留全部证明正文。

# An equality of the two ordinary cubic kernels at every Fourier index

Let $f=f_{144}$, $K=\mathbf Q(\sqrt{-3})$, $\delta^2=-3$, $\omega=(-1+\delta)/2$, and $\xi=\psi_{225}/\psi_{144}$ as in [the ordinary cubic diagonal](../notes/2026-12-10-the-four-ordinary-refinements-of-the-fixed-cubic-diagonal-class-and-its-comparison-with-the-hamilton-first-moment.md). Keep its three-cycle study primes, geometric Artin convention and ordinary CM place $\mathfrak p$. Write $u=1+p$. In the CM family parameter $T=(1+S)/u-1$, weight one is $T=0$. Denote the two normalized cubic families at $1+T=A$ by $g_+(A),g_-(A)$, with tame ideal characters $\xi,\xi^{-1}$ respectively. Their coefficient of $q$ is one. We use the same branch of Hsieh's square-root weight character and the same generator of the congruence ideal of $f$ in both calculations. The product of the three fixed branch characters is unchanged: the two finite cubic characters are trivial on rational ideles, and at $p$ their refinements differ only by the two unramified roots.

## The conjugation of ideals inside the input subject to $p$-depletion

For $p\nmid m$ put $e(m)=\log_p(m)/\log_p u$. For an integral ideal $\mathfrak a$ prime to $\mathfrak p$, write
$$
 l(\mathfrak a)=-\ell(\sigma_{\mathfrak a}),
$$
where $\ell$ is Castella (3.1) and $\sigma_{\mathfrak a}$ is geometric Frobenius. Since $K$ has class number one, for $\mathfrak a=(a)$ this is $\log_p(a)/\log_p u$ in the marked embedding, with roots of unity killed. Indeed a principal idele represents the identity, and the uniformizer factors away from $\mathfrak p$ are identified by reciprocity with the inverse of the local $\mathfrak p$-unit part of the generator. The chosen map sends $\mathrm{rec}_{\mathfrak p}(u)$ to one. Thus, for ideals of norm $m$ prime to $p$, one has $l(\mathfrak a)+l(\overline{\mathfrak a})=e(m)$.

Write $a_m(G)$ for the $m$-th coefficient. The exact CM family formula (3.7) in [Castella, §3.3](https://web.math.ucsb.edu/~castella/Kato-Schoen.pdf#page=12) now gives
$$
 a_m\big(g_-(A^{-1})\big)
       =A^{-e(m)}a_m\big(g_+(A)\big),\qquad p\nmid m.                \tag{1}
$$
Indeed the input in $g_-$ is the sum of $\xi^{-1}(\mathfrak a) A^{-l(\mathfrak a)}$. Replacing $\mathfrak a$ by $\bar{\mathfrak a}$ changes $\xi^{-1}$ to $\xi$. It preserves the prime-to-conductor condition since the tame conductor of $\xi$ is supported at the inert primes $2,5$ and all the ideals being summed are prime to $p$. Formula (1) holds also when there are no admissible ideals of norm $m$. Powers with exponent in $\mathbf Z_p$ are the ordinary integral binomial series in $A-1$.

Put $A=1+Z$. The two slices of Castella's centered weights $X=W_1,Y=W_2$ are as follows:
$$
 \begin{array}{c|cc}
       &1+T_1&1+T_2\\ \hline
 ++,\ (X,Y)=(Z,0)& A&A\\
 +-,\ (X,Y)=(0,Z)& A&A^{-1}.
 \end{array}
$$
The first family is literally the same $g_+(A)$ on both slices. Let $D_{++}(m)$ and $D_{+-}(m)$ be the two specializations of the complete coefficient multiplier in Hsieh's twisting operator immediately before Lemma 3.4 of §3.6. In his notation $H=g^\star\cdot (h^\star|[\Theta])$, these are the values of $\Theta(m)$ on the respective slices. On an integer $m$ prime to $p$ the ratio is
$$
                D_{++}(m)/D_{+-}(m)=A^{-e(m)}.                       \tag{2}
$$
To see this directly, a weight variable $S_i$ evaluates $[\langle m\rangle]$ at $(1+S_i)^{e(m)}$ in the definition of $\Theta$. Its exponent is $-1/2$ in each of the last two slots, while the first slot is fixed at $f$. Between the two slices the ratio of $1+S_2$ is $A^2$. All other factors of $D$, including its finite Teichmüller character, agree. Moreover $D_{+-}(m)$ is independent of $A$, since $(1+S_1)(1+S_2)=u^2$ on the mixed slice.

In [Hsieh, §3.6 and Definition 3.5](https://www.math.ntu.edu.tw/~mlhsieh/research/TRIPLE3.pdf#page=29) the sum over the second Fourier index $m$ in (3.5) is subject to $p\nmid m$. Thus (1) and (2) give identical summands for every index, with the same first factor $V_{81}g_+(A)$. In particular
$$
                  H_{++}(Z,0)=H_{+-}(0,Z)                            \tag{3}
$$
as formal Fourier expansions. The subsequent operation in (3.8) is the same multiple of $U_{10}$ on both sides. Its multiplier depends only on the fixed first family and its weight, since $\Sigma_{f,0}^{(\mathrm{IIb})}$ is empty. The ordinary projector, the trace from tame level $24300$ to $243$, the $f$-idempotent and the congruence generator in Definition 3.5 also coincide. Consequently
$$
                \mathcal L_{++}(Z,0)=\mathcal L_{+-}(0,Z)             \tag{4}
$$
with these coherent Hsieh choices. This fixes the constant $b_p$ in [the transverse Beilinson–Kato line, (5)](../notes/2026-12-10-the-transverse-diagonal-class-on-the-fixed-beilinson-kato-line-of-the-coefficient-144-curve.md) to $+1$. Each of the local regulators still has the period belonging to its own refinement.

## Two coefficients after the actual $U_{10}$

For a fixed prime-to-$p$ integer $m$ put $c_p(m)=D_{+-}(m)$, the full multiplier on the second Fourier coefficient before multiplication. It is nonzero and independent of $Z$. In the normalization $\Theta(m)=\psi_{1,(p)}\omega^{-a-1}(m)\langle m\rangle_{I_1}^{1/2}\langle m\rangle_{I_2}^{-1/2}\langle m\rangle_{I_3}^{-1/2}$, the marked square root at the origin has $a=-1$: the three $p$-parts of the branch characters are $1,\omega^{-1},\omega^{-1}$, as their classical characters at weights $(2,1,1)$ have trivial $p$-part. The group-like factors have product one on this slice. Thus $c_p(m)=1$ for that normalization. Ignore only the single nonzero overall weight-two scalar multiplying $U_{10}$ in (3.8); it can be restored in both formulas below. For the coefficient of $q^n$ in $U_{10}H$, the input indices satisfy $81i+m=10n$. At $n=9$ and $n=13$ the only possibilities are respectively $(i,m)=(1,9),(1,49)$. Suppose $p>13$.

The prime above $3$ is ramified and the unique ideal of norm $9$ is $(3)$. Its cubic character is one. Since $a_1(g_+(A))=1$, the mixed input at $q^9$ is exactly $c_p(9)A^{-e(3)}$, giving
$$
            [q^9]\,\partial_Z U_{10}H\big|_{Z=0}
                =-c_p(9)\frac{\log_p 3}{\log_p(1+p)}\ne0.             \tag{5}
$$

At $7$ write $(7)=\mathfrak l\bar{\mathfrak l}$, $\mathfrak l=(\lambda)$. As $10\equiv3\bmod7$ is not a cube and $\mu_3\subset\mathbf F_7$, $\xi(\mathfrak l)$ is a primitive cube root. Put $t=\xi^{-1}(\mathfrak l)$. The three ideals of norm $49$ give
$$
 [q^{13}]\, U_{10}H
   = c_p(49)\big(t^2 A^{-2l(\mathfrak l)}
          + A^{-e(7)} + t^{-2} A^{-2l(\bar{\mathfrak l})}\big).
$$
At $Z=0$ this coefficient is zero. In its derivative the coefficients of $l(\mathfrak l)$ and $l(\bar{\mathfrak l})$ are opposite, since $2t^2+1=-(2t^{-2}+1)=\pm\delta$. In particular the exact derivative is
$$
 [q^{13}]\,\partial_Z U_{10}H\big|_{Z=0}
   =-c_p(49)(2t^2+1)
                   \frac{\log_p(\lambda/\bar\lambda)}{\log_p(1+p)}
          \ne0.                                                       \tag{6}
$$
The ratio is a $p$-adic unit and its two prime ideal valuations above $7$ are opposite and nonzero. A $p$-adic unit in the kernel of the logarithm in a finite extension is a root of unity, which excludes this ratio. This coefficient also survives depletion of indices divisible by $2,3,5,p$ for the indicated primes. The first coefficient in (5) is removed by $3$-depletion.

Equations (3) and (4) identify the two ordinary constructions at every index, including the common projections. Equations (5) and (6) identify nonzero coefficients before ordinary projection and tame trace. Deciding whether the fixed $f_{144}$ functional after those operations detects the derivative for infinitely many $p$ remains the nonvanishing condition in (6) of the transverse Beilinson–Kato calculation. The supersingular physical rows at inert study primes have a different local study-prime construction.

## 补证：The ordinary and signed traces of the actual cubic diagonal deformation

完整补证原稿见 [来源笔记](../notes/2026-12-10-the-ordinary-and-signed-traces-of-the-cubic-diagonal-deformation.md)。以下保留全部证明正文。

# The ordinary and signed traces of the cubic diagonal deformation

Let $E=E_{144}$ and use the ordinary prime $p$, the cubic Hecke character $\xi$ of $K=\mathbf Q(\sqrt{-3})$ and the $(+,-)$ refinement of [the transverse Beilinson–Kato class](../notes/2026-12-10-the-transverse-diagonal-class-on-the-fixed-beilinson-kato-line-of-the-coefficient-144-curve.md). Use characteristic-zero coefficients $L$ and write $A=1+Y$. On the slice $X=W_1=0$ we give two fixed global trace maps on the full geometric Galois representation, and determine both of them on the family class. The same calculation determines the coefficient-deformation Bockstein on the two constant constituents.

## The trace on the full representation

Let $\Psi_A$ denote the character called $\Psi_{A-1}$ in [Castella, (3.1) and (4.3)](https://web.math.ucsb.edu/~castella/Kato-Schoen.pdf#page=17). On our slice the two inducing characters for the weight-one Galois representations are $\xi^{-1}\Psi_A$ and $\xi\Psi_A^{-1}$. Their induced representations are contragredient. The self-dual twist in Castella, Proposition 4.3.1, is trivial on this slice since the two one-prime weight characters there are mutually inverse. Thus the full family has representation
$$
              V_pE\otimes \operatorname{End}(\rho_A),\qquad
       \rho_A=\operatorname{Ind}_{K}^{\mathbf Q}(\xi^{-1}\Psi_A).      \tag{1}
$$
Here and below tensoring the constant representation with $L[[Y]]$ is understood. In the standard induction model use the two cosets $1,c$, with $c$ complex conjugation. Pair the two induction models in dual order so the evaluations on their own cosets are one. Write $P_0,P_c$ for the diagonal projectors onto these two cosets and put $I=P_0+P_c$, $D=P_0-P_c$. Then $I$ spans the trivial representation and $D$ spans $\epsilon_K$, the quadratic character of $K/\mathbf Q$. The matrices $P_0,P_c,D$ are constant in $Y$. The off-diagonal subspace is the induction of the quotient of the two characters on restriction to $K$.

On the two CM summands of $V_pE$ in the same order let $J$ have eigenvalues $+1,-1$. Thus $J$ gives the isomorphism $V_pE\to V_pE\otimes\epsilon_K$. Write $\iota_{\rm rev}$ for the inclusion of the second summand of Castella (4.3), identified with the constant $V_pE$ on this slice. On the $1$-coset of $V_pE$, that summand uses the conjugates of both inducing characters of the other two factors, hence $P_c$; on the other coset it uses $P_0$. It follows, on both basis vectors and therefore over the full coefficient ring, that
$$
              \iota_{\rm rev}(v)=
                  \tfrac12\big(v\otimes I-Jv\otimes D\big).           \tag{2}
$$
For the first summand the sign of the second term is positive. This distinguishes two constant constituents even though $V_pE$ admits a quadratic self-twist.

The matrix trace and $M\mapsto\operatorname{tr}(DM)$ are Galois equivariant with targets $L$ and $L(\epsilon_K)$ respectively. They are defined on the entire endomorphism representation in (1). Let $\boldsymbol\kappa(0,Y)$ be the full balanced family class. The three usual compact summands are zero before specialization, as in [the four refinements](../notes/2026-12-10-the-four-ordinary-refinements-of-the-fixed-cubic-diagonal-class-and-its-comparison-with-the-hamilton-first-moment.md). Apply (2) to the surviving summand, keeping the normalization of its expression $k_p(Y)z_{144,p}$ in the transverse calculation. We obtain
$$
 \begin{aligned}
   (\mathrm{id}\otimes\mathrm{tr})_*\boldsymbol\kappa(0,Y)
       &= k_p(Y) z_{144,p},\\
   (\mathrm{id}\otimes\mathrm{tr}(D\,\cdot))_*
                       \boldsymbol\kappa(0,Y)
       &=-k_p(Y) J_* z_{144,p}.                                      \tag{3}
 \end{aligned}
$$
These are identities of global cohomology classes, including the sign and the contribution of the quadratic character. In particular the two traces have only one independent Taylor coefficient at each order. The normalized rank-zero class on the right has nonzero dual exponential given by (1) of the transverse calculation.

## The infinitesimal action on both diagonal summands

On restriction to $G_K$ put $l=\ell\circ\mathrm{res}_{K_{\mathfrak p,\infty}}$ in Castella's notation, so $\Psi_A=(1+Y)^l$. In the dual-number ring $L[Y]/Y^2$ the logarithmic derivative of $\rho_A$ on $G_K$ is the matrix
$$
            \frac{l+l^c}{2}\,I+\frac{l-l^c}{2}\,D .
$$
The coset action of $c$ itself has derivative zero. The endomorphism representation deforms by conjugation; its logarithmic derivative acts by commutator with the displayed matrix. Hence it acts as zero on the diagonal subspace. Equivalently, (2) and its counterpart with a plus sign identify its two induced copies of $V_pE$ as exactly constant representations on the entire slice. The strict and relaxed local conditions of the reversed copy are also the constant strict and relaxed restriction maps, and the conditions away from $p$ are unramified. Consequently
$$
 0\longrightarrow VY\longrightarrow V\otimes_L L[Y]/Y^2
              \longrightarrow V\longrightarrow0,\qquad V=V_{\psi_{144}},
$$
is split, both globally and with those local conditions, by the coefficient inclusion $v\mapsto v\otimes1$. The connecting homomorphism, or Bockstein, in the Selmer complex of this coefficient extension is zero. The derivative of (3), in contrast, differentiates the particular geometric class. It has scalar $k_p'(0)$, with the same sign relation for the two traces. Thus the coefficient representation does not force a nonzero class from an anticyclotomic cup product on the diagonal summands.

## What the prime above seven contributes to finite old projections

There is a separate test of whether the fixed $7$-unit found in [the Fourier calculation, (6)](../notes/2026-12-10-an-equality-of-the-two-ordinary-cubic-kernels-at-every-fourier-index.md) can be read directly by the global $f_{144}$ functional. In the usual central normalization the full Hsieh multiplier on the second input equals one for $p\nmid m$ along the transverse slice. The first derivative in an ideal-pair summand is proportional to
$$
                \xi(\mathfrak a)\xi^{-1}(\mathfrak b)
                      (l(\mathfrak a)-l(\mathfrak b)).
$$
Here on ideal Frobenius we use the Fourier convention $l(\mathfrak a)=-\ell(\sigma_{\mathfrak a})$. To take the part indexed by a fixed prime ideal $\mathfrak l\nmid 30p$ of residue degree one, replace $l$ in this expression by $v_{\mathfrak l}$ on generators of ideals. For an integer $D\ge1$ first replace that valuation by $\min(v_{\mathfrak l},D)$. This is an honest finite sum of old tests: for any ideal character $\eta$ in either weight-one slot,
$$
 \sum_{\mathfrak a}\eta(\mathfrak a)\min(v_{\mathfrak l}(\mathfrak a),D)
                                   q^{N\mathfrak a}
       =\sum_{i=1}^D\eta(\mathfrak l)^i
                                   V_{(N\mathfrak l)^i}g_\eta(q).    \tag{4}
$$
Indeed the indicator for $\mathfrak l^i\mid\mathfrak a$ permits division by $\mathfrak l^i$ and the sum of these indicators equals the truncated valuation. The same identity holds for the actual ordinary stabilization of the first slot and the $p$-depletion of the second: $\mathfrak l$ is away from $p$. In the product take the difference of the two applications of (4), retaining $V_{81}$ in the first slot and then applying $U_{10}$.

At its own finite raised level, pair this product with any old vector for $f_{144}$, allowing the usual trace back and the ordinary eigenprojection. Every such pairing is zero. To verify this, each summand is a product of vectors in the *same* two cuspidal weight-one representations of $g$, with only finitely many local translations. Depletion and stabilization at $p$ are also finite translations at this classical weight. A classical $U_{10}$ or trace is a finite double-coset linear combination and can equivalently be moved to the other test factors. The $f_{144}$-isotypic projection is detected by pairing against its old vectors. By [Ichino's trilinear central-value formula, Theorem 1.1](https://www.math.columbia.edu/~goldfeld/Ichino.pdf), every global trilinear period on these three representations vanishes: the central value is the product $L(E_{144},1)^2 L(E_{22500},1)L(E_{225},1)$ and its last factor is zero. This argument applies to every fixed $D$ separately and to any fixed finite linear combination of these tests at different prime ideals. For $\mathfrak l\mid7$, formula (4) with $D\ge2$ already reads the full contribution of that prime to the $q^{13}$ coefficient in the Fourier calculation. It does not read the derivative after passage to the ordinary $f_{144}$ line.

The full logarithm of an ideal generator involves primes of unbounded norm and arbitrary ideal valuations. The raised tame levels in (4) grow with $D$. No passage from their separate finite-level traces to a termwise trace of the infinite logarithmic kernel follows from this calculation. The surviving scalar in (3) may still encode a global reciprocity law; a finite combination of these particular old local trilinear tests cannot supply it.

## 补证：The split ordinary boundary and the same global Robert class

完整补证原稿见 [来源笔记](../notes/2026-12-10-the-split-ordinary-boundary-of-the-fixed-coefficient-144-vector-and-the-global-robert-class.md)。以下保留全部证明正文。

# The split ordinary boundary of the fixed coefficient-144 vector and the global Robert class

Write $K=\mathbf Q(\sqrt{-3})$, $\delta=\sqrt{-3}$, $B=K+jK$ with $j^2=-1$, and $\mathcal R=\mathcal O_K+j\mathcal O_K$. Let $f_+$ and $f_-$ be the two ordered physical vectors in $\pi_{144}^B$ obtained by the rational Brandt isotypic idempotent from $C\otimes R_*$ and $R_*\otimes C$, where $R_*=a_{22500}/a_{22500}(O)$. Use the same scale for the two vectors, without the factor $D_*/\delta$. Thus the rational vector in the supersingular boundary formula is $w^0=(D_*/\delta)(f_+-f_-)$. The vector here is fixed as the study prime changes. We give its ordinary distribution using actual marked points of the conic, compare its full Mellin transform with the ordinary cubic diagonal, and identify a global elliptic-unit class in the reversed Selmer group.

The fixed data come from [the coefficient-144 Brandt vector, (1)–(5)](../notes/2026-12-10-the-fixed-quaternionic-coefficient-144-vector-and-its-noncritical-cm-boundary-integral.md) and [the two full oriented toric lines](../notes/2026-12-10-the-two-oriented-toric-old-lines-and-the-complete-mellin-transform-of-the-fixed-coefficient-144-vector.md). In ideal-character notation put $\xi=\psi_{225}/\psi_{144}$, the cubic character from $K(\sqrt[3]{10})/K$. The old unit action on $f_+$ is the inverse of the adelic character inserted in its period, and the old action on $f_-$ is the conjugate. These statements concern the **full** torus. In particular the ambiguity from a quadratic character of the rational norm at $2$ or $5$ is removed by the two independent norm residues at $7$ and $13$ in the oriented-line calculation. The ramified uniformizer at $3$ is accounted for there by conjugation with the rational quaternion $\delta$ and the old units at $2$ and $5$. Consequently the two CM factors in the positive orientation are
$$
       \psi_{144}\xi=\psi_{225},\qquad
       \psi_{144}\xi^{-1}=\psi_{22500}.
$$
Moreover $\bar f_+=f_-$, and the old right normalizer $j$ exchanges the two vectors. Indeed its integral matrix exchanges the two tensor slots with a sign in one coordinate, both sections are even, and the rational isotypic projector commutes with right translation and conjugation. At the spherical root $o$ both ordered vectors vanish. The projection on an old state of norm one gives $1/24$ of the original ordered evaluation, which at the identity contains the factor $C(O)=0$.

## The ordinary boundary with both conic marks retained

Let $p=\mathfrak p\bar{\mathfrak p}>5$ be a sufficiently large split prime and use the embedding at $\mathfrak p$. Let $\alpha=\psi_{144}(\bar{\mathfrak p})$ be the unit root, $\beta=p/\alpha$, and use the coordinate $t$ on the split conic in which the diagonal torus acts by $t\mapsto (a/\bar a)t$. Denote the portion $\mathbf Z_p^\times$ of the boundary by $U$. For $f=f_+$ or $f_-$ and a cylinder in $U$ at depth $k$ with vertex $v$ and parent $\widehat v$, put
$$
          d_f(C_v)=\alpha^{-k}\big(f(v)-\alpha^{-1}f(\widehat v)\big).
                                                                    \tag{1}
$$
The $p$ forward children have total vertex value $(\alpha+\beta) f(v)-f(\widehat v)$, so (1) is additive. Its values are bounded since $\alpha$ is a unit and the global vector has finite range. Every vertex on the split $K_p$-axis has value zero. Indeed a matrix for such a vertex is a power of the diagonal of a generator of $\mathfrak p$ or $\bar{\mathfrak p}$, up to central scaling. Moving the rational element to the old coordinates acts through the full toric character on $f$, while at other good places it is an integral spherical stabilizer. The resulting scalar multiplies $f(o)$. The spherical relation at $o$, after removing the two axial directions, now gives $d_f(U)=0$.

These measures admit a direct evaluation from the two algebraic points in [the marked conic formula, (1)–(3)](../notes/2026-12-10-optimal-embeddings-of-prime-power-conductor-and-the-marked-tangent-values-of-the-original-angular-product.md). The elementary divisors of the local lattice and the class number one of $\mathcal R$ give the following concrete rule. Represent $v$ by a primitive integral matrix $M=Q(a,b)$ of norm $p^k$, modulo the twelve left quaternion units. The line in $(\mathbf Z/p^k)^2$ is the kernel of $M\bmod\mathfrak p^k$. The lattice representing it is $p^k M_{\mathfrak p}^{-1}\mathbf Z_p^2$. Rational left translation by $M$ leaves at the old level the state $M\bmod180$, so $f(v)=f(M\bmod180)$; the central character of $\pi_{144}$ is trivial. Conversely the norm-$p^k$ right action on the standard lattice, or the principal-ideal construction for the tree, gives every such primitive kernel with this multiplicity.

For a line in $U$, a primitive row of $M$ at $\mathfrak p$ has both entries units: its kernel modulo $p$ has both coordinates nonzero. At least one row is primitive. The point $t_M$ for use in (1) is the indicated mark read with the chosen embedding:
$$
 t_M=
 \begin{cases}
  \bar b/a,&\text{if the first row is primitive},\\
  -\bar a/b,&\text{otherwise}.
 \end{cases}                                                        \tag{2}
$$
On $U$ both $a$ and $b$ are nonzero. The chosen mark is a unit in the required residue class modulo $p^k$. When both rows are primitive the two marks differ by $p^k/(ab)$, of valuation $k$. A change of left unit or a different choice among the primitive rows therefore leaves the residue unchanged. Ordinary integrals of locally analytic functions are the limits of their sums at these algebraic tags against (1); the logarithmic error from a change of tags is bounded by a constant times $p^{-k}$ in absolute value. At a split prime one of the two rows can be nonprimitive. Formula (2) specifies which mark still gives the full depth there. At an inert prime the mark used in the slope-$1/2$ formula is instead the norm-corrected midpoint, with the logarithm of the product of the two marks. The ordinary argument here uses (2).

Let $\Theta_\pm$ be the pushforwards of $d_{f_\pm}|_U$ to $U/\mu_{p-1}$. Use the Artin variable in which the idele character in the positive toric period is $\xi\chi$: on unit ratios $a/\bar a$ its wild factor is the corresponding character of $U/\mu_{p-1}$. If the opposite Artin convention is used, invert the argument of all the measures and the Hida character together. The rational normalizer acts on $U$ by $t\mapsto-1/t$ and preserves parents. Hence
$$
       \Theta_-(\chi^{-1})=\Theta_+(\chi),\qquad
       \int_U\log_p(t)\,d_{w^0}
                  ={2D_*\over\delta}\int_U\log_p(t)\,d_{f_+}.         \tag{3}
$$
Here every wild character is trivial on $-1$. The inversion sign in the logarithmic formula is independent of the generator used for the character variable.

## The full ordinary series

In this same variable let $A_d$ be the primitive anticyclotomic Katz function of $\psi_d$, in the marking of [the ordinary Hamilton comparison, (5)–(8)](../notes/2026-12-09-the-ordinary-hamilton-logarithm-and-the-usual-primary-group-of-the-curve-with-coefficient-225.md). Then, after a common coefficient extension in characteristic zero,
$$
           \Theta_+^2=b_p[v_p]\, A_{225}\, A_{22500}^{\iota},
           \qquad b_p\ne0,\quad \iota(\chi)=\chi^{-1}.                \tag{4}
$$
The symbol $[v_p]$ is the group-like unit for the fixed toric and additive-character markings. Here is the local verification specific to this vector. At a primitive wild $\chi$ of conductor $p^n$, $n\ge2$, the sum of $\chi$ on every group of children of a parent is zero. Its value in $\Theta_+$ is $\alpha^{-n}$ times the unweighted counting sum of $f_+$ over the $p^n$-unit residues, with the factor $\chi(t)$ in each summand. Class number one converts the counting sum divided by $\varphi(p^n)$ to the toric period of the translate at $t=1$. The finite character convention just given makes the two central values in its Hermitian square $L_K(\psi_{225}\chi,1)L_K(\psi_{22500}\chi^{-1},1)$. Indeed the two base-change characters before conjugating ideals are $\psi_{144}$ and its conjugate; after conjugation the toric character in the second factor is inverted. The full compact torus modulo the center at each of $2,3,5$ acts with its prescribed character on the vector. Each local toric projection fixes its toric line and gives a nonzero Hermitian pairing. A finite wild character is trivial at these old places, including on the uniformizer at $3$ whose class modulo the rational uniformizer has order at most two. The remaining good factors have the spherical normalization.

At $p$ a spherical Whittaker vector translated by $\left(\begin{smallmatrix}p^n&1\\0&1\end{smallmatrix}\right)$ restricts on the diagonal to $\psi_{\rm add}(y)W^0(\operatorname{diag}(p^ny,1))$. Only $v_p(y)=-n$ survives the primitive unit integral, and its normalized Whittaker value is one. The two conjugate Gauss integrals have product $p^n/\varphi(p^n)^2$, so the multiplier after the two counting sums and the ordinary normalizations is $p^n\alpha^{-2n}$. In the Katz product the two unit roots have product $\alpha_{225}\alpha_{22500}=\alpha^2$ because the two local cubic values are inverse. The inverse primitive Gauss sums contribute $p^n$ as well. This is the split local and period comparison of [Burungale–Disegni, equations (2.8)–(2.13) and the proof of Lemma 2.4](https://numdam.org/item/10.5802/aif.3381.pdf), used exactly as in the ordinary Hamilton comparison. The fixed-weight period ratio is a nonzero scalar; a common unit shift in the additive characters gives a group-like factor. Removed old Euler factors can be restored since the wild character at the old primes is trivial and a nontrivial Euler factor has local root of complex absolute value the square root of the norm. Reflection (3) gives the square in (4). To pass from the deep primitive identities to the bounded measures, apply finite Fourier inversion to the difference. Vanishing at all sufficiently deep primitive characters makes every deep coset mass its fixed-level ancestor's mass divided by the number of descendants. Boundedness makes every ancestor mass zero. This argument also applies to the convolutions in (4).

Now restrict to the ordinary three-cycle primes of [the four-refinement theorem, (1)–(4)](../notes/2026-12-10-the-four-ordinary-refinements-of-the-fixed-cubic-diagonal-class-and-its-comparison-with-the-hamilton-first-moment.md), so that the two Artin refinements are distinguished. Let $X=W_1$, $W_2=0$, let $H(X)=\mathscr L^\varphi_{++}(X,0)$ for the actual $(U_{10},V_{81})$ test, and use the pullback of the anticyclotomic variable determined by the reversed summand $T_{\psi_{225}}\otimes\Psi_X^{c-1}$. For precision, put a hat on the transforms in this Hida coordinate. Castella chooses geometric Frobenius and the generator satisfying $\Psi_X^{c-1}(\gamma^-)=1+X$ after (3.8). If $\epsilon$ is its finite ideal character in the geometric convention, its Katz value interpolates $L_K(\psi_d^{-1}\epsilon,0)=L_K(\bar\psi_d\epsilon,1)=L_K(\psi_d\epsilon^{-1},1)$. Thus the oriented toric ideal character in (4) is $\chi=\epsilon^{-1}$: $\widehat\Theta_+(\epsilon)=\Theta_+(\chi)$ and $\widehat A_d(\epsilon)=A_d(\chi)$, using the idele-to-unit-ratio identification above. Apply the same substitution to $[v_p]$ and all companion factors. In a convention already using the inverse ideal Artin label this is the identity on the displayed transform. By the four-refinement theorem,
$$
       H^2=w_p A_{144}(0)^2 \widehat A_{225} \widehat A_{22500}^{\iota},
                   \qquad w_p A_{144}(0)^2\ne0.
$$
Both right-hand Katz factors are nonzero bounded series by positive-sign anticyclotomic nonvanishing; the reference also has $A_{22500}(0)\ne0$. Thus in this single marked coefficient ring
$$
                     \widehat\Theta_+=d_p\widehat{[v_p^{1/2}]}\,H,\qquad d_p\ne0.       \tag{5}
$$
Indeed the pro-$p$ group admits unique division by two. After adjoining a square root of the fixed nonzero scalar, (4) and the last display give a difference of squares equal to zero in a domain, so a single sign works for the whole series. This compares the split boundary of the same ordered old vector as in the supersingular construction to the actual Hsieh series at every character, including its augmentation germ. In particular its first logarithmic moment is nonzero exactly when the usual $p$-primary group of $E_{225}$ is finite, by (3) of the four-refinement theorem and the ordinary Hamilton comparison with the nondegenerate mixed Mordell–Weil height.

## The Robert class in the same global cohomology

Use the characteristic-zero completed augmentation discrete valuation ring $\mathscr A$ in $X$, extending scalars for the local period maps. Let $\kappa(X)$ be the reversed $225$ projection of the actual $++$ diagonal class on $W_2=0$. Let $z_{\mathfrak a}(X)$ be the twisted Robert elliptic-unit Euler-system class of $E_{225}$ over the anticyclotomic tower of $K$, with its Shapiro variable transported by the same universal character. Choose a smoothing ideal $\mathfrak a$ prime to the conductor and $p$ whose smoothing factor $m_{\mathfrak a}(X)$ is a unit at the augmentation. Such an ideal exists by [Agboola–Howard, Proposition 2.3.4](https://web.math.ucsb.edu/~agboola/papers/bisi_aif_2006.pdf), whose image over the anticyclotomic extension is the unit ideal generated by these factors. Retain its primitive Coleman image in the transported Galois coordinate. Denote that series with its smoothing included by $M_{\mathfrak a}(X)$. Thus, before any identification of conventions, Agboola–Howard (2.4) evaluates their measure at $\epsilon^{-1}$ by the smoothing factor times the Katz value for $\epsilon\psi^{-1}$ at their marked place $\mathfrak p^*$.

For sign $+1$, Agboola–Howard, Proposition 2.4.3, gives $\operatorname{loc}_{\mathfrak p}z_{\mathfrak a}=0$. Proposition 2.4.4 and its proof give an injection of the relaxed global compact group into the local group at $\bar{\mathfrak p}$: both are torsion-free of rank one and the image of the elliptic units there is nonzero. In rational coefficients the local condition away from $p$ agrees with the propagated one in Castella, Remark 4.1.3. The class $\kappa(X)$ belongs to this relaxed group since it satisfies the reversed condition of [Castella, Proposition 4.3.2 and Definition 6.1.2](https://web.math.ucsb.edu/~castella/Kato-Schoen.pdf). Their coefficients agree: the twist of $\mathbf Z_p(1)$ by the inverse conjugate CM Tate character is the chosen CM Tate character of $E_{225}$. Localization stays injective after the flat augmentation localization and completion. Consequently it suffices to perform the following calculation on a single local line.

Write $\mathrm{Col}$ for the Agboola–Howard map at $\bar{\mathfrak p}$ and $\mathrm{Log}_\varphi$ for Castella's regulator on the same line. The first is an isomorphism after the stated scalar extension by Proposition 2.3.4. The second is also an isomorphism on the augmentation germ. Indeed the local representation has neither invariants nor dual Tate invariants at the origin, by the good split CM Frobenius root and its complex absolute value. Local duality and the Euler characteristic therefore give a free rank-one local group with base change at the origin (equivalently use the perfect local complex and Nakayama). Equation (5.2) and Theorem 5.1.1 in Castella identify the special value of the regulator with a nonzero constant times the local dual exponential isomorphism. In particular $\mathrm{Log}_\varphi=r_p(X)\mathrm{Col}$ for a unit $r_p$ of $\mathscr A$. Put $m^*_{\mathfrak a}=M_{\mathfrak a}/\widehat A_{225}$ in the fraction field of $\mathscr A$. This is a unit of the augmentation germ. Indeed the smoothing, old Euler factors and nonzero period constants are units there; for the primitive part the equality of orders follows directly from Agboola–Howard, Theorem 2.4.17(1)(c), and Castella, Theorem 4.1.4 (whose CM elliptic-curve case is precisely that theorem), applied to the usual dual group. Conjugating the CM component and changing the Shapiro convention can invert the anticyclotomic variable, by Agboola–Howard, Lemma 1.2.1. This preserves the order since $(1+X)^{-1}-1=-X/(1+X)$. The quotient here retains the transported measures themselves; no equality of an unmarked power series and its involute is used. Explicit reciprocity for the two actual global classes gives
$$
 \mathrm{Col}(\operatorname{loc}_{\bar{\mathfrak p}}z_{\mathfrak a})
                =M_{\mathfrak a}=m^*_{\mathfrak a}\widehat A_{225},\qquad
 \mathrm{Log}_\varphi(\operatorname{loc}_{\bar{\mathfrak p}}\kappa)=H .
$$
Since $\widehat A_{22500}^{\iota}$ is a unit at the origin, (4)–(5) and the injectivity of global localization give the following equality of **global classes**:
$$
 z_{\mathfrak a}=
 \frac{m^*_{\mathfrak a}r_p\,d_p\widehat{[v_p^{1/2}]}}
      {b_p\widehat{[v_p]}\,\widehat A_{22500}^{\iota}}\ \widehat\Theta_+\,\kappa
       \quad\text{in }\mathrm{Sel}_{0,\varnothing}(K,\,
                  T_{\psi_{225}}\otimes\Psi_X^{c-1})_{\mathscr A}.    \tag{6}
$$
Every factor in front of $\widehat\Theta_+\kappa$ is a unit of this germ. Thus the first divided global Robert class specializes to the same unit at zero times $\widehat\Theta_+'(0)\kappa(0)$, since $\widehat\Theta_+(0)=0$. The formula accounts for a possible vanishing of the geometric class at the augmentation itself. The ordinary local reciprocity and injectivity used in (6) require no finiteness assumption on the usual primary group. The height formula in Section 3 of Agboola–Howard assumes the opposite global sign; it supplies no separate Mordell–Weil input to (6) here. Establishing the nonvanishing of the first moment for unbounded study primes remains open.


## 补证：The actual adjoint Beilinson–Flach prime unit and its anticyclotomic lift

完整补证原稿见 [来源笔记](../notes/2026-12-10-the-adjoint-beilinson-flach-prime-unit-in-the-anticyclotomic-tower-of-the-coefficient-225-curve.md)。以下保留全部证明正文。

# The adjoint Beilinson–Flach prime unit in the anticyclotomic tower of the coefficient-225 curve

Write $K=\mathbf Q(\sqrt{-3})$, let $c$ be its nonidentity automorphism, and put $\chi_K=\chi_{K/\mathbf Q}$. Take $p>5$ split as $\mathfrak p\bar{\mathfrak p}$, choose $\pi$ with $(\pi)=\mathfrak p$, and fix the embedding at $\mathfrak p$. Write $D_n$ and $C_n$ for the degree-$p^n$ layers over $K$ in its anticyclotomic and cyclotomic $\mathbf Z_p$-extensions. The former is the tower of the [original split boundary and global Robert class](../notes/2026-12-10-the-split-ordinary-boundary-of-the-fixed-coefficient-144-vector-and-the-global-robert-class.md). In multiplicative groups tensored with $\mathbf Z_p$ or $\mathbf Q_p$, write
$$
        v=\pi/\bar\pi,\qquad
        s=v_p\!\left({\log_p v\over\log_p(1+p)}\right).
$$
Here $\log_p p=0$. Changing the generator adds only a root of unity. At $\mathfrak p$, $\log_p v=-2\log_p\bar\pi$. This is nonzero since $\bar\pi$ is a $p$-adic unit and is not a root of unity. In particular $s$ is a finite nonnegative integer.

There is a norm-compatible system of completed global $p$-units on $D_\infty$ whose value at $K$ is $v^{p^s}$. The system can be chosen anti-invariant under $c$. At every level, the divisor can be prescribed to be $p^s(\mathfrak P_n-\bar{\mathfrak P}_n)$, where the two primes over $p$ are totally ramified. By contrast, the exact condition for $v^a$ to be an *element norm* from $C_n$ is
$$
                       v_p(a)+s\ge n,\qquad a\in\mathbf Z\setminus\{0\}.
                                                                    \tag{1}
$$
This condition also holds necessarily for a norm of completed $p$-units in $C_n$. It distinguishes the two directions even after allowing a fixed nonzero multiple before passing up the towers.

## The class of the actual weight-one pair

On the ordinary study primes with Frobenius a three-cycle in $K(\sqrt[3]{10})/\mathbf Q$, let $g=\theta_\xi$ for the cubic character of this extension over $K$. This is the weight-one factor in the fixed $(f_{144},g,g)$ construction. The representation $\rho$ of $g$ is the standard representation of $S_3$. Thus $\operatorname{ad}^0(\rho)=\chi_K\oplus\operatorname{Ind}_K^{\mathbf Q}\xi^2$, with the first summand the trace-zero diagonal. The dual form $g^*$ is isomorphic to $g$ as an Artin representation. Keep the refinement $(g_\alpha,g^*_{1/\beta})$ used in the adjoint exceptional-zero theorem. Its residual representation is absolutely irreducible for $p>3$, the two eigenvalues at $p$ are distinct primitive cube roots, and the $S_3$ field has just the imaginary quadratic subfield. These verify the hypotheses in the dihedral case of [Rivero and Rotger, Theorem B and Proposition 5.1](https://arxiv.org/pdf/1806.10022).

In their notation, choose the $p$-unit basis vector in the diagonal $\chi_K$ line. It is a nonzero algebraic multiple of $v$ by the divisor map, class number one and finiteness of the global units of $K$. Its local off-diagonal logarithm is zero. The global unit in the standard summand has nonzero selected off-diagonal logarithm as in their Theorem B. Equivalently the standard unit module of the $S_3$ field is the augmentation representation on its three complex places, and Baker–Brumer gives linear independence over the algebraic numbers of the logarithms of an independent integral basis. Substitution in Theorem B leaves the negative of the chosen $p$-unit times the adjoint $\mathcal L$-invariant up to their algebraic normalization. Proposition 5.1 identifies the latter with $\log_p(v)$ up to a nonzero algebraic factor. Consequently the derived Beilinson–Flach class is a nonzero multiple of $\log_p(v)\operatorname{Kum}(v)$ in $H^1(\mathbf Q,\chi_K(1))$, and its projection to the cubic standard summand is zero. This identifies the actual summand before tensoring with the elliptic representation.

## The two independent local reciprocity characters

Let $\ell^+$ and $\ell^-$ be the additive Galois characters of $G_K$ cutting out $C_\infty$ and $D_\infty$, each normalized to have image $\mathbf Z_p$. Normalize the cyclotomic character by the logarithm divided by $\log_p(1+p)$. A common change between arithmetic and geometric reciprocity changes the displayed local evaluations by a sign and leaves their orders intact.

The ray sequence, $h_K=1$, and $\mathcal O_K^\times=\mu_6$ identify the maximal abelian pro-$p$ quotient unramified away from $p$ with the product of the principal unit groups at $\mathfrak p,\bar{\mathfrak p}$. Complex conjugation exchanges the two factors. The sum and difference give the two primitive coordinates, since $2$ is a unit. Each inertia group maps surjectively to each of $\operatorname{Gal}(D_n/K)$ and $\operatorname{Gal}(C_n/K)$. In the direct product for $C_nD_n/K$ it maps to a graph of order $p^n$. This proves that $C_nD_n/D_n$ is a cyclic unramified extension of degree $p^n$.

For the principal idele $v$, all local evaluations away from $p$ vanish, by the unit and unramified conditions. Its local evaluations for $\ell^-$ at $\mathfrak p$ and $\bar{\mathfrak p}$ agree, since $cv=v^{-1}$ and $c\ell^-=-\ell^-$. Global reciprocity therefore gives $\ell^-_{\mathfrak p}(v)=\ell^-_{\bar{\mathfrak p}}(v)=0$. For $\ell^+$ the two evaluations are opposite. At $\mathfrak p$ their absolute $p$-adic valuation is $s$, by local cyclotomic reciprocity and the specified logarithm. In particular both evaluations are nonzero. This proves (1) by the local norm criterion and the Hasse norm theorem for the cyclic extension $C_n/K$. In cup-product terms the anticyclotomic Bockstein of $\operatorname{Kum}(v)$ vanishes, whereas its cyclotomic Bockstein over $K$ has opposite nonzero local Brauer invariants over $p$. These assertions follow from the compatibility of the local Tate pairing with local reciprocity, and the injection of the global Brauer group into the sum of the local Brauer groups. The same injection for rational Tate coefficients follows by first taking the compatible finite Kummer pairings.

## Uniform principalization at the two ramified primes

Consider $A_n=\mathrm{Cl}(D_n)^{\operatorname{Gal}(D_n/K)}$. Chevalley's ambiguous class number formula gives
$$
             |A_n|
              ={h_K\,p^{2n}\over
                p^n[\mathcal O_K^\times:
                   \mathcal O_K^\times\cap N_{D_n/K}D_n^\times]}
              =p^n .
$$
The two primes over $p$ are the only ramified ones and the $p^n$-power map on the six units is surjective. See [Yu, Theorem 1.1](https://arxiv.org/pdf/1412.1458).

Let $\vartheta_n$ denote the Artin map to $\operatorname{Gal}(C_nD_n/D_n)$. The two ramified prime classes belong to $A_n$, and their images under $\vartheta_n$ agree because conjugation fixes this cyclotomic Galois quotient. More precisely, $v$, regarded in $K_\mathfrak p^\times$, is a local norm from $D_{n,\mathfrak P_n}$ since $\ell^-_\mathfrak p(v)=0$. Its valuation is one, so any such preimage under the norm has valuation one in the totally ramified extension. Local Artin functoriality now gives
$$
         \operatorname{ord}\vartheta_n(\mathfrak P_n)
                  =p^{\max(n-s,0)} .
$$
The image of $A_n$ therefore has at least this order. The difference of the two prime classes belongs to its kernel, of order at most $p^{\min(n,s)}$. In particular
$$
      p^s[\mathfrak P_n-\bar{\mathfrak P}_n]=0\quad\text{in }\mathrm{Cl}(D_n)
                         \quad\text{for every }n .                     \tag{2}
$$
Choose a generator of the corresponding principal fractional ideal. It is a global $p$-unit. Its norm to $K$ differs from $v^{p^s}$ by a unit in $\mu_6$, which can be removed by multiplying the generator by a unit of $K$. Passing to the pro-$p$ completions, take the compact nonempty set of $p$-units with this prescribed divisor and bottom norm at each level. The compactness follows from finite generation of the group of $p$-units. Norm sends each set into the preceding one since the residue degrees are one. The product of these compact sets has a point satisfying every norm relation, by the finite intersection property using the highest level in any finite list. Applying $(1-c)/2$ to the resulting system preserves its divisors and bottom component. This proves the asserted global universal norm. The construction identifies a lift of the actual adjoint class after scalar extension, without asserting it is the Beilinson–Flach family in all layers.

## The transverse map for the original reversed Selmer condition

Let $T=\mathbf Q_p(\psi_{225,\mathfrak p})$ over $K$ with the usual compatible marked embedding, and use the reversed conditions $0$ at $\mathfrak p$ and full at $\bar{\mathfrak p}$ as in the split-boundary comparison. Let $U_v$ be the Kummer extension of $\mathbf Q_p$ by $\mathbf Q_p(1)$ attached to $v$ over $K$. Tensoring by $T$ gives
$$
  0\longrightarrow T(1)\longrightarrow T\otimes U_v
                         \longrightarrow T\longrightarrow0.          \tag{3}
$$
Use the same two local conditions on all three terms. Outside a finite set containing $p$ and the bad primes take the usual unramified cochains. At the old primes the Tate module has nontrivial finite inertia character on its CM line (equivalently the primitive character has nontrivial inertia at each conductor prime), and $v$ is a unit. On rational cochains the unramified condition is compatible with (3): when inertia is trivial this follows from the unramified Kummer extension of a local unit away from $p$, and in the nontrivial-character case the corresponding invariant terms are all zero. Thus (3) gives the connecting homomorphism for the actual reversed Selmer complex
$$
 \partial_v:\ H^1_{0,\emptyset}(K,T)\longrightarrow
                     H^2_{0,\emptyset}(K,T(1)),\qquad y\mapsto v\cup y .
                                                                    \tag{4}
$$
A simultaneous sign change is possible under the opposite cup convention. By Poitou–Tate duality its target is dual to $H^1_{\emptyset,0}(K,T^{-1})$. For every finite place the image of this cup in unrestricted local $H^2(K_w,T(1))$ is zero. Local duality identifies its dual with $H^0(K_w,T^{-1})$, which is zero by the nontrivial CM character, including at the good primes by the absolute value of its Frobenius eigenvalue. At $\mathfrak p$ the character has nontrivial inertia, and at $\bar{\mathfrak p}$ its unramified eigenvalue has complex absolute value $\sqrt p$. The same statement holds at the old places by their inertia.

There is also a literal two-step Yoneda extension: compose (3) with the cyclotomic infinitesimal character, or equivalently use the class $\ell^+\cup v$ as a degree-two endomorphism with twist $T\to T(1)[2]$. It is locally nonzero as an **extension class** in $H^2(K,\operatorname{Hom}(T,T(1)))=H^2(K,\mathbf Q_p(1))$. Its map on the original degree-one reversed Selmer classes has target $H^3_{0,\emptyset}(K,T(1))=0$ by duality and $H^0(K,T^{-1})=0$. Thus the known nonzero cyclotomic invariant measures an obstruction on the prime unit itself. The one-step map (4) tests lifts of the original elliptic class through (3) and retains the indicated opposite Selmer group as its dual. The calculations give neither a nonzero value of (4) on the specialised generalised Kato class nor an upper bound on the dimension of the usual Selmer group of $E_{225}$.
