# R1276. The two original Jacobi sections, their reciprocal polynomials and all 248 nontorsion zeros

**Theorem.** The two marked Jacobi sections that supply the exact central identities for $E_{\pm506}$ in [R1275](R1275-the-two-original-rational-square-rows-and-their-simultaneous-characteristic-zero-nonvanishing.md) have a common algebraic description on $Y^2=s(s^2-42s-7)$. For the positive section its complete zero divisor is $2[0]+3[U]$ plus 248 distinct nontorsion points, where $U=(0,0)$ in these coordinates. The negative section translates this divisor by $U$. The two sets of 248 points are disjoint. The additional zeros are cut out by a monic rational $Q(s)$ of degree 124, or by its normalized reciprocal $s^{124}Q(-7/s)/Q(0)$, respectively.

Parts I–V compute the integral model, the two independent CM markings and the resultant, and prove the non-torsion assertion at every root. Part VI gives the residual modular forms and the exact adjacent contact orders. The two original coefficient extractions in (5) of Part I have different kernels; the fixed resultant does not bound their valuations at the moving prime.

## I. The reciprocal sections and the two original windows

Let $f=2024$, $M=f/4=506$, $b=33151307$, $N=4f^2$, $\tau=(b+\sqrt{-7})/(2N)$, and $y_\tau=\Im\tau$. Use the same algebraic CM period $\Omega_\tau$, determination of square roots, characters and Maaß derivatives as in the [original central-period calculation](../notes/2026-12-07-the-two-original-minus-seven-central-period-rows-as-single-unary-theta-coefficients.md). Set $t=2\pi i/\Omega_\tau$, $w=X/\Omega_\tau$ and $e(x)=\exp(2\pi i x)$. The even and odd exponential generating series have coefficients $E_{2j}=Z_{j,+}$, $O_{2j+1}=Z_{j,-}$, respectively. Write $E_n=0$ for odd $n$ and $O_n=0$ for even $n$. Both $E_2$ and $O_3$ are nonzero by the actual order-two and order-three normal contacts.

### The marked section

Put $\Theta(w)=\sum_m\chi_+(m)e(m^2\tau+mw)$, where $\chi_+=\chi_8(\cdot)(\cdot/11)(\cdot/23)$, and $\chi_-=\chi_+\chi_{-4}$. Then

$$
 E(X)=t^{1/2}e^{\pi w^2/(4y_\tau)}\Theta(w),\qquad
 O(X)=t^{1/2}e^{\pi w^2/(4y_\tau)}\Theta(w+1/4)/i. \tag{1}
$$

Indeed on odd indices $e(m/4)=i\chi_{-4}(m)$. For $z=2\pi i w$, multiplying $\exp(mz)$ by the displayed Gaussian gives the coefficient of $z^n/n!$ as $\sum_{h\le n/2}n!m^{n-2h}(-1/(16\pi y_\tau))^h/(h!(n-2h)!)$. For $n=2j+\epsilon$, repeated raising in weight $\epsilon+1/2$ gives the same coefficients, since $\binom jh (j+\epsilon-1/2)_{\underline h}=n!/(4^h h!(n-2h)!)$. The factors of $t^n$ then give exactly $t^{2j+\epsilon+1/2}$.

Take $\Lambda=(\Omega_\tau/2)(\mathbb Z+\tau_1\mathbb Z)$ with $\tau_1=1/2+f\tau$, and write $S(X)=(\Omega_\tau/2)\exp(\pi (2w)^2/(2\Im\tau_1))\vartheta_1(2w;\tau_1)/\vartheta_1'(0;\tau_1)$, with derivative in its first argument. Thus $S'(0)=1$ and its only lattice zeros are simple. The discriminant is $-28$. In detail, $\tau_0=2f\tau$ solves $2f\tau_0^2-b\tau_0+2f C=0$, $C=(b^2+7)/(16f^2)$; substituting $\tau_0=2\tau_1-1$ gives $8f\tau_1^2-(8f+2b)\tau_1+2f+b+2fC=0$ with primitive coefficients (the last coefficient is odd, and the discriminant is $-28$).

The Gaussian of $S^{253}$ equals the one in (1). On the first period $w\mapsto w+1/2$ both theta sums and $\vartheta_1^{253}$ change sign. On the second period $w\mapsto w+1/4+2M\tau$, shift the summation index by $M$. Since $M=2\bmod8$ and $11\cdot23\mid M$, $\chi_+(m-M)=\chi_{-4}(m)\chi_+(m)$ on the support. Consequently their holomorphic multipliers, with common factor $e(-M^2\tau-Mw)$ suppressed, are

$$
 \Theta(w): -i,\qquad \Theta(w+1/4):+i,\qquad
 \vartheta_1(2w;\tau_1)^{253}:+i .
$$

