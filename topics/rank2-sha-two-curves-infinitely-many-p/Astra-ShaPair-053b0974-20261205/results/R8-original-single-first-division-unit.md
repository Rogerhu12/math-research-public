# A single first-division Robert unit tests the original CLS fourth divisibility

**Proved intermediate result.** For either fixed rank-two curve $E_d:y^2=x^3-d^2x$, $d=137,219$, we identify the original CLS divisibility at every sufficiently large split study prime with the depth of one non-torsion algebraic number in a local unit group. Its frequency of avoiding the specified depth remains open.

Use [the first-division moments](R6-first-division-moment-formula.md) and [the minimum Robert unit, (3), (8)](https://github.com/Rogerhu12/math-research-public/blob/119d0638ea05bfd790c5c394cc003e88db9a684e/topics/rank2-sha-two-curves-infinitely-many-p/Astra-ShaPair-4ec5e805-20261203/results/R6-one-fixed-rational-coleman-unit-and-minimum-mellin-order.md). Put $I=\mathbf Q(i)$, $\lambda=(1+i)^3$ and let $\beta$ generate the real periods of $dx/(2y)$ on $E_1$. The full marking is $P_b=\beta(1+\bar\lambda b)/(d\bar\lambda)$, $\gamma_b=(N(1+\bar\lambda b)/d)$ for $b\in\mathbf Z[i]/d$, omitting zero weights. The meromorphic function $R=R_d$ over $I(\sqrt d)$ satisfies
$$
 R(O)=1,\qquad R(-Z)=R(Z)^{-1},\qquad
 f(Z)=\partial\log R(Z)=2\sum_b\gamma_b\,(y/x)(P_b+Z).
$$
Here $\partial$ is dual to $dx/(2y)$. The equality $f(O)=0$ for both curves follows from $L(E_d,1)=0$ and its complete weight-one marking in [R4](../../Astra-2Sha-a091f83b-20261203/results/R4-all-prime-third-digit-from-the-same-series.md).

Fix a sufficiently large split $p=\pi\bar\pi$, at the place where the primary $\pi$ is the connected ordinary isogeny. Take the R6 ordinary isomorphism $\iota:\widehat{\mathbf G}_m\to\widehat E_1$ with differential $\Omega_1\,dX/(1+X)$, for a unit $\Omega_1$ in the completed unramified coefficient ring. Write $\omega:\mathbf F_p^\times\to\mu_{p-1}\subset\mathbf Z_p^\times$, choose primitive $\zeta=\zeta_p$, put $\varpi=\zeta-1$, $T=\iota(\varpi)$ and $m=p-1$. In the completion $L$ of $I(E_1[8d],E_1[\pi],\zeta)$ at this place write $U^a=1+\varpi^a\mathcal O_L$. Its ramification index is $m$. The old field is unramified at these large primes, $\zeta$ already gives index $m$, and $\iota$ puts every $\pi$-division point in the compositum of the completed maximal unramified extension with $\mathbf Q_p(\zeta)$. This compositum has value group $m^{-1}\mathbf Z$.

For any integers $b_t\equiv\omega(t)^{-1}\bmod p^4$ form
$$
  u_t=R([t]T),\qquad V_{d,p}=\prod_{t\in\mathbf F_p^\times}u_t^{b_t}.
$$
These numbers are algebraic and units at the selected place. In fact each $u_t$ and $V_{d,p}$ belongs to $J=I(E_d[\pi])$, the first connected division field on the original twist, as shown below. The coefficients $b_t$ need only the indicated integer residues.

**Theorem.** At this same place,
$$
 v_p(c_p(d))\ge4
 \quad\Longleftrightarrow\quad V_{d,p}\in U^{4m+1}
 \quad\Longleftrightarrow\quad V_{d,p}\in (U^{p})^{p^3}. \tag{1}
$$
In the completion $J_\pi$ of the original division field at its unique place above the selected $\pi$, the condition in (1) is equivalently $V_{d,p}\in(J_\pi^\times)^{p^4}$. In particular finiteness follows from nonzero localization of the single global Kummer class of $V_{d,p}$ in $H^1(J_\pi,\mu_{p^4})$.

Here $c_p(d)=(\beta/\sqrt d)^{-p}L(\bar\psi_d^p,p)$ is the original CLS scalar. The number $V_{d,p}$ is non-torsion for every allowed $p$ and every choice of lifts. Its untruncated logarithmic projection in (4) is also nonzero. A failure of membership in (1) gives finite usual $\Sha(E_d/\mathbf Q)[p^\infty]$ by CLS Theorem 2.2 with the parity, differential and field comparison checked in R4. Non-torsion supplies no upper bound $4m$ on this depth.

## Transport to the exponent $-1$

Let $\mu$ be the bounded integral Amice measure with transform $f(\iota(X))$. R6 proves $\int_\times 1\,d\mu=\int_\times\log_p x\,d\mu=0$ from [Coates–Liang–Sujatha, Proposition 2.4, Theorem 2.5, (28), (31)–(33)](https://arxiv.org/pdf/0901.3832). For $h(x)=\log_p(x)/\log_p(1+p)\in\mathbf Z_p$, the pushforward on units has integral transform
$$
 \mathcal M(Y)=\int_{\mathbf Z_p^\times}(1+Y)^{h(x)}\,d\mu(x)
                =Y^2 H(Y),\qquad H\in\mathcal O[[Y]].              \tag{2}
$$
All binomial coefficients in the integral are integral. The constant and coefficient of $Y$ are the two exact zero moments, with the latter divided by the fixed nonzero $\log_p(1+p)$. Removing $Y^2$ therefore preserves integrality. Put $T_s=(1+p)^s-1$ and $M(s)=\mathcal M(T_s)$, the moment of $\langle x\rangle^s$ with $\langle x\rangle=x/\omega(\bar x)$.

Both $T_m$ and $T_{-1}$ have valuation one, and $v_p(T_m-T_{-1})=2$ since $m+1=p$. Integral $H$ takes congruent values modulo $p^2$ at these arguments. R6 (4) with $n=p$ removes nonunits with error in $p^{p-1}$. With the original unit $U_{d,p}=-4(\bar\lambda\sqrt d)^p\Omega_1^{p-1}(p-1)!$, this gives
$$
 U_{d,p}c_p(d)\equiv (T_m/T_{-1})^2M(-1)\pmod{p^4}.              \tag{3}
$$

## Negative moment and the local unit test

Let $D=(1+X)d/dX$ and $B(X)=\log_p R(\iota(X))$. The normalized marked divisor is prime to $p$ and $R(O)=1$, so this converges on the open unit disk. The projector $P_a$ for $a\ne0$ averages a function at $\zeta^t(1+X)-1$ with weights $\zeta^{-at}$ for $0\le t<p$. We have $DB=\Omega_1 f(\iota(X))$. Thus $P_a B$ and $\Omega_1$ times the Amice transform of $\mathbf 1_{a+p\mathbf Z_p}x^{-1}\mu$ have the same $D$-derivative. Their difference is constant on the open disk. Both multiply by $\zeta^a$ under $1+X\mapsto\zeta(1+X)$, so the constant is zero. Evaluating at $X=0$ and summing with weights $\omega(a)$ gives
$$
 M(-1)={g\over p\Omega_1}
          \sum_{t\ne0}\omega(t)^{-1}\log_p u_t,\qquad
 g=\sum_{a\ne0}\omega(a)\zeta^{-a}.                                \tag{4}
$$
The zero torsion term vanishes. The factor $\Omega_1^{-1}$ is the original ordinary period to the indicated power and is a unit.

For $0\le r_a<p$ representing $-a$, expand $(1+\varpi)^{r_a}$. For $0\le k<m-1$ the coefficient $\sum_a\omega(a)\binom{r_a}{k}$ is divisible by $p$, by summing the polynomial $a\binom{-a}{k}$ over $\mathbf F_p^\times$. For $k=m-1$ its leading term is a nonzero multiple of $a^m$ and its sum is nonzero. It follows that $v_p(g)=(m-1)/m$.

The expansion of $R(\iota(X))$ has constant 1 and no linear term by $f(O)=0$. The involution $X\mapsto -X/(1+X)$ and $R(-Z)=R(Z)^{-1}$ kill its quadratic coefficient as well. The coefficients are integral away from the fixed exclusions, so $u_t\in U^3$. Logarithm is an isometry on $U^a$ for $a>1$. Replacing $\omega(t)^{-1}$ by $b_t$ in (4)'s sum changes it by an element of $p^4\varpi^3\mathcal O_L$. Equations (3)–(4) give the first equivalence in (1). Logarithm and exponential identify $U^p$ with $\varpi^p\mathcal O_L$ and $U^{4m+1}$ with $\varpi^{4m+1}\mathcal O_L$. Multiplication by $p^3$ takes the former ideal onto the latter since $p+3m=4m+1$. Changing the chosen first-division generator rescales the character projection by a unit, preserving (1).

## Four local $p$-powers in the original division field

Let $\phi_d:E_1\to E_d$ be $(x,y)\mapsto(dx,d^{3/2}y)$. The function $S_d=R_d\circ\phi_d^{-1}$ is defined over $I$. The automorphism negating $\sqrt d$ takes $R_d$ to $R_d^{-1}$ by the fixed-unit construction cited above, takes $\phi_d^{-1}$ to $-\phi_d^{-1}$, and $R_d(-Z)=R_d(Z)^{-1}$. Hence $u_t=S_d([t]\phi_d(T))$ and $V_{d,p}$ belong to $J=I(E_d[\pi])$. Inertia acts on the one-dimensional residual CM character $\rho_\pi$ with image of order $m$: the twist is unramified and the unramified formal isomorphism identifies first division with $\mu_p$ on inertia. Since the global image has order at most $m$, the field $J/I$ is cyclic of degree $m$ and totally ramified at $\pi$. In particular $J_\pi$ has residue degree one and is a subfield of $L$; the two fields have the same absolute ramification index.

The local field $J_\pi$ does not contain $\mu_p$. Write $\rho_{\bar\pi}$ for the other residual CM character of $E_d$. The Weil pairing gives $\chi_{\rm cyc}=\rho_\pi\rho_{\bar\pi}$ with the residual cyclotomic character. The character $\rho_{\bar\pi}$ is unramified at $\pi$ since $E_d[\bar\pi]$ is étale there; its Frobenius is the nonzero root modulo $p$ of $X^2-a_p(E_d)X+p$, hence equals $a_p(E_d)\bmod p$. Equivalently Frobenius on the ordinary étale part has the unit root of that polynomial. If $\mu_p$ lay in $J_\pi$, the degree-$m$ extensions cut out by $\rho_\pi$ and $\chi_{\rm cyc}$ would coincide. Both characters agree and are onto on inertia, so the automorphism of their common cyclic image relating them would be the identity. This would imply $a_p(E_d)=1\bmod p$. But $a_p(E_d)$ is even from the rational two-torsion and $|a_p(E_d)|\le2\sqrt p<p-1$ for the large primes considered. This proves the claim.

Let $\mathfrak m$ be the maximal ideal of $J_\pi$. The depth in (1) means $V_{d,p}\in1+\mathfrak m^{4m+1}$. Here $\log:1+\mathfrak m\to\mathfrak m$ is an isomorphism. Every logarithm term of a principal unit lies in $\mathfrak m$ since $n-mv_p(n)\ge1$. Logarithm is already an isomorphism on $1+\mathfrak m^2$. If a class of $(1+\mathfrak m)/(1+\mathfrak m^2)$ mapped to zero in $\mathfrak m/\mathfrak m^2$, its logarithm could be matched by a unit from $1+\mathfrak m^2$. The quotient unit would have zero logarithm and hence be a $p$-power root of unity (take a large $p$-power to enter $1+\mathfrak m^2$). No nontrivial such root lies in $J_\pi$. The induced map is injective between two groups of the same finite order, hence surjective. Thus $(1+\mathfrak m)^{p^4}=1+\mathfrak m^{4m+1}$. Any $p^4$th root in $J_\pi^\times$ of a principal unit must be a principal unit by valuation and reduction. This proves the asserted local $p^4$th-power criterion in the original division field.

Equations (3)–(4), with the stronger error $p^4\varpi^3$, give the same equivalence for $1\le r\le4$ with $p^r\mid c_p(d)$, depth $rm+1$, and local $p^r$th power. In particular $V_{d,p}$ is always a local $p^2$th power. For $v_p(c_p(d))=2,3,$ or $\ge4$, its local Kummer class modulo $p^4$ has order $p^2,p,$ or $1$, respectively, by the torsion-free logarithmic lattice. No global saturation of the elliptic units is assumed.

For comparison, [R. I. Yager, *A Kummer criterion for imaginary quadratic fields*, Compositio Math. 47 (1982), 31–42, Theorem 3 on p. 33](https://www.numdam.org/item/CM_1982__47_1_31_0.pdf), already detects irregularity of each of these fields $J$ for every sufficiently large split $p$. Take $F=J$, $k=p$, $j=0$: the nontrivial character $\chi_1^p=\chi_1$ belongs to this field, and the original critical value with the same period generator is $c_p(d)$ up to the harmless differential normalization. The characters $\psi_d^p$ and $\bar\psi_d^p$ have the same $L$-value here by complex conjugation of ideals on the rational curve. The forced divisibility $p^2\mid c_p(d)$ makes it a nonunit. Thus Yager's irregularity condition, existence of an extra degree-$p$ cyclic extension of $J$ unramified outside $\pi$, holds already at the universal depth. It does not distinguish the three local Kummer orders above.

## Non-torsion and nonzero full projection

The divisor of $R$ is $2\sum_b\gamma_b([P_b]-[-P_b])$. Indeed $y/x$ has residues $-1,+1$ in the invariant parameter at $O,(0,0)$, and the marking pairs $P_b$ with $(0,0)-P_b$ with the same sign. Fix a complex embedding with $T=\beta u/\pi$, with $u$ prime to $\pi$. Conjugate the old data and the CM prime together if necessary. Write $\chi(t)=\omega(t)^{-1}$ under this embedding, an odd, faithful character. We first show
$$
                 \sum_{t\ne0}\chi(t)\log|u_t|\ne0.                 \tag{5}
$$

For the lattice $\beta\mathbf Z[i]$ put $Z(P,s)=\sum_\gamma |P+\gamma|^{-2s}$ off the lattice, continued from $\Re s>1$. Its value at zero is 0 for nonlattice $P$ by the theta integral or functional equation [Bannai–Kobayashi–Tsuji, (27) and Proposition 2.2, pp. 21–22](https://arxiv.org/pdf/0711.1701). Its derivative in $s$ at zero has singularity $-2\log|P|$ at the lattice, up to a smooth function. Its Laplacian off the lattice is constant, since $\partial_P\partial_{\bar P} Z(P,s)=s^2Z(P,s+1)$ and the residue at 1 is independent of the shift. These identities follow by differentiation in the convergent range and continuation of the theta integrals locally away from the lattice. For the singularity subtract the isolated $\gamma=0$ summand near $O$. Hence $\log|R(Z)|$ equals $-\sum_b\gamma_b(Z'(Z-P_b,0)-Z'(Z+P_b,0))$ up to a constant: the difference has removable singularities and is harmonic on the compact torus. In (5) the constant disappears and oddness of $\chi$ makes the two Green terms add.

For $\Re s>1$, the CRT as in R6 (7) changes $\sum_{b,t\ne0}\gamma_b\chi(t)Z(P_b+[t]T,s)$, with all retained $b$, into
$$
 (|d\bar\lambda\pi|/\beta)^{2s}(p/d)\,\chi(d\bar\lambda u)^{-1}
                         L(s,\eta).
$$
Here on each odd primary generator prime to $d\pi$ the finite Hecke character is $\eta((\alpha))=(N\alpha/d)\chi(\alpha\bmod\pi)$. Indeed the numerator of the shift is $\pi(1+\bar\lambda b)+d\bar\lambda ut$ with denominator $d\bar\lambda\pi$. The character ramifies at every removed prime. At each odd factor of $d$, variation of the residue norm gives the nontrivial Jacobi character, independently by CRT. At $\pi$ its restriction is faithful. At the dyadic prime the primary convention corrects a generator by its unique unit in $\mu_4$; on elements congruent to 1 at $d\pi$ and to $-1$ at $\bar\lambda$ its value is $\chi(-1)=-1$. Thus no omitted unramified Euler factor adds a zero at $s=0$.

The finite-order Hecke functional equation over $I$ has one factor $\Gamma(s)$ at infinity. We have $L(1,\bar\eta)\ne0$. In fact for $s>1$ apply $3+4\cos\theta+\cos 2\theta\ge0$ to prime powers to get $(\zeta_I^S(s))^3 |L^S(s,\bar\eta)|^4 |L^S(s,\bar\eta^2)|\ge1$, where $S=\{\mathfrak l:\mathfrak l\mid 2d\pi\}$. Both characters are nontrivial by restriction to $\pi$, hence regular at 1: in the finite residue-class theta sums the common possible residue cancels. Since $\zeta_I^S$ has a simple pole there, a zero of the middle factor is impossible. The functional equation gives a simple zero of $L(s,\eta)$ at 0. In particular $L'(0,\eta)\ne0$. One may obtain the functional equation here directly from BKT Proposition 2.2 applied to the shifted lattice sums: the finite Fourier transform of the primitive ray character is its conjugate times a nonzero Gauss factor (it vanishes on nonunits), and the positive scaling and different factors are nonzero. The conductor is $d\bar\lambda\pi$: the odd local components have conductor exponent one, and the dyadic component does not factor modulo $(1+i)^2$ since $-1\equiv1\bmod(1+i)^2$. This proves (5).

For every $h\in\mathbf F_p^\times$ an inertia automorphism at the selected prime fixes the old unramified data and sends $T$ to $[h]T$. Indeed the unramified isomorphism $\iota$ identifies the first connected division group with $\mu_p$ with its full tame inertia. Thus for such $\sigma_h$, reindexing gives
$$
 \sum_h\chi(h)\log|\sigma_h V_{d,p}|
  =\bigl(\sum_t b_t\chi(t)^{-1}\bigr)
    \bigl(\sum_s\chi(s)\log|u_s|\bigr)\ne0 .
$$
Under the original $p$-adic embedding the first factor is $p-1\bmod p$. Some complex absolute value of a conjugate of $V_{d,p}$ therefore differs from 1.

Finally every rational linear relation among the $\log_p u_t$ comes from a multiplicative relation: clear denominators and use the isometry on $U^3$. Every such relation also kills the complex absolute logarithms. By [A. Brumer, *On the units of algebraic number fields*, Theorem 1, Mathematika 14 (1967), 121–124](https://doi.org/10.1112/S0025579300003703), a rationally independent basis among these logarithms remains independent over $\overline{\mathbf Q}$. All algebraic-coefficient relations are therefore linear combinations of the rational relations. Equation (5) rules out a relation with coefficients $\chi(t)$, proving $M(-1)\ne0$ in (4).

The equivalent depth test (1) uses one non-torsion number and its first connected division field. The field and integer representatives vary with $p$. No infinitely repeated upper bound on $v_{\varpi}(V_{d,p}-1)$ for either fixed curve follows from the nonzero logarithm.
