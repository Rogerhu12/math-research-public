# R1375 — 同一对角高中心值在全部普通分裂素数的通常 Selmer 下界

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-08-the-split-ordinary-selmer-bound-on-the-same-diagonal-central-values.md)。以下保留全部证明正文。

# Ordinary split primes and the same diagonal central values on the rank-two curve

Let $D=E_{-648}$, $R_0=E_{5625}$, where $E_d:y^2=x^3+d$, and put $K=\mathbf Q(\sqrt{-3})$. Use the Néron frame $dz=dx/(2y)$ away from the finitely many bad primes. For $C=D,R_0$ let $\phi=\phi_C$ denote its type $(1,0)$ CM Hecke character, $(f)$ its primitive conductor, $\Omega_C\mathcal O_K$ the period lattice, and $A_C=\sqrt3|\Omega_C|^2/(2\pi_{\mathbf R})$. For every multiple $m\ge0$ of 6 put
\[
 H_C(m)=6m!\,\frac{\overline{(\Omega_C/f)}^m}
 {A_C^m(\Omega_C/f)^{m+1}}L_K(\phi^{2m+1},m+1).
 \tag{1}
\]
These are the fixed algebraic numbers of the [supersingular two-slot calculation](../notes/2026-12-08-the-supersingular-two-slot-reduction-of-the-actual-high-central-hecke-values.md). In particular $H_C(m)/(m!)^2$ is the coefficient of $z^m w^m$ in the fixed Kronecker series with the original finite character and all primitive old marks. The equality follows from the theta expansion and the principal-ideal sum since $6\mid m$, as in that calculation. Both definitions use the same generator $f$ of the conductor. Different curves can have different $f$ and $\Omega_C$.

Let $p$ be a sufficiently large good rational prime splitting in $K$, $p=\mathfrak q\bar{\mathfrak q}$, and choose the embedding belonging to $\mathfrak q$. Write
\[
 s_p=\operatorname{corank}_{\mathbf Z_p}\operatorname{Sel}_{p^\infty}(D/\mathbf Q).
\]
There is a finite integer $h_p\ge s_p$ such that for every $k\ge1$
\[
 v_p H_D(k(p-1))\ \ge\ h_p(1+v_p k),\qquad
 v_p H_{R_0}(k(p-1))=0 .                                      \tag{2}
\]
Valuations have $v_p(p)=1$ and we allow $v_p(0)=+\infty$. For $k=p^j$, both quantities in (2) are finite for all large $j$ and
\[
 v_p H_D((p-1)p^j)=(j+1)h_p+b_p                              \tag{3}
\]
with an integer $b_p\ge0$ independent of $j$. Thus the slope in (3) is an upper bound for the corank of the entire usual Selmer group over $\mathbf Q$. At the first index $m=p-1$, infinite usual $\Sha(D/\mathbf Q)[p^\infty]$ forces $p^4\mid H_D(m)/(m!)^2$. The factorial is a unit at this one index. Equations (2) and (3) at higher indices are statements about (1) with the factorials retained.

## The integral character and the primitive ordinary parameter

The image of $\widehat\phi_{\mathfrak q}$ on the ordinary ray group is contained in $\mathbf Z_p^\times$. Its conjugate character in the same coefficient embedding is denoted $\widehat{\bar\phi}_{\mathfrak q}$. The hats are the characters continued from their values on ideals prime to $fp$. Let $\Gamma^-$ be the Galois group of the anticyclotomic $\mathbf Z_p$ extension of $K$. The character
\[
 a=(\widehat\phi_{\mathfrak q}/\widehat{\bar\phi}_{\mathfrak q})^{p-1}
\]
descends to $\Gamma^-$ and maps it onto $1+p\mathbf Z_p$. To see this, the old local finite factors have order dividing 6, and $p\equiv1\bmod6$. The residue-character parts of the two $p$-units are also killed by $p-1$. The character is inverted by conjugation. In the ray class sequence, after passing to the pro-$p$ part and omitting $p$ dividing the fixed old ray class number, the two groups of local principal units give $(1+p\mathbf Z_p)^2$. The class number of $K$ is one and its global units $\mu_6$ have no pro-$p$ component. On $(x,y)$ the type $(1,0)$ and its conjugate give the quotient $x/y$, or its inverse if the reciprocity convention is reversed. Its $(p-1)$-st power maps onto $1+p\mathbf Z_p$, kills the diagonal, and therefore factors through the indicated anticyclotomic quotient. Equivalently one may take $y=1$ to see surjectivity. Hence for any generator $\gamma$ of $\Gamma^-$,
\[
  u=a(\gamma),\qquad v_p(u-1)=1,\qquad v_p(u^k-1)=1+v_p k.   \tag{4}
\]
All these choices can be made separately for $D$ and $R_0$. On the pro-$p$ part the two characters $a$ agree since the curves are sextic twists and $6\mid p-1$.