For the last sign use $-e(-253\tau_1/2-506w)$ and $e(-253/4)=-i$. For the first use $i e(-M/4)=-i$. Thus $O/S^{253}$ is elliptic and $E/S^{253}$ has flat multipliers $(+1,-1)$.

### The polynomial and the reciprocal formula

On $C=\mathbb C/\Lambda$ write $x=\wp(X)$, $U=\Omega_\tau/4\bmod\Lambda$, $e_U=x(U)$, $s=x-e_U$, $A=(e_U-e_V)(e_U-e_{U+V})$, where $V$ is either of the other two nonzero half-periods. Let $B^2=s$ with $XB(X)\to1$. The signed square root is odd, has a simple pole at $0$, a simple zero at $U$ and multipliers $(+1,-1)$: this follows from the theta ratio $\vartheta_1(2w+1/2;\tau_1)/\vartheta_1(2w;\tau_1)$, normalized at $0$. Both $E/(S^{253}B)$ and $O/S^{253}$ are even elliptic functions; their only possible pole is $0$, of order $250$. Indeed at $U$, translation by the real quarter-period exchanges $E$ and $O$ up to nonzero analytic factors by (1), giving true orders $3$ and $2$. Hence $E/(S^{253}B)$ and $O/S^{253}$ are degree-125 polynomials in $s$, each with a simple root at $s=0$. Their leading coefficients are $E_2/2$ and $O_3/6$ since $x\sim X^{-2}$. For monic degree-124 polynomials $Q,P$, with $Q(0)P(0)\ne0$, we have

$$
 E=(E_2/2)S^{253}B^3Q(s),\qquad
 O=(O_3/6)S^{253}B^2P(s). \tag{2}
$$

Translation by $U$ takes $s$ to $A/s$ and takes $B$ to a constant times $B^{-1}$. Also $S(X+U)/S(X)$ is a constant times $e^{cX}B(X)$, by the displayed theta quotient. Substituting these facts in $E(X+U)/O(X)$ from (1) shows $P(s)/(s^{124}Q(A/s))$ is a constant times the exponential of a linear function in $X$. It is elliptic, so is constant (a linear exponential periodic with two non-collinear periods must be constant). Comparing leading terms gives

$$
 oxed{\displaystyle P(s)=\frac{s^{124}Q(A/s)}{Q(0)}.} \tag{3}
$$

The coefficients of the monic polynomial are algebraic in the CM normalization. For a verification of the only transcendental frame in this assertion, represent the maximal order CM elliptic curve with period lattice homothetic to $\Omega_\tau(\mathbb Z+\tau\mathbb Z)$ by its algebraic model. The two horizontal lattice inclusions are finite isogenies of algebraic elliptic curves with algebraic pulls of invariant differentials; thus $g_2(\Lambda),g_3(\Lambda)$ and the marked two-torsion coordinates are algebraic. The coefficient in the reduced sigma exponential is the CM de Rham splitting coefficient of this algebraic model: split $H^1_{\rm dR}$ into the two eigenspaces of the fixed nonrational CM endomorphism (one may take $\sqrt{-7}$, which preserves $\Lambda$). The second-kind differential representing that eigenspace is the usual $ (\wp+s_2^*)dX$; comparison of the two period integrals with the Legendre relation gives the reduced-theta normalization used above. All coefficients of $S$ follow algebraically from the Weierstrass differential equation and this constant. Finally $E_{2j}/E_2$ are algebraic by the CM period statement, so successive Laurent coefficients in the first formula (2), from degree $s^{124}$ down to $s^0$, determine the algebraic coefficients of $Q$.

In particular $O/E$ is a section of the nontrivial flat character on $C$ and $(O/E)^2$ is an elliptic function. Pullback to the index-two lattice generated by $\Omega_\tau/2$ and $f\Omega_\tau\tau$ makes $O/E$ itself elliptic. Equations (2) and (3) are exact in characteristic zero. They do not assert that reduced sigma has an integral power series on the whole disk at an inert prime, or that nonzero original characteristic-zero coefficients are units at that prime.


### A rational model and the reduced splitting constant

After a fixed algebraic change of differential, the model of the marked quotient can be taken to be
$$
 Y^2=x^3-595x-5586=s(s^2-42s-7),\qquad s=x+14.
$$
Indeed the maximal-order curve $X_0(49)$ has model $y^2+xy=x^3-x^2-2x-1$. Its only rational point of order two is $(2,-1)$. Complex conjugation interchanges the two maximal-order CM two-isogeny kernels since 2 splits, and fixes their diagonal. Thus under an algebraic differential normalization the curve before the final quotient is $X_0(49)$ with the diagonal point just specified. The lattice $\Lambda$ is obtained from the preceding maximal-order lattice by quotient by this diagonal: on the basis $1,\tau_0$, the CM generator $(1+\sqrt{-7})/2$ acts by multiplication with coordinates $((1-b)/2,2f)$ on $1$ and $(-2fC,(1+b)/2)$ on $\tau_0$. Reduction modulo 2 is the projection onto one coordinate. Hence the classes of $1/2$ and $\tau_0/2$ are the two distinct axes, and $(1+\tau_0)/2$ their diagonal, as asserted. On the first curve completing the square then shifting by 2 gives $v^2=u(u^2+(21/4)u+7)$. In the standard degree-two quotient formula the new quadratic factor is $u'^2-(21/2)u'-7/16$. Scaling coordinates by $(4,8)$ gives the model above. The surviving marked $U$ is the kernel of the dual isogeny, with $e_U=-14$ and $A=-7$.

