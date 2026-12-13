# R3298 — The explicit definite quaternion order, all signed norm theta series and a 128-cusp test for the four inert native central values

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-the-explicit-definite-quaternion-order-all-signed-norm-theta-series-and-a-128-cusp-test-for-the-four-inert-native-central-values.md)。以下保留全部证明正文。

# The explicit definite quaternion order, all signed norm theta series and a 128-cusp test for the four inert native central values

Let $K=\mathbf Q(\sqrt{-3})$, $\mathcal O=\mathbf Z[\omega]$ for $\omega=(-1+\sqrt{-3})/2$, $\kappa=\chi_K$, and $E:y^2=x^3+225$. Its conductor is $N=24300=2^2 3^5 5^2$. Let $p$ be a sufficiently large split prime. Choose four distinct good $K$-inert marks $Q=\{q_1,\ldots,q_4\}$ in the [paired all-sign level raising construction](../notes/2026-12-13-the-first-two-full-congruence-depths-on-the-entire-steinberg-sign-cube-and-separation-of-its-true-branches-by-preassigned-good-inert-primes.md) at depth $a\ge2$. Put $D=\prod_{q\in Q}q$ and $L=ND$. Each sign vector $\epsilon\in\{\pm1\}^Q$ has a unique characteristic-zero native system $g_\epsilon$ in the original residual block, at its selected coefficient place of completion $\mathbf Q_p$. We label by its genuine $U_q$ values. Write $\mathfrak m_E$ for the good Hecke residual system of $E$. Denote its integral direct summand projector by $e_E$. In a finite Hecke algebra over $\mathbf Z_p$ this is the idempotent for the entire local factor. All coefficients at good primes outside $pL$ can be used to define it.

For $S\subset Q$, put $d_S=\prod_{q\in S}q$ and $\epsilon_S=\prod_{q\in S}\epsilon_q$. Write $\vartheta(z)=\sum_{u\in\mathcal O}e^{2\pi i N_K(u)z}$ and set
$$
 H_\epsilon(z)=\frac1{32}\sum_{S\subset Q}\epsilon_S\,
     \vartheta(d_S z)\vartheta(8100D z/d_S).
 \tag{1}
$$
For $J\subset\{4,25\}$ let $b_J=\prod_{b\in J}b$. A version which imposes the two old inert local signs is
$$
 H_\epsilon^*(z)=\frac1{128}\sum_{S,J}\epsilon_S(-1)^{|J|}
     \vartheta(b_Jd_S z)\vartheta(8100D z/(b_Jd_S)).
 \tag{2}
$$

**Theorem.** At the original residual maximal ideal both forms have exactly the same true projection
$$
 e_EH_\epsilon^*=e_EH_\epsilon
      =c_\epsilon\,g_\epsilon,\qquad
 c_\epsilon=\|\operatorname{pr}_{g_\epsilon}[1]\|^2
      =\frac{9\,\alpha_{g_\epsilon}}{(a_t(g_\epsilon)-1-t)^2}.
 \tag{3}
$$
Here $[1]$ is the principal class of the definite quaternionic order defined below, the projection takes the trivial $K_3^\times$ toric line, and $\alpha$ uses the [native integral toric normalization](../notes/2026-12-13-the-old-cubic-normalizer-three-integral-winding-paths-and-a-stable-positive-first-moment-for-the-native-cm-base-change-contributions.md) at a fixed auxiliary good split prime $t$. Its centering factor is a $p$-unit. The coefficient $c_\epsilon$ lies in $\mathbf Z_p$ and, with length $+\infty$ for a nontorsion Selmer dual,
$$
 v_p(c_\epsilon)=
 \ell\operatorname{Sel}(\mathbf Q,A_{g_\epsilon})+
 \ell\operatorname{Sel}(\mathbf Q,A_{g_{-\epsilon}}).
 \tag{4}
