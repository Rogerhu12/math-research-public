# R1971 — The global semiabelian lift of the original Robert derivative and its local Tate boundary

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-the-global-semiabelian-lift-of-the-original-robert-derivative-and-its-local-tate-boundary.md)。以下保留全部证明正文。

# The global semiabelian lift of the original Robert derivative and its local Tate boundary

Let $K=\mathbf Q(\delta)$, $\delta^2=-3$, and $E:y^2=x^3+225$. Write $P=(-6,3)$ and $Q=(6,21)$. Use the fixed everywhere integral Poincaré lifts of [the six marked points](../notes/2026-12-11-the-everywhere-integral-marked-one-motive-that-reads-the-original-tame-pairing-and-its-whole-flat-selmer-group.md). For a lattice direction $D$ in $E(K)$ let $G_D$ be the pushout of their semiabelian variety by evaluation at $D$. Its elliptic quotient is $E$ and its torus over $K$ is $\mathbf G_m$. Write $g_D(B)$ for the everywhere locally compact lift of $B\in E(K)_{\mathbf Q}$ to this extension. The maps extend linearly on $p$-adic point tensors. All fixed denominators coming from the marked lattice and CM isogenies are inverted.

Take a sufficiently large inert prime $p$. Fix a generator $\gamma$ of the anticyclotomic $\mathbf Z_p$-extension $\Gamma$ of $K$ and an augmentation parameter $t$ equal to $\gamma-1$ to first order. Use the inverse tautological action on the group-ring coefficient. Normalize the additive local character by $\operatorname{rec}(a)|_\Gamma=\gamma^{\ell_\Gamma(a)}$, with arithmetic Frobenius as the unramified reciprocity convention. Write $z$ for the global twisted Robert unit class and $Z=z/t$ for its integral first division in the original construction. The local quadratic division is
$$
 \operatorname{loc}_p Z=t Y \quad\text{in }H^1_{\rm Iw}(K_p,T_pE).
$$
All these formulas hold under the original integral unit scalings on changing the generator or taking the antisymmetric parameter $(\gamma-\gamma^{-1})/2$. In the latter choice, $Y$ and $Z$ refer to the quotients by that same parameter.

Every $Z$ has a global lift $\widetilde Z_D$ to the actual representation $T_pG_D$ with the torus unramified at the old primes. Its bottom localization above the zero class $\operatorname{loc}_p Z_0=0$ has an unambiguous $\ell_\Gamma$-coordinate. There is an exact equality
$$
 \ell_\Gamma(\operatorname{loc}_p\widetilde Z_{D,0})=
    \operatorname{inv}_p\big(\partial_{G_D}Y_0\big).                 \tag{1}
$$
The connecting map on the right is taken in the actual sequence
$0\to\mathbf Z_p(1)\to T_pG_D\to T_pE\to0$ over $K_p$. Thus it pairs the original local quadratic derivative with the fixed Poincaré extension class. No finite-order interpolation or choice of a local splitting enters (1).

**Global integral lifting.** First omit $2,3,5$ and compute the torus over $X=\operatorname{Spec}\mathcal O_K[1/p]$. Because $p$ is inert, $X$ has one omitted finite place. The Kummer sequence, the class number one of $K$, the unit group of order six and the global Brauer exact sequence give
$$
 R\Gamma(X,\mathbf Z_p(1))\simeq \mathbf Z_p[-1],
 \qquad H^1=\mathbf Z_p\cdot[p].
$$
In degree two there are no classes from the class group and at a single omitted place the sum of local invariants is injective. There are no higher degrees for these coefficients. In degree zero $K$ has no compatible system of $p$-power roots of unity. The same computation with $\mu_p$ leaves one residue vector in degree one. The perfect Iwasawa cochain complex with coefficient $\Lambda^\#(1)$ over $\Lambda=\mathbf Z_p[[\Gamma]]$ specializes by derived tensor to the indicated complex, also modulo the maximal ideal. Equivalently, use the finite free cochain model of a global Galois group unramified outside these places, of $p$-cohomological dimension two, followed by the usual inverse-limit Shapiro identification. In a minimal free representative the residue dimension in degree $i$ is the number of terms in degree $i$. Consequently the full toric complex is a free rank-one module in degree one. Normalize a generator $w$ to specialize to the actual $p$-unit $p$. It can be made invariant under semilinear complex conjugation by averaging with its conjugate, which has the same specialization.

Restore the old places and set $S=\{2,3,5,p,\infty\}$. At each $v\mid 30$ the complex $R\Gamma(K_v,E[p])$ vanishes for all sufficiently large $p$. Indeed the local points have finite prime-to-residue-character torsion at large $p$, local duality also gives zero in degree two and the local Euler characteristic is one. The same holds with Iwasawa coefficients by perfect base change and Nakayama. Alternatively these old places are fixed by conjugation in $K$. They are unramified in the anticyclotomic tower and their Frobenius is its own inverse in $\Gamma$, so each splits completely.

