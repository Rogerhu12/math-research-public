# R1514 — 原奇层角分量全消与完整环类投影

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-09-the-vanishing-odd-angular-component-and-the-complete-ring-class-projections-of-the-original-marked-curve.md)。以下保留全部证明正文。

# The vanishing odd angular component and the complete ring-class projections of the original marked curve

Let $K=\mathbf Q(\sqrt{-3})$, $\delta=\sqrt{-3}$, $E:y^2=x^3+225$ and $R:y^2=x^3+5625$. Fix a sufficiently large prime $p\equiv-1\bmod90$ and put $r=p+1$, $q=p^2$. Use the Néron differential $dx/(2y)$ and the arithmetic Grössencharacter $\psi_D$ for $D=E,R$. Both conductors are $(90)$, and both root numbers are positive. The original orbit $\mathcal A_D$ is the full orbit of $\Omega_D/90$ for the 648 residues in the kernel of the finite character. Each ideal prime to 90 has exactly one generator in that kernel, namely $\psi_D(I)$. Take $\Omega_D$ purely imaginary; the other simultaneous orientation negates the weight-one value. Prime-to-$p$ torsion markings in this proof are always transported with the curve.

On the framed supersingular deformation disk write $F_D(u)=\sum_n f_{D,n}u^n$ for the marked Eisenstein function $\sum_{A\in\mathcal A_D}E_1^*(A)$. Its algebraic definition on the entire family is the sum of the logarithmic derivatives of the odd division function for $a=91$, divided by $a-a^2$. Indeed $aA=A$ for all the marked sections. Equivalently, the inverse division function is divided by $a^2-a$. A change to a native split-ideal smoothing is made via its actual elliptic-unit Euler factor. In the original signed series it is a unit for all but a fixed finite set of study primes; it must not be applied as a constant to all the unprojected coefficients. In what follows the normalization is always the rational smoothing just specified. Write $J_D(Z)$ for the corresponding sum of translated logarithmic derivatives at $A+Z$ on the canonical curve. Unless otherwise qualified all finite sums use the true invariant differential, including its multiplier on a quotient.

## The tame projection determined by every odd quotient

The ordinary notions of parity of a power of $u$ and of the level of a quasi-canonical isogeny are different. The assertion at odd level here is the integral identity
$$
           \sum_{n\equiv-1\bmod r} f_{D,n}u^n=0,\qquad D=E,R.             \tag{1}
$$
We give the framing calculation. Use the complete cyclic sums $A_{m,j}=\sum_{j(C)=j}\sum_{T\in C}J_D(T)$ for cyclic $C$ of order $p^m$. Here $j$ labels the primitive torsion generator modulo rational units and the tame roots of $\mathcal O_{K_p}^\times$. There are $r$ groups in each tame orbit. The [complete signed comparison](../notes/2026-12-09-the-complete-signed-operator-on-the-quasi-canonical-deformation-disk-of-the-coefficient-225-curve.md), (1)–(2), gives $A_{m,j}=0$ for every odd $m$. To recall the normalization, the primitive Fourier transform for $\chi$ is $(-p)^m(90/\Omega_D)L^{(90p)}(\bar\psi_D\chi,1)$ in our rational smoothing. Summing over children multiplies the primitive sum by $-p$, since $[p]\mathcal A_D=-\mathcal A_D$. Deep primitive characters of odd conductor exponent have negative sign. At each such odd level the primitive child sums are constant over a parent label and equal minus the primitive parent. The complete odd sums therefore reproduce those two levels earlier, and $A_{1,0}=\sum_{T\in D[p]}J_D(T)+pJ_D(0)=0$. This retains the parent contribution also for the rank-zero reference.

