# R2082 — The ordinary physical first derivative detects finiteness in both directions and its mixed point height fixes the scale

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-the-ordinary-physical-first-derivative-detects-finiteness-in-both-directions-and-its-mixed-point-height-fixes-the-scale.md)。以下保留全部证明正文。

# The ordinary physical first derivative detects finiteness in both directions and its mixed point height fixes the scale

Take $A=E_{225}, B=E_{2025}, C=E_{25}$ with $E_d:y^2=x^3+d$ and $K=\mathbf Q(\lambda)$, $\lambda=\sqrt{-3}$. Take any sufficiently large split study prime $p$, with the arithmetic ideal marking, the embedding at the opposite prime, and the coordinate $T=[1+p]-1$ of [the repeated ordinary shell](../notes/2026-12-11-the-repeated-prime-shell-at-its-own-study-prime-and-the-integral-ordinary-point-quotient.md). Let $\mathcal R=\mathcal O_K\otimes\mathbf Z_p$, retain both CM slots on points, and write $\iota$ for the chosen projection. Write $u_D$ for the rational $p$-adic unit root and $\delta\in\mu_3$ for the marked unramified character satisfying $u_A=\iota(\delta)u_C$, $u_B=\iota(\delta)u_A$. Set
$$
 E_D=(1-\iota(\delta)/u_D)(1-\iota(\bar\delta)/u_D),\qquad
 a=-27/64,\qquad L=p-1 .
$$
The two factors defining each $E_A,E_C$ are units by the nonanomaly of all three curves proved in the repeated-shell calculation. Its integral point system is $U=\Theta U'$, where $U$ arises from source $C$, $U'$ from source $A$, and both have target $B$. Let $\Lambda_p^*$ be the ordinary stabilized logarithmic shell reading. Let $A_p$ be the original logarithmic moment of the degree-$90$ section $s_{225}$, in [the ordinary measure comparison](../notes/2026-12-11-the-ordinary-brandt-measure-of-the-repeated-shell-and-the-physical-norm-logarithm-of-the-marked-weight-two-form.md).

Then, for each of these primes, the following are equivalent:
$$
 \#\Sha(A/\mathbf Q)[p^\infty]<\infty,\qquad
 \Theta_\iota'(0)\ne0,\qquad \Lambda_p^*\ne0,\qquad A_p\ne0 .        \tag{1}
$$
In particular the finite study-prime support question on the split primes is an exact question about the derivative of this one fixed section. On the strong old splitting ray it is also exactly the question about the marked norm derivative of the fixed weight-two form of the [CM differential comparison](../notes/2026-12-11-the-ordinary-tangent-as-the-norm-logarithm-of-one-fixed-weight-two-form-at-its-marked-cm-point.md).

## The two primitive Katz branches

Let $\mathcal K_D$ be the primitive Katz measure specialized to the central anticyclotomic line for the CM character $\psi_D$ in the type of $\iota$. As in [the ordinary Hamilton calculation, Sections 2–3](../notes/2026-12-09-the-ordinary-hamilton-logarithm-and-the-usual-primary-group-of-the-curve-with-coefficient-225.md), use arithmetic Frobenius on ideals, with evaluation at $\chi$ interpolating $L_K(\psi_D\chi,1)$. Indeed conjugating ideals takes $L_K((\psi_D\chi)^{-1},0)$ to this value, using $\psi_D\bar\psi_D=N$ and $\chi^c=\chi^{-1}$. Use the same local additive characters, tame marking and branch for both $D$. An inverse convention for $\Gamma$ replaces the argument of both Katz branches by its inverse.