At these places form the fiber product of the global cochain complex for $T_pG_D$ with the unramified local torus complexes, inside the full local complexes for $T_pG_D$. The torus-to-semiabelian map at each old place is a quasi-isomorphism by the vanishing just proved. Purity, or the unramified local valuation sequence, then gives an exact triangle with first term $R\Gamma_{\rm Iw}(X,\mathbf Z_p(1))$, middle term this global fiber product, and third term the original full elliptic complex $R\Gamma_{S,\rm Iw}(K,T_pE)$. The absence of a degree-two torus obstruction gives the required lift of $Z$. The ambiguity is precisely the image of $\Lambda w$. In fact the map from $\Lambda w$ is injective since the elliptic invariant group is zero. In the rank-two pushout with directions $P,\delta P$ use the two corresponding copies of $\Lambda w$, with the conjugation action on their cocharacters as prescribed by the marked torus. This construction permits full $\mathcal O_{K,p}$-multiplication through its CM action on the rank-two extension. It does not require a nonrational CM scalar to act on a one-dimensional rational torus.

At the bottom, any difference of lifts is a multiple of the actual rational $p$-unit $p$ in each torus. Its $\ell_\Gamma$ is zero, either by universal norm compatibility or by invariance under conjugation and the anticyclotomic sign. The map from torus to semiabelian local $H^1$ is injective because $H^0(K_p,T_pE)=0$. This proves that the left side of (1) is well defined. The same proof gives lifts of all genuine global $t$-divisions for which the elliptic class has already been shown divisible.

**The local cochain and its sign.** Locally $H^2_{\rm Iw}(K_p,\mathbf Z_p(1))=\mathbf Z_p$ with trivial $\Gamma$-action. Indeed in each finite layer the invariant isomorphism identifies corestriction in the local Brauer groups with the identity. These isomorphisms also identify Iwasawa specialization in degree two with the original local invariant. Choose a one-cochain $a$ lifting the local cocycle $Y$ to the semiabelian representation. Its differential represents $\partial_{G_D,\rm Iw}Y$. Choose the local cocycle representing $\widetilde Z_D$ to map to $tY$, by correcting by a coboundary. Then $b=\operatorname{loc}_p\widetilde Z_D-ta$ is a torus one-cochain and $db=-t\,da$. Its reduction $b_0$ is the torus class on the left of (1). With the inverse tautological action the augmentation Bockstein of a torus cocycle is $-\ell_\Gamma\cup b_0$. This follows by writing the extra factor in the group differential as $1-t\ell_\Gamma(\sigma)\bmod t^2$. Hence $\ell_\Gamma\cup b_0=\partial_{G_D}Y_0$. Arithmetic local reciprocity gives $\operatorname{inv}(\ell_\Gamma\cup\kappa(a_0))=\ell_\Gamma(\operatorname{rec}(a_0))$ for a Kummer class. For example, an unramified generator paired in this order with a uniformizer has invariant $+1$ in the cyclic group normalization. This proves (1), including the sign. The extension class may equivalently be read via the Weil pairing and Kummer class of its dual parameter with consistent Poincaré conventions. Retaining the connecting map fixes this sign even if the opposite identification of the elliptic dual is used.

**Cyclotomic comparison and split auxiliary primes.** The rational pushout $G_{\delta P}$ has torus $\mathbf Z_p(\chi_K)(1)$ over $\mathbf Q$, as does $G_P\otimes\chi_K$ after taking Tate modules. For the cyclotomic extension of $\mathbf Q$ and any sufficiently large inert $p$, the unrestricted $S$-global complex of this torus is zero over the entire cyclotomic Iwasawa algebra. At the bottom its cohomology is the anti-invariant part of the Kummer cohomology over $K$. Each of the places above $2,3,5,p$ is fixed by conjugation, so the valuation lattice of the $S$-units has no minus part and the kernel of the sum of the local Brauer invariants has no minus part. The global units and class group supply no remaining $p$-classes. The statement follows integrally by the same derived specialization and Nakayama argument. Thus every actual cyclotomic Kato class of the appropriate elliptic quotient has a unique unrestricted $S$-global lift to these actual pushouts, at all finite quotients as well.

If one adds a rational prime $l=\lambda\bar\lambda\ne p$ split in $K$, purity contributes exactly the local anti-invariant complex
$$
 [\,\Lambda_{\rm cyc}\ \xrightarrow{\ [\operatorname{Fr}_l]^{-1}-1\ }\ 
      \Lambda_{\rm cyc}\,] \quad\text{in degrees }1,2.                 \tag{2}