Take an odd $m=2k+1$. The special isogeny of the quotient by $C$ is $\Pi_m=(-p)^k\operatorname{Fr}_p$ on the rational model. On the $p$-divisible group $\Pi_m z=\bar z\Pi_m$ for $z\in\mathcal O_{K_p}$, where $\bar z=z^p$ on $\mu_{q-1}$. On prime-to-$p$ rigidifications $\operatorname{Fr}_p$ acts by complex conjugation followed by a member of $G_K$. The latter preserves the original orbit and conjugation takes it to its negative, since the starting period is purely imaginary. The scalar $(-p)^k$ equals one modulo 90. Thus the target old orbit is precisely $-\mathcal A_D$ at every odd level. The rational $[91]$-subgroup is preserved. The function on this target is $-F_D$ because the logarithmic derivative is odd. Applying this argument in each curve's native frame avoids any Frobenius assumption about a chosen isomorphism between the two curves.

For one quotient choose its quasi-canonical parameter $u_C$ and multiplier $\lambda_C\ne0$, the pullback of the framed target differential relative to the source. By the isogeny norm of the logarithmic derivative the sum over all $T\in C$ equals $-\lambda_C F_D(u_C)$. The identity uses the full kernel with multiplicity one and holds for the normalized rational division function since $p\nmid91$. For a tame source root $z$ the quotient by $zC$ has target framing changed by $\bar z$, rather than $z$, because of the odd power of Frobenius. Explicitly the change of source framing multiplies its differential by $z$, the target change multiplies it by $k_{\bar z}=\bar z$, and $\tau_{\bar z}(u)=\bar z^{\,1-p}u$. Both
$$
       \lambda_{zC}/\lambda_C=\bar z/z=z^{p-1},
           \qquad  u_{zC}=\bar z^{\,1-p}u_C=z^{p-1}u_C
$$
descend to $\mu_{q-1}/\mu_{p-1}$. Summing gives
$$
              A_{m,j}=-r\lambda_C
                      \sum_{n\equiv-1\bmod r} f_{D,n}u_C^n .              \tag{2}
$$
This explains the shift by one in the projection. At even level conjugation is absent and the factor from the differential is one, giving instead the original projection $n\equiv0\bmod r$.

The quasi-canonical valuations are $v_p(u_C)=1/(rp^{m-1})$. They tend to zero along the odd levels. A nonzero bounded series over the unramified discrete integer ring cannot vanish at every such point. After division by the least coefficient valuation, take its first unit coefficient; it is the unique least-valuation term when the positive valuation of the argument is sufficiently small. Equations (2) and the odd-level vanishing prove (1). In particular $f_{E,p}=0$ exactly, with the identical statement for $R$.

## The shared full component and the first mixed angular value

Match the two curves by $(x,y)\mapsto(r_0^2x,r_0^3y)$ where $r_0^3=5$, using $r_0\omega_R$ on the reference and its dually scaled horizontal companion. Compatible choices give $\Omega_R=\Omega_E/r_0$ in the native coordinates. We now compare both entire expansions in the common chart with the transported old markings. Write $H_D(w)=\sum h_{D,n}w^n$ for the corresponding horizontal value. The true period map of the marked lattice is $M_w(v)=v-w\bar v/A_\Lambda$ with $A_\Lambda=\operatorname{area}(\Lambda)/\pi$. It follows that for a sixth root $\eta$,
$$
       F_{\eta\mathcal A}^{\rm hor}(w)=
                 \eta^{-1}F_{\mathcal A}^{\rm hor}(\eta^{-2}w).             \tag{3}
$$
In fact $M_w(\eta v)=\eta M_{\eta^{-2}w}(v)$, and the logarithmic derivative has weight one.

The two characters $\psi_E,\psi_R$ differ by a cubic twist, since the ratio of the coefficients of the two Mordell curves is $5^2$. Their finite characters $\epsilon_E,\epsilon_R$ thus have the same cube. For either one the three rotations $\eta\mathcal A_D$, $\eta\in\mu_3$, are disjoint; their union is the orbit for $\ker(\epsilon_D^3)$, since the finite character restricts faithfully to the global units. In the common chart these two unions are the same actual marked set. Equation (3) gives
$$
       h_{E,n}=h_{R,n}\quad(n\equiv1\bmod3),\qquad
       f_{E,n}=f_{R,n}\quad(n\equiv1\bmod3).                             \tag{4}
