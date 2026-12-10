# Complementary small torsion characters with primitive ordinary units at every nonquadratic depth

Status: **Proved**.

Assume integral $J=j(E)$, full residual nonsplit normalizer, $p>37$, and nonquadratic own-prime type of defect three, four or six as in [the ordinary-unit theorem](R2119-local-saturation-of-the-neighboring-units-and-the-type-character-on-all-ordinary-units.md). Write $L=\mathbf Q(E[p])$ and mark the full linear Cartan of $\Gamma=\operatorname{Gal}(L/\mathbf Q)$ by $k^\times$ for $k=\mathbf F_{p^2}$. For $m$ define $V_m$ by the pair of full Cartan characters $r^m,r^{pm}$ interchanged by the other coset. For $4\le m\le p-3$, these are distinct and $V_m$ is absolutely irreducible; let $r_m$ be its multiplicity in the ordinary $\mathrm{Cl}(L)[p]$. The cyclotomic mirror of $V_m$ is $V_{p+1-m}$.

For every such $p$ and type, a finite calculation depending only on $p$ and on whether the CM center is cubic or Gaussian specifies **distinct** $m,m'=p+1-m$ in $[4,p-3]$ with
$$
                 r_m=r_{m'}.                                      \tag{1}
$$
Each of these two ordinary unit components of the original $L$ has nonzero localization modulo $p$, for every actual $\nu\ge1$ and each allowed $\theta$. More precisely, put $e=6$ at the cubic center and $e=4$ at the Gaussian center. Define $w_i$ by
$$
 w_0=1,\quad X(z)=\wp(z)=\sum_{i\ge0}w_i z^{i-2},\qquad
                    (X')^2=4X^3-g_2X-g_3 .
$$
Use the centered good short model, with a unit invariant differential, and the corresponding $g_2=0$ or $g_3=0$. For **every** $e\mid i$, $4\le i\le p-3$, with $\bar w_i\ne0$, the ordinary units of type $V_i$ have nonzero localization and
$$
                           r_i\ge r_{p+1-i}.                        \tag{2}
$$
All admissible pairs with $\bar w_i\bar w_{p+1-i}\ne0$ give equality; at least one is off the diagonal. The set of admissible pairs is unchanged by the retained unit or by admissible scaling of the invariant differential. Exchanging the two residue embeddings interchanges the two weights of every $V_i$, preserving the assertion. In particular failure of these simultaneous inequalities or of one required equality excludes that original full division field at every indicated own-prime depth.


The rank constraints (1) and (2) also hold for nonintegral $J$ if $p^2\mid m_q=-v_q(J)$ at every true pole $q$. This includes all nonintegral inputs in these local types with global attained Cartan depth $h\ge2$, since an attained level $p^h$ forces $p^h\mid m_q$ at every true pole. In this extension the classes supplied by the cross-ratios are virtual units, and the local primitivity and joint virtual-unit localization statements still hold. The ordinary-unit assertion above uses integral $J$.

For the extension, enter a Tate splitting field at a true pole $q\ne p$, normalizing $v(q)=1$. After the common affine $x$-coordinate change, choose a representative $\zeta_p^a Q^{b/p}$ of each Kummer pair with $0\le b\le(p-1)/2$, where $v(Q)=m_q$. For $b>0$ the first nonconstant Tate $x$ term is $\zeta_p^a Q^{b/p}$ and the opposite term has valuation $(1-b/p)m_q>b m_q/p$. If two such $b$ coincide for distinct Kummer points their leading coefficients differ by a $q$-unit. At $b=0$ a nonzero label gives the unit residue $\zeta_p^a/(1-\zeta_p^a)^2$ up to the common constant. Two such residues coincide exactly for identical or inverse labels, by the rational difference formula for $u/(1-u)^2$, also in characteristic two. Thus any signed $x$-difference between distinct Kummer labels, after cancelling the common scale, has valuation $m_q\min(b_1,b_2)/p$. Every cross-ratio consequently has valuation in $(m_q/p)\mathbf Z$, and the integer valuation on $L$ multiplies this by its local ramification index. The own prime is potentially good in these types; the remaining finite places are covered by the good reduction argument below. This proves virtual-unit membership at all places under the stated divisibilities. Only such membership is needed in the argument giving (2).

## Units detected strictly before degree p

Use $K_0=\mathbf Q_{p^2}$, $N=p^2-1$, $M=K_0(\pi)$, $\pi^N=p$, and the integral LT parameter $Z$ on the good center with the torsion labels $[u]\pi$ for $u\in k^\times$. Write $\mathcal X(Z)=x(Z)$ and fix $dz=\omega$ on the good short equation. Formally $z=\beta Z+O(Z^{N+1})$ with $\beta\in\mathcal O_{K_0}^\times$: the invariant differential in the LT coordinate has degrees $0\bmod N$ by the $\mu_N$-action. Thus $\mathcal X(Z)=X(\beta Z)+O(Z^{N-2})$ as a **formal** Laurent series. The integral change to $w=x^{-1/2}$ gives $\mathcal X\in Z^{-2}\mathcal O_{K_0}[[Z]]$. All coefficients $\beta^{i-2}w_i$, $i\le p+1$, are integral because their degrees are below $N-2$. Only truncated coefficients will be compared; an additive elliptic logarithm at a nonzero LT division point is unnecessary.

For distinct signed labels form the cross-ratio $U$ with positive pairs $(u,v),(r,s)$ and negative pairs $(u,r),(v,s)$, and write $\delta$ for the signs. In the original $L$ this is an ordinary unit. Away from $p$ pass to good reduction, where distinct prime-to-residue-characteristic $p$-torsion Kummer points remain distinct. At $p$ the distinct residues in the signed LT labels give identical valuations of all $x$-differences, including in the transported markings. This is the cross-ratio part of [the second-character calculation](R2119-the-second-projective-character-its-ordinary-mirror-and-the-cubic-own-prime-depth.md).

At the center substitute $\mathcal X([u]Z)$, etc., in the four differences. The resulting unit series $U_0(Z)/U_0(0)$ is integral of constant one; the individual leading differences are units times $Z^{-2}$. For $2\le i<p$, the coefficient of $Z^i$ in its truncated logarithm is
$$
 -\frac{\beta^i w_i}{i(i-1)}
      \sum_{\text{pairs }(a,b),\,\pm}\delta([a]\pm[b])^i .          \tag{3}
$$
Here $U_0(0)$ denotes the constant of the cross-ratio along this one-parameter specialization and not an evaluation at a tuple of four coincident geometric points. To prove (3), replace the LT variables formally by $\beta[a]Z$ in the **additive** Weierstrass coordinate, which preserves all logarithmic coefficients in this range. The second derivative along these straight formal paths of $\log(x(P)-x(Q))$ is
$$
 -(A+B)^2X((A+B)Z)-(A-B)^2X((A-B)Z)
                       +2A^2X(AZ)+2B^2X(BZ),\quad A=\beta[a],\ B=\beta[b].
$$
This is the chord and invariant-differential identity, with the same formula also when $g_2\ne0$: $D^2x=6x^2-g_2/2$ in the Gaussian case. The singleton terms cancel in the cross-ratio, giving (3). The truncated logarithm on $1+Zk[Z]/(Z^p)$ is an isomorphism to its additive ideal because all needed denominators are $<p$. This allows evaluation at $Z=\pi$ modulo $\pi^p$; $p=\pi^N$ vanishes there, and $\mathcal O_{K_0}$ reduces to $k$. Thus no logarithm of a shallow unit over the characteristic-zero local field is used.

For every even $4\le i\le p-3$ one can choose a tuple with nonzero residue of the sum in (3). It is a polynomial in four variables; the coefficient of $u^{i-2}v^2$ is $2\binom i2\ne0$. Only the positive pair $(u,v)$ contributes this mixed monomial. Multiply by the product of the four variables and all twelve signed pair differences $a-b,a+b$ to enforce nonzero distinct Kummer labels. This product remains a nonzero polynomial of degree in each variable at most $i+7<p^2$. Evaluation on $k^4$ is injective for polynomials of degree $<p^2$ in each variable. Take any nonzero value. Different $i$ may use different tuples in the same actual $E[p]$.

At every allowed actual $t=v(T)=\nu+\theta\ge4/3$ for the cubic types and $\ge3/2$ for Gaussian, the marked cross-ratios and their centered values are congruent multiplicatively modulo $\pi^p$. In [the working-disk bound](R2119-bounds-at-every-nonquadratic-own-prime-depth-from-two-ordinary-unit-logarithms.md), the normalized signed differences have positive-degree multiplicative corrections of valuation at least $S=(p+1)/N$ on $v(T)\ge D_0=1+2/N$. On the actual disk their valuations are therefore at least $S+t-D_0>p/N$. Products and inverses of unit series preserve the bound. A scale common to all $x$-differences cancels exactly, so this comparison includes the original twist and the chosen compatible marking.

Raise the ordinary global unit to $N$ to remove residues in the chosen $M$, since its residue field is $k$. On the truncated logarithm this multiplies (3) by the unit $N$, after removal of the constant: the center constant lies in $\mathcal O_{K_0}^\times$, hence its $N$-th power is $1\bmod\pi^p$. The rational Cartan projector to the pair $r^i,r^{pi}$ is the sum of the two Teichmüller Fourier projectors, belongs to $\mathbf Z_p[\Gamma]$, and is representable at finite precision by integer products of conjugate ordinary units. Simultaneous scaling by $r$ on labels multiplies the degree $d$ coefficient by $[r]^d$. Below degree $p$ the only term retained is $d=i$, since $i<p$ and $p<pi<N$. The preceding calculation therefore gives a projected unit with first $\pi$-order **exactly $i$** whenever $\bar w_i\ne0$. Because $i<p$, a principal unit of this order cannot be a $p$-th power in $M$: a $p$-th power of a principal unit has order at least $p$. A $p$-th power with residue one already has root of residue one. This exhibits an actual local nonpower after base extension, and consequently before extension. In particular localization of the ordinary $V_i$-plane at all places taken jointly is nonzero.

The ordinary mirror argument gives $\operatorname{mult}_{V_i}\operatorname{loc}_p V(L)=1+r_i-r_{p+1-i}$ for global virtual units $V(L)$. For clarity, the inertia rotation subgroup has index at most three in $k^\times$ by R1743 (22). Its order is larger than $i$ and $p+1-i$, so neither plane has a local trivial vector, and dualizing and twisting excludes a local cyclotomic constituent on either. Complex conjugation fixes one line in each plane. The ordinary $p$-split Kummer kernel is therefore the indicated mirror class multiplicity, exactly as in [the ordinary mirror theorem](R2119-ordinary-mirror-class-ranks-giving-a-nonzero-virtual-type-value.md). The nonzero localization gives (2). If the complementary coefficient is also a unit, the same inequality in the other direction gives equality.

## A distinct complementary pair for every prime in the two types

All positive $w_i$ vanish off $e\mid i$, by the automorphisms of the center (here and below “positive” refers to $i>0$). Let $n=p+1$. The coefficient $w_n$ is a $p$-adic unit. Indeed in $w=x^{-1/2}$ the differential $x\omega$ equals, up to sign,
$$
 w^{-2}(1+b_0 w^6)^{-1/2}dw\quad\hbox{or}\quad
 w^{-2}(1+a_0 w^4)^{-1/2}dw .
$$
It has residue zero and coefficient at $w^{p-1}dw$ equal up to sign to $\binom{-1/2}{n/e} $ times the $n/e$-th power of the retained unit. Since $e\mid n$ and $2n/e<p$, this coefficient is nonzero modulo $p$. Under an invertible integral coordinate transition $w\mapsto Z$ the coefficient remains nonzero: modulo $p$ take the residue of $x\omega/Z^p$, using $Z^{-p}$ equal to a nonzero constant times $w^{-p}$ times a series in $w^p$ of constant one. The pole of $x\omega$ has order two and residue zero, so no additional residue enters. In LT coordinate $\omega=\beta(1+O(Z^N))dZ$, proving $w_n\ne0\bmod p$ by the formal comparison above.

Write $C=\bar w_n$ and $S=\sum_{i+j=n,\ i,j>0}\bar w_i\bar w_j$ with ordered indices. In $X''=6X^2-g_2/2$, comparing $z^{n-4}$ gives
$$
                         S=-5C/3\ne0\quad\text{in }k,              \tag{4}
$$
because $(n-2)(n-3)-12=-10\bmod p$. Thus complementary unit coefficients exist. Suppose all nonzero contributions in (4) came from a diagonal pair. If $n/2$ is not an allowed integer index this is already impossible. Otherwise apply the following independent differential identity.

* At $g_2=0$ one has $2XX''-3(X')^2=3g_3$. Compare $z^{n-6}$. The contributions involving $w_0,w_n$ together have coefficient $2n(n+1)=4\bmod p$ times $C$. At an interior diagonal the weight multiplying the product is $b(2-b)$ for $b=n/2$, which reduces to $3/4$. Thus the coefficient on the left would be $4C+(3/4)S=11C/4\ne0$, whereas the right coefficient is zero.
* At $g_3=0$ one has $2XX^{(4)}+X'X'''-8(X'')^2=-2g_2^2$. This follows from $X'''=12XX'$ and $X^{(4)}=120X^3-18g_2X$. Compare $z^{n-8}$. For a monomial $z^{i-2}$ its $a$-th derivative has falling factorial $(i-2)_a$. The endpoint exponents are $-2,-1\bmod p$, giving combined coefficient
$$
  2(120+24)+(12+24)-16\cdot6\cdot2=132.
$$
The diagonal exponent is $-3/2\bmod p$, giving
$$
 2(945/16)+315/16-8(225/16)=405/16.
$$
Thus the left coefficient would be $132C+(405/16)S=1437C/16$, whereas the right coefficient is zero. The only prime $>37$ dividing $1437=3\cdot479$ is $479$. A second identity, still on the Gaussian center, is
$$
 2X'X^{(7)}+16X''X^{(6)}-9X'''X^{(5)}-34(X^{(4)})^2=-72g_2^3 .
$$
For a direct check write $g=g_2$; $X^{(5)}=(360X^2-18g)X'$, $X^{(6)}=5040X^4-1008gX^2+9g^2$, and $X^{(7)}=(20160X^3-2016gX)X'$. Substitution cancels the coefficients of $X^6,gX^4,g^2X^2$ and leaves the displayed constant. Compare $z^{n-12}$. At the endpoints the combined coefficient is
$$
 2(10080+40320)+16(4320+10080)-9(2880+4320)-68(120)(24)=70560 .
$$
At the diagonal it is
$$
 \bigl(2(3)(2027025)+16(15)(135135)-9(105)(10395)-34(945)^2\bigr)/256
                   =4408425/256.
$$
The hypothetical diagonal-only coefficient is therefore $10715985 C/256$. Since $10715985=479\cdot22371+276$, this is nonzero also at $479$. All three identities have thus excluded a diagonal-only sum by rational identities and integer arithmetic.

For distinct $i,j=p+1-i$ in this range, $V_i\not\simeq V_j$: their sets $\{i,pi\}$ and $\{j,pj\}$ are distinct modulo $N$ since only their first members are below $p$. All interior nonzero indices lie in $[e,n-e]\subset[4,p-3]$. The residue set of $w_i$ is independently reproducible by the differential recurrence using $w_4=g_2/20$ and $w_6=g_3/28$. On a Gaussian center $w_{4d}$ is a fixed rational coefficient times $w_4^d$ and on a cubic center $w_{6d}$ is a fixed rational coefficient times $w_6^d$, by the homogeneous recurrence; all coefficients here are evaluated in the integral range proved above. This establishes field-independent selection of the pair and completes (1).

These are ordinary class constraints on the actual varying full division field. They do not assert that either of the two multiplicities is nonzero, or that any of the required rank equalities is violated for all large primes. The small complementary indices sum to $p+1$ as integers. The higher angular reflection in R980, involving $p$ times an index modulo $p^2-1$, does not establish this small-degree pair or its primitive true global units.