In this differential the reduced sigma is $S=\sigma\exp(-9X^2/2)$. Here is a rational check. Set $a=-595,b_0=-5586$, $k(x)=x^3+63x^2+1211x+7357$. This cubic has discriminant $200704$ and cuts out the kernel of the endomorphism with differential $\delta=\sqrt{-7}$. To verify without a division-field computation, in the integral quotient by $k$ let $h=x^3+ax+b_0$, $c_3=3x^4+6ax^2+12b_0x-a^2$, $c_4=x^6+5ax^4+20b_0x^3-5a^2x^2-4ab_0x-8b_0^2-a^3$. Direct polynomial reduction gives both identities
$$
 (32 h^2c_4-c_3^3)c_3^3-128h^2c_4^3=0,\qquad
 (4h)^3 k\!\left((x^4-2ax^2-8b_0 x+a^2)/(4h)\right)=0 .
$$
The first is the seventh division polynomial and gives nonzero seven-torsion, with $h$ nonzero there. The second gives stability under doubling; since $\{\pm1,\pm2,\pm4\}=\mathbb F_7^\times$, these three roots specify exactly one subgroup. Their power sums of degrees one through three are $-63,1547,-43239$. Vélu's coefficients are $a-5(6\cdot1547+6a)=49a$ and $b_0-7(10(-43239)+6a(-63)+12b_0)=-343b_0$. Applying the inverse coordinate scaling of the quotient by $(\delta^2,\delta^3)$ identifies the quotient with the original curve and gives differential $\delta$.

The canonical reduced-sigma multipliers on $\Lambda$ have linear part proportional to $\bar\lambda X$ on translation by $\lambda$. In $S(\delta X)/S(X)^7$ the linear, quadratic and absolute factors therefore cancel because $\delta\bar\delta=7$. The remaining characteristic at $\lambda$ also cancels: the odd theta characteristic sign for a nonzero class in $\Lambda/2\Lambda$ is $-1$ for each of its three nonzero classes, and multiplication by the odd-norm $\delta$ permutes them. Zeros, poles and the leading term at zero now give $S(\delta X)=\delta S(X)^7 k(x)$. As $D_X\log S=1/X-s_2^*X+O(X^3)$, $D_X\log k(x)=-6/X+126X+O(X^3)$, one obtains $(7-\delta^2)s_2^*=126$, or $s_2^*=9$. The fixed coordinate change rescales $X$, the original CM period, and the monic $Q$ in (2) and (3); throughout the following formulas we use these simultaneously changed objects. At all but finitely many primes the scalars are units.

### The two original finite windows and their integral coefficients

Use $z=1/B$, $u=z^2$, $h=(1-42u-7u^2)^{-1/2}$. With $\ell(z)$ the additive parameter, $\ell'(z)=h$ and $\ell(z)/z=H(u)$. Put $\Sigma(u)=S(\ell(z))/z$ and $W(u)=z(D_X\log S)(\ell(z))$. The three initial values are one. Differentiation gives exactly
$$
 2uH'+H=h,\qquad 2uW'-W=-(1-5u)h,\qquad
 2u\Sigma'=(Wh-1)\Sigma. \tag{4}
$$
In particular $W$ and $\Sigma$ have integral coefficients through degree $k=(p-1)/2$ at every odd prime of good reduction. In these recursions $2j-1$ and $2j$ are units for $1\le j\le k$. For $H$, the sole possibly nonunit denominator in that range is $2k+1=p$. At an inert supersingular prime the invariant differential has zero Cartier operator, so $[z^{p-1}]h(z^2)$ is zero in the residue field and $[u^k]H=[u^k]h/p$ is integral. No bound on the full reduced theta series is used.

Write $P_0(u)=u^{124}Q(1/u)$, $P_1(u)=Q(-7u)/Q(0)$. Then $P_0(0)=P_1(0)=1$. Substitution in (2)-(3) gives $E=(E_2/2)z^2\Sigma^{253}P_0$, $O=(O_3/6)z^3\Sigma^{253}P_1$. The ordinary change-of-variable formula for residues now gives the following exact reads on the same polynomial:
$$
 \frac{E_{p+1}}{(p+1)!(E_2/2)}
 =[u^k]\Sigma^{253}h H^{-p-2}P_0,\qquad
 \frac{O_p}{p!(O_3/6)}
 =[u^{k-1}]\Sigma^{253}h H^{-p-1}P_1. \tag{5}