$$
For the second equality use $\Phi_0(u)F_D(u)=H_D(w(u))$ in the same Honda frame: $\Phi_0$ has degrees zero modulo $r$ and $w/u$ has the same property. Since $3\mid r$ this preserves the stated class. In native coordinates the reference horizontal coefficients must first be multiplied by $r_0^{-(2n+1)}$. Formula (4) agrees with the [central-value expansion](../notes/2026-12-09-two-central-hecke-values-and-a-sequence-integral-away-from-thirty-for-the-quadratic-robert-residue.md), (1), because these powers of the two actual Hecke characters agree on all ideals prime to 90.

The coefficient $h_{E,1}$ is nonzero. The ratio $225/1296=(5/12)^2$ gives $\psi_E^3=\psi_{1296}^3$ away from the bad primes. For the latter the weight-four theta series of the primitive cube is the normalized cusp form $\eta(3z)^8$, as in the [marked first-angular comparison](../notes/2026-12-09-a-nonzero-first-angular-moment-in-the-split-ordinary-table-and-its-derivatives-along-the-quinary-apartment.md). Its Mellin transform at two is strictly positive because $\eta(3iy)^8>0$ for $y>0$. The finitely omitted Euler factors at $90$ are nonzero at this point by the weight. The horizontal formula at $n=1$ identifies the specified nonzero value up to its nonzero period factor and gives $h_{E,1}\ne0$. Its algebraicity in this normalization is proved there by the de Rham expansion. Consequently $f_{E,1}\equiv h_{E,1}/c_p\not\equiv0\bmod p$ outside finitely many primes, with $w=u/c_p+O(u^{r+1})$ and $c_p$ a unit.

For the actual strict local mover in the [mixed-return calculation](../notes/2026-12-09-the-first-return-of-a-supersingular-isogeny-preserving-the-original-conductor-and-its-quadratic-angular-coefficient.md), take $S^2=p$ and $g=1+g_1S+\cdots$, $b=g_1^p$ in the quadratic residue field. In its mod-$p$ right-action convention $gF=t_0^{-1}F(t_0^{p-1}u)$, the terms needed for the first native angular read are
$$
       t_0=1+bu-g_1u^p+O(u^{p+1}).
$$
For the original $E$ one has $f_0=0$ by the central zero and $f_r\equiv0$ by the physical rank-two first-layer comparison. In degree $r$ the term $f_1$ contributes $2g_1f_1$ since the exponent of $t_0$ is $p-2$; the degree-$p$ term contributes $-bf_p$. For $2\le m\le p-1$ the coefficient uses $\binom{p-1-m}{p+1-m}=0$ in the residue field. The resulting exact mod-$p$ read is
$$
            [u^r]\,gF_E=2g_1 f_{E,1}\quad\bmod p .                       \tag{5}
$$
It is nonzero for each such mover with $g_1\ne0$. If the geometric isogeny has a leading local CM unit, its tame scaling and differential multiplier must be restored in using (5). In the old-pointwise returning case the mark is indeed the original one. Formula (5) concerns the moved first read. Equations (1) and (4) identify its nonzero source with the component shared by the rank-zero curve. They give no equality of the native quadratic coefficients.

## All optimal cyclic subgroups and the complete ring-class trace

Let $N$ be prime to $90\cdot91p$. In $E[N]\simeq\mathcal O_K/N$ take the cyclic subgroups of order $N$ generated by an $\mathcal O_K/N$-unit. These are called optimal here. A choice of CM torsion generator identifies the set with a torsor for
$$
 H_N=(\mathcal O_K/N)^\times/(\mathbf Z/N)^\times,\qquad h_N=|H_N|.
$$
Its quotient by the image of the global units is $\operatorname{Pic}(\mathbf Z+N\mathcal O_K)$, since $h_K=1$. All unit-related kernels are counted individually in the marked sum. A change of generator only translates a character-labeled sum by its appropriate group element.

For the comparison on $E$ define on the canonical curve
$$
       J^{[N]}(Z)=\sum_{C\ {\rm optimal}}\sum_{T\in C}J_E(Z+T).
