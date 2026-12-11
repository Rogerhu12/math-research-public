# R2040 — The split point derivative and the elliptic theta logarithm in the fixed Mordell–Weil pairing

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-the-split-point-derivative-and-the-elliptic-theta-logarithm-in-the-fixed-mordell-weil-pairing.md)。以下保留全部证明正文。

# The split point derivative and the elliptic theta logarithm in the fixed Mordell–Weil pairing

Let $A,B,C$ be the curves of coefficients $225,2025,25$, respectively, over $K=\mathbf Q(\lambda)$, $\lambda=\sqrt{-3}$, and let $\mathcal O=\mathcal O_K$. Use $P_1=(-6,3),P_2=(6,21)$ on $A$, $Q=(-9,36)$ on $B$, and all normalizations of [the adelic coefficient](../notes/2026-12-11-one-signed-adelic-coefficient-without-precision-loss-and-the-denominators-of-canonical-ring-class-points.md) and [the split theta logarithm](../notes/2026-12-11-a-single-split-ray-logarithm-with-its-exact-sign-at-every-auxiliary-depth.md). Take any sufficiently large prime $p$, any $m=p^h$, $h\ge1$, and a good split rational prime $s$ prime to $30p$, with a chosen $\mathfrak s\mid s$. The hypotheses for the point formula are just
$$
                  m\mid s-1,\qquad p\nmid\#A(\mathbf F_s).       \tag{1}
$$
Use the full local ring class generator $\sigma$ at $s$ and its compatible images. Thus $\ell_s$ is the logarithm in this generator of the local Artin image from $\mathfrak s$, taking uniformizers to arithmetic Frobenius in unramified extensions. Use the same logarithm on the residual torus in the [everywhere integral marked pairing](../notes/2026-12-11-the-everywhere-integral-marked-one-motive-that-reads-the-original-tame-pairing-and-its-whole-flat-selmer-group.md), and put
$$
 H_s=H_{{\rm int},s}(P_2,\lambda P_1)\quad\bmod m,\qquad
 \alpha=\psi_A(\mathfrak s),\qquad
 \delta=\omega({\rm Fr}_{\mathfrak s}),\qquad M=a_s(C)-\delta-\bar\delta .
$$
Here $H_s$ is the actual finite-field index of the fixed, everywhere compact Poincaré lift. In the original admissible range $2H_s=j_s$ modulo $p$ for the same index. We use the index at the full depth $h$. The cubic value $\delta=1$ is permitted.

We prove
$$
     \boxed{\displaystyle
                D_s W_{B,s}=2M\bar\xi\,c(p)\,H_s\,Q\bmod m .}     \tag{2}
$$
The original $B$-point is the one with source $C$, and the point calculation includes the actual old division by six. There is no anomaly restriction for $B,C$ in (2). If in addition $p\nmid\#B(\mathbf F_s)\#C(\mathbf F_s)$, then
$$
       \boxed{\displaystyle
        \sum_{x\in\mathbf F_s^\times}\ell_s(x) f_A(x)
                    =-\frac{\alpha-1}{\lambda k}\,c(p)H_s
                                                   \pmod m .}      \tag{3}
$$
The $f_A$ are the rigidified split ray values of $-27s_{225}(2z)/64$ on $E_1[\mathfrak s]$ in the split theta logarithm. The constant $k$ has the fixed sign of [the common orientation](../notes/2026-12-11-one-orientation-for-all-inert-primes-by-interpolating-in-two-different-wild-towers.md). There is no additional condition on the image of $\mathfrak s$ in a fixed auxiliary tower. In particular at nonanomalous $s$ for all three curves the multiplier of $c(p)H_s$ in (3) is a unit at each coefficient place.

## 1. A Poincaré lifting obstruction

We first record the elementary simultaneous lift that will compare the two sides of (2). Use $\mathsf R=\mathbf Z/m$, $V=A[m]$, and $\ell:G_K\to\mathsf R$ given by the $s$-extension and $\sigma$. This character is unramified off $s$, anticyclotomic, and has local unit reading $\ell_s$ at $\mathfrak s$. For an $\mathsf R$-representation $D$ put
$$
   D_\varepsilon=D\otimes_{\mathsf R}\mathsf R[\varepsilon]/(\varepsilon^2),
   \qquad g(d\otimes a)=gd\otimes(1-\varepsilon\ell(g))a .
$$

