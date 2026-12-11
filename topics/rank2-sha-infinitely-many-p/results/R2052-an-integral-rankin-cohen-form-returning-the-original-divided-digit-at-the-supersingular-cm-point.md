# R2052 — An integral Rankin–Cohen form returning the original divided digit at the supersingular CM point

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-an-integral-rankin-cohen-form-returning-the-original-divided-digit-at-the-supersingular-cm-point.md)。以下保留全部证明正文。

# An integral Rankin–Cohen form returning the original divided digit at the supersingular CM point

Let $p>7$ be inert in $K=\mathbf Q(\sqrt{-3})$ and exclude finitely many fixed old denominators. Keep the true $C=a_{225}$, $d=90$, and the forms $\Psi_s$ of [the harmonic lift](../notes/2026-12-11-a-harmonic-lift-of-the-original-unary-to-one-weight-seven-cm-form-and-its-norm-twists.md). Write $F_s=\Psi_s/h(0)$ for their common normalization with algebraic Fourier coefficients. In particular $F_6$ is the fixed additive filter of the weight-seven CM form $\eta(\tau)^6\eta(3\tau)^6\vartheta_{A_2}(\tau)$. All moduli, characters, dilations and old normalizations in this $F_6$ are retained.

Use the Fourier variable $\tau$ of $F_s$ and the elliptic parameter $\sigma=3d\tau-1/2$. Set
$$
 A(\tau)=E_{p-1}(3d\tau-1/2),\qquad \theta=q\,d/dq,\qquad
 D_k f=A\,\theta f-\frac{k}{p-1}(\theta A)f.
$$
The form $A$ here is the Hasse lift on the $\sigma$-curve. Taking it on this curve ensures that at the specified CM point its value already vanishes in characteristic zero. For $f$ of weight $k$, $D_k f$ is the first Rankin–Cohen bracket divided by $p-1$ and has weight $k+p+1$. Write $D^{[6]}f$ for six applications with the weight updated each time. On a common fixed tame level define
$$
 \mathcal B_p=\frac{D^{[6]}F_{p-5}+
                   A^6 F_{p+7}-2A^6 D_7 F_6}{p}.                      \tag{1}
$$
This is an integral holomorphic modular form of weight $7p+2$. The quotient $\mathcal B_p/A^6$ is regular in the entire integral local ring completed at the original supersingular CM section. Its value there has valuation exactly $v_p(u_{p+1}(C))-1$. The reduction of $\mathcal B_p$ also has a nonzero value at some point of the same supersingular divisor for every indicated prime. The two statements refer to different evaluations: the first uses the sixth local coefficient at the specified mark, while the second concerns the global restriction of the numerator.

## Integrality and the entire Fourier expansion after division

All three terms have the indicated weight: $p-4+6(p+1)=7p+2$, and $A^6$ adds $6(p-1)$ to weight $p+8$. The old harmonic filter gives coefficientwise
$$
 F_{p+7}\equiv\theta F_6,\qquad
 \theta^6 F_{p-5}\equiv\theta F_6\pmod p,\qquad
 F_{p+7}+\theta^6 F_{p-5}
      \equiv(\theta+\theta^p)F_6\pmod{p^2}.                            \tag{2}
$$
The first follows from $a^{p+1}\equiv Na\bmod p$ in the old sum. The second and third use the complete pairing $a\leftrightarrow\bar a$ and the same $h$ in both slots, as in the full Fourier congruence there. Also $A\equiv1\bmod p$ in the Fourier expansion, so (2) makes the numerator of (1) divisible by $p$. These divisibilities hold on an integral tame model. One may take full level divisible by all the fixed levels and the denominators of the rational change of variable, and fix the geometric component by its Weil pairing. The integral Fourier expansion principle on this smooth geometrically connected component detects reduction to zero. Equivalently, if an integral section is zero as a power series at its cusp, its reduction vanishes on the entire component. Since $h/h(0)$ has only fixed coefficient denominators, all the inputs are integral there for the stated primes. For varying $s$ its additional coefficients $a^s$ are integral algebraic integers. The same principle applies to $D_k$ using its modular transformation law, since $p-1$ is a unit.

Here is an explicit expansion of the reduction of (1) using only the fixed $F=F_6$. Put $P=(A-1)/p$ in Fourier expansions and let
$$
 \mathcal L_p F=(\theta^p-\theta)F/p .