$$
The positive bad-Selmer gate $E_{p+1}\in p^2$ therefore forces the first read to vanish modulo $p$. The negative gate $O_p\in p^3$ forces the second to vanish modulo $p^2$. These assertions exclude the fixed finite set of bad denominators and of nonunit contacts. Through the required degrees $H^{-p}=1\bmod p$ and $H^{-p}=1-p\log H\bmod p^2$, since degrees are less than $p$ and $H(0)=1$. In the positive read the contribution of $H_k$ from $hH^{-p-2}$ is $(p-p-2)H_k=-2H_k$; $\Sigma_k$ is computed from $h$ and $W$, and modulo $p$ does not depend on $H_k$. The negative read involves only coefficients of smaller index. Thus a simultaneous Bézout argument for the reciprocal polynomials alone would still have to match these different linear coefficient functionals and the exact correction $-p\log H$.

## II. Rational descent and integral interpolation of the last logarithm coefficient

This supplements the fixed reciprocal degree-124 Jacobi formula. Retain its notation and the normalized rational model $Y^2=x^3-595x-5586$, $s=x+14$.

### Rational coefficients on exactly this model

Put $x_1=(1+2f\tau)/2$, $I_1=\mathbb Z+x_1\mathbb Z$, and write $r=1138$, $s_0=1125$, $J=2f(s_0\tau-r)$. The norm equation $N r^2-brs_0+Cs_0^2=1$ gives $J\bar J=1$. Directly
$$
 J=2s_0 x_1-s_0-2fr,\qquad
 J\bar x_1=(s_0+2fr)x_1+s_0(C-1)/2-2fr-rb/2 .
$$
Both constant terms are integers since $b,C,s_0$ are odd and $r$ is even. Hence $J\bar I_1\subset I_1$, and equal covolumes give equality. The real half-period class remains fixed by this identification since $s_0$ is odd.

Use the integral weight-eight and CM-frame descent of the rational-square note to get $Z_{j,\epsilon}/Z_{1,\epsilon}\in K$, where $K=\mathbf Q(\sqrt{-7})$. The simultaneous normalization there is $\Omega_\tau=\Omega_E/\kappa$, where $\kappa\mathcal O_K=\mathbb Z+\tau\mathbb Z$ and $\Omega_E\mathcal O_K$ is the period lattice of the rational model $X_0(49)$. The prequotient lattice $\frac12(\mathbb Z+2f\tau\mathbb Z)$ is another proper maximal-order ideal, so equals $\lambda\mathcal O_K$ for $\lambda\in K^\times$. Scalar $\kappa/\lambda$ therefore identifies the prequotient in its original differential with the rational maximal-order model. The normalized quotient isogeny and the final coordinate change $(4,8)$ change its differential by a rational factor. The final homothety $\eta$ from the original $\Lambda=(\Omega_\tau/2)I_1$ to the short model thus lies in $K^\times$.

The period lattice of the latter rational Weierstrass differential is invariant under complex conjugation. Consequently multiplication by $\bar\eta/(\eta J\Omega_\tau/\bar\Omega_\tau)$ preserves $\Lambda$, using $J\bar I_1=I_1$ above. Its units form $\{\pm1\}$. The true Fricke formula gives
$$
 \overline{Z_{j,\epsilon}/Z_{1,\epsilon}}
   =(J\Omega_\tau/\bar\Omega_\tau)^{2j-2} Z_{j,\epsilon}/Z_{1,\epsilon}.
$$
It follows that $\eta^{2-2j} Z_{j,\epsilon}/Z_{1,\epsilon}\in K\cap\mathbb R=\mathbb Q$. These are the normalized Taylor derivatives in the *same* rational model on which $e_U=-14$, $A=-7$, $s_2^*=9$. Its $x,B,S$ have rational Laurent coefficients, directly by the Weierstrass equation and the splitting constant. Taking successive Laurent coefficients in the positive source proves that its monic $Q(s)$ has rational coefficients, and the reciprocal formula does the same for the negative polynomial.

### The canonical last digit from a fixed degree-seven isogeny

Let $z=1/\sqrt{x+14}$, fixed by $z/X\to1$ at zero. For the true endomorphism $\delta=\sqrt{-7}$ define the odd algebraic germ
$$
 g(z)^2=\frac1{x([\delta]P)+14},\qquad g'(0)=\delta .
$$
It is integral at every sufficiently large inert prime. Indeed the normalized seven-isogeny with kernel polynomial $k=x^3+63x^2+1211x+7357$ and the inverse coordinate scaling give
$$
 x([\delta]P)=\delta^{-2}\left(x(P)+\sum_{Q\in\ker[\delta]\setminus 0}\big(x(P+Q)-x(Q)\big)\right).
$$
The input $x(P)=z^{-2}-14$ and the sum is a fixed rational function of $x(P)$ with rational coefficients. After removing the double zero under the square root, the remaining unit series has unit constant and a unique square root with the prescribed sign at every such odd prime.