Use the line with its two axis rigidifications
$$
 \mathcal P={\rm add}^*\mathcal L\otimes{\rm pr}_1^*\mathcal L^{-1}
    \otimes{\rm pr}_2^*\mathcal L^{-1}\otimes0^*\mathcal L,\qquad
                     \mathcal L=\mathcal O_A([O]).
$$
For $Y\in A(K)$ let $G_Y$ be the multiplicative extension of $A$ by the nonzero vectors of $\mathcal P(-,Y)$. This agrees with the cited integral pairing: in the marked Picard description the line of the first argument is $\mathcal O_A(-\sum x_iP_i^{\rm mark})$ with Abel coordinate $u(x)=-\sum x_iP_i^{\rm mark}$. Taking the tensor product of its nonzero fiber vectors with exponents $y_i$ has extension class of Abel coordinate $\sum y_iP_i^{\rm mark}=-u(y)$, the class of $\mathcal P(-,u(y))$. The sign uses vectors in the lines. In particular the lift in that source extends this same pairing to the rational span. Write $\widetilde P_Y$ for the everywhere compact lift of $P$ in $G_Y(K)$ with fixed denominators allowed. Existence and uniqueness in the rationalized group follow by removing the torus valuation at each finite place using principality and then using finiteness of $\mathcal O^\times$. In what follows we need only integral combinations of finitely many $P,Y$, so all fixed denominators are units at $p$.

Put $W=G_Y[m]$, an extension of $V$ by $\mu_m$. On $V$ we use the Weil pairing in the orientation
$$
        e_m(x,y)=\exp\big(m(\bar x y-x\bar y)/H_A\big),
              \qquad H_A={\rm area}(\Lambda_A)/\pi_{\mathbf R},
$$
on complex lifts in the period lattice notation. For clarity the boundary $H^1(K_v,V)\to H^2(K_v,\mu_m)$ of $W$ is
$$
                    z\longmapsto- e_m(z\cup \kappa(Y)) .          \tag{4}