$$
Use the positive $\lambda$ coordinate to identify the anti-invariant pair with one local copy. Arithmetic Frobenius is nontrivial in the cyclotomic $\mathbf Z_p$-extension: an integer prime $l$ cannot be a root of unity in $\mathbf Q_p$. Hence (2) has zero Iwasawa $H^1$ and cokernel in degree two. At the augmentation the genuine $H^1$ is generated by $\pi_\lambda/\bar\pi_\lambda$, where $(\pi_\lambda)=\lambda$, with valuation one at $\lambda$. Its normalized Bockstein generates the ideal $(\log_p(l)/\log_p\chi_{\rm cyc}(\gamma_{\rm cyc}))$ in the anti-invariant local Brauer coordinate. Several added split primes give a direct sum of (2), since the original complex is acyclic. Thus a declaration of new split ramification requires keeping each of these local terms. This cyclotomic calculation alone makes no comparison between Kato and the anticyclotomic Robert system.

**The two marked coordinates with the original supersingular normalization.** For the pushout corresponding to $D$ the character $x$ on the six-mark torus satisfies $\sum_i x_iP_i=-D$. In the variable $B$, identified in $\operatorname{Pic}^0(E)$ by $\mathcal O(B-O)$, its fiber is the product of the fibers of that line at the six $P_i$, raised to their respective $x_i$. As a class in $\operatorname{Pic}^0(E_B)$ this is $\mathcal O((-D)-O)$, namely $t_D^*\mathcal O(O)/\mathcal O(O)$. The rigidification at $B=O$ is the Poincaré rigidification. Thus this pushout is the extension for the usual principal polarization evaluated at $D$ with the same positive torus coordinate.

Let $c e=Z_0$, where $e=u_QP-u_PQ$ and $u_B=\log_E B$ for the differential $dx/(2y)$. The supersingular signed comparison gives the precise coefficient over $K_p$:
$$
 c=\frac{\lambda_v}{h_0}[t^2]\mathcal L,\qquad
 h_s(ce,B)=h_0 I_\delta(c\,\overline{\log_E B}),\qquad
 I_\delta(a)=\frac{a-\bar a}{2\delta}.
$$
Here $\mathcal L$, its elliptic unit smoothing and its signed basis $v$ are exactly as in [the first global derivative of the twisted elliptic unit](../notes/2026-12-09-the-first-global-derivative-of-the-twisted-elliptic-unit-and-the-two-mordell-weil-division-fields.md). In particular $h_0=h_s(\delta e,P)/u_P$ and $\lambda_v$ uses the oriented local pairing of that source. Its comparison with the Poincaré height for the local character $\operatorname{inv}(\ell_\Gamma\cup\operatorname{Kum})$ is the [supersingular mixed regulator and signed Bockstein](../notes/2026-12-09-the-supersingular-mixed-regulator-and-the-signed-bockstein-of-the-coefficient-225-curve.md), with the stated minus mapping-cone convention.

In fact the marked torus reading in (1) is exactly $h_s(ce,D)$. To verify the geometric evaluation, take the global lift $g_D(ce)$ by extending the everywhere compact lift on the point lattice $\mathbf Q_p$-linearly, using the rank-two CM pushout first when the coefficient is nonrational. At any old finite place this lift belongs to the compact subgroup and gives zero unramified height. At $p$ the elliptic component of $ce$ is zero in the local point tensor. Any splitting used to evaluate the Poincaré height restricts on this torus fiber to the given local character. All local choices involving the elliptic tangent space disappear. The bottom global lift obtained above differs from this compact lift by a multiple of the rational $p$-unit in that torus, which is killed by the character. The equality with $h_s$ now follows from the signed comparison on strict first arguments. This argument works also when $Z_0=0$. It uses the supersingular normalization for inert primes throughout.

Consequently, writing $a_D=\operatorname{inv}_p\partial_{G_D}Y_0$ and $\operatorname{Re}(c)=(c+\bar c)/2$, the two actual coordinates are
$$
 a_P=h_0u_P I_\delta(c),\qquad
 a_{\delta P}=-h_0u_P\operatorname{Re}(c),\qquad
 \boxed{\ \delta a_P-a_{\delta P}=u_P\lambda_v[t^2]\mathcal L.\ }       \tag{3}
$$
The last equality uses $\delta I_\delta(c)+\operatorname{Re}(c)=c$ and retains the full scalar at the given embedding. In particular the two torus readings detect both components of the original derivative. The remaining arithmetic question is simultaneous vanishing of these two specific local cup products as the study prime varies. The nonzero regulator on the marked point lattice calibrates their coefficient and supplies no independent nonvanishing of $Y_0$.