Use the good integral CM model with lattice $\Gamma=\Omega(f)$, where $\Omega=\Omega_C/f$, in the two-variable construction of [Bannai and Kobayashi, §§3.1, 3.3, Definitions 3.8–3.9 and Theorem 3.11](https://arxiv.org/pdf/math/0610163). Write $W$ for the ring of integers in the completed maximal unramified extension of $\mathbf Q_p$. The compatible ordinary period $\Omega_p$ is a unit in $W$, as seen by the differential of the formal-group isomorphism with the multiplicative formal group. Representatives of the finite ray classes can be chosen prime to both primes above $p$. The corresponding theta measures are integral, restriction to the two unit groups preserves integrality, and the factors $N(f),N(\mathfrak a),\Omega_p$ in the definitions are units. Twisting this ordinary Katz measure by $\widehat\phi_{\mathfrak q}$ and projecting to $\Gamma^-$ therefore gives a bounded integral power series $A_{C,p}(T)\in W[[T]]$ with $T=\gamma-1$. This construction uses the $\mathfrak q$ Katz measure and the $\mathfrak q$ avatar of $\phi$ in the same coefficient embedding.

Set $m=k(p-1)$ and $\psi_m=\phi(\phi/\bar\phi)^m$. Evaluating the series at $u^k-1$ is the evaluation of the Katz measure at $\widehat\psi_{m,\mathfrak q}$. The latter is the ordinary avatar of an algebraic character of type $(m+1,-m)$, unramified at both primes over $p$ as a complex Hecke character. Its finite old conductor is still exactly $(f)$, since the added old character has order dividing six. The local Gauss factor in Theorem 3.11 is one. The sign is $(-1)^{2m}=1$. The imprimitive value at zero omits $\bar{\mathfrak q}$, and the other ordinary Euler factor is $1-\psi_m(\mathfrak q)/p$. The identity $\phi\bar\phi=N$ gives $\psi_m^{-1}=\bar\phi^{2m+1}N^{-(m+1)}$. Conjugating ideals identifies this primitive complex $L$-series with $L_K(\phi^{2m+1},m+1)$. Finally $A_C=\sqrt3|\Omega_C|^2/(2\pi_{\mathbf R})$ gives
\[
 H_C(m)=6m!(2\pi_{\mathbf R}/\sqrt3)^m
          \frac{\Omega^{-(2m+1)}}{N(f)^m}
               L_K(\phi^{2m+1},m+1).
\]
The interpolation formula in the indicated periods is thus
\[
 A_{C,p}(u^k-1)=\frac{\Omega_p^{2m+1}N(f)^m}{6}
     (1-\psi_m(\mathfrak q)/p)(1-\psi_m^{-1}(\bar{\mathfrak q}))H_C(m).
 \tag{5}
\]
The formula also holds at $k=m=0$. For $m>0$, $\phi(\mathfrak q)$ has valuation one and $\phi(\bar{\mathfrak q})$ valuation zero at the chosen embedding. Thus each of the two quantities subtracted from 1 in (5) has valuation $m$, and all factors multiplying $H_C(m)$ in (5) are units. This calculation includes the original old conductor and is independent of the size of $m!$.

## The Selmer rank over the rational base

Let $K_\infty^-/K$ be the above extension. The sign of $D$ is $+1$. In [Agboola and Howard, Theorem 2.1.1, Remarks 2.1.2–3, (2.4), Corollary 2.1.5 and Theorem 2.4.17(1)](https://web.math.ucsb.edu/~agboola/papers/bisi_aif_2006.pdf), label our chosen $\mathfrak q$ by their $\mathfrak p^*$. The torsion module $X^*(K_\infty^-)$ is the dual of the usual $\mathfrak q$-primary Selmer group. Its characteristic ideal has generator their $\mu_{\mathfrak p^*}(K_\infty^-;\psi_{\mathfrak p^*})$ after scalar extension. This is the same twist and pushforward of the $\mathfrak q$ Katz measure as above: their (2.4), second line, evaluates the primitive measure on the $\mathfrak p^*$ avatar of the original Hecke character, with an optional auxiliary smoothing explicitly separated. Their Remark 2.1.2 identifies the untwisted primitive measure with de Shalit's measure. In (5) we use the primitive, unsmoothed measure. One may choose matching ordinary periods and additive characters in the two constructions. At finite-order anticyclotomic characters with fixed type $(1,0)$ a rescaling of the complex and $p$-adic periods is one common nonzero factor; changing a generator of the additive character multiplies its Gauss sums by the character of a fixed unit. These changes multiply the series by a nonzero scalar and a group-like unit, without changing its order at $T=0$. Nontrivial finite-order evaluations in the bounded Iwasawa algebra determine that order and the series up to these stated normalizations: if a bounded difference vanishes there, its numerator after clearing a scalar is integral and Weierstrass preparation precludes infinitely many distinct zeros unless it vanishes. Alternatively both constructions calculate the Katz measure in the same period/frame. The conjugate branch with the opposite avatar has a different sign rule and is not used here. Write $h_p$ for the order at $T=0$ of $A_{D,p}$. It is finite by the torsion main conjecture above (also by (5) and eventual complex nonvanishing in [the fixed auxiliary-prime argument](../notes/2026-12-08-simultaneous-eventual-nonvanishing-of-the-two-moving-central-hecke-values-at-one-auxiliary-prime.md)).

To compare with the entire rational group, restriction to $K$ identifies the rational usual $p$-primary Selmer group with the conjugation invariants over $K$. Indeed the extension has degree two, so restriction and corestriction give the identification in global cohomology and in the local Kummer quotients, since 2 is invertible. The two CM idempotents split the Selmer group over $K$ into its $\mathfrak q$ and $\bar{\mathfrak q}$ parts, exchanged by that involution. Projection from the fixed subgroup onto either part is an isomorphism, with inverse $x\mapsto x+c(x)$. Thus the corank of the base $\mathfrak q$-Selmer group is exactly $s_p$.

Restriction from $K$ to $K_\infty^-$ on this component is injective. At its ordinary connected prime, $D[\mathfrak q]$ has nontrivial tame inertia character of order $p-1$; this character remains nontrivial over the pro-$p$ extension. Hence $D[\mathfrak q^\infty](../notes/K_\infty^-)=0$. Inflation–restriction gives the global injection, and restriction of Kummer classes preserves the usual local conditions. Dually, the augmentation quotient of $X^*(K_\infty^-)$ surjects onto the dual of the base $\mathfrak q$-Selmer group. After tensoring with $\mathbf Q_p$ the dimension of this quotient is at least $s_p$. Localizing at the augmentation prime gives a torsion module over a DVR: each nonzero elementary divisor contributes one to the dimension of the augmentation quotient and at least one to the characteristic order. The main conjecture now yields $h_p\ge s_p$. Only this augmentation-order consequence is needed. Integrality of the actual series used in (5) was obtained before applying the main conjecture.

Consequently $A_{D,p}(T)=T^{h_p}(B_p+T C_p(T))$ with $B_p\in W$ nonzero, $b_p=v_p(B_p)\ge0$, and $C_p(T)\in W[[T]]$. Equations (4) and (5) prove (2) for $D$. At $k=p^j$ with $j+1>b_p$, the term $T C_p(T)$ has strictly larger valuation than $B_p$, giving the exact assertion (3).

## The rank-zero reference and the whole-primary threshold

For $R_0$ the number $H_{R_0}(0)$ is fixed, algebraic and nonzero by the [rank-zero calculation at conductor 24300](../notes/2026-12-08-one-generalized-weight-one-factor-in-the-usual-selmer-test-for-e-minus648.md). It is a unit away from finitely many primes. At $m=0$ the two Euler factors in (5) both equal $1-\phi(\bar{\mathfrak q})^{-1}$. The ordinary unit $\phi(\bar{\mathfrak q})$ is congruent to $a_p(R_0)$ modulo $\mathfrak q$. The point $(0,75)$ is a rational point of order 3: its horizontal tangent meets the cubic triply there. It reduces to a point of order 3 at every good $p>3$. If $a_p(R_0)\equiv1\bmod p$, then the Hasse bound gives $a_p(R_0)=1$ for large $p$, so $\#R_0(\mathbf F_p)=p$, contradicting the 3-torsion. This proves that the constant coefficient $A_{R_0,p}(0)$ is a unit for all sufficiently large split $p$. Its values at $u^k-1\in p W$ are units, proving the second assertion of (2). In particular the valuation of the ratio of the two original high values equals the absolute valuation for $D$ throughout this ordinary tower.

The rational rank of $D$ is two by the known three-isogeny and the exact rank computation for $E_{24}$. With root number $+1$ the usual $p^\infty$-Selmer parity theorem gives even $s_p$. Infinite usual $p$-primary Sha has positive corank, since this primary group is cofinitely generated. Hence $s_p\ge4$ in that case; for $m=p-1$ the stated bound on the fixed diagonal follows. An eventual slope at most three likewise gives finiteness at that prime. For large $j$ formula (3) concerns $H_D((p-1)p^j)$ itself and dividing by the two factorials would change its slope calculation. At inert primes the [complete toric quotient](../notes/2026-12-08-the-exact-valuation-of-one-rank-two-central-value-in-the-original-first-toric-moment.md) supplies a distinct comparison for the same fixed numbers, including the threshold at $p+1$. Neither formula bounds the frequency of the needed smaller valuation.
