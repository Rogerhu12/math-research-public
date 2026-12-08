# The differential of the second kind and the dual Weil unit at the original supersingular CM mark

Let $p$ be a sufficiently large prime inert in $k=\mathbf Q(\sqrt{-30003})$. Use the three actual signed auxiliary primes, $m=p^a$, the good-reduction curve $X$, $J=\operatorname{Jac}(X)$, $E:y^2=x^3-x$, and the finite-flat quotient $Q:J[m]\twoheadrightarrow E[m]$ of R57.59 and R57.63. The original principal CM point $x$ is defined locally over $L=\mathbf Q_{p^2}$, as its rational prime ideal is principal. Write $s$ for its supersingular reduction and $D$ for the original degree-corrected divisor, including the prescribed old operation. All calculations on a marked branch are followed by that actual operation. Put $W=\mathcal O_L$. At the principal canonical CM lift use the same linearizing parameter $u$ as in R57.63, and put $A_p=a_p(E)$. Thus, if $\omega_Q=\sum c_j u^jdu$ is the first-digit Lie differential, the original finite reading $z$ satisfies
$$
 (1-A_p\sigma)\bar z=-\mathrm{Tr}_{\mathrm{old}}\bigl((U/p)c_p(s)\bigr).
                                                                    \tag{1}
$$
Here $\sigma$ is the Frobenius of $L/\mathbf Q_p$, and $U/p$ is the fixed unit from the $p+1$ actual quasi-canonical neighbors. The arithmetic input in (1) is R57.63. We give two constructions of its designated coefficient. The first identifies the test at $s$ in a perfect Serre-dual quotient. The second uses the true Weil dual of $Q$ and also reads the whole finite depth. Both use the original point and quotient.

## The supersingular study type

First let $p$ be inert in $\mathbf Q(i)$, so that $E$ is supersingular and $\mathcal C\omega_Q=0$ for the Cartier operator $\mathcal C$. Do the geometry on the smooth proper geometric special fiber, over a perfect algebraically closed residue field, component by component. The construction of the rational function $G_\omega$ in R57.60 applies to any $\omega\in\ker\mathcal C$ there. In particular, it is available on the curve with the present inert $k$-mark: the ordinary-mark hypothesis in the application to $G_\omega(D)$ in R57.60 played no role in its construction. We use $dG_\omega=\omega$ and the entire principal part
$$
 \operatorname{PP}_{v}(G_\omega)=P_v(\omega)z_v^{-p},\qquad
 P_v(\omega)=-w_v a_v^{-2}b_v^{\,2-p}
$$
at every supersingular point $v$, with the Hasse, Kodaira--Spencer and differential coordinates of R57.60. There are no poles elsewhere. We use $z_s=u\bmod p$ at $s$.

Choose a meromorphic differential $\eta_s$ with the sole principal part
$$
                 \operatorname{PP}_s(\eta_s)=u^{-p-2}\,du .
$$
Existence follows from the exact sequence of principal parts for $\Omega^1$: the only obstruction on a connected proper curve is the sum of residues, which is zero. Any two choices differ by a regular differential. Cartier kills the displayed polar term, whose exponent is incongruent to $-1\bmod p$. Thus $\mathcal C\eta_s$ is holomorphic everywhere. Define the mark-dependent class
$$
   \mathfrak d_s=[\mathcal C\eta_s]\quad\text{in}\quad
        H^0(X,\Omega^1)/\mathcal C H^0(X,\Omega^1).
$$
It is independent of the choice. The following identity includes the summand from the pole at the marked point itself:
$$
 c_p(s)=-\sum_{v\ \mathrm{supersingular}}
       P_v(\omega_Q)
       \left((\mathcal C\eta_s)/dz_v\,(v)\right)^p .                  \tag{2}
$$
Indeed, the coefficient of $u^{p+1}$ in $G_{\omega_Q}$ is $c_p(s)$ since $p+1=1$ in the residue field. In the residue of $G_{\omega_Q}\eta_s$ at $s$ the specified polar part of $\eta_s$ contributes precisely this coefficient. At every $v$, including $s$, the polar part of $G_{\omega_Q}$ contributes $P_v(\omega_Q)$ times the coefficient of $z_v^{p-1}dz_v$ in the regular part of $\eta_s$. That coefficient equals the displayed $p$-th power by Cartier's local formula. The residue theorem gives (2).