$$
In particular $\Sha(E/\mathbf Q)[p]=0$ if and only if some such four-mark menu and some two-positive two-negative sign have $e_E H_\epsilon^*\ne0\bmod p$. This equality of residual forms can be tested through index
$$
 B_*=\left\lfloor\frac{9720}{128}\,D\prod_{q\in Q}(1+q^{-1})\right\rfloor
 \tag{5}
$$
on the displayed signed space. The idempotent in (3) still depends on the level. The unlocalized form (1) already has first coefficient $3/16$ on *every* sign, irrespective of the original Selmer dimension.

One can simultaneously impose any specified invertible residue class on each $q_i$ modulo a fixed $M$, subject to compatibility with its being inert in $K$. In particular $q_i\equiv-1\bmod M$ and $D\equiv1\bmod M$ are permitted for all sufficiently large split study primes. This can be combined with the Selmer choices in the converse and any prescribed lower bound for the marks.

## The algebra, its order and the old test types

Take $B=K+Kj$ with $j^2=-D$ and $ju=\bar u j$. Its reduced norm is $N_K(u)+D N_K(v)$ on $u+vj$. At the four inert primes the parameter has odd valuation. At 3 its residue $-D$ is a nonsquare since $D\equiv1\bmod3$. At all other unramified nonsplit places it is a unit norm, and at infinity it is negative. Thus $B$ is ramified exactly at $3,Q,\infty$. In the basis $1,\omega,j,\omega j$, the trace discriminant of $\mathcal O+\mathcal O j$ has absolute value $9D^2$. Its reduced discriminant is the discriminant $3D$ of the algebra, so it is a maximal order $R^0$. Use
$$
 R=\mathcal O\oplus90\mathcal O j,\qquad
 \operatorname{nrd}(u+90v j)=N_K(u)+8100D N_K(v).
 \tag{6}
$$
It is an order of reduced discriminant $3D\cdot90^2=L$ and meets $K$ in $\mathcal O$. Its localizations at 2 and 5 are $\mathcal O_\ell+\ell R^0_\ell$, the nonsplit Cartan orders in the split matrix algebras. At 3 it is $\mathcal O_3+9R^0_3=\mathcal O_3+\mathfrak P_B^4$, with $\mathfrak P_B$ the maximal ideal of the local division order. At all remaining primes it is maximal.

Here is a check that these are the places for the toric formula for the trivial character. At an inert place and trivial character, the definite local transfer sign is determined by the parity of the conductor exponent. The exponents at 2,5 are even and those at the four Steinberg primes are odd. At infinity the transfer is definite. The global base-change root number is $+1$: for $E$ it is the product of the root numbers of a form and its CM self twist, unchanged at the old places by the original type condition and multiplied four times by $-1$ at the new inert places. At a ramified or inert old supercuspidal place an allowed local unramified twist with fixed central character does not change this assertion: at 2 and 5 it becomes trivial on the unramified quadratic field and at 3 the restricted conductor exponent is even (both original $K_3$ characters have exponent four). Hence the remaining place 3 must be division by the product of the local dichotomy signs. The local conductor four here also follows from the induction conductor formula $5=1+4$ for the ramified quadratic extension. The original-type lifts have the same inertia at these places. In particular the local base-change Euler factor at 3 is one.