**A split study prime in the cyclotomic calculation.** For comparison, if $p=\mathfrak p\bar{\mathfrak p}$ is split, take $S$ as above and $C=\mathbf Z_p(\chi_K)(1)$. The cohomology of $R\Gamma_S(\mathbf Q,C)$ is free of rank one in each of degrees one and two. For degree one use $\pi/\bar\pi$ with $(\pi)=\mathfrak p$. For degree two use the invariant at $\mathfrak p$ on the unique anti-invariant Brauer pair. At $2,3,5$ each place is fixed by conjugation. The same computation modulo $p$ makes the minimal universal cyclotomic complex a single arrow between free rank-one modules in degrees one and two. Its differential is $T f_p(T)$, $T=\gamma_{\rm cyc}-1$, since the bottom differential vanishes and the bottom cohomology is free in the indicated dimensions. The ideal of its first coefficient is
$$
 (f_p(0))=
 \left(\frac{\log_p((\pi/\bar\pi)_{\mathfrak p})}
                 {\log_p\chi_{\rm cyc}(\gamma_{\rm cyc})}\right).
$$
Indeed the universal cochain Bockstein is minus the cup with the additive cyclotomic character, computed on the displayed actual $p$-unit. At $\mathfrak p$, arithmetic local reciprocity acts on $p$-power roots of unity by the inverse unit, and the uniformizer $p$ acts trivially. A change of orientation or of the Brauer generator multiplies the coefficient by a unit. It is nonzero: otherwise the element $(\pi/\bar\pi)/p$, a unit in $\mathbf Q_p$ at $\mathfrak p$, is a root of unity there and hence algebraically a root of unity. Its valuation at $\bar{\mathfrak p}$ is $-2$. Thus the augmentation zero here is simple over $\mathbf Q_p$. This evaluates the torus term, without changing the representation in (3).

**The central order of the fixed elliptic factor.** Here is a direct bound for the nonzero complex value used for the integral marked motive. The usual rational $3$-isogeny takes $E$ to $y^2=x^3-6075$. Rescaling by $(x,y)\mapsto(4x,8y)$ gives $y^2=x^3-432\cdot30^2$, the Jacobian of the Fermat cubic of parameter $30$. The Birch–Stephens sign formula gives $-1$ at $2,3,5$ and at infinity, hence global sign $+1$ (see Das and Jha, [equation (0.1)](https://arxiv.org/pdf/2508.05361)). The known independent points imply analytic order at least two by the analytic rank zero and one theorems. It remains to bound the second derivative from below independently.

Let $N=24300$ be the fixed conductor, $c_0=2\pi/\sqrt N\in(1/25,1/24)$ and $a_n$ the coefficients of the normalized newform. The plus functional equation and Mellin splitting at the fixed point give the second derivative of the completed $L$-function at $1$ as
$$
  2\sum_{n\ge1}a_n I_n,\qquad
  I_n=\int_1^\infty e^{-c_0nt}(\log t)^2\,dt.
$$
The nonzero completion factor at the double zero is positive. The contribution $I_1$ exceeds $944/9$. Indeed integrate separately on $[4,8],[8,16],[16,\infty)$, use $e^{-2/3}>1/2$, $\log 2>2/3$, and on the last interval integrate $e^{-t/24}$ exactly. This gives the lower bound $(4(16/9)+8(4)+24(64/9))/2$.

Also $(\log t)^2\le 3(t-1)/4$ for $t\ge1$. With $x=\log t$ use $e^x\ge 1+x+x^2/2+x^3/6+x^4/24$. The resulting quadratic $1-5x/6+x^2/6$ is nonnegative except on $[2,3]$ where it is at least $-1/24$, which is absorbed by $x^3/24$. Consequently $I_n<(3/4)625e^{-n/25}/n^2$. The bad Euler factors at $2,3,5$ are one, and the inert CM Euler factors have only even powers, so a nonzero coefficient has $n\equiv1,7,13,19\bmod30$. Use the good-prime bound $|a_n|\le d(n)\sqrt n$. In $\sum_{n>1}d(n)e^{-n/25}/n^{3/2}$ the aggregate for $7,13,19$ is less than $13/100$, using the upper exponential bounds $4/5,5/8,1/2$ and the lower square-root bounds $26/10,35/10,43/10$. For all later terms use $d(n)\le2\sqrt n$ and sum the four permitted progressions. Their aggregate is at most
$$
 \frac{2}{31}\frac{e^{-31/25}(1+e^{-6/25}+e^{-12/25}+e^{-18/25})}{1-e^{-30/25}}
 <\frac{2}{31}\frac{3}{10}\cdot3\cdot\frac32<\frac9{100}.
$$
The estimate uses $e^{-6/25}<4/5$, $e^{-31/25}<3/10$, and $e^{-30/25}<1/3$. Thus $\sum_{n>1}|a_n|I_n<(3/4)625(22/100)<104$. This proves $L''(E,1)>0$ and analytic rank exactly two. No conclusion on the variable $p$-primary Tate–Shafarevich group is used in this bound.