Write $\ell(z)=zH(z^2)$, $H_i=h_i/(2i+1)$, $h_i=[u^i](1-42u-7u^2)^{-1/2}$. The exact identity $\ell(g(z))=\delta\ell(z)$, evaluated at $z^p$ for $p=2k+1$, gives
$$
  H_k=
  \frac1{\delta-\delta^p}
       [z^p]\sum_{i=0}^{k-1}\frac{h_i}{2i+1}\,g(z)^{2i+1}.
$$
All denominators are units at $p>7$ inert in $K$, including $\delta-\delta^p$ since it reduces to $2\delta$. Thus computing the top coefficient to precision $p^j$ needs only precision $p^j$ in this fixed algebraic formula. In the common kernel $\Phi=\Sigma^{253}hH^{-p-2}$ the two exact normalized reads are $[u^k]\Phi P_0$ and $[u^k]\Phi uHP_1$, where the $P_i$ are fixed reciprocal polynomials. Their arguments differ by the factor $uH$ on the second polynomial; neither an identity in their ideal nor the nonvanishing of their Wronskian directly supplies a valuation bound for these reads.

## III. The two intrinsic CM directions and the complete finite vector

Use the rational Jacobi model and the notation of the fixed degree-124 reciprocal calculation. Set $N=253$, so $f=8N$, and use $v=2w$, $\tau_1=1/2+f\tau$ as normalized periods. Write $\chi_N=(\cdot/11)(\cdot/23)$ and $\zeta_N=e(1/N)$. The following construction of the positive original Jacobi section needs only division points on the rational minus-28 CM curve and finite algebraic operations. The reciprocal gives the negative mark.

### The original finite vector and all phases

Let $P=1/N$, $V=\tau_1/N$ on the torus with lattice $\mathbb Z+\tau_1\mathbb Z$. Define the half-integer-index basis of its theta space by
$$
 s_j(v)=\sum_{a\in N/2+j+N\mathbb Z} e\big(a^2\tau_1/(2N)+a v\big),\qquad j\bmod N .
$$
Every section below is multiplied by the same reduced Gaussian when comparing invariant frames. From the original $\Theta(v/2)$, substitute $a=m/2$ and $\tau=(\tau_1-1/2)/(8N)$. Its old coefficient is
$$
 \chi_8(m)\chi_N(m)e(-m^2/(16N)).
$$
CRT writes the last root of unity as $e(-N^{-1}m^2/16)\zeta_N^{-16^{-1}m^2}$, where the inverses are taken in their respective residue rings. The product of its first factor and $\chi_8(m)$ is independent of the odd index $m$: changing $m^2\bmod16$ from 1 to 9 reverses both signs. With $m=2j\bmod N$ the remaining vector, up to a nonzero common constant, is exactly
$$
         \sum_{j\bmod N}\chi_N(j)\zeta_N^{-j^2/4}s_j .
$$

The symmetric finite Heisenberg lifts are
$$
 T_P f(v)=-f(v+1/N),\qquad
 T_V f(v)=e(\tau_1/(2N)+v)f(v+\tau_1/N).
$$
Thus $T_Ps_j=\zeta_N^j s_j$, $T_Vs_j=s_{j+1}$ and $T_PT_V=\zeta_N T_VT_P$. Each has order $N$ and conjugation by inversion sends it to its inverse. For any order-$N$ point these two properties characterize the lift in the theta group: changing the scalar requires both its square and its $N$th power to be 1. These lifts and the reduced-Gaussian versions define the same finite translations after changing trivialization.

Set $V_0=V-P/2$, with the inverse of two in $\mathbb Z/N$. At the actual original CM mark, multiplication by $\delta=\sqrt{-7}$ gives
$$
 [\delta]P=-bP,\qquad [\delta]V=bV-bP,\qquad [\delta]V_0=bV_0 .
$$
Indeed $\delta=8f\tau_1-b-4f$ and $\delta\tau_1=(b+4f)\tau_1-(2f+b+2fC)$. These two eigendirections are distinct at each of 11,23. From the stated commutator and symmetric lift, $T_V=\zeta_N^{-1/4}T_{P/2}T_{V_0}$. Since $T_{P/2}s_0=s_0$, it follows that $T_V^j s_0=\zeta_N^{j^2/4}T_{V_0}^j s_0$. The original positive source is therefore a constant times
$$
             s_+=\sum_{j\bmod N}\chi_N(j)\,T_{V_0}^j s_0.             \tag{1}
$$
Changing the generator of the second eigendirection only multiplies (1) by $\chi_N$ of a unit; changing the generator of the first does not change $s_0$ except for its scalar.

### Finite algebraic construction