The conductor-one trivial toric character has an admissible order of discriminant $L$ and full $\mathcal O$ intersection, unique locally up to $K_v^\times$ conjugacy. This is Definition 1.3 of Cai, Shu and Tian. Their Proposition 3.8 gives exactly one toric invariant line at each inert place. At the ramified place the $\mathcal O_3^\times$ invariant space can a priori have two lines. Impose the local involution given by $\varpi=\sqrt{-3}$ with eigenvalue $+1$. It normalizes $R_3$, its square is central and this projector is integral for $p>2$. Since $\varpi$ is a unit in $R_v$ at every other finite place, its local right action at 3 fixes the principal class. The full $K_3^\times$ trivial line has multiplicity one. Thus the projection of this class to the whole $g_\epsilon$ space is already on the required test line. The same argument applies to its good Hecke translates. The explicit formula used here is their general Theorem 1.10, in particular it allows $3^5\mid L$ with $3$ ramified in $K$. [Cai–Shu–Tian, Algebra & Number Theory 8 (2014), Definition 1.3, Proposition 3.8 and Theorem 1.10](https://msp.org/ant/2014/8-10/ant-v8-n10-p05-s.pdf)

For use in (2), the classical Atkin–Lehner signs at $2^2,5^2$ of $g_\epsilon$ are both $-1$. At either prime $\ell$, the original curve is a cubic twist of $y_0^2+y_0=x_0^3$, which has good reduction there. Indeed $y=15(2y_0+1)$ and $x=\sqrt[3]{900}\,x_0$. Since $v_\ell(900)=2$, inertia has order three. The unitary local parameter is induced from the unramified quadratic extension, by a character $\xi$ whose conductor is one and whose restriction to $\mathbf Q_\ell^\times$ is the unramified quadratic character. In particular $\xi(\ell)=-1$. For a conductor-zero additive character, the normalized finite Gauss sum of its unit character on $\mathbf F_{\ell^2}^\times$ is one. To check, group the sum by $\mathbf F_\ell^\times$-orbits. The trace-zero orbit contributes $(\ell-1)\xi(z)$, each other orbit has additive sum $-1$, and the sum of the multiplicative character on all orbits is zero. Thus the full sum is $\ell\xi(z)=\ell$, since $z^2\in\mathbf F_\ell^\times$ and the unit character has order three. This includes $\ell=2$. The unramified quadratic induction constant for the conductor-zero additive character is one. The local root number is consequently $\xi(\ell)=-1$, hence the same Atkin–Lehner sign. An unramified quadratic twist over $\mathbf Q_\ell$ keeps this local sign by the even conductor exponent. This checks the signs for the native type as well.

## The principal class and all sixteen exact Gram functions

Use $X=B^\times\backslash\widehat B^\times/\widehat R^\times$ and the divisor lattice $\mathbf Z[X]$ with diagonal pairing $w_x=|R_x^\times/\{\pm1\}|$. For $x=[1]$ equation (6) gives $R^\times=\mathcal O^\times$ of order six, so $w_x=3$. At $q\mid D$ write $J_q$ for right action of a division uniformizer, an involution since its square is a central idele times a unit. These involutions commute, are self-adjoint, and on the $\chi_q\circ\operatorname{nrd}$ transfer of an unramified Steinberg twist act by $\chi_q(q)=a_q(g_\epsilon)=\epsilon_q$. Write $J_S=\prod_{q\in S}J_q$ and $P_\epsilon=2^{-4}\prod_q(1+\epsilon_qJ_q)$. For $n\ge1$ prime to $L$, the exact Gram coefficient is
$$
 \langle x,T_nJ_S x\rangle=\tfrac12
 \#\{(u,v)\in\mathcal O^2:n=d_S N_K(u)+(8100D/d_S)N_K(v)\}.
 \tag{7}
$$
In fact the $x$ coefficient is represented by integral $\alpha=u_0+90vj$ of norm $nd_S$ modulo the six units. At $q\in S$ its norm has valuation one, which puts it in the local division-uniformizer coset. At $q\mid D$ outside $S$ it is a unit. At the old primes it is a unit of $R$ as its norm is a unit. At primes of $n$ the usual $T_n$ includes all sublattices of index the prescribed prime power, allowing scalar sublattices as well. These are precisely the local conditions from this norm count. Multiplication by $w_x$ gives the factor $1/2$. Reduction modulo each $q\in S$ forces $q\mid u_0$ because $K_q$ is unramified quadratic and $N_K(u_0)$ is zero modulo $q$. Substituting $u_0=d_Su$ and dividing the norm by $d_S$ proves (7).

It follows that $a_n(H_\epsilon)=\langle x,T_nP_\epsilon x\rangle$ for every such $n$. At $n=1$ the only represented subset is the empty set, giving $a_1(H_\epsilon)=3/16$. Equivalently the sixteen $J_Sx$ are pairwise orthogonal with norm squared three. For $n$ coprime to $30D$ the $S$ summand of (7) is supported on $\kappa(n)=(-1)^{|S|}$, by reduction modulo 3. Thus opposite sign packets are precisely quadratic twists on these coefficients. More generally as long as $1\le n<\min Q$ and $(n,30D)=1$ one has
$$
 a_n(H_\epsilon)=r_K(n)/32,\qquad
 a_n(H_\epsilon^*)=r_K(n)/128,\qquad
 r_K(n)=\#\{u\in\mathcal O:N_K(u)=n\}.
 \tag{8}
$$
For a nonempty proper $S$ both coefficients in (1) exceed or equal $\min Q$. For $S=Q$ and the first coordinate zero the second norm coefficient is divisible by 3. In (2) this remains true since $b_J\mid100$. If $S=\varnothing$ and the second coordinate is zero then $b_J\mid n$, forcing $J=\varnothing$. The formulas include $r_K(n)=6\sum_{d\mid n}\kappa(d)$ for $n>0$ by unique factorization of ideals.

Cai–Shu–Tian's height formula has one CM class because $\operatorname{Pic}(\mathcal O)=1$. The unit index is $u=3$, $\Sigma_D=\{3\}$ and $|\operatorname{disc}K|=3$. The omitted finite Euler factor at 3 is one by the inertia check above. With the classical unnormalized Petersson integral at level $L$, their formula therefore gives
$$
 L(g,1)L(g\otimes\kappa,1)
   =\frac{4\pi^2(g,g)_{\Gamma_0(L)}}{9\sqrt3}\,
                       \|\operatorname{pr}_{g}x\|^2.
 \tag{9}
$$
This proves the precise scalar in (3), including when the period is zero. In particular no congruence factor arising from a multiple of $q+1$ remains outside the projection.

## Exact level and local signs of the classical theta series

The binary norm theta is a weight-one form of level 3 and character $\kappa$ (equivalently use its binary even lattice with Gram matrix $\left(\begin{smallmatrix}2&-1\\-1&2\end{smallmatrix}\right)$). Every term in (1) and (2) is consequently a weight-two form of level $L$ and trivial character. For $q\mid D$, writing $\Theta_S$ for the summand of (1) before signs and scaling, one has on the *whole* Fourier series
$$
 U_q\Theta_S=\Theta_{S\triangle\{q\}},\qquad
 W_q\Theta_S=-\Theta_{S\triangle\{q\}}.
 \tag{10}
$$
For the first identity, if $q\nmid d_S$ then $q$ dividing the represented integer forces $q\mid u$ and removal of one factor of $q$ sends $d_S$ to $qd_S$. If $q\mid d_S$, the same reasoning applies to $v$. This includes indices divisible by $q$ and gives the identity at the constant term as well.

For the second identity take an exact divisor $h$ of $L$ and use a matrix $\left(\begin{smallmatrix}hA&B\\LC&hD_0\end{smallmatrix}\right)$ of determinant $h$. Suppose one binary factor has scale $k$ with $(h,3k)=1$ and $3k\mid L/h$. For $f(z)=\vartheta(kz)$, the actions on $f(z)$ and $f(hz)$ are respectively $\kappa(hD_0)\sqrt h\, f(hz)$ and $\kappa(D_0)f(z)/\sqrt h$. Indeed factor the first matrix on the right by $\operatorname{diag}(h,1)$ and, for the second action, multiply it on the left by $\operatorname{diag}(h,1)$, then remove its central factor $h$. The two determinant-one matrices belong to the required congruence subgroups. Apply this to the two independent binary factors, exactly one of whose scales contains $h$, after removing $h$ there. The combined factor is $\kappa(h)$. This gives (10) and also the two analogous exchanges for $h=4,25$ with scalar $+1$. In the latter operations on (1), the entire square moves from the second scale to the first. In particular
$$
 H_\epsilon^*=\tfrac14(1-W_4)(1-W_{25})H_\epsilon .
 \tag{11}
$$
For every term $\vartheta(Az)\vartheta(Bz)$ above, $L=3AB$. Poisson summation on the binary lattice yields $\vartheta(-1/(3z))=-i\sqrt3\,z\,\vartheta(z)$. Applying it twice proves $W_L=-1$ on each product, with no dependence on the marks. Since the seven prime-power Atkin–Lehner operators commute and their product is $W_L$ on this trivial character space, (2) is an eigenform for all seven operators. Its eigenvalues are $-1$ at $4,25$, $-\epsilon_q$ at $q\mid D$ and $-\prod_q\epsilon_q$ at $3^5$.

The form (1) satisfies all $U_q=\epsilon_q$ over characteristic zero. Any cuspidal constituent old at such a $q$ would have its $U_q$ roots solving $X^2-a_q(f)X+q=0$ for a lower-level primitive form unramified there. A root $\epsilon_q$ would force $|a_q(f)|=q+1>2\sqrt q$, impossible. Thus *every cuspidal constituent is genuinely new at every marked place*. The good residual idempotent kills all Eisenstein constituents by absolute irreducibility of $E[p]$. The old conductor of $E[p]$ at $2,3,5$ equals that of $E$ for sufficiently large $p$; at that level, old local inertia is the original type (finite inertia of prime-to-$p$ order, with no norm-$-1$ exceptional primes at that fixed level). Ordinarity at $p$ follows for a congruent weight-two form by the ordinary distinguished residual inertia. The native lifting uniqueness on the signed original residual block now implies $e_EH_\epsilon$ is a scalar multiple of the genuine normalized eigenform, including all Fourier coefficients at the bad places. There is no $q$-old translate supported on bad indices in this identity.

To identify the scalar, apply the same good Hecke operator to the signed classical series and to the definite divisor. Equation (7) identifies their resulting first coefficients and pairings, by linearity and the good Hecke product relations. This passes to $e_E$ by the finite integral Hecke algebra, or first by a rational projector on the joint characteristic-zero spectra and then by $p$-adic continuity. The same good residual block on the definite side consists only of the chosen native system on the sign in question: at $2,5$ invariance by $1+\ell M_2(\mathbf Z_\ell)$ bounds the conductor exponent by two, at 3 invariance by $1+\mathfrak P_B^4$ bounds its transfer conductor by five, and at the four division primes the maximal-order character transfers to unramified Steinberg. These bounds follow respectively from the depth-zero types and the local division-algebra conductor relation (a representation trivial on $1+\mathfrak P_B^r$ has transfer conductor at most $r+1$ for $r\ge1$). The lower bounds follow from the minimal residual level. The toric involution at 3 was imposed above. The output on divisors is therefore $\|\operatorname{pr}_{g_\epsilon} x\|^2$. This proves the first projection formula in (3), and (11) together with the two old signs proves it also after (2). Integrality follows either from this Hecke idempotent on the modular lattice or on the divisor lattice at $p>3$.

Equation (4) is now the native valuation in the earlier toric normalization. If this valuation is zero, both Selmer groups vanish. In the original residual Selmer space of dimension $s=\dim\operatorname{Sel}_p(E)$, a positive Steinberg mark can cut at most one dimension for $g_\epsilon$ and the opposite signs play this role for its twist. Thus $s\le\#\{q:\epsilon_q=+1\}$ and $s\le\#\{q:\epsilon_q=-1\}$. With four marks and the two rational points this forces $s=2$ and two marks of each sign. Conversely if $s=2$ the [simultaneous zero Selmer construction](../notes/2026-12-13-simultaneous-sharp-central-values-on-both-sides-of-the-original-cm-base-change-and-genuine-ordinary-lifts-of-zero-selmer-group-on-any-prescribed-multiquadratic-extension.md) takes exactly $2s=4$ marks, two independent residual evaluations in each of the two complementary sign blocks. Both genuine Selmer groups vanish at once, proving the converse.

## A bound using the seven Atkin–Lehner involutions

At $p\nmid6L$ the modular curve has good reduction, and the prime-to-$p$ cyclic quotient isogenies defining the Atkin–Lehner operators extend on the compactified model and preserve vanishing orders. The $128=2^7$ images of $\infty$ by the prime-power involutions are distinct geometric cusps. Indeed each exact divisor gives a cusp whose denominator has complementary valuations either zero or the full level exponent at each of the seven primes, and those denominator gcds distinguish the cusps. Their reductions remain distinct at $p\nmid L$. In weight two the degree of the modular line bundle is $[\mathrm{SL}_2(\mathbf Z):\Gamma_0(L)]/6$; here there are no elliptic stabilizer corrections to individual vanishing orders since $4,9\mid L$. Equivalently weight two gives the bundle of differentials allowing simple poles at cusps and the genus formula gives this degree. On the geometrically connected good fiber a nonzero section has a zero divisor of this degree. A simultaneous signed eigenform vanishing to order $h$ at infinity has order $h$ at each of those $128$ cusps. This gives $128h\le L\prod_{\ell\mid L}(1+\ell^{-1})/6$ and proves (5). It applies as well to arbitrary good Hecke operations on (2). One can therefore compute the residual localization in the finite Fourier coefficient realization of the signed space. Once the projector is known, its first coefficient alone suffices by (3). This bound does not limit the size of the good primes required to construct a separating Hecke operator.

There is a second exact bound on the original unsigned geometry. Its usual Sturm range in entire level $L$ ends at $\lfloor9720D\prod(1+q^{-1})\rfloor$. For sufficiently large marks this is $<24300D$. Since the first two distinct positive norms in $\mathcal O$ are $1,3$, throughout this entire range the coefficient of the principal lattice $\vartheta(z)\vartheta(8100Dz)$ is precisely
$$
 r_K(n)+6r_K(n-8100D)
$$
with $r_K(0)=1$ and $r_K(n)=0$ for $n<0$. This last short expression is specifically for the principal lattice. The other signed summands are the explicit convolutions in (1)–(2).

## Simultaneous congruence control of the four true marks

Fix $M$ independently of the study prime, and enlarge the lower bound on $p$ so $p\nmid M\phi(M)$. At each stage in the construction the prescribed Frobenius lies in a field $F$ obtained from the $p^{a+1}$-division field $F_0$ by adjoining finitely many old Selmer translations and adjoint and dual adjoint cocycles. The extension $F/F_0$ is a $p$-extension. Thus $F\cap\mathbf Q(\zeta_M)\subset F_0$ by restriction to $\operatorname{Gal}(F/F_0)$. For $E$ and large split $p$, the group of $F_0$ is the full split Cartan with the swapping element. Its commutator subgroup in the Cartan is the determinant-one diagonal group: the quotients of a diagonal element by its swapped element give every $(d,d^{-1})$. The abelianization therefore cuts out $K\mathbf Q(\mu_{p^{a+1}})$ by determinant and the quadratic component character. Its intersection with $\mathbf Q(\zeta_M)$ lies in $K$, since the full cyclotomic $p$-factor is ramified at $p$ and disjoint from $\mathbf Q(\zeta_M,K)$ there. Consequently the only compatibility is the inert quadratic restriction when $K\subset\mathbf Q(\zeta_M)$. Otherwise there is none. Prescribe the chosen unit residue class in this cyclotomic factor and the original independent translations in $F$; Chebotarev realizes their pair and allows the prime to be arbitrarily large. This applies to all temporary candidates as well as the retained marks, so the original determinant and exact-depth choices go through unchanged.

Earlier [fixed quaternionic norm shells](../notes/2026-12-08-three-finite-quaternion-norm-shells-for-the-first-digit-and-the-full-split-derivative.md) treat a derivative in a different fixed algebra. The [one-sided Artin theta series](../notes/2026-12-13-a-classical-one-sided-artin-theta-series-at-fixed-cm-elliptic-curves-gives-the-exact-native-central-value-product-on-every-tame-face.md) varies split tame characters of fixed CM forms. Here the variable is the four-prime discriminant of the definite algebra, and the class number one principal divisor gives the exact primitive central weight of each all-new native lift. The formulas above leave open proving that its $\mathfrak m_E$ projection is a unit for infinitely many $p$.