$$
For every $d\mid N$ an element of rational order $d$ can be in one of these $C$ only when its $\mathcal O_K$-annihilator is $(d)$. If this holds it belongs to exactly $h_N/h_d$ of them. Indeed the unique cyclic subgroup that it generates is optimal at $d$ and the reduction map $H_N\to H_d$ is onto. Write $\mu_K$ for the ideal Möbius function. The norm of the Robert function along an ideal isogeny, with the differential chain rule, gives
$$
  J^{[N]}(Z)=
   \sum_{d\mid N}\frac{h_N}{h_d}\sum_{\mathfrak a\mid(d)}
       \mu_K((d)/\mathfrak a)\,\psi_E(\mathfrak a)
                J_E([\psi_E(\mathfrak a)]Z).                            \tag{6}
$$
In fact Möbius inversion makes the inner raw sum exactly the points annihilated by $(d)$ and by no larger ideal. For $\beta=\psi_E(\mathfrak a)$ the sum over the whole $E[\mathfrak a]$ of the derivative at $A+Z+T$ is $\beta$ times that at $[\beta](A+Z)$. The norm is exact up to a constant, which drops out of the logarithmic derivative; the divisor and the rational smoothing are compatible as $\mathfrak a$ is prime to 91. The generator $\beta$ preserves the entire set $\mathcal A_E$, with multiplicities. Equation (6) holds as an elliptic function, including regular marked specializations; it has not been derived from a formal sum of undeformed CM endomorphisms on non-CM fibres.

Write $[\mathfrak a]$ for the operation taking the primitive division label of $Z$ to that of $[\psi_E(\mathfrak a)]Z$. Its tame and rational parts act trivially after the native complete even-level projection. This is an unambiguous translation convention; a pushforward on group-valued Fourier coefficients uses its inverse if the character in that transform is held fixed. On the cyclic sums at all such levels (6) induces the actual group ring operator
$$
 S_N=\sum_{d\mid N}\frac{h_N}{h_d}
             \sum_{\mathfrak a\mid(d)}\mu_K((d)/\mathfrak a)
                                    \psi_E(\mathfrak a)[\mathfrak a].
                                                                         \tag{7}
$$
Applying the true differential factors and even quasi-canonical comparison to these sums realizes $S_N$ on the native even-level disk by the normalized CM operators $U_\beta F=(k_\beta/\beta)F(\tau_\beta u)$ in the complete signed comparison. The character of the normalization is here already in the displayed coefficient $\psi_E(\mathfrak a)$. Equality on the disk follows from all even levels and the same bounded-series uniqueness used in (2). The complementary prime-to-$p$ kernels on the left of this statement are transported through the prime-to-$N$ $p$-isogeny: it sends them bijectively to the complete set there. Thus the statement describes the native projections of the actual kernel sums.

The factors for relatively prime $N$ multiply. If $\ell$ is inert then $h_{\ell^e}=(\ell+1)\ell^{e-1}$ for $e\ge1$, and $\psi_E((\ell))=-\ell$ with trivial label. The inner sum for $d=\ell^i$, $i\ge1$, is $(-\ell)^i-(-\ell)^{i-1}$. Hence
$$
 S_{\ell^e}=
 \begin{cases}0&e\ {\rm odd},\\h_{\ell^e}&e\ {\rm even}.\end{cases}       \tag{8}
$$
If $\ell$ splits, put $A=\psi_E(\lambda)[\lambda]$, $B=\psi_E(\bar\lambda)[\bar\lambda]$ for the two prime ideals. Then $AB=\ell$ and $h_{\ell^e}=(\ell-1)\ell^{e-1}$. The inner sum at $d=\ell^i$ is $(A^i-A^{i-1})(B^i-B^{i-1})=\ell^{i-1}(\ell+1-A-B)$. It follows that
$$
     S_{\ell^e}=\ell^{e-1}\big((\ell-1)+e(\ell+1-A-B)\big).             \tag{9}