There is a nondegenerate pairing underlying this computation. Use the principal-parts boundary $\partial_v$ with residue convention $\langle\partial_v f,\gamma\rangle=\operatorname{res}_v(f\gamma)$. Set
$$
 b(\omega)=\sum_v\partial_v\bigl(P_v(\omega)^{1/p}z_v^{-1}\bigr)
                  \in H^1(X,\mathcal O_X).
$$
The result is unchanged by choosing another base parameter for the same simple principal part. Frobenius $F$ kills $b(\omega)$ because the $p$-th powers are the principal parts of the global function $G_\omega$. If $b(\omega)=0$, the simple principal parts are themselves those of a global rational function $b_0$. Then $G_\omega-b_0^p$ is constant and $\omega=0$. The map is Frobenius-inverse-semilinear. Since $\mathcal C$ and $F$ are adjoint under Serre duality, their kernels have the same dimension, and $b$ identifies $\ker\mathcal C$ with $\ker F$. In particular $\ker F$ and $H^0(\Omega^1)/\operatorname{im}\mathcal C$ are perfect duals and
$$
             c_p(s)=-\langle b(\omega_Q),\mathfrak d_s\rangle^p .     \tag{3}
$$
The dual vector $\mathfrak d_s$ depends on the canonical parameter at the specified CM point. Under a change of such a linearizing parameter, $u'=d u+O(u^{p+2})$, the leading coefficient $c_p$ scales by $d^{-p-1}$ and $U/p$ scales inversely in (1). A holomorphic summand of $\eta_s$ has no effect in (3). These assertions apply to each branch before the fixed degree and old projections.

Equivalently one can compute the same number by an additive trace in the marked disk. If $v_0=u^{p+1}$, then
$$
  \frac1{p+1}\sum_{\zeta^{p+1}=1}G_{\omega_Q}(\zeta u)
        =g_0+c_p(s)v_0+O(v_0^2).
$$
The pole $P_s u^{-p}$ drops out since $p+1$ does not divide $p$. Thus using regular evaluation of $G_{\omega_Q}$ at its pole is unnecessary.

## The ordinary study type

Now let $p$ split in $\mathbf Q(i)$. The marked curve still has supersingular reduction at $s$ because $p$ is inert in $k$. The target $E$ is ordinary, and the two integral CM idempotents give its connected and étale $p$-divisible factors over $\mathbf Z_p$. Write $\alpha_p$ for the unit root of $Y^2-A_pY+p$. Use arithmetic Frobenius on the étale Tate module. Let $t$ generate the étale part of $E^t[m]$, and take $L'/L$ unramified of degree $n=\mathrm{ord}_{m}(\alpha_p^2)$ so that $t$ is rational. Put
$$
           T=Q^D(t)\ \in J^t[m](L').
$$
Here $Q^D$ is the Cartier dual with the usual Weil pairing identifications. Use the Jacobian polarization and fix the sign convention that $t$ or $T$ is the first argument of the Weil pairing. Choose a divisor $V_T$ representing $T$ and a Weil function $f_T$ with $\operatorname{div}(f_T)=mV_T$. Move the representative away from the marked divisor and normalize the function up to a scalar. These choices can be made with disjoint reductions after an auxiliary unramified extension: use a sufficiently positive line bundle and two sections representing the divisor difference, with neither section vanishing on the finite prescribed set of special points. Relative global generation, base change and lifting the sections give the required integral model. The $m$-th power of the torsion line bundle is trivial, so a vertical scalar can be removed. For finite values first use any disjoint $L'$-divisor representatives, which exist on the component with a rational base point by moving over the infinite local field. The resulting class is over $L'$. The extra unramified extension only serves to choose a convenient integral function for the special-fiber expansion. Fixed old markings or several components are combined after the calculation, and fixed denominators in $D$ are cleared and inverted in $\mathbf Z/m$.

The actual local reading has a Kummer-unit realization
$$
 w_T(D)=[f_T(D)]\in L'^\times/(L'^\times)^m .
