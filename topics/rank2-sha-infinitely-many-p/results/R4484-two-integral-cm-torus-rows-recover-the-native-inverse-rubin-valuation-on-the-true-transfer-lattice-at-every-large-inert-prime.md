# R4484 — Two integral CM torus rows recover the native inverse Rubin valuation on the true transfer lattice at every large inert prime

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-two-integral-cm-torus-rows-recover-the-native-inverse-rubin-valuation-on-the-true-transfer-lattice-at-every-large-inert-prime.md)。以下保留全部证明正文。

# Two integral CM torus rows recover the native inverse Rubin valuation on the true transfer lattice at every large inert prime

Fix $q=19$ or $37$, with the original rank-two cubic label $\nu$, and let $p$ be any sufficiently large inert prime of $K=\mathbf Q(\sqrt{-3})$. Keep the two genuine primitive CM transfer vectors $v_1,v_2$ at minimal old conductor and positive Lie type, and let $\Lambda$ be the saturation of their span in their actual lattice of quaternionic functions. Work over the unramified coefficient DVR $O$, with $v_p(p)=1$. Set
$$
 \delta=\operatorname{length}_O\bigl(\Lambda/(Ov_1+Ov_2)\bigr)\in\{0,1\},
 \qquad t=\tfrac12 v_p\bigl(\mathcal R_{q,p}(\rho^{-1})\bigr).
$$
The bound on $\delta$, with both primitive vectors reducing to the fixed Artin section $w=\theta(\nu)$ up to units when $\delta=1$, is the [two-transfer lattice theorem](../notes/2026-12-14-the-fixed-cuspidal-weight-one-artin-vector-lies-in-the-reductions-of-the-two-actual-cm-transfers-with-a-nonzero-ordinary-quotient.md). In both cases $w$ belongs to the span of their actual reductions. No assumption on the size of the ordinary Hecke algebra is needed.

There are three marked toric functionals $P_-,P_0,P_+$ on this same $\Lambda$. The first is the negative cubic color used for the crystalline Gram source. The second uses the unique torus-invariant line at the actual midpoint of the level-$q^2$ segment and has no cubic weight there. The last is the positive cubic comparison. Put $\mathcal E=(P_-,P_0):\Lambda\to O^2$, and let $c(\mathcal E)$ be the valuation of the ideal of *all* its integral entries (infinite for the zero map). Then
$$
                     t=c(\mathcal E)+\delta.                            \tag{1}
$$
In particular $c(\mathcal E)=1-\delta$ proves finiteness of the whole usual $\Sha(F_q/\mathbf Q)[p^\infty]$. Infinite usual primary implies $\mathcal E(\Lambda)\subseteq p^{\,2-\delta}O^2$. For finite $t$ the individual Smith exponents of the genuine two-row map are
$$
 \begin{cases}
 (t-1,t),&\delta=1,\\
 (t,t+s),&\delta=0,
 \end{cases}
 \qquad
 s=\max_{c=1,2}v_p(P_+(v_c)).
                                                                         \tag{2}
$$
In the first case both positive-color values are units. In the second at least one is a unit; the other is kept in (2). In particular (1) extends the [discriminant-$p$ Gram coordinate comparison](../notes/2026-12-14-the-first-coordinate-of-the-crystalline-fermat-gram-vector-detects-the-inverse-rubin-value-by-a-divided-cm-period.md) to the primes where a four-dimensional clean Steinberg block need not be available, by evaluating the actual two-transfer lattice itself.

### The neutral test and the common positive row

Write $d=D/\sqrt N$ for the unitary conductor-$27$ character, $\tau=[D\bmod p]$, $u=\tau/\bar\tau$, $L_i=L_K(1/2,d\nu^i)$ and $M_i=L_K(1/2,du^{-1}\nu^i)$, with subscripts modulo three. Thus $L_1=0$, $L_0L_2\ne0$. The input $v_c$ is in the definite transfer of ${\rm AI}_K(d\tau^{-1}\nu^c)$ on the algebra ramified at $p,\infty$. For $h=-1,0,+1$ take the character $\tau\nu^h$. At 3 all three use the same unit-orbit vector on $\mathcal O_{K_3}$ from the actual two-lattice trace. At $p$ they use the same positive Lie line. At $q$ the negative and positive test lines are the open-orbit character lines of the compact principal type described in the Gram coordinate comparison. For $h=0$, restriction of this finite principal representation to the diagonal has trivial character only on the open orbit: its two closed flags carry the two distinct nontrivial cubic characters. Thus the projector averaging the diagonal over its units alone has rank one in the type. The level-$q^2$ new line at the segment midpoint is exactly this diagonal-invariant line, since conjugating the level subgroup to the midpoint gives the diagonal subgroup modulo $q$ and the central character is trivial on rational $q$-units.

For each row one moves the minimal vector by the same fixed group-algebra map on both columns at $3,q$. On the neutral row this can be the identity on the midpoint line at $q$. The maps for the other lines are fixed matrix units over $K$, integral isomorphisms of the indicated compact lines outside fixed primes. They make linear functionals on $\Lambda$. Concretely the class-number-one toric integral reads the value on the fixed marked $E_0$ after the finite unit average with the reciprocal of the old marking $D((a))\nu^h((a))/a$. Haar masses and the chosen geometric trivialization are units at sufficiently large $p$. If a compact model other than the minimal one is used initially, make the same midpoint identification for all three rows before this computation.