$$
For $i\ge1$ write $\theta^{-i}_{(p)}F$ for the series obtained by multiplying its coefficient of index $n$ by $n^{-i}\bmod p$ on $p\nmid n$, and setting all other coefficients to zero. Then
$$
\begin{split}
 \mathcal B_p\equiv\ &\mathcal L_pF-2P\theta F-8(\theta P)F
      -20(\theta^2P)\theta^{-1}_{(p)}F
      -50(\theta^3P)\theta^{-2}_{(p)}F\\
     &-48(\theta^4P)\theta^{-3}_{(p)}F
      -22(\theta^5P)\theta^{-4}_{(p)}F
       -4(\theta^6P)\theta^{-5}_{(p)}F \pmod p.                        \tag{3}
\end{split}
$$
The scalar logarithmic series $P$ is explicit. The ordinary Eisenstein Fourier expansion and $pB_{p-1}\equiv-1\bmod p$ give
$$
 P\equiv-2\sum_{n\ge1}\left(\sum_{k\mid n,\ p\nmid k} k^{-1}\right)
                                   (-q^{3d})^n\pmod p.                  \tag{4}
$$
Thus the $p$-unit part is imposed also when the Fourier index is itself divisible by $p$. The nonunit terms of $\mathcal L_p F$ use its displayed integral definition. In (3) the inverse powers act only on the specified $p$-unit indices.

For verification, first fix $s=6$, $k=p+2-s$ and put $G=F_{p+1-s}$. Modulo $p$, $G=\theta^{1-s}_{(p)}F_s$: at a unit norm $m$, $a^{p+1-s}\equiv m/a^s\equiv m^{1-s}\bar a^s$, and one exchanges the two conjugates under the old weight. At a norm divisible by $p$ one has $p\mid a$ and the terms on both sides vanish. The first correction to $D^{[s]}G$ beyond $\theta^sG$ is $p$ times
$$
 \sum_{j=0}^{s-1}\theta^{s-1-j}
   \left(P\theta^{j+1}G+(2-s+j)(\theta P)\theta^jG\right)\pmod p .
$$
For $i\ge1$ the coefficient of $(\theta^iP)\theta^{s-i}G$ in this sum is
$(1-i)\binom{s}{i+1}+(2-i)\binom{s}{i}$; the term with $i=0$ has coefficient $s$. This follows by summing the Leibniz binomials, using $l\binom l{i-1}=(i-1)\binom l{i-1}+i\binom li$. Expanding the other two $A^s$ factors gives the additional terms $-(s+2)P\theta F_s-2(s+1)(\theta P)F_s$, by the first congruence of (2). The initially undifferentiated pair contributes $\mathcal L_p F_s$ by the last congruence of (2). Substitution of $s=6$ gives precisely (3). This calculation takes place on Fourier expansions of a genuine already integral form of one weight.

## Normalization on the fixed curve and value at its CM section

Use $E_v:y^2=x_E^3+v x_E+1$, $\omega_v=dx_E/(2y)$ and its transported old structure from [the mixed numerator](../notes/2026-12-11-the-original-divided-inert-coefficient-in-a-mixed-weight-one-theta-series-with-a-fixed-algebraic-numerator.md). The characteristic-zero center on the $\sigma$-curve is $\omega=(-1+i\sqrt3)/2$ at $v=0$. The map taking this family with its old level to the modular curve is étale at the point outside fixed primes: the coefficient of its Kodaira–Spencer map is nonzero already on the ordinary tangent of the family at zero (in the de Rham matrix it is $1/6$). The rational affine change between $\tau$ and $\sigma$ is a fixed prime-to-$p$ isogeny correspondence, also étale on a fine common level. All evaluations below use the transported differential on the $\sigma$-family. Equivalently pull modular forms of $\tau$ back as functions of $(\sigma+1/2)/(3d)$ before evaluating on $\omega_v$; the derivative $\theta_\tau$ thereby contributes $3d$ times $\theta_\sigma$.

We record the weight dependence of this trivialization. For the two periods in the harmonic lift write $A_{\rm per}(x)$ for the normalized first solution, $K(v)$ for the other, $t=\alpha K/A_{\rm per}$, $I_1(v)$ for the actual first period and $\mathscr A$ for the area of the original hexagonal lattice. If $\phi_s(v)$ denotes the algebraic evaluation of the pullback of $F_s$ in this frame, then
$$
 f_s(v)=\frac{N_s(t)}{A_{\rm per}^{s+1}}
      =b_0\,a_0^s\phi_s(v),\qquad
 b_0=\frac{h(0)\omega_0}{2\pi i},\qquad
 a_0=-\frac{\omega_0^2}{2i\mathscr A}.