$$
At the augmentation the term in the latter parentheses after $e$ is $\#E(\mathbf F_\ell)$. In particular no full trace at such a level adds the component $f_{E,1}$ to the native branch. If $F_E^+$ is its native series, $S_NF_E^+$ has zero first angular read modulo $p$, and its second read equals $S_N(0) f_{E,2r}$ modulo $p$. In fact translation by a local CM unit reduces on $u^r$ to identity on the diagonal of its action on the first few coefficients: its Teichmüller ratio has $r$-th power one and its normalized differential has constant one. Lower native coefficients are already zero modulo $p$. These conclusions use the unnormalized sum (7), even if $p\mid h_N$.

## All six fixed ring-class branches at seventeen

Here we distinguish the full local set from the six genuine fixed-order characters of the ring class group. The prime 17 is inert in $K$ and is prime to 90, 91 and the study primes in question. One has
$$
  H_{17}=\mathbf F_{17^2}^\times/\mathbf F_{17}^\times\simeq C_{18},
       \qquad \operatorname{Pic}(\mathbf Z+17\mathcal O_K)\simeq C_6 .
$$
After identifying the group of norm-one residues with complex roots of unity, the six characters are $\xi_j(x)=(x/\bar x)^{3j}$ for $0\le j<6$. Each is trivial on the global units and defines a genuine finite anticyclotomic Hecke character, with the inverse choice of reciprocity interchanging $j$ and $-j$. The five nontrivial ones have conductor $(17)$. More concretely the extension $K(17^{1/6})/K$ is the full degree-six ring-class extension. It is cyclic of degree six, totally tamely ramified at 17, and complex conjugation inverts its group. The number 17 is a sixth power in $\mathbf Q_2$ (square by $17\equiv1\bmod8$, cubing bijective on units), and is a cube in $\mathbf Q_3$ by $17\equiv-1\bmod9$. Its residual quadratic extension at three is unramified there. Thus there is no other ramified prime. The local character at 17 is trivial on rational units: the sixth-power residue exponent $(17^2-1)/6$ is a multiple of $17-1$. The ray quotient by these rational units has order six, proving the assertion. The corresponding twists of $\psi_E$ are the fixed rational sextic twists $E_{225\,17^j}$ up to the single choice of generator.

Every one of the five nontrivial twists has negative central root number. We give the relative local calculation for the unitary normalization of $\bar\psi_E$; complex conjugating all the marks gives the same sign. Use the self-dual trace character, with different $(\delta)$ for $K$. Away from 17 the twisting character is unramified. Its finite local changes of root number multiply to its value, or the reciprocal in the inverse reciprocity convention, on
$$
          \mathfrak f(\bar\psi_E)\mathfrak d_K=(90)\delta .
$$
This is $\xi_j(\delta)=(-1)^j$: the rational part is trivial and $\delta/\bar\delta=-1$ at 17. This value can equally be computed from the unit $\delta$ via the principal idele formula; inversion makes no difference. At infinity the finite twist is trivial. At 17 the old unitary character is unramified, with value $-1$ on the rational uniformizer, since the CM arithmetic generator of $(17)$ is $-17$. The additive character is unramified. The epsilon factor of the new tame conductor-one character has normalized Gauss phase $\xi_j(\delta)$. Indeed partition the nonzero elements of $\mathbf F_{17^2}$ into $\mathbf F_{17}^\times$-lines. With the residue trace as additive character the trace-zero line is spanned by $\delta$, contributing $16\xi_j(\delta)$, and every other line has additive sum $-1$. The sum of the nontrivial multiplicative character over all 18 lines is zero. The Gauss sum is therefore $17\xi_j(\delta)$. The same calculation with the conjugate character gives the same real phase. Unramified units in the rational trace normalization do not change it. Twisting by the old unramified character contributes the value $-1$ once at this conductor exponent. Thus the total relative sign is
$$
              (-1)^j\cdot[-\xi_j(\delta)]=-1.                            \tag{10}
$$
This calculation neither requires nor asserts analytic rank one for these curves.