$$
This sends $Q_*\kappa_m(D)$ to its restriction paired with $t$. Indeed choose $m\widetilde A=[D]$, a divisor $\widetilde D$ representing $\widetilde A$, and $\operatorname{div}g=m\widetilde D-D$, with all required evaluations disjoint. Weil reciprocity shows $(f_T(\widetilde D)/g(V_T))^m=f_T(D)$. Its ratio under a Galois element $\tau$ fixing $T$ is
$$
 \frac{f_T(\tau\widetilde D-\widetilde D)}
      {(\tau g/g)(V_T)}
       =e_m(T,\tau\widetilde A-\widetilde A)
       =e_m(t,Q(\tau\widetilde A-\widetilde A)).
$$
This proves the assertion and fixes its orientation. A scalar in $f_T$ disappears on degree zero, and changing $V_T$ by a principal divisor multiplies the answer by an $m$-th power. The formula is the explicit descent used in R57.40; for the general geometric description of the $\mu_p$-cover of a Jacobian see E. V. Flynn and A. Shnidman, *Arbitrarily large p-torsion in Tate–Shafarevich groups*, §§2.3, 3.1, especially Lemmas 3.2, 3.5 and 3.7.

No depth is lost on the original local finite class. In fact $\#E(\mathbf F_{p^2})=(p+1)^2-A_p^2$ is prime to all sufficiently large $p$, as in R57.63. Thus a representative for that class can be taken in $\widehat E(pW)$, and its finite coordinate is the normalized formal logarithm modulo $m$. Over the completion of the maximal unramified extension the height-one formal group is the multiplicative formal group. A compatible sequence of generators of the étale dual extending $t$ gives precisely the corresponding isomorphism on its $p$-power kernels by the Weil pairing; denote this formal-group coordinate by $\Phi$. For a formal representative $P$ the class of $f_T(D)$ there is the class of $\Phi(P)$. This follows either by using formal division points in the last cocycle calculation, or by functoriality of the connected Kummer sequence. The logarithms differ from the Néron formal logarithm by the one unit $d\Phi/\omega_E$. Unramified extension preserves all $p$-valuations. In particular $w_T(D)$ is represented by a unit over $L'$ (a valuation divisible by $m$ can be removed by an $m$-th power of $p$). Its additive order is exactly the order of the original **local** finite reading. For a unit representative this order is determined by $p^{-1}\log f_T(D)\bmod m$, because the Teichmüller part has order prime to $p$ and the logarithm on $1+p\mathcal O_{L'}$ identifies it with $p\mathcal O_{L'}$.