$$
Here and below a cup paired by $e_m$ takes values in the additive notation for $\mu_m$. To verify (4) choose $mY'=Y$. The splitting at $x\in V$ is the vector obtained from the trivial fiber at $(mx,Y')$ by biextension transport to $(x,mY')$. It is additive in $x$ and is killed by $m$. Changing $Y'$ by $y\in V$ multiplies this vector by $e_m(x,y)$. Indeed the period multiplier for $\mathcal P$ on shifting the first variable by $a$ is $\exp(\bar aY'/H_A)$ in the reduced frame. The vector has coordinate $\exp(\overline{mx}Y'/H_A)$; comparison after the period shift $my$ in the second variable gives the asserted ratio. This computation of the two algebraic trivializations applies to the Galois action. Thus the differential of the split lift at $g,h$ is $e_m(gz(h),\kappa(Y)(g))$. Alternation and graded commutativity give (4).

Suppose $X\in H^1(K,V_\varepsilon)$ specializes to the Kummer class of $P$. Use the short exact sequence
$$
 0\longrightarrow\mu_m\xrightarrow{\ \varepsilon\ }W_\varepsilon
                 \longrightarrow V_\varepsilon\times_V W
                 \longrightarrow0 .                             \tag{5}
$$
The pair $X,\kappa(\widetilde P_Y)$ has a unique class in $H^1$ of the fiber product, by the exact sequence with quotient $V$ and $H^0(K,V)=0$. Its boundary in (5) is global. Write ${\rm inv}_v$ in $\mathsf R$, multiplying the usual $m$-torsion invariant by $m$.

* At a place $v$ split completely in the $s$-extension write $X=X_0+\varepsilon X_1$. The extension (5) is the ordinary boundary for $X_1$, so its invariant is $-{\rm inv}_v e_m(X_1\cup\kappa(Y))$. Local uniqueness of the fiber product class here follows from the split lift of $H^0(V)$ into $H^0(V_\varepsilon)$.
* At either prime of $s$, $H^0(K_v,V)=H^1(K_v,V)=0$ by (1), Weil duality and the local Euler characteristic. Thus $H^1(K_v,V_\varepsilon)=0$ too. The local class comes from $\kappa(t_v)$ in the torus, where $t_v$ is the local torus coordinate of $\widetilde P_Y$ modulo $m$. It is a unit class. Indeed in $G_Y(K_v)/m$ one can multiply the compact lift by $\#A(\mathbf F_s)$, take reduction to the torus and invert the multiplier as in the integral pairing. Equivalently subtract an $m$-multiple lifting the unique local division of $P$, choosing the lift compact. The formal kernels are uniquely $m$-divisible. The boundary is now $-\ell\cup\kappa(t_v)$, by the definition of the twist on $(\mu_m)_\varepsilon$. Its invariant is $-\ell({\rm rec}_v(t_v))$ in arithmetic local reciprocity, the cup in character-first order. In particular for an unramified character and a uniformizer the positive cup invariant reads the character on arithmetic Frobenius.
* At a place of good reduction away from $s$, when $X$ is finite flat over the valuation ring, the boundary is zero. Indeed (5) extends as an exact sequence of flat sheaves, by the abelian scheme, the integral extension by $\mathbf G_m$ and the unramified twist. The compact lift has a flat Kummer class. Their specializations in $H^1(V)$ agree over the valuation ring, as finite flat torsors trivial at the generic point have an integral section by properness. The fiber product class is then flat: lift the pair there first, and any difference on the generic fiber comes from $H^0(V)$, whose elements also extend. The boundary belongs to $H^2_{\rm fl}(\mathcal O_v,\mu_m)=0$ by the Kummer sequence and the zero Picard and Brauer groups of this local ring. This includes the places over $p$.
* At the fixed bad places the local cohomology of $V$ in degrees zero and one vanishes for sufficiently large $p$. The compact subgroup of each of the finitely many $G_Y(K_v)$ is a finite extension of a pro-residue-characteristic group, so its Kummer class vanishes as well after fixed exclusions. The complex places give zero.

## 2. The mixed class realizing the boundary

Take $r\equiv-1\bmod120m$ inert as in the adelic coefficient. Use the same $D_r$, place, finite coordinate $a_r$ at arithmetic $r^2$-Frobenius, singular coordinate $\partial_r$ at the selected lift of $\sigma_r$, and
$$
  b_r=a_r(Q),\qquad J=\tau_{\bar u^{-1}}{\rm Fr}_r:B[m]\to A[m],
       \qquad L_i=L_{r,h}(P_i),\qquad R=L_1P_2-L_2P_1 .
$$
Here $\bar u$ is the reduction of $\sqrt[3]3$ in $\mathbf F_r$. The transport $J$ is anti-CM and reverses the Weil form. The prime over $r$ splits completely in $L_s/K$, the full ring class $p$-subextension at $s$, since $(r)$ is generated by a rational integer.

First $D_s W_{B,s}$ descends modulo $m$ to $u_s Q$ with $u_s\in\mathcal O/m$. This part of Section 4 of the adelic coefficient needs no Frobenius condition. Indeed $N_sW_{B,s}=0$ after completion, as the initial point is torsion. The singular value at $s$ is minus $[(s-1)/m]$ times the reduced point before applying $D_s$. The étale quotient on reduction identifies the latter with a cubic multiple of inverse Frobenius of the initial point, so the singular value is zero. The usual conditions elsewhere, absence of ring class $p$-torsion, and the base Selmer calculation for $B$ give the assertion, even at anomalous $B$.

Use the original mixed $A$-point at $rs$ and sum the prime-to-$p$ part of the split factor, keeping the normalized old trace. Apply $D_r$. The resulting Kummer class modulo $m$ descends over $L_s$: the full $r$-norm is zero by $a_r(C)=0$, the remaining kernel is killed by the old and prime-to-$p$ sums, and there is no ring class $p$-torsion. Apply Shapiro using the inverse group action on coefficients, then project by $\sigma\mapsto1+\varepsilon$, which is allowed since $m\mid |G_s|$. This gives $X\in H^1(K,V_\varepsilon)$ with
$$
                      X_0=\kappa(M\xi c(p)R),\qquad
                    \partial_r X_1=-\bar u_s J b_r .             \tag{6}
$$
For the first assertion take the $s$-norm. Its two horizontal terms act by $\bar\delta{\rm Fr}_{\mathfrak s}$ and $\delta{\rm Fr}_{\mathfrak s}^{-1}$ on the lower $D_r$-point, which is invariant modulo $m$. For the second use the actual singular comparison of Section 2 of [the wild linear term](../notes/2026-12-11-the-exact-wild-linear-term-of-the-companion-quotient-from-the-original-inert-rows.md) before any wild polynomial division. At each translate the $r$-quotient reduces to relative Frobenius, giving exactly $J a_r$ of the lower $B$-point with the split line transported. The Shapiro coefficient at $g$ uses the $g^{-1}$-translate. Its $\varepsilon$ coefficient therefore takes minus the derivative $D_s$ of this lower system, since the exponent of $g^{-1}$ is minus the exponent of $g$ modulo $m$. Summing first over the prime-to-$p$ factor gives the same exponent because $m\mid |G_s|$. This proves the sign and conjugation in (6).

Away from $p,r,s$ and the fixed bad places the mixed class is unramified. At $p$ it is finite flat. To check this before Shapiro, the extension on which the descended Kummer class is represented by a point is unramified locally. The local finite quotient is dual under Tate pairing to the local point group modulo $m$, and norm on points of good reduction in a finite unramified extension is onto. The latter follows from reduction and the finite-field norm by Lang's theorem, then the surjective trace on the residue-field quotients of the formal filtration and completeness. Hence restriction to this extension detects the finite condition. The local point condition equals the flat one by the flat Kummer sequence and vanishing of $H^1$ for the abelian scheme over this ring, by Lang and Hensel. Shapiro for the finite étale extension at $p$ and the coefficient projection preserve flat classes. Thus all assertions on local conditions used in Section 1 hold for (6).

## 3. Evaluation of the obstruction

Take $Y=[w]P_i$ with $w=1,\lambda$ and $P=M\xi c(p)R$, using lifts of the integral coefficients. All identities of indices are taken modulo $m$. The local invariant at $r$ of (5), using (4), (6), is
$$
   \langle\bar u_s J b_r,\,[w]a_r(P_i)\rangle_{A,r}
                 ={\rm coeff}_\lambda(wu_s)\,L_i .               \tag{7}
$$
Here ${\rm coeff}_\lambda$ uses the basis $1,\lambda$; the bracket is the singular-first scalar Tate pairing of the adelic coefficient. Indeed $\bar u_s J b_r=J(u_s b_r)$. Moving $J$ and interchanging the coordinate Weil arguments introduces two minus signs. Moving $w$ then gives the pairing of $J^{-1}a_r(P_i)$ against $[wu_s]b_r$ on $B$, which is (7).

Write $H(X,Y)=H_{{\rm int},s}(X,Y)$ in this calculation only. By the switch of fibers and CM adjunction in the integral pairing, $H$ is symmetric and $H([z]X,Y)=H(X,[\bar z]Y)$. By uniqueness of the compact lift, conjugating both points conjugates their lift. The $\bar{\mathfrak s}$-character on conjugated units is the negative of the $\mathfrak s$-character. Thus the sum of the two local invariants at $s$ is
$$
 \begin{split}
     -M c(p)\big(H(\xi R,wP_i)-H(\bar\xi R,\bar wP_i)\big)
       &=-2M c(p)\,{\rm coeff}_\lambda(\xi\bar w)\,H(\lambda R,P_i)\\
       &= 2M c(p)\,{\rm coeff}_\lambda(\xi\bar w)\,H_s L_i .
 \end{split}                                                      \tag{8}
$$
The last step uses $H(\lambda P_i,P_i)=0$ and $H(\lambda P_1,P_2)=H_s$. Together (7), (8) sum to zero by global reciprocity. Choose an inert row with $L_1$ a unit by Section 1 of the adelic coefficient. Then
$$
            {\rm coeff}_\lambda(wu_s)=
                    2M c(p) H_s\,{\rm coeff}_\lambda(w\bar\xi).
$$
The two choices of $w$ determine $u_s$ also at split $p$. This proves (2).

## 4. A split theta identity without an auxiliary marking condition

Assume the additional nonanomaly conditions on $B,C$. We prove that the equality of group ring elements in Section 5 of the split theta logarithm still holds here:
$$
                       \Theta_s M_C=a_0 k\delta\, M_A,
      \qquad M_D=\sum_{x\ne0} f_D(x)[x]_s,\qquad a_0=2\lambda\bar\xi .
                                                                    \tag{9}
$$
In this expression $M_C$ is a group ring element, as distinct from the scalar $M$ of (2). We verify the input changes, including how to choose a test that retains the same sign.

Write $M'=a_s(A)-\delta-\bar\delta$. In the residue field at either coefficient place at $p$, $s\equiv1$ implies $\bar\alpha\equiv\alpha^{-1}$. By the three nonanomaly assumptions,
$$
            \alpha\not\equiv 1,\delta,\bar\delta,\qquad
     M'\equiv(\alpha-\delta)(\alpha-\bar\delta)/\alpha\ne0 .
$$
The freeness and character comparison of Sections 1–3 of [the split system](../notes/2026-12-11-the-split-ring-class-system-of-companion-quotients-and-its-exact-central-value-ratio.md) apply. Indeed nonanomaly at both places for $B,C$ gives the zero local $H^1$ needed for their Selmer control over the $p$-extension, and the full norm of the exchanged point is $M'Q$, which is primitive at $p$. Consequently the exchanged point freely generates the entire completed $B$-module over the CM group ring and the $C$ space is zero. The original norm is zero, so the quotient $\Theta_s$ has augmentation zero. The split local integral and the component argument only require split degree one modulo three and a nontrivial character. The split theta calculation in Sections 1–3 of the split theta logarithm also uses no value of $\alpha\bmod p$ except for the initial nonzero exchanged point there. This gives the same absolute squares and a sign constant along every added odd-layer tower, for each fixed $\chi\ne1$ of $G_s$.

Use the same $q,\eta_0$ as in that calculation and the finite list $\eta_0^j$, $1\le j\le q-1$. Every one has nonzero numerator and denominator. In fact the point character sums are conjugate on coefficients over $K$ using the cyclotomic automorphisms, and the common orientation gives the same conclusion for the theta sums. We may exclude the finite set of primes where any fixed point or theta reading in this list fails the primitivity test in Section 4 there. Work at one such remaining coefficient place. Put $\rho=\eta_0^j({\rm Fr}_{\mathfrak s})$, with $j$ chosen so that in the residue field
$$
               (\alpha\rho-1)(\bar\delta\alpha\rho-1)
                                      (\delta\alpha-\rho)\ne0.    \tag{10}
$$
If $\eta_0({\rm Fr}_{\mathfrak s})=1$, this is automatic. Otherwise the $q-1$ choices are distinct, so one avoids the three prohibitions. The fixed prime $q$ may be taken larger than five and is excluded from the study primes; if $s=q$ then $s$ would be inert.

For $\eta=\eta_0^j$, projection of the point quotient at $\eta\chi$ down to $\eta$ modulo the coefficient maximal ideal gives the factor
$$
 \frac{a_s(C)-\delta\rho-\bar\delta\rho^{-1}}
      {a_s(A)-\bar\delta\rho-\delta\rho^{-1}}
 \equiv
 \frac{(\alpha\rho-1)(\bar\delta\alpha-\delta\rho)}
      {(\bar\delta\alpha\rho-1)(\delta\alpha-\rho)}
       =\delta\frac{\alpha\rho-1}{\bar\delta\alpha\rho-1}.
$$
The separate multipliers before division are the two products in the middle expression, each divided by $\alpha\rho$, and are units by (10). This implies nonzero projected points at $\eta\chi$ exactly as in the split theta logarithm. The theta factor by (5) there is $(\alpha\rho-1)/(\bar\delta\alpha\rho-1)$. Their quotient is $\delta$, so the sign of (9) holds individually at every $\chi\ne1$ by the same continuation to the trivial $q$-character. At the trivial $s$-character both sides are zero. This proves (9). In particular the choice of this extra test introduces no condition on $s$.

Finally in the integral group ring modulo $m$, apply the cyclic derivative at $s$ to the point identity defining $\Theta_s$. Since $(\sigma-1)D_s=|G_s|-N_{G_s}$ on that group, the first coefficient of $\Theta_s$ is $-u_s/M'$; all higher powers are killed in this calculation. The projection from the full cyclic group first sums the prime-to-$p$ part as in Section 2. By (5) of the split theta logarithm, $M_C(1)=\bar\delta\alpha-1$. We have, now modulo the full $m$,
$$
       M=\bar\delta(\alpha-1)(\alpha-\bar\delta)/\alpha,\qquad
       M'=(\alpha-\delta)(\alpha-\bar\delta)/\alpha .
$$
Taking the first coefficient of (9), using (2) and cancelling the unit factors, gives
$$
  \sum_{x\ne0}\ell_s(x) f_A(x)
    =-\frac{(\bar\delta\alpha-1)M}{\delta M'}\,
                    \frac{c(p)}{\lambda k}H_s
    =-(\alpha-1)\frac{c(p)}{\lambda k}H_s .
$$
This proves (3) at the claimed precision. The critical multiplier here is the same $c(p)$ as in the Kolyvagin derivatives of the two actual point systems. The known nonzero values of a fixed marked pairing alone do not imply nonzero values of the displayed theta logarithm.