After restriction of the inducing character to $K$, the pairs of central factors in the two actual transfer spaces are
$$
\begin{array}{c|cc}
  &G_1&G_2\\ \hline
 P_-&L_0 M_2 & L_1 M_0\\
 P_0&L_1 M_1 & L_2 M_2\\
 P_+&L_2 M_0 & L_0 M_1 .
\end{array}                                                            \tag{3}
$$
Each entry records the factors of the squared period before inserting its norm, adjoint and local test factors. In particular $P_-(v_2)=P_0(v_1)=0$ in characteristic zero. For all three rows the local toric matrix coefficient at $q$ of the normalized open-orbit vector is supported on the projective compact units. Indeed the flag coordinate of its support is $\mathbf Z_q^\times$; a nonzero difference of the two torus valuations translates it to a disjoint annulus. On units its phase cancels the integrating character. This applies also to the new neutral line with trivial phase. Thus all three raw integrals at $q$ equal the same unit-orbit volume. The norms of the fixed compact vectors on the same column have fixed nonzero algebraic ratios. These facts and the [toric period identity of Cai–Shu–Tian, §2, (2-1)](https://msp.org/ant/2014/8-10/ant-v8-n10-p05-p.pdf) give, column by column,
$$
 \begin{aligned}
 2v_p(P_-(v_1))-2v_p(P_+(v_1))&=v_p(\mathcal R_{q,p}(\rho^{-1})),\\
 2v_p(P_0(v_2))-2v_p(P_+(v_2))&=v_p(\mathcal R_{q,p}(\rho^{-1})).
 \end{aligned}                                                         \tag{4}
$$
Here are the denominator details without assuming a primitive reduction in either column separately. In the second line the central quotient after deleting $q$ is $L_2^{(q)}M_2^{(q)}/(L_0^{(q)}M_1^{(q)})$, and in the first it is $L_0^{(q)}M_2^{(q)}/(L_2^{(q)}M_0^{(q)})$. In both, the fixed low ratio is an algebraic unit outside finitely many $p$; both moving passive old sections have leading first-orbit valuation $1/(p+1)$. Hence $M_1^{(q)}/M_0^{(q)}$ is a unit and both $M_0,M_1$ are nonzero, by the [marked first-orbit calculation](../notes/2026-12-14-the-inverse-weight-of-the-true-rubin-measure-at-the-first-cm-isogeny-orbit-is-nonzero-for-density-one-inert-primes.md). The remaining old deletions have unit ratios as checked in (4) of the Gram coordinate comparison. At $3,p$ the tests are unchanged down each column. This proves in particular that *both* positive periods are nonzero even before their valuations are known.

For the two factors in a Hermitian square, on $K(\mu_{p^2-1})$ the exponent $-p$ fixes $K$, carries either input $G_c$ to its determinant twist by the cyclotomic Teichmüller character, and carries every one of the three toric characters to its inverse determinant twist on $K$. In either same-column ratio the twists cancel, including in the neutral numerator. Compact field-of-definition and norms are as in (5) of the Gram coordinate comparison; midpoint determinants only change a root of unity. Since this coefficient automorphism is complex conjugation followed by the local Frobenius, both factors in the squared ratio have the same valuation at the marked place. None of these ratio calculations uses cleanness. This proves (4), including when $M_2=0$.

The positive row on the fixed $w$ has unit reduction outside finitely many primes. Its old toric character on the classical weight-one section is $d\nu$; the two low primitive central factors are $L_2,L_0$, and all local tests on the actual chosen vectors are nonzero by the preceding unit-orbit calculation at $3,q$, the spherical tests elsewhere, and the compatible holomorphic weight at infinity. Evaluation with the fixed algebraic CM differential gives a fixed nonzero algebraic number. Since $w|_Y$ is in the span of $\bar v_1,\bar v_2$ even in the semisimple case, their two positive periods cannot both reduce to zero. If the two reductions are dependent they are both nonzero multiples of $w|_Y$, so both positive periods are units. In particular $t$ is integral when finite.

### Integral image

Write $A_1=P_-(v_1)$, $A_2=P_0(v_2)$, $s_i=v_p(P_+(v_i))$. Equations (3), (4) give $\mathcal E(v_1)=(A_1,0)$, $\mathcal E(v_2)=(0,A_2)$, $v_p(A_i)=t+s_i$, with $\min(s_1,s_2)=0$. For $\delta=0$ the two primitive vectors are a basis; this immediately gives (1)–(2). For $\delta=1$ choose a unit $c$ so that $v_2,(v_1-cv_2)/p$ are an integral basis. Now $s_1=s_2=0$, and the columns of the integral image are
$$
             (0,A_2)^t,\qquad (A_1/p,-cA_2/p)^t .
$$
The entry ideal has valuation $t-1$ and the determinant valuation $2t-1$ for finite $t$. If $t=\infty$, (3)–(4) give the zero linear map already in characteristic zero. This completes the image calculation. Finally the original rank and the even-order Rubin criterion force $t\ge1$ and force $t\ge2$ in the infinite usual-primary case, as in the proof of (1) in the Gram coordinate comparison. The argument gives no cross-prime bound on the entry ideal in (1).