The norm is restricted by the true dual Frobenius. The element $\varphi=\mathrm{Fr}_L$ of $\mathrm{Gal}(L'/L)$ sends $w_T(D)$ to $w_T(D)^{\alpha_p^2}$ by bilinearity, since $D$ is $L$-rational. As $\alpha_p^2-1$ is a unit and $\alpha_p^{2n}\equiv1\bmod m$,
$$
             \operatorname{N}_{L'/L} w_T(D)=1
                         \quad\text{in }L^\times/(L^\times)^m .       \tag{4}
$$
For precision, the geometric-series calculation first gives triviality after restriction to $L'$. Restriction on unit classes from $L$ is injective by the unramified logarithm, and the norm of a unit is a unit. This proves (4) in $L$ itself. The intersection of the $\varphi=\alpha_p^2$ subgroup of unit classes with the image of $L^\times$ is trivial. In particular the two fixed quadratic Pell units, whose values at $p$ already belong to $L$, cannot supply a nonzero member of this eigenspace by restriction. After logarithm the eigenspace in $\mathcal O_{L'}/m$ is a free rank-one $W/m$-module: lift a finite-field normal basis to an integral normal basis of this unramified extension and solve $\varphi z=\alpha_p^2z$ in its cyclically permuted coordinates. The injective map from $E(L)/m$, of cardinality $m^2$, fills this eigenspace. This also covers $p\mid n$.

The first digit on the canonical disk has a norm formula over the residue field. Here take the generator at level $p$, replacing $t$ by $p^{a-1}t$ and using the restricted quotient on $J[p]$ if needed. Let $\bar f$ denote the integral reduction of its Weil function, chosen to be a unit at $s$. There is one nonzero scalar $b_t$ in the chosen unramified residue field such that
$$
                    d\log\bar f=b_t\omega_Q .
$$
To check the differential and its normalization, apply the preceding equality of Kummer symbols to the formal difference of two sections reducing to an arbitrary geometric point away from the divisor of $\bar f$. Such sections exist over finite unramified extensions. In a local parameter take their difference to be $p w$ to first order. The first digit of $p^{-1}\log(f(y)/f(x))$ is $(d\log\bar f/du)(s)\bar w$. The finite-flat Lie formula on a formal difference gives $(\omega_Q/du)(s)\bar w$, followed by the multiplicative formal coordinate whose unit differential at the identity is $b_t=\overline{d\Phi/\omega_E}$. This formal-difference computation can be performed after completion of the maximal unramified extension, where the étale kernel splits and the signed formal coordinate has the same elementary divisor $p$. Comparing every tangent direction proves the equality of regular differentials. Regularity also follows directly from $\operatorname{div}\bar f=p\bar V_T$. The argument fixes the scalar globally on the marked curve. Equivalently it is the invariant logarithmic differential of the pushout of the Jacobian $[p]$-torsor by $e_p(t,Q(\,\cdot\,))$.

In the Honda linearizing parameter let $v_0=u^{p+1}$ and form the local product
$$
             N_s(v_0)=\prod_{\zeta^{p+1}=1}\frac{\bar f(\zeta u)}{\bar f(0)} .
$$
Then
$$
 \left.\frac d{dv_0}\log N_s(v_0)\right|_{v_0=0}
    = [u^p]\,\frac{\bar f'(u)}{\bar f(u)}
    = b_t c_p(s).                                                     \tag{5}
$$
Taking $d\log$ of the product sums $\zeta\,\bar f'(\zeta u)/\bar f(\zeta u)$, which selects precisely the exponents congruent to $p\bmod p+1$. Dividing the resulting differential by $dv_0=(p+1)u^pdu$ proves (5). If $\bar f(u)/\bar f(0)=\prod_{j\ge1}(1-b_j u^j)$, the same coefficient is $-\sum_{j\mid p+1}j b_j^{(p+1)/j}$. Replacing the function by a constant times a $p$-th power times itself leaves its logarithmic differential and (5) unchanged.

## The ramified Weil unit in the supersingular study type

For $p$ inert in $\mathbf Q(i)$ the full finite depth also has a Weil realization. Take $F_a=L(E[p^a])$. The good CM formal module at this place is the height-one formal $\mathcal O_L$-module for the uniformizer $-p$. Indeed the square of the $p$-Frobenius on the reduction of $E$ is $[-p]$, so the series of $[-p]$ is congruent to $X^{p^2}$ modulo $p$. The Lubin--Tate theorem identifies its division-field group with $(W/m)^\times$ acting on its free rank-one $W/m$-module of torsion. This follows also by transport to the Lubin--Tate series $[-p](X)=-pX+X^{p^2}$, which we use below. See J. S. Milne, *Class Field Theory*, version 4.03 (2020), Chapter I, Proposition 2.14, Corollary 2.16, Proposition 3.4 and Theorem 3.6, for the conjugacy of Lubin--Tate series, their endomorphisms and the division-field action.

Use the principal polarization and let $t$ be any generator of $E^t[m]$ over $W/m$. Take $T=Q^D(t)$ and construct $f_T$ as above, now over $F_a$. The same characteristic-zero Weil calculation identifies $w_T(D)=[f_T(D)]$ with the corresponding character of the restricted original Kummer class. It is a unit class. Indeed that original local class is in the finite-flat Kummer condition, and pairing with the section $t$ is a morphism to $\mu_m$ over $\mathcal O_{F_a}$. The resulting class is in $H^1_{\mathrm{fppf}}(\mathcal O_{F_a},\mu_m)=\mathcal O_{F_a}^\times/(\mathcal O_{F_a}^\times)^m$.

A single such $w_T(D)$ has exactly the order of the original local class for every $a$. Restriction on $H^1(L,E[m])$ to $F_a$ is injective by inflation–restriction and Sah's identity, using the central element $-1$ of the Cartan acting by minus one on $E[m]$. Over $F_a$ the two evaluations with $t,it$ form a faithful Weil-dual basis, and a Cartan element interchanges $t$ with $it$. Their readings are conjugate and have the same order. Thus each has the order of the pair. With $\iota$ the Cartan element $-1$, $\iota w_T(D)=w_T(D)^{-1}$. Its norm to $L$ is trivial: the conjugates cancel in pairs after restriction to $F_a$, while restriction on $L^\times/(L^\times)^m$ is injective by Sah's identity on $\mu_m$, this time using a Cartan element whose determinant is different from one modulo $p$. The norm map $(\mathbf F_{p^2})^\times\to\mathbf F_p^\times$ supplies one. Any element of $L^\times$ is fixed by $\iota$, so its restricted class has zero intersection with this anti-invariant subgroup.

Over the ramified field the valuation of $p^{-1}\log$ on the unramified unit lattice used above is inappropriate. On $U^1_{F_a}=1+\mathfrak m_{F_a}$ write $U^-$ for the minus part under $\iota$, using that $2$ is invertible in this pro-$p$ group. The logarithm is injective on $U^-$: its kernel on $U^1$ is the group of $p$-power roots of unity, and an involution whose determinant is one modulo $p$ acts trivially on these roots. Upon removing its Teichmüller part, a unit representative $v$ for $w_T(D)$ may be replaced by $(v/\iota v)^{(m+1)/2}$ without changing its class. The reading is measured in the genuine lattice $\log U^-/m\log U^-$.

At the first digit this description gives an explicit single ramification coefficient. Here are the choices fixing signs and scalings. Set $q_0=p^2$ and $F=F_1$. In the above Lubin--Tate coordinate write a primitive torsion coordinate as $\pi$ with $\pi^{q_0-1}=p$. Then $F/L$ is tamely ramified of degree $q_0-1$, and $\pi$ is a uniformizer. The Teichmüller points $[\beta]\pi$, with $\beta\in\kappa=\mathbf F_{p^2}$, are all of $E[p]$. Fix $\zeta_p\in F$ and write $\delta=\zeta_p-1$. Define $\lambda_t\in\kappa^\times$ by the actual Weil pairing
$$
 e_p(t,[\beta]\pi)=\zeta_p^{\,\operatorname{Tr}_{\kappa/\mathbf F_p}(\lambda_t\beta)} .
$$
The trace pairing is perfect, so this definition is unambiguous. Take the $p$-formal representative $P$ of the original $Q_*\kappa_p(D)$, let $P_0\in pW$ be its Lubin--Tate parameter and put $z_{\rm LT}=\overline{P_0/p}$. It is the original local reading in this coordinate. The differential of this coordinate specifies the Néron unit when combining it with (1)–(3).

In $F^\times/(F^\times)^p$ one has the exact equality
$$
             w_T(D)=
        \left[1-\frac{\delta^p}{\pi}\,[\lambda_t]\,\frac{P_0}{p}\right].
                                                                      \tag{6}
$$
In particular write $U^j_F=1+\pi^j\mathcal O_F$. For $z_{\rm LT}\ne0$ the right hand side has its first unit term at
$$
                        j=p(p+1)-1 .
$$
In the graded coordinate $1+(\delta^p/\pi)d\mapsto\bar d$ it is $-\lambda_t z_{\rm LT}$. The class in this graded quotient is well-defined: if a principal unit is a $p$-th power with first term below $p(p+1)$, its first degree must be a multiple of $p$. In fact if $v_F(v-1)=h<p+1$ then $v_F(v^p-1)=ph$, and for $h\ge p+1$ that valuation is at least $p(p+1)$. A Teichmüller unit does not affect the assertion. All units of depth greater than $p(p+1)$ are $p$-th powers, by the logarithm and exponential above the radius $v_F(p)/(p-1)=p+1$. Thus only $z_{\rm LT}$ modulo $p$ enters (6). When $z_{\rm LT}=0$, $P$ is locally $p$-divisible and both sides are trivial.

To prove (6) in the remaining case, take $X$ the coordinate of a $p$-division of $P$. Then $[-p](X)=-P_0$, since $[-1]$ acts by $-X$ in this coordinate. Put $Y=X/\pi$. We have
$$
             Y^{q_0}-Y=-P_0/\pi^{q_0},\qquad v_F(Y)=-1/q_0 .
$$
The extension $M=F(X)$ is totally ramified of degree $q_0$: $v_F(X)=(q_0-1)/q_0$ forces this degree and the division polynomial has degree $q_0$. It is Galois since all torsion points are rational over $F$. If $\tau X=X+_E[\beta]\pi$ then $\tau Y-Y\equiv\beta$ modulo $\mathfrak m_M$, since the other terms of the integral formal addition have positive valuation after division by $\pi$. Put $\lambda=[\lambda_t]$ and $A=\lambda Y+(\lambda Y)^p$. Binomial coefficients give
$$
       A^p-A=-\lambda P_0/\pi^{q_0}\pmod{\mathfrak m_M},\qquad
       \tau A-A=\operatorname{Tr}_{\kappa/\mathbf F_p}(\lambda_t\beta)
                                          \pmod{\mathfrak m_M}.
$$
The congruences here allow the displayed negative-valuation leading terms: the differences lie in the maximal ideal. Every intermediate binomial coefficient is divisible by $p$, whereas the pole of $Y$ has valuation only $-1/q_0$.

Let $H(Z)=((1+\delta Z)^p-1)/\delta^p$. Its linear coefficient $p/\delta^{p-1}$ is $-1$ modulo $\delta$, by $(1+\delta)^p=1$; the intermediate coefficient at $Z^j$ has valuation $(j-1)(p+1)$ for $2\le j<p$. Since $v_F(A)=-1/p$, $H(A)$ differs from $A^p-A$ by an element of $\mathfrak m_M$, and $H'(A)$ is a unit. The translated polynomial $H(A+Z)-H(A)$ is integral, with unit linear coefficient. By Hensel's lemma there is $B\in\mathfrak m_M$ with $H(A+B)=-\lambda P_0/\pi^{q_0}$. Then $1+\delta(A+B)$ is a $p$-th root of the representative in (6), because $\pi^{q_0}=p\pi$. Its Galois ratio is in $\mu_p$ and the exponent of that ratio modulo $p$ equals $\overline{\tau A-A}=\operatorname{Tr}(\lambda_t\beta)$. Indeed $(\zeta_p^j-1)/\delta\equiv j$ and $1+\delta(A+B)\equiv1$ modulo $\mathfrak m_M$. These are exactly the cocycles of the original $f_T(D)$, giving (6). As a ramification check, $\pi/X$ is a uniformizer of $M$, and for every $\tau\ne1$ its difference under $\tau$ has $M$-valuation two. The nontrivial cyclic quotient singled out by $t$ accordingly has the single ramification break one.

In the supersingular study case (1) has $A_p=0$, and (2)–(3) express the same $z_{\rm LT}$ in (6) through the original special mark, with the common differential normalization. The Weil units in both study types can therefore be used to test positive order of the original local class. Their prescribed Frobenius or Cartan action accounts for the failure of a direct identification with the fixed Pell units. Nonvanishing of the actual value on infinitely many distinct study primes is still required.

Reference for the local formal module: [J. S. Milne, *Class Field Theory*, Chapter I](https://www.jmilne.org/math/CourseNotes/CFT.pdf). For the explicit Jacobian torsor see [Flynn and Shnidman, §§2.3–3.1](https://www.cambridge.org/core/journals/journal-of-the-institute-of-mathematics-of-jussieu/article/arbitrarily-large-ptorsion-in-tateshafarevich-groups/ADBC2856EDAB8638EABC8A9ECFF466D9).