There is an integral implication on the native deformation disk. Weight the cyclic kernels $C$ at 17 by $\xi_j(C)$, keeping all their elements inside the derivative sum. For $j\ne0$ the contributions of the zero point cancel, so this is the full sum over nonzero $T\in E[17]$ with weight given by its line. Denote the translated combination by $J_j(Z)$. Use compatible CM torsion coordinates. Its primitive $p^m$ Fourier sums, for $m\ge1$, are
$$
   -17(-p)^m\frac{90}{\Omega_E}
                L^{(90\cdot17p)}(\bar\psi_E\,\xi_j\chi,1)                \tag{11}
$$
with our rational smoothing and division labels. Changing the initial generator of $E[17]$ only multiplies (11) by a fixed root of unity. To check (11), express each marked point $A+T+T_p$ with denominator $90\cdot17p^m$. Its numerator modulo 90 lies in $17p^m\Delta_E=(-1)^{m+1}\Delta_E$, modulo 17 its line is that of $T$, and modulo $p^m$ its $p$-label is that of $T_p$, since all extra multipliers there are rational. The uniquely marked generator for a prime-to-modulus ideal is therefore $(-1)^{m+1}\psi_E(I)$. The scalar from the denominator is $17p^m$, and the applied character factors are precisely $\xi_j(I)\chi(I)$. For the rational $[91]$ smoothing the rescaled point at 17 is multiplied by 91, a rational unit, and the $p$-label is also unchanged. Thus the correction is the single scalar $91-91^2$, already divided out. The ideal-sum calculation uses absolute convergence after a norm-power displacement and then Eisenstein continuation, as in the central-value proof. At level zero the same calculation without the $p$-Euler deletion gives the root-negative central value and hence $J_j(0)=0$.

For clarity, $[p]$ preserves the 17-line weight, so the parent trace still multiplies the primitive sum by $-p$. In the anticyclotomic $p$-tower the change of root number at even primitive $p$-conductor exponent is $+1$. This is the same local sign law recorded in the complete signed comparison; the fixed ring-class character at 17 is trivial on $(p)$, and a character in the $p$-power anticyclotomic tower has trivial value on the rational ideal $(17)$. Old unramified changes at 17 thus add no sign. By (10) the primitive even characters in (11) all vanish. At level one $A_{1,0}=0$ by the trace computation and $X_{1,0}=-(p+1)J_j(0)=0$. At every even level the absence of the new Fourier frequencies gives $X_{m,j'}=-X_{m-1,j'_0}$ by the parent trace; hence $A_{2,j'}=0$ and for $m\ge4$ even $A_{m,j'}=A_{m-2,j'_{00}}=0$. No division by a central value is involved.

Even $p$-isogenies specialize to a rational scalar $(-p)^{m/2}$. It fixes the full 90-mark and permutes the points of each 17-line by a rational unit, preserving every weight. Consequently the complete even sums, after multiplication by the true common $\lambda_C$, are evaluations of the native tame projection of the 17-weighted modular function. Bounded-series uniqueness proves that this projection is identically zero for each $j\ne0$. For $j=0$ the full sum at 17 is itself zero by (8), since it includes the zero points in all kernels. If one adjoins a complementary conductor $M$ prime to $90\cdot91\cdot17p$ and takes its complete optimal trace, the five vanishing branches stay zero. Indeed in (6) rescaling $T\in E[17]$ by $\psi_E(\mathfrak a)$ contributes the scalar $\xi_j(\psi_E(\mathfrak a))^{-1}$ in the weighted sum, by changing variables. Thus (7)–(9) apply with this scalar on each ideal translation; changing the Fourier convention conjugates all these characters together. There is no transfer between distinct 17-characters through this trace.

In particular the full projection at the complementary primes and onto the six fixed ring-class characters at 17 cannot explain an individual nonzero moved read in (5). The same vanishing holds at the second read of these weighted sums. The identity on the whole original disk in (4), the odd-level identity (1), and the complete marked trace (7) distinguish this cancellation from finiteness of the original $p$-primary group. None gives a bound on the valuation of the original quadratic coefficient for infinitely many study primes.