Here and below a primitive character at level $k\ge2$ has order $p^{k-1}$ and conductor $p^k$ at both split places. In the convention of (9)–(11) of the repeated-shell calculation, the *unstabilized* scalar $\theta(\chi)$ has $\theta(\chi)/a_0$ real in the chosen complex embedding, with $a_0=2\lambda\bar\xi$. Its squared absolute value is $D_0L_K(\psi_A\chi,1)/L_K(\psi_C\chi,1)$. These are the point ratio and phase from [the full split system, (3)](../notes/2026-12-11-the-split-ring-class-system-of-companion-quotients-and-its-exact-central-value-ratio.md), with the repeated-prime local factor computed in the repeated-shell proof. At a primitive character the returning point has zero projection, so stabilization gives $\Theta_\iota(\chi)=\iota(\delta^k\theta(\chi))$, where the extension of the marked embedding is the same on the points, the algebraic $L$-values and the character roots. The exchanged $U'$ generates a free module in both CM slots, so its primitive projection is nonzero. Its Gross–Zagier identity gives nonzero $L_K(\psi_C\chi,1)$ there. The numerator point and numerator $L$-value can both be zero.

For clarity about the comparison of the two algebraic $L$-values, use [Burungale–Disegni, AIF 70, §2.4.3, (2.9)](https://www.numdam.org/item/10.5802/aif.3381.pdf). Both twists have the same infinity type $(1,0)$, so the period powers, archimedean factors and the index of units are fixed, independently of the varying finite character. If curve-dependent periods are used, their quotient gives a constant in the corresponding normalized calculation. The two Hecke characters differ by the fixed cubic character of $K(\sqrt[3]3)/K$. At the selected local prime above $p$ this character is unramified. In (2.9) the ramified local $L$-factors are one. Twisting a primitive local Gauss sum by an unramified cubic character multiplies the epsilon factor by a third root of unity: use the same uniformizer and additive character and factor out the value of the twist on the one valuation shell supporting the Gauss integral. The same conclusion holds for the reciprocal factor in (2.9). In particular its cube is unaffected, irrespective of which of the two conjugate uniformizer values occurs. The interpolation of the primitive complex value at other finite places is identical in its dependence on $\chi$. The only old bad primes are $2,3,5$; the primes above $2,5$ are rational principal and the square of the ramified prime above $3$ is rational principal. The unramified anticyclotomic character of odd $p$-power order is trivial at each of them. Any old removed Euler factors are fixed and nonzero there since the unramified CM roots, when present, have absolute value the square root of the norm. Use a primitive measure or restore these factors. There is no smoothing factor at a new vanishing character. The algebraicity of the period-scaled constant in the point ratio is included in the full split system after (3).

Consequently there is a nonzero constant $b_p$ in the marked coefficient completion such that
$$
     \Theta_\iota(T)^6\,\mathcal K_C(T)^3
                          =b_p\,\mathcal K_A(T)^3 .                    \tag{2}
$$
One may fix common period conventions on both branches as above; an independent fixed Artin translation inserts a group-like unit, and a common change of direction inverts both arguments simultaneously. To see (2), cross-multiply at primitive characters. The phase $a_0/\bar a_0$ in the square of the complex point scalar and the period constants are fixed. The cube removes the conductorial factors both from ordinary stabilization and from the local primitive epsilon ratio. The identity used at a zero is the cross-multiplied equality, with both numerators zero. As an alternative to transporting any unnormalized period, compare at one primitive character at which the numerator is nonzero to fix $b_p$. Such a character exists since $\mathcal K_A$ is a nonzero bounded measure by the positive-sign CM main conjecture; if all sufficiently deep primitive values vanished, boundedness and Fourier inversion would force it to be zero. Equality at all the primitive characters of sufficiently large conductor implies equality of the bounded measures. Indeed below any missing initial levels the mass of every finer coset would be its ancestor's mass divided by the number of fine cosets. This is incompatible with boundedness unless all those masses vanish. This proof does not use an accumulation point of the primitive roots in the open $p$-adic disk.

The reference augmentation $\mathcal K_C(0)$ is nonzero. Its ordinary Euler factors are nonzero and its actual complex central value is positive by the row $25$ in the [certified cubic table](../notes/2026-12-08-actions-certificate-for-the-fifty-four-fixed-cubic-twists.md). It follows that
$$
               2\,\operatorname{ord}_0\Theta_\iota
                         =\operatorname{ord}_0\mathcal K_A .            \tag{3}
$$
The usual-primary equivalence $\operatorname{ord}_0\mathcal K_A=2$ if and only if the group in (1) is finite was proved for this curve and all sufficiently large good split $p$ in [the ordinary mixed height calculation, (1), (2), (10)](../notes/2026-12-09-the-mixed-height-of-two-rational-points-and-the-ordinary-hamilton-derivative-of-the-coefficient-225-curve.md). Its inputs are [Agboola–Howard, Theorem 2.4.17(1)](https://web.math.ucsb.edu/~agboola/papers/bisi_aif_2006.pdf) for the actual positive-sign CM branch, and [Perrin-Riou, Mém. SMF 17, Chapter V, Theorems 8 and 17](https://www.numdam.org/issue/MSMF_1984_2_17__1_0.pdf) with the proven nondegeneracy of the mixed ordinary height on the two rational directions. This application retains the full base Tate–Shafarevich corank. The height on the plus and minus subspaces has zero diagonal blocks and a nonsingular alternating off-diagonal block on the original rational points and their $\lambda$-multiples. Thus the finite-primary case has exact order two and a positive primary corank forces a larger order. Using $\Theta(0)=0$, (3), and the exact scalar comparisons of the repeated ordinary shell (12) and ordinary measure comparison (1) proves (1).

## Exact first coefficient in the two ordinary CM slots

Write $Z=\lambda T/(2+T)$ in $\mathcal R[[T]]$. Use the inverse group action on coefficients, the cone differential $d(c,l,b)=(dc,dl,\mathrm{res}\,c-i(l)-db)$, and invariant of singular-first Weil cup products as in [the inert first-coefficient formula, Sections 2–3](../notes/2026-12-11-the-exact-wild-linear-term-of-the-companion-quotient-from-the-original-inert-rows.md). At the two places above $p$ now use the ordinary connected local condition at each place, including the switch of the connected CM idempotent between the two places. Let $h_Z^K$ denote the coefficient Bockstein and compact trace on $K$, with the Bockstein in the first argument. For rational points set $h_Z(P,Q)=h_Z^K(P,Q)/2$ and
$$
 H=h_Z(P_1,P_2),\qquad P_1=(-6,3),\quad P_2=(6,21).
$$
This normalization specifies a value, rather than a height up to an unspecified multiple. The marked height is alternating on rational arguments: the ordinary $T$-height is symmetric, multiplication by $\lambda$ has adjoint $-\lambda$, and passage from $T$ to $Z$ acts on its first coefficient by $2/\lambda$. Complex conjugation negates both $T$ to first order and $\lambda$, and consequently preserves the $Z$-height. The cross pairing of rational with anti-invariant arguments in this coordinate is zero. These properties also follow directly from alternating Weil duality and inversion of the coefficient variable as in the inert first-coefficient formula. The comparison (1) above uses the independently established ordinary regulator and is unaffected by choices of convention for its absolute sign.

In this normalization, with $c(p)\in\mathbf Z_p,\xi\in K^\times$ from [the signed adelic coefficient, (1), (3), (4)](../notes/2026-12-11-one-signed-adelic-coefficient-without-precision-loss-and-the-denominators-of-canonical-ring-class-points.md), the exact identity in $\mathcal R$ is
$$
              [Z]\Theta=2\lambda\bar\xi\,(E_C/E_A)c(p)\,H.            \tag{4}
$$
Here $[Z]$ takes a coefficient before projecting to either split factor. We give details of the two bottom Euler factors, local finite conditions and sign.

Fix $m=p^h$ and an inert $r\equiv-1\bmod120m$ at the prescribed place of the signed adelic coefficient. Put $L_i=L_{r,h}(P_i)$ and $R=L_1P_2-L_2P_1$ in Kummer classes modulo $m$. In the source $C$ system add the downward $r$-line to every $p$-path of the repeated shell, make its old sum divided by six and full $p$-tame sum, stabilize with the same **rational** $u_C^{-k}$ and return $-u_C^{-1}$, then take $D_r=\sum j\sigma_r^j$. At $k=h+1$ its Kummer class uniquely descends over the $p^h$ layer as in Section 5 of the repeated shell: $a_r(C)=0$, $(\sigma_r-1)D_r=r+1-N_r$ and the ring class tower has no $p$-torsion points. These facts hold independently of the value of $c(p)$; only the deduction that the augmentation is zero in that section assumed $c(p)=0\bmod m$. Use Shapiro and specialize the group variable at $Z^2=0$. This specialization is defined since $(1+T)^{p^h}=1$ modulo $(m,T^2)$. Denote the resulting lifted class by $X$.

At $p$ the two horizontal neighbors at the initial vertex act by the two inverse ideal transports times their old cubic multipliers. More explicitly (4) of [the split auxiliary calculation](../notes/2026-12-11-a-split-auxiliary-determinant-and-the-integral-quotient-in-one-free-companion-module.md) uses the Frobenius multiplier of $t_1:C\to A$ and its inverse on the $\mathfrak s,\bar{\mathfrak s}$ branches. At the auxiliary level $r$, writing the lower transports as $g,g^{-1}$, their coefficients therefore sum to $\delta g+\bar\delta g^{-1}$, with the possible simultaneous exchange of the two branch labels. Applying $D_r$ and passing to the lower old-summed point modulo $m$, both transports act trivially because $D_rW_{A,r}$ descends to $K$. Equivalently the transport in the residual $r$-group is a power of $\sigma_r$, and $(\sigma_r-1)D_rW_{A,r}=0\bmod m$. The sum of the two multipliers is exactly $\delta+\bar\delta$. The first return from level two has multiplicity $p-1$; the subsequent forward sum has one return. Applying the scalar stabilization gives the bottom factor
$$
 u_C^{-2}\big((a_p(C)-p/u_C)(a_p(C)-\delta-\bar\delta)-(p-1)\big)
     =E_C ,
$$
since $a_p(C)-p/u_C=u_C$. The exchanged source $A$ has the factor $E_A$ and initial point $Q=(-9,36)$ in $B$. We obtain
$$
               X(0)=E_C\,\xi c(p)R,\qquad U'(0)=E_A Q .               \tag{5}
$$

At $r$ the anticyclotomic tower splits completely. With $J=\tau_{\bar u^{-1}}\mathrm{Fr}_r:B[m]\to A[m]$ for $\bar u$ the reduction of $\sqrt[3]3$, apply the pointwise finite-singular comparison to all translates. At each translate the $r$-isogeny reduces to relative Frobenius, and the finite and singular multipliers are both $-[(r+1)/m]$. The group array under inverse-action Shapiro reads the $g^{-1}$-translate at $g$. Hence $J$ conjugates CM coefficients and keeps the group variable $T$ fixed. The stabilizers on the two original $C$-source arrays on opposite sides of $J$ are the same rational scalars. The conclusion is $\partial_r X=\overline\Theta^{\,T}J a_r(U')\bmod(m,Z^2)$ with $a_r$ arithmetic $r^2$-Frobenius and bar acting on coefficients. In particular, for $b=[Z]\Theta$,
$$
                   [Z]\partial_r X=-E_A\bar b\,J a_r(Q).              \tag{6}
$$
The minus sign uses $\bar Z^{\,T}=-Z$. Formula (6) follows from the same local comparison as (14) of the repeated shell before removing the first nilpotent; it does not use a division by $c(p)$.

Let $l_i=\log_A(P_i)$, with differential $dx/(2y)$, and $e=l_2P_1-l_1P_2$. The rational $p$-adic numbers $l_i$ are integral and nonzero: nonanomaly reduces to the formal group after a unit multiple, and the rational points are nontorsion. The formal logarithm is injective on the completed points. The restrictions of $e$ at **both** $K$-places over $p$ vanish, because the points, differential and $l_i$ are rational over the local $\mathbf Q_p$. Pair (5) with $[w]e$ for $w=1,\lambda$ in the bottom compact comparison, reducing integral coefficients modulo $m$. The local Greenberg conditions introduce no further term. Indeed the unramified étale quotient has no invariants modulo $p$, so there is no extended degree-zero local contribution, and local duality gives $H^2(K_v,V^+)=0$ for the connected $V^+$ modulo $m$. A bottom finite class therefore has a finite first-order lift at $v\mid p$. The difference between this and the restriction of the global lift pairs with the zero restriction of $[w]e$. The unramified conditions away from $p,r$ lift in unramified cohomology, and the fixed bad local groups vanish outside the original finite exclusions. At $r$ the bottom finite class admits an unramified lift, since the coefficient deformation is trivial there. Its difference from $X$ is precisely the singular contribution (6). With the specified cone differential the boundary $(0,0,b_{\rm loc})$ pairs by $+\operatorname{inv}(b_{\rm loc}\cup\operatorname{res}y)$.

On the one hand the height is, with $\mathrm{Re}(v)=(v+\bar v)/2$,
$$
   -2E_C c(p)\mathrm{Re}(\xi\bar w)H\,L_{r,h}(e).
$$
Indeed $h_Z(R,e)=-H L_{r,h}(e)$ by alternation, and the rational part of the CM scalar is the only contributing part. On the other hand (6), the adjoint of CM multiplication, the anti-isometry $J$ and the singular-first row of the signed adelic formula give
$$
    -E_A\operatorname{coeff}_\lambda(w b)\,L_{r,h}(e).
$$
These are the two evaluations of the same Bockstein. Their signs are the ones of (6)–(7) of the inert first-coefficient proof, since the group involution, finite evaluation, Weil pairing and order of the local arguments are the same over this $r$; its newly inserted $p$ factors are those in (5)–(6). The formula for $\operatorname{coeff}_\lambda$ in the basis $1,\lambda$ holds also for split $\mathcal R$ by the same trace and adjoint identities. The signed adelic row realization at level $h$ permits choosing $L_{r,h}$ on the two Mordell–Weil basis points so $v_p L_{r,h}(e)=\min_i v_p(l_i)$. This loss is finite and independent of $h$. Take $h$ arbitrarily large. Since $\operatorname{coeff}_\lambda(w\lambda\bar\xi)=\mathrm{Re}(\xi\bar w)$ for $w=1,\lambda$, and the two coordinate tests determine $b$, this proves (4).

Combining $[T]\Theta_\iota=\iota(\lambda)\iota([Z]\Theta)/2$ with (12) of the repeated-shell result and (1) of the ordinary measure comparison gives
$$
 \left(\frac{A_p}{p-1}\right)^2=
 \left(\frac{(1-u_C^{-1})\,\iota(\lambda)}{2 a k_0}
                    \frac{E_C}{E_A}\right)^2\,c(p)^2H^2 .             \tag{7}
$$
Here $k_0\in\mathbf Q^\times$ is the fixed signed scale of the repeated shell. This is an equality of squares owing to its point-to-theta comparison; (4) itself is oriented. In particular if the usual primary is finite, then $H\ne0$ by (1), (4), and
$$
 v_p(A_p)=\tfrac12\log_p|\Sha(A/\mathbf Q)[p^\infty]|+v_p(H).
$$
No lower bound across varying $p$ for the nonzero valuations or for the set of primes where the left-hand scalar survives is used. The pointwise comparison leaves the global infinitude question open.