$$
Indeed the standard Tate differential is $2\pi i\,dz$ on the lattice with first period one, so $\phi_s=(2\pi i/I_1)^{s+1}F_s$. Now use (1) of the harmonic lift and $A_{\rm per}(1-ct)=I_1/\omega_0$. The scalar $a_0$ belongs to $K^\times$ by the hexagonal lattice. The nonzero constant $b_0$ is algebraic: for $s=0$, compare a nonzero initial coefficient of the algebraic $\phi_0$ with the series $N_0(t)/A_{\rm per}$, whose coefficients are algebraic and whose first nonzero term comes from $|u_6(C)|^2$. This leaves just a fixed set of exceptional primes. In particular the normalization remains a unit transfer when $s=p-5$ varies.

The chosen Hasse lift $A$ is zero at the CM section already over characteristic zero: weight $p-1\equiv4\bmod6$ is incompatible with its order-six automorphism on the level-one form $E_{p-1}$. It has a simple zero modulo $p$ by the reduced supersingular divisor of the Hasse invariant on a fine modular curve. Thus its coefficient $A_1$ at $v$ is a unit. All the $\phi_s$ in (1) vanish at $v=0$ to order at least six since $C(0)=0$ and the centered expansion has only multiples of six. For $\phi_{p-5}$ its precise sixth coefficient is
$$
              a_6=\frac{\alpha^6 u_6(C)\overline{u_{p+1}(C)}}
                                  {6!\,b_0 a_0^{p-5}}.                 \tag{5}
$$
The formula uses $t=\alpha v+O(v^4)$.

In a local differential frame the Rankin–Cohen bracket is
$$
        \ell(v)\left(A\,\frac{df}{dv}
                -\frac{k}{p-1}f\frac{dA}{dv}\right).
$$
The derivatives of the chosen frame cancel because the weights match. The factor $\ell(v)$ is the inverse Kodaira–Spencer factor for this chart, including the just specified $3d$; $\ell(0)$ is a unit. On the $v^6$ coefficient of any input beginning in degree six, this bracket acts by $\ell(0)A_1(6-k/(p-1))$. Both terms preceded by $A^6$ in (1) begin at order at least twelve in characteristic zero. This proves the exact value
$$
 \left.\frac{\mathcal B_p}{A^6}\right|_{v=0}
 =\ell(0)^6\prod_{j=0}^{5}
       \left(6-\frac{p-4+j(p+1)}{p-1}\right)\frac{a_6}{p}.            \tag{6}
$$
The product reduces to $2\cdot3\cdot4\cdot5\cdot6\cdot7\bmod p$. Equation (1) supplies integrality, and the exact characteristic-zero vanishing of all lower coefficients supplies divisibility by $v^6$ in the same integral completed local ring. Since $A/v$ is a unit in that ring the quotient in (6) is regular there. As $u_6(C)=35\cdot6!$, (5) and (6) give the claimed valuation. In particular an infinite usual primary group forces the value (6) to vanish modulo $p$, and any nonzero reduction suffices for usual finiteness.

## The numerator on the full supersingular divisor

On the same tame curve one has the following geometric restriction of forms:
$$
     \mathcal B_p|_{\rm SS}
         =120\,\bigl(\operatorname{KS}^{-1}dA\bigr)^6\,
                       F_{p-5}|_{\rm SS}\quad\text{in characteristic }p,  \tag{7}
$$
where the differential expression at a zero of $A$ is taken with the bracket normalization (in a local parameter it is $\ell A'$). Work after unramified base extension at a point of the supersingular divisor and lift its simple zero of $A$ by Hensel's lemma. At this root the two terms preceded by $A^6$ in (1) vanish exactly. Each bracket on a value multiplies by $-k(\ell A')/(p-1)$. Of the six weights $k_j=p-4+j(p+1)$ only $k_4=5p$ is divisible by $p$. After division by $p$, the remaining constant modulo $p$ is $5(-4)(-3)(-2)(-1)\cdot1=120$. This proves (7), independently of the original point's special vanishing.

The reduction of $F_{p-5}$ is nonzero: its Fourier coefficient at $M^2$, $M=180$, is exactly $6M^{p-5}$ by (5) of the harmonic lift. A nonzero holomorphic form of positive weight $p-4$ cannot vanish on the entire reduced supersingular divisor. Division by $A$ would give a holomorphic form of weight $-3$, since $A$ is a unit at every cusp and its zeros at the supersingular points are simple. The Hodge line has positive degree on the proper tame curve, excluding that form. The same applies on the fixed connected component using the Fourier coefficient just given. Consequently (7) is nonzero at some supersingular point. At the prescribed CM mark the arithmetic datum is instead the sixth-coefficient quotient (6). Formula (7) alone gives no nonvanishing of that specific value.
