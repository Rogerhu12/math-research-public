# R1269 — Integral high Gauss–Manin rows, full local Cartier–Hecke, and improved native normal coefficients

Session: Astra-rank2-Sha-405cb21f-20261207. The fixed curves are \(E_{\pm506}\) over \(K=\mathbf Q(\sqrt{-7})\), with their entire original units, usual Selmer groups and original \(p\)-adic coefficient field. Put \(s_\pm=\dim_{\mathbf F_p}\operatorname{Sel}_p(E_{\pm506}/\mathbf Q)\). All primes below are sufficiently large good inert primes.

The root agent has read and independently audited all three full proofs reproduced below: commits \(a450e7\), \(7571357\), and \(39eb73be\). The Ramanujan restricted power was checked against [Bianchini, Theorems 1–2 and §3.1](https://arxiv.org/pdf/2602.20109), and the canonical lift against [Tsuji, §2, Theorem 2.1 and Proposition 2.2](https://swc-math.github.io/notes/files/DLSTsuji1.pdf). The complete global determinant and the usual finite condition are precisely those of [R1262](R1262-the-entire-selmer-determinant-and-both-integral-native-coefficient-windows.md). The arguments do not replace that condition by a different higher motive.

## The new estimates

Let \(M\) be the complete weight-one mass, \(R\) the integral Gauss–Manin raising operator evaluated in the CM frame, and \(m(U)=\sum m_nU^n\) its scalar in the actual integral tame eigenparameter and Hodge frame. On both fixed sources \(m_0=0\) exactly.

For \(1\le h<p\),
\[
                 v_p(R^{h(p+1)}M)\ge s.
\tag{A}
\]
Here \(R^J M\) includes the genuine factorial of the CM Eisenstein–Kronecker evaluation. It is an integral functional on every local norm unit before evaluating the global source.

There is a further division in the conjugate native character. On the entire local \(e_{\omega_2^p}\)-module,
\[
       \lambda(v)=\frac{R^pM_v(O)}{p\,p!}
\]
is integral. The row \(p\lambda\) has zero reduction, so it kills the usual finite condition. Applying the same global determinant gives
\[
                v_p(R^pM)\ge s+1,
        \qquad v_p(m_p)\ge s .
\tag{B}
\]
No assertion is made that \(\lambda\bmod p\) itself kills the finite condition.

More generally, for each fixed \(j\ge1\), and also for \(1\le j<p-1\) within the original deformation hypotheses,
\[
 \boxed{\quad
      v_p(m_{j(p+1)})\ge s-j,\qquad
      v_p(m_{j(p+1)-1})\ge s-j+1 .
       \quad}
\tag{C}
\]
The second estimate is one power stronger than the preliminary divided-period estimate in Full proof 2; its proof using Full proof 3 is given immediately below.

The central value indexed by \(n\) has root number \((-1)^n w(E)\). Thus the genuine sign-positive candidates are \(n=j(p+1)\) on \(E_{+506}\), and \(n=j(p+1)-1\) on \(E_{-506}\). In particular \(m_{p+1,+}\notin p^3\) or \(m_{p,-}\notin p^5\) suffices for the respective whole usual primary group to vanish. Equivalently \(v_p(R^pM_-)<6\) suffices for the negative curve. Infinitely many successful study primes are still not proved.

## Proof of the stronger second half of (C)

Full proof 2 gives, uniformly on arbitrary local masses \(f(U)\),
\[
 \frac{R^nf(O)}{n!}
    =K(0)^{-n}f_n+
      \sum_{a=1}^{\lfloor n/(p+1)\rfloor}
             \gamma_{n,a} f_{n-a(p+1)},
       \qquad v_p(\gamma_{n,a})\ge-a,
\tag{D}
\]
with an integral unit \(K(0)\). It proves this using the horizontal period coordinate, the integral connection's \(n!\)-denominator bound, and the exact \(\mu_{p^2-1}\) supports of both the period and its inverse.

Take \(n=j(p+1)-1\) and multiply (D) by \(p^{j-1}\). This is an integral row on the entire native conjugate module: every \(a\) satisfies \(a\le j-1\). All terms of its reduction vanish except possibly the last, which is an integral scalar multiple of \(f_p\). By Full proof 3, \(f_p=0\bmod p\) on that entire local module, including external linear coefficients. The residual row is therefore zero. Its exact CM specialization character is \(\rho^{n+1}\bar\rho^{-n}\), whose tame reduction is \(\omega_2^p\); multiplying by the rational scalar changes no character. The original global determinant gives
\[
       p^{j-1}\frac{R^nM}{n!}\in p^s\mathcal O .
\]
For \(j=1\), (D) has no lower terms, yielding (B). For \(j>1\), induction shows that each lower term has valuation at least
\[
 (j-1-a)+\big(s-(j-a)+1\big)=s.
\]
The coefficient on \(p^{j-1}m_n\) is a unit. This gives \(v_p(m_n)\ge s-j+1\), proving the second half of (C). The first half is Full proof 2.

## Why the local division is legitimate

The proof of (B) is on all local norm units, not just on the original global mass. It requires all of the following points.

- The physical coefficient field is \(F=K_p=\mathbf Q_{p^2}\). The entire signed old divisor and its normalized function descend to the original curve over \(F\), although its individual torsion points need not be \(F\)-rational.
- The universal Coleman lift satisfies the full norm equation for the integer multiplication \([-p]\), which exists on every deformation and fixes its deformation parameters.
- Uniqueness remains true after pullback to the possibly nonsmooth cyclic-isogeny deformation ring. The mixed maximal-ideal argument uses the finite free trace and its purely inseparable special fiber; it does not assume a smooth target.
- Norm along every degree-\(p\) subgroup agrees with the quotient's actual universal lift. Summing all \(p+1\) subgroups counts each nonzero \(p\)-point once, so the full local Hecke mass is zero.
- The relative Cartier–Hecke formula is proved first by the two Tate expansions and then extended to arbitrary completed local sections. The extension uses affine approximation, finite flat trace, continuity after dividing by \(p\), and the simple Hasse zero.
- A harmless fine level \(N=p+1\) distinguishes the two Frobenius germs. It is used only for this proof and adds no level to the original unit or Selmer problem.
- Exact Teichmüller covariance makes all lower derivatives \(0\le n<p\) vanish on \(e_{\omega_2^p}\). The relative Cartier value thus reads the actual coefficient \(m_p\bmod p\), with no lower period coefficient or extra physical Frobenius ambiguity.

The full details follow. The separate factor at \(5\), all original tame marks, the exterior coefficient convention and the usual finite Kummer line remain those of the existing proofs. The source-note URLs for Tsuji are corrected below to the author seminar file actually read by the root agent.


---

## Full proof 1

## Central Gauss–Manin derivatives in the original residual characters

Let $K=\mathbf Q(\sqrt{-7})$ and use the two [complete units on the twists by $506$ and $-506$](../notes/2026-12-07-two-reciprocal-complete-sources-on-the-quadratic-twists-by-plus-and-minus-506.md). Write $M$ for either entire weight-one section $D\log\Phi(O)$ and $s=\dim_{\mathbf F_p}\operatorname{Sel}_p(E/\mathbf Q)$ for the corresponding curve. Write $\mathcal D$ for Gauss–Manin raising in the CM Hodge decomposition with the Kodaira–Spencer normalization. For every sufficiently large good inert $p$ and $1\le h<p$ one has
$$
 v_p(\mathcal D^{h(p+1)}M)\ \ge s .
 \tag{1}
$$
In (1) it is the indicated derivative, including the factorial in the complex Eisenstein–Kronecker evaluation, which is normalized integrally. A valuation less than four on the positive curve suffices for the vanishing of the entire usual $p$-primary group, by parity and the Cassels pairing as in [R1252](../results/R1252-an-exact-selmer-bound-from-the-native-tame-coordinates.md). The true root number on the negative curve forces these even-index complex central values to vanish. Its odd-index derivatives at $h(p+1)-1$ belong to the conjugate character. The undivided row in that character has zero reduction. On both sources the first division at index $p$ admits the global computation below. No frequency estimate over $p$ is asserted.

### The integral differential operator on every local norm unit

Fix a symplectic de Rham basis $(\omega,\eta)$ with $\omega$ in the Hodge line and $\eta$ in the complementary CM eigenline at the fixed elliptic curve. On the space of such enhanced bases, the Ramanujan vector field $R$ has $\nabla_R\omega=\eta$ and $\nabla_R\eta=0$. Choose the symplectic pairing and the Kodaira–Spencer identification consistently with these equalities. Changing their common normalization by any fixed algebraic unit just changes unit factors in (1). To see the integral construction, a tangent in the base gives $\nabla\omega\bmod\omega$ by Kodaira–Spencer, an isomorphism. Choose its unique horizontal component making this reduction $\eta\bmod\omega$. The two vertical frame components then fix the $\omega$ component of $\nabla\omega$ and the $\omega$ component of $\nabla\eta$. Horizontality of the symplectic pairing fixes the remaining component. This defines the integral derivation away from $2,3$ on the enhanced moduli space, including its tame étale level covers and completions.

By [Tsuji, Proposition 2.2](https://swc-math.github.io/notes/files/DLSTsuji1.pdf), every norm-compatible local unit has its canonical integral universal Coleman lift. Its logarithmic derivative at the identity, evaluated in the current invariant differential, is a regular formal weight-one Hodge section, independent of the choice of the complementary frame. Therefore $R^J$ of that section is integral for all $J$. In characteristic zero the formal integral curve of $R$ has horizontal second vector and first vector $\omega(0)+z\eta(0)$ in a flat basis. Evaluation of its ordinary $J$th derivative is precisely iterated Gauss–Manin projection with that horizontal complement and Kodaira–Spencer. This proves the identification with $\mathcal D^J$ without dividing any operator by $J!$. All equalities hold on the integral source by torsion-freeness. As in the [first two Gauss–Manin rows](../notes/2026-12-07-the-higher-cm-selmer-line-and-the-complete-gauss-manin-reduction-of-both-windows.md), CM isogeny functoriality on the universal lift gives wild specialization character $\rho^{1+J}\bar\rho^{-J}$ on untwisted units. Indeed an isogeny rescales the frame by the two CM eigenvalues and the base tangent by their ratio. The same norm normalization and fixed factor $\pm(25+5)/2$ apply to the complete original source.

### The restricted power in characteristic $p$

Here is a direct proof of the restricted-power formula, also obtained in [F. Bianchini, Theorems 1 and 2](https://arxiv.org/pdf/2602.20109). In the classical enhanced coordinates $(e_2,e_4,e_6)$ the derivation sends the three coordinates to $(e_2^2-e_4)/12$, $(e_2e_4-e_6)/3$ and $(e_2e_6-e_4^2)/2$. Put $F=-12\partial_{e_2}$ and let $H$ be the Euler derivation for their weights. Direct differentiation gives $[R,F]=H$ and $[H,R]=2R$. In characteristic $p\ge5$ it follows that $[F,R^p]=0$. Therefore every nonconstant $e_2$-degree of $R^p(e_i)$ is a multiple of $p$. For $i=4,6$ its potential highest $e_2^p$ coefficient contains the product of $p$ successive integers, divided by $12^p$. This follows by iterating the weight contribution and $R(e_2)$ on the highest $e_2$ term. For $i=2$ the $e_2^{p+1}$ coefficient vanishes likewise, and an $e_2^p$ term would require a weight-two polynomial in $e_4,e_6$. Thus all three are holomorphic polynomials. Put $A=E_{p-1}$ and $B=E_{p+1}$ reduced modulo $p$. The same-weight $q$-expansion principle, $\theta^p=\theta$ on $q$-series, $A(q)=1$, and $B(q)=E_2(q)$ now yield
$$
 R^p(e_2,e_4,e_6)=
 \left((B^2-e_4A^2)/12,\ A(e_4B-e_6A)/3,\ A(e_6B-e_4^2A)/2\right).
$$
At $A=0$ this gives $R^p=-uF$, where $u=(B/12)^2$ is a unit. Indeed the Hasse invariant has simple zeros on the smooth modular stack, Kodaira–Spencer identifies the transverse direction and the Serre derivative of $A$ is $B/12$ in this normalization. The formula extends to étale covers and formal completions by uniqueness of the extended continuous derivation. Since $FA=FB=0$, the supersingular ideal is preserved by $R^p$ and $Fu=0$. For any formal holomorphic weight-$k$ section $G$ one has $FG=0$ and $FR^jG=-j(k+j-1)R^{j-1}G$. Consequently at a supersingular point
$$
 R^{np+j}G=u^n(j)_{\underline n}(k+j-1)_{\underline n}R^{j-n}G
 \quad (0\le n\le j<p),
 \tag{2}
$$
and the left side is zero for $n>j$ when $j<p$. The products in (2) are falling factorials.

For $G=M_u$ the mass of an arbitrary integral local unit, take $k=1$ and $j=n=h$. Its row reduces to $u^h(h!)^2 M_u$. At $J=h(p+1)$ the inertia character $\omega^{1+(1-p)J}$ is exactly $\omega$ and the unramified residual ratio is trivial on the global CM division representation, since $\bar\rho\bmod p=\rho^p\bmod p$. The residual mass functional kills the usual finite local classes by [R1262](../results/R1262-the-entire-selmer-determinant-and-both-integral-native-coefficient-windows.md). Append the integral row to that result's same global two-term matrix in this character. Its reduction has a kernel of dimension at least $s$, so its determinant is in $p^s$. The genuine specialized complete unit gives (1). Taking $j=h-1,n=h$ proves the asserted zero reduction on conjugate inertia. Taking $j=n+r$ instead, with $r=2$ or $3$, gives unit rows on the corresponding original mass by [the exact contact orders](../results/R1261-exact-normal-orders-and-the-original-third-and-fourth-transverse-units.md) after excluding finitely many primes for each fixed $n$. Their tame characters are $\omega^{1+(1-p)r}$. Those units measure the higher central motives, and give no bound for the usual elliptic-curve Selmer group.

### The first divided value at the negative index $p$

This paragraph computes only the original fixed algebraic Eisenstein mass, without identifying a divided row on arbitrary norm units. Use the fixed quartic and its parameter $t=a-a_0$. In a flat frame write its differential as $A_1(t)\omega_0+B_1(t)\eta_0$, with $A_1(0)=1$, $B_1(0)=0$. Rescale the local parameter or second basis vector by a fixed nonzero constant so that $B_1'(0)=1$. Set $W=B_1'A_1-B_1A_1'$. The de Rham pairing identifies $W\,dt$ with Kodaira–Spencer of $\omega^2$, up to this same fixed normalization. In the normalized horizontal coordinate $w=B_1/A_1$ the section evaluates to $A_1 M$; hence the residue change of parameter gives
$$
 R^pM/p! =[t^p] M(t) A_1(t)^p(t/B_1(t))^{p+1} W(t)
$$
up to the fixed frame normalization raised to the indicated degree. Write $\mathscr H$ for the quartic Hasse polynomial. The Picard–Fuchs equation $\Delta B_1''+2a B_1'+B_1/4=0$ is also satisfied modulo $p$ by $\mathscr H$, by the degree-$(p-1)/2$ Legendre equation. Its zero at $a_0$ is simple. Power-series uniqueness up to degree $p-1$ yields $B_1(t)\equiv \mathscr H(t)/\mathscr H'(0)$ within that range. The fixed mass vanishes to order at least two, so only coefficients of $A_1$ and $t/B_1$ through degree $p-2$ are needed. All are integral by the same ordinary-point differential recurrence. Since their Frobenius powers are constant to this order, the readout modulo $p$ is a unit times the coefficient of degree $p-1$ of $MW/\mathscr H$. That coefficient is the physical $p$th power of the value of Cartier on the differential $M\,\mathrm{KS}(\omega^2)/\mathscr H$ at this point.

For completeness this Cartier readout vanishes. The displayed input transforms by $v^p$ under $\omega\mapsto v\omega$. Its Cartier image divided by $\mathrm{KS}(\omega^2)$ therefore gives a meromorphic weight-one section. In the Tate frame $\mathrm{KS}(\omega^2)=dq/q$ and $\mathscr H=1$, so its expansion is the index-$p$ coefficient-extraction operator on the original $q$-series, with inverse physical Frobenius on the scalar coefficients. The weight-one Hecke identity $U_pM=T_pM-\langle p\rangle V_pM$ shows, by the $q$-expansion principle after clearing the Hasse denominator, that up to coefficient Frobenius this section is $T_pM-(\langle p\rangle M)^{(p)}/\mathscr H$. Here the Frobenius-pullback modular form includes the matching scalar twist; this convention leaves its vanishing at a conjugate original point unchanged. The second summand vanishes at our point because the original mass vanishes there to order at least two. To compute the first summand, let $E_{1,T}$ be the weight-one completed zeta evaluated at the original flat mark. For each cyclic subgroup $C\subset E[p]$ its evaluation on the quotient is $\sum_{S\in C}E_{1,T+S}$ in the pullback frame, by the completed zeta distribution formula. Summing over all $p+1$ subgroups counts $S=O$ with excess multiplicity $p$ and the complete sum over $E[p]$ is $pE_{1,pT}$. Thus the normalized Hecke operator is $E_{1,T}+E_{1,pT}$, with an inverse diamond convention only permuting the second mark by $p^{-1}$. Multiplication by $p$ scales the complete signed old weights by their finite character on $p$, so $T_p M$ vanishes at the point as well. In particular $R^p M$ belongs to $p^2$ at every sufficiently large inert prime. Higher divisibility here still involves the full original mass.


---

## Full proof 2

## Integral divided period rows on the two native classes of the normal mass

On each of $E_{+506},E_{-506}$ let $s=\dim_{\mathbf F_p}\operatorname{Sel}_p(E/\mathbf Q)$ as in [R1262](../results/R1262-the-entire-selmer-determinant-and-both-integral-native-coefficient-windows.md). Take a sufficiently large good inert $p$. Use the [integral tame eigenparameter and Hodge frame](../notes/2026-12-07-separating-the-native-normal-jets-by-integral-p-typical-coordinates.md) of the formal deformation of the original marked elliptic curve. Write $e$ for that frame, $U$ for that parameter, and $m(U)e$ for the original weight-one mass of its complete marked unit. Thus $m(U)=\sum_{n\ge0}m_nU^n$ and $m_0=0$ in characteristic zero on both curves. Normalize $v(p)=1$. For each fixed $a\ge1$ and all sufficiently large inert $p$,
$$
        v(m_{a(p+1)})\ge s-a,\qquad
        v(m_{a(p+1)-1})\ge s-a.                                    \tag{1}
$$
The statement with arbitrary $1\le a<p-1$ holds wherever the original integral Selmer and deformation hypotheses hold. These bounds give integral precision for the [two earlier residue-class tests](../notes/2026-12-07-two-residue-classes-of-the-actual-normal-mass-from-the-full-wild-selmer-bound.md). Both estimates can be used without identifying the reduction of a divided Hecke operator on the entire local module.

### Horizontal period coordinate and its denominators

Work over the unramified coefficient ring $\mathcal O$. Let $E_0,F_0$ be a horizontal basis of the rank-two de Rham module over $\operatorname{Frac}(\mathcal O)[[U]]$, obtained from the CM Hodge and complementary eigenvectors at zero, integrally symplectically normalized. Write
$$
 e=A(U)E_0+B(U)F_0,\qquad A(0)=1,\ B(0)=0,\qquad \tau=B/A .
$$
The horizontal complement in the CM raising operator is generated by $F_0$. With its polarization normalization the Kodaira–Spencer factor is $K(U)dU=A(U)^2\,d\tau$, after choosing the sign of $F_0$ consistently. In particular $K(0)=\tau'(0)$ is a unit. As $\mu_{p^2-1}$ acts on $U$ by $t/\bar t$, on the two horizontal basis vectors by $t,\bar t$, and on $e$ by $t$, the series $A$ and $\tau/U$ have support in degrees divisible by $p+1$. The varying-frame statement follows by functoriality of horizontal continuation. The old prime-to-$p$ marks are transported by the CRT isogenies used in the linked eigenframe construction.

In a local integral trivialization the Gauss–Manin connection is a matrix over $\mathcal O[[U]]\,dU$. The matrix giving the coordinates of an integral frame in the horizontal basis, and its inverse, have $n$th Taylor coefficient with denominator dividing $n!$: this follows by differentiating the first-order matrix equation repeatedly at zero, or by the product rule on exponential-generating coefficients. The same bound holds for $A_n,B_n$. For $0\le i<p-1$ it follows that the coefficients of degree $i(p+1)$ in $A$ and $B/U$ have valuation at least $-i$, since $\lfloor (1+i(p+1))/p\rfloor=i$ in that range. Within this range the bound of at most $i$ powers of $p$ in degree $i(p+1)$ is preserved by products and by inversion of unit series. Hence it holds for $\tau/U$. It also holds for $U(\tau)/\tau$: solve the unit-leading compositional inverse degree by degree, observing that each product of coefficients contributing to degree $i(p+1)$ has total index at most $i$. The leading scalar of every inversion is a unit.

For an arbitrary scalar $f(U)$ of Hodge weight $w$, the projected connection is $df+wf\,dA/A$. Therefore
$$
 \frac{\mathrm{GM}^{n} f(0)}{n!}
       =[\tau^n]A(U(\tau))^w f(U(\tau)).                            \tag{2}
$$
Indeed the step taking weight $w$ to weight $w+2$ becomes ordinary differentiation with respect to $\tau$ after multiplication by $A^w$ and $A^{w+2}$ on the two sides. Since $A(0)=1$, iteration proves (2).

For weight one and $n=a(p+1)$ or $a(p+1)-1$, (2) expresses the divided value as
$$
 K(0)^{-n} f_n+
 \sum_{1\le i\le\lfloor n/(p+1)\rfloor}\gamma_{n,i}
                   f_{n-i(p+1)},\qquad v(\gamma_{n,i})\ge-i.        \tag{3}
$$
This estimate is uniform on all input series. In fact the contribution of $f_h$ is the coefficient of $\tau^{n-h}$ in the product $A(U(\tau))(U(\tau)/\tau)^h$. The integral denominator calculation above applies, and the support restricts $n-h$ to multiples of $p+1$.

### The two integral Selmer rows

For any local norm-compatible unit, [Tsuji, Proposition 5.2, seminar version Proposition 2.2](https://swc-math.github.io/notes/files/DLSTsuji1.pdf), gives an integral universal Coleman lift $\mathfrak F(U,Y)$. Its centered mass in the normalized coordinate is $(\partial_Y\mathfrak F/\mathfrak F)(U,0)\in\mathcal O[[U]]$. The divided values above thus define continuous linear functionals on the entire local norm-unit module after multiplying by $p^a$. This follows from (3), and requires no special property of the global input. Covariance of (2) at the CM center gives full character $\rho^{n+1}\bar\rho^{-n}$. Its residual tame character is $\omega$ for $n=a(p+1)$ and $\omega^p$ for $n=a(p+1)-1$.

For $n=a(p+1)$ the reduction of $p^a$ times (3) contains only a scalar multiple of $f_0$, by the denominator bound. This vanishes on the native residual finite Kummer line by R1262. For $n=a(p+1)-1$ all indices satisfy $i\le a-1$, so multiplication by $p^a$ makes the residual functional zero on the entire local module. The integral functional in each case gives an appended row after twisting by its full weight, since the two wild characters are congruent at residual augmentation. The determinant and finite-kernel argument of R1262 imply
$$
 p^a\,\mathrm{GM}^{n}m(0)/n!\in p^s\mathcal O.
$$
Here the actual old unit is Tsuji's canonical lift: the étale marked divisor transports under the universal isogeny, and its norm factor is determined at the origin by pairing opposite kernel points. Finite smoothing is by an invertible Iwasawa factor in these native components.

For the first class use $m_0=0$, and then induct on $a$ in (3). For $i<a$ the product $p^a\gamma_{n,i}m_{n-i(p+1)}$ lies in $p^s$ since the two factors have lower valuations $a-i$ and $s-(a-i)$. The case $i=a$ is zero. For the second class the same induction uses only $i\le a-1$. The coefficient on $p^am_n$ is a unit. This proves (1).

In particular for $a=1$ the row at $n=p$ before multiplication by $p$ is already integral and equals $K(0)^{-p}f_p$ on every local unit. In $p$ successive raising steps a connection term of order $U^p$ has at most $p-1$ subsequent differentiations, so it cannot affect the constant term. The first $K(U)-K(0)$ term has order $p+1$ and also contributes zero. At $n=p+1$ put $\beta=d\log A/dU=\beta_p U^p+\cdots$. Then the exact row is
$$
 \frac{\mathrm{GM}^{p+1}f(0)}{(p+1)!}
  =K(0)^{-p-1}
       \left(f_{p+1}+\frac{\beta_p}{p+1}f_0\right).
$$
Only the first raising step can insert the order-$p$ connection term and still allow $p$ differentiations. One has $p\beta_p\in\mathcal O$ by the same horizontal denominator bound. On the actual mass the correction is zero. Thus for a hypothetical infinite whole primary group, both $m_p$ and $m_{p+1}$ have valuation at least three on the positive curve and at least four on the negative curve. The [Igusa Cartier formula](../notes/2026-12-07-the-complete-igusa-logarithm-and-cartier-law-for-the-two-minus-seven-masses.md) already forces $m_p=0\bmod p$ on both curves.

By the CM evaluation formula of [Tsuji, Theorem 1.4 and Proposition 1.7](https://swc-math.github.io/notes/files/DLSTsuji1.pdf), the undivided covariant value for weight $n$ measures the central value $L(\psi^{2n+1},n+1)$ with its original algebraic period, factorial and smoothing normalization. The root number is $(-1)^n$ times the root number of the original elliptic character. Indeed every odd power has the same finite quadratic residue character and conductor $\mathfrak f=2024\delta$, with $\delta^2=-7$. A generator of $\mathfrak f\mathfrak d_K$ may be chosen real because this ideal is generated by $2024\delta^2$. The finite epsilon-factor Gauss sum is unchanged, including the unramified angular factor on that generator; the complex archimedean phase changes by $i^{2n}=(-1)^n$. The original signs are positive and negative, respectively, as in the fixed contact calculation. It follows that the $n=p$ special value has sign $+$ for $E_{-506}$, while the $n=p+1$ value has sign $+$ for $E_{+506}$. A central value with sign $+$ still needs its actual $p$-adic valuation. Formula (1) by itself does not establish infinitely many finite usual primary groups.


---

## Full proof 3

## A divided central derivative on the entire local unit module at an inert prime

Continue with the two [fixed twists by $506$ and $-506$](../notes/2026-12-07-two-reciprocal-complete-sources-on-the-quadratic-twists-by-plus-and-minus-506.md) over $K=\mathbf Q(\sqrt{-7})$. Write $F=K_p$ for a sufficiently large good inert prime, $k=\mathbf F_{p^2}$, $\omega_2$ for the character of $\Delta=\mu_{p^2-1}$ on the original CM Tate line, and $s=\dim_{\mathbf F_p}\operatorname{Sel}_p(E/\mathbf Q)$. Write $R$ for the integral [Gauss–Manin derivation on the space of symplectic de Rham frames](../notes/2026-12-07-central-gauss-manin-derivatives-in-the-original-residual-characters.md), evaluated in the CM frame. For either complete original weight-one Eisenstein mass $M$ one has
$$
 v_p(R^pM)\ \ge s+1 .
 \tag{1}
$$
The root number at this odd derivative makes it an actual central test on the negative twist. In particular a valuation less than six there implies that the usual $p$-primary Tate–Shafarevich group vanishes. Here the group is the usual one for the elliptic curve over $\mathbf Q$, at a prime of supersingular reduction. As in the previous note the normalized algebraic readout is the derivative in its CM frame, where its factorial is included. No estimate on the number of successful primes is deduced.

### Integral local functions and degree-$p$ isogenies

Use each curve on its original rational model. Frobenius squared on its special elliptic curve is $[-p]$, since the trace at a good inert prime is zero. Thus $[-p]$ reduces to a purely inseparable map of degree $p^2$. The complete local extension generated by the $p$-power division points is the totally ramified Lubin–Tate extension of $F$. On its full local unit module the physical unramified coefficient base in [Tsuji, §2, Theorem 2.1 and Proposition 2.2](https://swc-math.github.io/notes/files/DLSTsuji1.pdf) is $F$ itself. A local unit $v$ has a canonical integral Coleman lift $f$ to the universal deformation, satisfying $\operatorname{Norm}_{[-p]}f=f$. The multiplication $[-p]$ exists on every deformation over its own base and fixes its deformation parameters. If a larger unramified ring of coefficients is used explicitly, Tsuji's norm instead includes its arithmetic $p^2$-Frobenius. External tensor coefficients in $\mathcal O_F$ can be added linearly after taking logarithmic derivatives.

We need uniqueness after base change to the space of cyclic subgroups, where the complete local ring need not be smooth. The following proof gives this independently. Let $A$ be any complete Noetherian local deformation ring at this special elliptic curve, with maximal ideal $\mathfrak m$. On formal group coordinates, $B=A[[T]]$ is finite free of rank $p^2$ over $S=[-p]^*A[[T]]$, by Weierstrass preparation. Suppose two norm-compatible lifts have the same reduction to the residue field. If their quotient is $1+b$ with $b\in\mathfrak m^nB$, $n\ge1$, then its norm is $1+\mathrm{Tr}_{B/S}(b)$ modulo $\mathfrak m^{n+1}S$, by expansion of the determinant. Write $b=\sum c_i b_i$ for generators $c_i$ of $\mathfrak m^n$ over $A$. The trace of every $b_i$ is zero modulo $\mathfrak m$, because finite free trace commutes with reduction and the special fiber field extension $k((T))/k((T^{p^2}))$ is purely inseparable. Hence $\mathrm{Tr}(b)\in\mathfrak m^{n+1}S$. Norm compatibility and induction show that the quotient is one. This proof applies also with an invertible arithmetic automorphism on the coefficient ring preserving $\mathfrak m$. We use existence from the smooth universal deformation by pullback; only uniqueness is needed on the subgroup space.

Let $\varphi$ denote physical $p$-power Frobenius on the residue coefficients, with its order-two unramified lift on $\mathcal O_F$. For a formal unit $v$, the local unit denoted by $v^\varphi$ is obtained by conjugating its Coleman coefficients in a model over $\mathbf Z_p$; on the special fiber its series is obtained by applying $\varphi$ coefficientwise. On the formal neighborhood of the cyclic degree-$p$ isogeny $E\longrightarrow E/C$, the norm $\operatorname{Norm}_C f_v$ and the pullback from the quotient deformation of $f_{v^\varphi}$ are norm-compatible for $[-p]$, by transitivity of finite flat norms in the multiplication-isogeny square. On the special fiber the unique subgroup is the kernel of relative Frobenius. The norm of $g(T)$ for this map is $g(T)^p$ written in the target parameter $T^p$, hence it conjugates exactly these coefficients. The two lifts are therefore identical by the preceding argument. A fixed sign or isomorphism used to identify the special target is transported on both functions.

Write $M_v=D\log f_v(O)$ as a differential-valued section, before choosing a frame. On an auxiliary fine modular curve take the customary weight-one operator given by $p^{-1}$ times the trace of the pullback of invariant differentials along the universal degree-$p$ isogeny. Apply it to the quotient sections just obtained. In the generic fiber the identity on each isogeny implies
$$
 p\,T_pM_{v^\varphi}
 =pM_v+D\log\left(\prod_{S\in E[p]}f_v(P+S)\right)_{P=O}
 =pM_v-pM_v=0.
 \tag{2}
$$
Indeed all nonzero points occur once in the $p+1$ cyclic subgroups and $O$ occurs with excess multiplicity $p$. The complete product is the pullback by $[-p]$ of its norm. This gives the minus sign in (2). The source and target in (2) are formal neighborhoods, and the target section is evaluated using its actual isogeny marking. With an extra physical unramified coefficient extension the difference would be $p(M_v-M_{\sigma v})$, with consistent Frobenius conventions; one cannot simply set $\sigma=1$ in that extension.

### The local Cartier identity on a modular curve

Give the curve a prime-to-$p$ fine $\Gamma_1(N)$ level, where this auxiliary level is used solely for the local computation. One can take $N=p+1$. On $E[N]$ the absolute Frobenius squared then equals $[-p]=1$. Choose a primitive $P$ such that its Frobenius image is neither $P$ nor $-P$: if every primitive vector were an eigenvector with eigenvalue $\pm1$, applying this to a basis and its sum would force a common scalar $\pm1$, whose trace $\pm2$ differs from the trace zero modulo $p+1$. The two points $(E,P)$ and $(E,\mathrm{Fr}(P))$ on the fine curve are distinct and defined over $k$; the only geometric automorphisms of the fixed elliptic curve are $\pm1$ for all sufficiently large primes. Their formal deformations have the same underlying Lubin–Tate deformation as before. The choice of auxiliary level changes no original local unit, global curve, or Selmer condition. Write $d_p$ for the diamond map $T\mapsto pT$, $F_X$ for the $k$-linear relative Frobenius with its target identified by the $\mathbf F_p$-model, and $\mathscr H$ for the Hasse invariant. For a weight-one section $V$ define
$$
 \mathcal C(V)=C_{\rm rel}\!\left(V_\xi\,\mathrm{KS}(\xi^2)/\mathscr H_\xi\right)/\mathrm{KS}(\xi^2).
$$
Here $\xi$ is a local Hodge frame and the output is in the corresponding frame on the Frobenius twist. Changing $\xi$ to $v\xi$ multiplies the input differential by $v^p$, so its Cartier image gives a well-defined meromorphic weight-one section. Normalize $\mathrm{KS}$ in the Tate frame to $dq/q$. For a global weakly holomorphic weight-one modular form integral away from the cusps, the identity in characteristic $p$ is
$$
 T_p V=d_p^*\mathcal C(V)+F_X^*V/\mathscr H.
 \tag{3}
$$
At a Tate cusp marked by a primitive $\zeta_N$, with coefficients $b_n(V;\zeta_N)$, the first term has coefficients $b_{pn}(V;\zeta_N)$, since the relative Cartier output of this expansion is at the cusp $\zeta_N^p$. The second contributes $b_{n/p}(V;\zeta_N^p)$ when $p\mid n$ and zero otherwise. These are the two terms of the weight-one Hecke formula, valid also for finite principal parts at cusps. On clearing the Hasse denominator the $q$-expansion principle proves (3). Using an auxiliary full level after base change yields the same identity with the corresponding diamond labels.

The identity holds for sections of the relevant completed local rings. To see this, include the finitely many supersingular target points in (3). On the affine smooth modular curve with the cusps removed, the invertible sheaf of weight one has global sections surjecting on any prescribed finite quotient by powers of the maximal ideals at those points, by exactness of sections on an affine scheme. Equivalently one can allow sufficiently many cusp poles on the compactification and use Riemann–Roch. This works for integral mixed-characteristic approximations over the Witt ring of a finite field containing the auxiliary labels. The degeneracy maps on the integral cyclic-subgroup space are finite flat here; on the supersingular closed fiber the cyclic subgroup is unique. On the relevant completions the radicals of the two pulled-back base ideals are the maximal ideals of the finitely many neighborhoods above them. Hence an error of order $n$ at the target pulls back to an error of arbitrarily large order with respect to the source ideal as $n\to\infty$. Multiplication by the isogeny differential and finite flat trace preserve the resulting powers of the source ideal. Division by $p$ loses at most one maximal-ideal order at the smooth source, since in $W[[t]]$ the initial form of $p$ is a nonzero divisor on the associated graded ring. For integral weakly holomorphic sections the normalized trace is integral: its numerator is divisible by $p$ at the generic point of each special-fiber component by its integral $q$-expansion, and smoothness gives integrality off the cusps. This also proves integrality and continuity for the completed limit. On the right of (3) coefficient extraction by Cartier is continuous on formal Laurent series with bounded pole order; at a supersingular point before applying Cartier the Hasse denominator has only a simple zero. These observations prove (3) on arbitrary integral local sections by passage to the limit, including at a point where its two meromorphic terms separately extend regularly.

### Dividing the original row and returning to usual Selmer

Project now to $e_{\omega_2^p}$ in the usual integral local module tensored over $\mathbf Z_p$ with $\mathcal O_F$. For $0\le j<p$ the exact Teichmüller character of $R^jM_v(O)$ is $\omega_2^{\,1+(1-p)j}$. None equals $\omega_2^p$, so all these derivatives vanish in characteristic zero on this projector, by isogeny equivariance of the canonical lifts. As Kodaira–Spencer is nonzero at the fixed point, the local mass in any integral base parameter $t$ centered there has order at least $p$. Consequently $R^pM_v/p!$ is an integral unit multiple of $[t^p]M_v$; there are no lower Taylor terms for a denominator of a period to multiply. Reduction of this last coefficient is, up to a nonzero frame scalar, the value of $\mathcal C(M_v)$ at the relative Frobenius of the marked point: the simple zero of $\mathscr H$ makes $V_\xi\mathrm{KS}(\xi^2)/\mathscr H_\xi$ start in degree $p-1$.

Write $y$ for that original marked special point. Take $x=d_p^{-1}F_X(y)$, so $d_p x=F_X(y)$ and $F_X(x)=d_{-1}y$, since Frobenius squared on the fixed curve acts by $[-p]$. The latter point has the same underlying curve and marking up to the isomorphism $[-1]$. Transport the given local unit and its section under this isomorphism. In (3) the Frobenius-pullback term has zero value at $x$, by the at-least-$p$ order at its target. The left side has zero value by (2), applying it to the physical inverse conjugate which gives the specified target function. Thus $\mathcal C(M_v)(F_X(y))=0$. Equivalently, in a tame eigenparameter $U$ with $\mathscr H=U$ times a unit and $\mathrm{KS}(\xi^2)=K(U)dU$, the degree-$p-1$ input of Cartier is $K(0)(\mathscr H/U)(0)^{-1}[U^p]M_v$. The terms below degree $p$ of $M_v$ vanish exactly. This coordinate extraction gives the same zero as the framed relative Cartier calculation. External coefficients are handled linearly before this relative Cartier readout. We have proved that
$$
 \lambda(v)=\frac{R^pM_v(O)}{p\,p!}
$$
is an integral row on the entire $e_{\omega_2^p}$ component. It has the same specialization character $\rho^{p+1}\bar\rho^{-p}$ as its undivided row. Its first divided multiple $p\lambda$ reduces to zero and hence kills the usual finite condition, with no claim that the further divided $\lambda\bmod p$ has that property.

Finally apply [the original characterwise global determinant of R1262](../results/R1262-the-entire-selmer-determinant-and-both-integral-native-coefficient-windows.md) with the integral row $p\lambda$; its specialization has residual character $\bar\rho$ since $\rho^p\bmod p=\bar\rho\bmod p$. The usual residual kernel has dimension at least $s$. Therefore its value $R^pM/p!$ on the original complete smoothed elliptic unit lies in $p^s$; $v_p(p!)=1$ gives (1). Equivalently the integral $\lambda$ on that source belongs to $p^{s-1}$. The factor at $5$ remains $\pm15$, a unit for the primes in question.

To check the physical coefficient field of this application, on each original twist the full signed divisor is fixed by $G_K$: the conductor marking transforms by $v\mapsto\chi(v)v$, and its sign is preserved since $\chi(-1)=-1$. Rigidification by $\Phi(O)=1$ descends the function to $K(E)$. At the inert completion the arithmetic $p^2$-Frobenius on individual tame marks acts by $[-p]$, with $\chi(-p)=1$: the quadratic factor on the rational norm $p^2$ is one and the conductor-$\sqrt{-7}$ factor has sign $-1$ on the inert $p$. The full signed old marking, carried as a sum of all flat torsion sections, descends to the $F$-deformation; $[-p]$ preserves its divisor, and the norm scalar at $O$ is fixed by pairing all opposite points of odd order. The same holds for the $5$-smoothed combination. This justifies applying the local proof over $F$ to each full original source. No identification of individual old marks with $F$-rational points is used.