Here $s_0(v)=\vartheta_2(Nv;N\tau_1)$. Its zero divisor is $U+\langle P\rangle$, where $U=1/2$ is the original dual two-torsion point. In the rational frame for $D=(N-1)(0)+(U)$ this even section is therefore, up to a scalar,
$$
 f_0(x)=\prod_{\{T,-T\}\subset\langle P\rangle\setminus\{0\}}(x-x(U+T)).
$$
The frame means dividing by $S^N B$. For $v_0$ any generator of the second eigendirection, form the usual rational Miller function $f_{N,-v_0}$ with divisor $N(-v_0)-N(0)$ and let $g_{U,-v_0}$ be the chord divided by the vertical at $U-v_0$. Define $w=f_{N,-v_0}/g_{U,-v_0}$. Its divisor is $D-v_0-D$ in the sense of translated divisors, namely $(N-1)(-v_0)+(U-v_0)-(N-1)(0)-(U)$. The operator $Gf(X)=w(X)f(X+v_0)$ acts on $H^0(D)$. Its scalars $a=G^N,\ b_0=(\iota G\iota)G$ can be computed at any regular point, where $\iota f(X)=f(-X)$. The needed symmetric lift is $T_{v_0}=b_0^{(N-1)/2}G/a$, since $a^2=b_0^N$ by conjugation and composition. This computes every term of (1) algebraically. Their sum in this frame equals a scalar times $(x-e_U)Q(x-e_U)$ by the earlier exact Jacobi formula. It gives the fixed monic rational $Q$ without numerical recovery of any complex periods.

## IV. Integral specialization and the rational resultant

Use the rational differential and the two actual CM eigenspaces of the preceding construction, with $N=253$ and $U=(-14,0)$. Set $l=512579$ and choose the embedding $\sqrt{-7}\mapsto(-7)^{(l+1)/4}$ in $\mathbf F_l$. The curve has good reduction and its $N$-division and order-two markings extend étale. The script verifies that $P=(119948,415692)$ and $V_0=(188201,342917)$ have exact order $253$ and satisfy $[\sqrt{-7}]P=-bP$, $[\sqrt{-7}]V_0=bV_0$. The two eigenvalues differ at 11 and 23. These points are therefore bases of the two intrinsic summands. Over an unramified extension they have unique lifts to the corresponding étale division points. Changing either generator has only the scalar effect proved above.

The monic product for $f_0$ is integral on this model. Its 126 roots are the distinct $x(U+jP)$ for nonzero $j$ up to sign, since $U$ has order two and $\langle P\rangle$ has odd order. On every orbit used to evaluate $G$, the intermediate Miller denominators and the theta-group scalars used as divisors are explicitly inverted in the residue field. They are therefore units in the lifting ring. The theta-group identities hold upstairs and downstairs. The specialized signed theta section, with this one common scalar, is $s$ times a polynomial of degree at most 124. At the first 125 test points with distinct $s$ the Vandermonde determinant is a unit. The integral values determine integral coefficients upstairs. The leading coefficient is a unit by direct reduction of the interpolant, so dividing by it yields the actual monic characteristic-zero $Q$ reduced modulo $l$. Five further evaluated points agree. The nonzero constant term justifies reduction of the normalized reciprocal $P(s)=s^{124}Q(-7/s)/Q(0)$.

The symmetric Miller scalar is $474197$. The SHA-256 of the 125 ascending coefficients written in usual decimal notation, joined by commas without spaces or a final separator, is
**5233eecc6689f0dc95477690cc822d4272062b3076e7769c434ee615b845810e**.
Polynomial division gives $\gcd(\bar Q,\bar P)=\gcd(\bar Q,\bar Q')=1$. Hence $\operatorname{Res}(Q,P)$ and $\operatorname{disc}(Q)$ are nonzero rational numbers and units at $l$. The nonvanishing here is a property of the characteristic-zero polynomials on the fixed rational curve. The two functionals at each study prime are given by (5) of Part I.

## V. Exclusion of torsion for all 248 points

Let $Q$ be the normalized rational degree-124 Jacobi polynomial and $P(s)=s^{124}Q(-7/s)/Q(0)$. All the points above the roots of either polynomial on $Y^2=s(s^2-42s-7)$ are nontorsion. The positive degree-253 theta section therefore has two copies of the origin, three of its marked rational two-torsion point $U$, and 248 distinct non-torsion zeros. The negative section exchanges the orders two and three and translates these 248 points by $U$. The two non-torsion subsets are disjoint by the rational resultant theorem.

For any root $s_0$ of $Q$, put $T=(s_0,y_0)$. If $T$ is torsion and a prime $r>249$ divides its order $m$, then $T'=[m/r]T$ has order $r$. Its $x$-coordinate lies in $K(s_0)$, of degree at most $124$ over $K=\mathbf Q(\sqrt{-7})$. This uses only the usual even rational multiplication function on $x$; $y_0$ need not belong to this field. The CM reduced Cartan theorem for a Weber function shows $[K(x(T')):K]\ge(r-1)/2$; see [Bourdon–Clark, *Torsion points and Galois representations on CM elliptic curves*, Theorem 1.4 and the Weber-function description preceding it](https://arxiv.org/abs/1612.03229). Indeed the ring class field of the order of discriminant $-28$ is $K$ since its class number is one. Because its units are exactly $\{\pm1\}$, $x$ is a Weber coordinate after an affine $K$-change. At such an $r$ the order is maximal locally. The split Cartan orbit of any nonzero vector modulo the sign has size at least $(r-1)/2$, and the nonsplit Cartan orbit has size $(r^2-1)/2$. Either contradicts the degree bound. Thus only primes up to 249 can divide the order of a torsion $T$. This deduction includes all exponents at 2 by imposing no bound at all on powers of any allowed prime.

At the auxiliary $l=512579$ from the rational-resultant check, all characteristic-zero roots have integral reductions because $Q$ is monic and integral there. Their reductions stay simple, as the polynomial Euclidean algorithm gives $\gcd(\bar Q,\bar Q')=1$. Also $\bar Q(0)\ne0$. A coordinate root over the residue field has degree $d\le124$, and either elliptic point above it lies in $\mathbf F_{l^{2d}}$. Hasse's bound and the two independent rational $253$-torsion points give the unique trace $t_1=508$, since $253^2$ divides $l+1-t_1$. Put $t_0=2$, $t_n=508t_{n-1}-l t_{n-2}$. For each $1\le d\le124$ take the part of $l^{2d}+1-t_{2d}$ supported on primes at most 249. Let $B$ be the least common multiple of these 124 integers. If a reduction comes from a torsion $T$, its order divides $B$ by the good reduction group homomorphism. No injectivity assumption on reduction is required.

Test this condition simultaneously in $R=\mathbf F_l[s]/\bar Q$. Start on the Kummer line from $P=(s:1)$. Doubling and differential addition with fixed difference $P$ are
$$
( X:Z )\longmapsto
\big((X^2+7Z^2)^2:4XZ(X^2-42XZ-7Z^2)\big),
$$
$$
 (X_1:Z_1),(X_2:Z_2)\longmapsto
 \big((X_1X_2+7Z_1Z_2)^2:s(X_1Z_2-X_2Z_1)^2\big).
$$
They follow by adding $P_1\pm P_2$ in the Weierstrass group. The ladder begins at $(1:0),(s:1)$, maintains two consecutive multiples and uses no division. At a specialized point with $s\ne0$, if an addition formula ever had both coordinates zero then all subsequent multiples using that pair are zero pairs; the final check that the denominator has no root also excludes such degeneracies on a path contributing to the answer. Alternatively the fixed difference has finite nonzero coordinate and differs from $(0,0)$, hence the differential addition law is complete at the applicable pairs. Here $B$ is the 416-bit integer

119450367162707481112392394555845891031742419766117632342038167031601839079280522700603206230902972191272141401396251197440000.

The denominator $Z_B$ of the first ladder output satisfies $\gcd(\bar Q,Z_B)=1$. Consequently no specialized point is annihilated by $B$, proving all the assertions. This computational test is on one fixed auxiliary prime, whereas the resulting nontorsion and relative-primality statements hold on the fixed characteristic-zero curve.

For a smaller independent illustration the cubic factor $s^3+182034s^2+1553s+163233$ of $\bar Q$ is irreducible over $\mathbf F_l$. Write $x=s-14$ and $d_0=x^3-595x-5586$ in the cubic field. This $d_0$ is a nonsquare. The point $(d_0x,d_0^2)$ on the twist with coefficients $-595d_0^2,-5586d_0^3$ has group order dividing $134673586602206656$. Its part supported on primes up to 249 is $9664=2^6\cdot151$. Multiplication by $9664$ gives coordinates $(348247+259096s+173787s^2,\ 46143+394271s+439036s^2)$; the full group order kills the point. The uniform ladder is what treats all 124 roots.

These fixed algebraic points are genuine divisors of the Jacobi sections. A comparison from their elliptic logarithms to a nonvanishing derivative of the original study-prime Honda rows would require an additional identity.

## VI. Exact contacts of the two original unary derivatives on the modular curve

Keep the two primitive unary theta forms $F_+,F_-$ of the full minus-seven central-period identity, of weights $w=1/2,3/2$. Their Fourier series are $\sum_m\chi_+(m)q^{m^2}$ and $\sum_m\chi_-(m)m q^{m^2}$. The CM markings and fixed algebraic periods are the original ones. For every sufficiently large good inert $p$, their complete residual derivatives at the target orders $j_+=(p+1)/2$ and $j_-=(p-1)/2$ are
$$
 D^{j_+}F_+= A DF_+ +\tfrac12(DA)F_+,\qquad
 D^{j_-}F_- = A F_- .                                            \tag{1}
$$
These are identities on the modular curve in characteristic $p$, where $A$ is the Hasse invariant and $D$ is the usual raising on enhanced Hodge frames, normalized to $q\,d/dq$ in the Tate splitting. The display is covariant with respect to the algebraic choice of horizontal complement. Relative to any nonvanishing frame, the left sides have **exact** normal orders one and two at the original supersingular CM point.

### Complement calculation and Fourier normalization

One can work on a smooth prime-to-$p$ fine cover trivializing the fixed multipliers, then descend. More intrinsically, $F_\pm$ have integral models with their fixed half-integral multipliers away from a finite set by the theta transformation and the $q$-expansion principle. The raising operator is the Ramanujan derivation on frames with a de Rham complement. It acts on a local square root by the chain rule ($2$ is invertible); hence the usual formal weight identities hold for $w\in \tfrac12\mathbb Z$. In the translation of a fixed complement by $c$ times the Hodge line one has
$$
 (D^j F)_c=\sum_{a=0}^j {j\choose a}(w+j-1)_{\underline a}
             c^a D^{j-a} F.                                      \tag{2}
$$
Here the sign of $c$ is chosen so that $(DF)_c=DF+wcF$. The formula follows either by the weight-$w$ slash law and the chain rule or by commuting lowering past $j$ raising operators: $L D^j F=j(w+j-1)D^{j-1}F$ for $LF=0$, then applying $\exp(cL)$. The coefficients are integral, including in each application before reduction.

For both original indices $w+j-1=p/2$. Every nonconstant term in (2) vanishes in characteristic $p$. The values $D^j F$ thus define genuine modular forms of weights $w+2j$ on the original tame level. The expression $A DF -w(DA)F/(p-1)$ similarly descends, by the weight $p-1$ of $A$. Its $q$-expansion is $q\,dF/dq$ since $A(q)=1$. For $F_+$ the operator $D^{j_+}$ multiplies the $m$-summand by $m^{p+1}\equiv m^2$, even if $p\mid m$. For $F_-$ it multiplies it by $m^{p-1}$, and the original coefficient already contains $m$; its reduced series is precisely $F_-$. The weights agree with the right sides, giving (1) by the $q$-expansion principle. Both sides transform identically at tame level and under the square-root multiplier. In particular the Fourier identity does not invoke an ordinary splitting at the supersingular point.

By the fixed-order calculation, the two $F$ have characteristic-zero simple zeros at that very point. Their first derivatives are fixed nonzero algebraic numbers after the CM period normalization, hence remain units outside a fixed finite set. The Hasse invariant has a simple zero at the good supersingular lift on the tame fine curve. In any datum with nonzero Kodaira–Spencer parameter, let $A',F'$ denote the corresponding residual derivatives. At the origin (1) then gives the first nonzero normal derivatives $(3/2)A'F'_+$ and $2A'F'_-$ respectively. More precisely the latter is the second derivative on the negative source. The true CM complements and smooth frames of either period convention differ by units and lower contact terms, so the asserted orders are intrinsic. Equivalently the adjacent actual algebraic values $D^{j_++1}F_+(\tau)$ and $D^{j_-+2}F_-(\tau)$ are units at each sufficiently large inert $p$. This last equivalence uses that the section $D^{j}F$ is complement independent mod $p$ *on the whole enhanced curve*. Hence applying another raising differentiates the same coefficient modulo $p$. At an exact zero the weight part does not alter its first nonzero derivative.

The bad usual-Selmer conditions concern $D^{j_+}F_+(\tau)\in p^2$ or $D^{j_-}F_-(\tau)\in p^3$ on those two central rows, whereas (1) prescribes the local shape of their reductions. The fixed higher units identify their normal directions; the $p$-adic displacement from the true CM lift remains to be determined.

### The first divided change of complement

At the true central point, put $Z_d=(D^d F)(\tau)$ with the algebraic normalization. The first divided discrepancy under any integral complement shift is exactly
$$
 \frac{(D^jF)_c-Z_j}{p}
 \equiv \frac12\sum_{a=1}^j {j\choose a}(-1)^{a-1}(a-1)!c^a Z_{j-a}
 \pmod p .                                                       \tag{3}
$$
All the displayed lower derivatives are integral in the given smooth prime-to-$p$ frame. The coefficient at $a=j$ vanishes since $Z_0=0$. For $j\ge2$ the coefficient at $a=j-1$ is nonzero in characteristic $p$: it is $j(-1)^{j-2}(j-2)!Z_1/2$. Thus the change of frame is a polynomial of exact degree $j-1$. In particular a different de Rham complement can change the very divided digit under study. The two canonical bad-Selmer evaluations retain their original complement.

The [standalone arithmetic certificate](../scripts/check_original_jacobi_124_and_its_torsion_support.py) uses only the Python standard library. Running it calculates the polynomial from the two actual CM kernels, five extra interpolation values, both polynomial gcds, all 124 extension-degree bounds and their common multiplication test. The cubic factor gives the additional finite-field check reported in Part V.
