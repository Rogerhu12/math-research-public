# R2117 — Full local torsion comparisons at the original prime, two, and both original endpoints

Write $P=p^h$, $p>37$, and use the actual original half equation
$$
 U-V=2z^2,\quad U=3^jX^{4P},\quad V=Y^{4P},\quad j=1,5,\quad
 XY=b,\quad (z,6XY)=1 .
$$
The original signed pole congruences at least modulo $p$ are assumed, so all primes dividing $XY$ are $\pm1\bmod p$. For $F:y^2=x^3+4x^2+6x$ use the two actual Frey models and the reference pair
$$
\begin{array}{c|cc}
 &a_2&a_4\\\hline
 E&4z&2U\\
 E'&-8z&-8V\\
 F_{j,s}&4s z_j&2\cdot3^j\\
 F'_{j,s}&-8s z_j&-8 ,
\end{array}
\qquad z_1=1,\quad z_5=11.
$$
The remaining coefficients in $y^2=x^3+a_2x^2+a_4x$ are zero. Primes $q\mid a$ refer to the opposite endpoint of this same rational half. At $j=1$ the reference is the quadratic twist $F^{(s)}$; at $j=5$ it is a rational degree-five quotient of $F^{(-s)}$ by the explicit degree-five map proved in Appendix A below. Each primed model is the quotient of the corresponding unprimed model by $(0,0)$. The [common-exponent theorem](R2117-the-full-common-perfect-power-exponent-of-an-original-half.md) already gives a global isomorphism $E[D]\simeq F^{(e)}[D]$, where $D$ is the prime-to-$30$ part of $P\gcd_{q\mid b}v_q(b)$: apply its first-layer statement to the base $b^{P/p}$. In particular $P\mid D$. The comparisons below give explicit local models and signed consequences for this global module.

## Full local level at the original prime

There is a sign $s=\pm1$ such that the two pairs $E,F_{j,s}$ and $E',F'_{j,s}$ have Weil-pairing-preserving, Galois-equivariant isomorphisms on their full $p^h$-torsion over $\mathbf Q_p$. If the original signed normalizer containment holds at genuine level $p^h$ so that **each** prime of $XY$ is $\pm1\bmod p^h$, replace $p^h$ in both local conclusions by $p^{2h-1}$.

Indeed $X^{2P}=Y^{2P}=1\bmod p^{h+1}$ from the baseline congruence, and modulo $p^{2h}$ under the stronger congruence. The primitive equation then gives $z=s z_j$ at the same precision, since $z_j^2=(3^j-1)/2$ and $p\nmid 2z_j$. The displayed coefficients agree at the stated precision, and both curves have good reduction at $p$ by $p\nmid 6XY$.

Here is the local comparison that lifts the coefficient equality. If two good elliptic Weierstrass models over $\mathbf Z_p$, $p\ge3$, agree modulo $p^{n+1}$ with $n\ge1$, their $p^n$-torsion modules are symplectically isomorphic over $\mathbf Q_p$. Take $\mathcal O=\mathcal O_{\mathbf C_p}$ and use the common proper smooth elliptic scheme modulo $p^{n+1}$. The reduction map into its $\mathcal O/p$-points injects on $p^n$-torsion: its kernel consists of formal parameters of valuation at least one, and the formal logarithm is an isomorphism on this group onto $p\mathcal O$. More generally $[p^n]$ is an isomorphism from this kernel onto the subgroup of parameters in $p^{n+1}\mathcal O$. For completeness the formal logarithm has linear coefficient one and its coefficients of degree $k$ have denominator dividing $k$, since it integrates an integral invariant differential. At valuation at least one, for $k\ge2$ one has $k-1-v_p(k)>0$ when $p\ge3$; the nonlinear part is strictly contracting on $p\mathcal O$. This proves the asserted isomorphism and inverse by successive approximation, also on every deeper integral power.

The image of the torsion modulo $p$ consists precisely of points which lift to a point killed by $p^n$ modulo $p^{n+1}$. One implication is reduction of an actual torsion point. In the other direction lift the latter truncated point to the full smooth model over $\mathcal O$, by smooth lifting and $p$-adic completeness. Its $p^n$-multiple lies in the formal subgroup of depth $n+1$; subtract the unique correction in the subgroup of depth one to make the lift torsion. The corrected lift has the prescribed reduction modulo $p$. Thus both curves give the same subgroup of the common $\mathcal O/p$-points, with the same group law and Galois action. Weil pairings reduce functorially to the same value on the common elliptic scheme modulo $p$. Reduction on $\mu_{p^n}$ is injective modulo $p$ because a nontrivial $p$-power root of unity has $v_p(\zeta-1)\le1/(p-1)<1$. This proves true preservation of the pairing, including at supersingular reduction.

At an ordinary $p=3\bmod4$ the already established global residual comparison $E[p]\simeq F^{(e)}[p]$, $e=(z/3)$, additionally forces $e=s$ for $j=1$ and $e=-s$ for $j=5$. In fact the étale quotient at ordinary reduction is the unique one-dimensional unramified quotient and arithmetic Frobenius on it has eigenvalue $a_p\bmod p$, a unit. The fixed reference has the same trace as $F^{(s)}$ or $F^{(-s)}$ respectively, by its degree-five isogeny in the second case. Changing that twist sign at $p=3\bmod4$ multiplies the unit eigenvalue by $-1$. This sign test does not require ordinary logarithmic depth for $g=(1+\sqrt{-2})/(1-\sqrt{-2})$.

## Dyadic reduction by one of four fixed models

Choose the fixed model $F_0$ by $z\bmod8$:
$$
 \begin{array}{c|rrrr}
 z\bmod8&1&7&3&5\\\hline
 F_0&F_{1,+1}&F_{1,-1}&F_{5,+1}&F_{5,-1}.
 \end{array}
$$
Then for **every odd prime $\ell$** over $\mathbf Q_2$ one has a Weil-pairing-preserving isomorphism of complete Tate modules $T_\ell E\simeq T_\ell F_0$. The two primed models likewise have symplectically isomorphic Tate modules, by composition with the two respective degree-two isogenies (their pairing multipliers cancel). In particular for $\ell=p>37$, $T_p E$ is locally isomorphic to $T_p F^{(e)}$ with an available multiplier of squareclass $1$ if $z=\pm1\bmod8$, and $5$ if $z=\pm3\bmod8$.

Indeed $a_2(E),a_4(E)$ coincide with the chosen entries modulo $32$: $X^{4P}=1\bmod16$, $3^j=3\bmod16$, and $44=12\bmod32$. These integral models have $v_2(\Delta)=9$, $v_2(c_4)=5$ and hence potentially good reduction. For $E$ this also follows from $\Delta=-2^9U^2V$ and $c_4=32(U-4V)$, with $U,V$ odd; the fixed models correspond to the trivial rational endpoints $X=Y=1$.

For an integral proof of the dyadic comparison, choose a finite Galois extension $L/\mathbf Q_2$ giving good reduction to $F_0$ and a change
$$
            x=u_0^2 x'+r,\qquad y=u_0^3 y'+u_0^2 s_0x'+t_0
$$
to a good model there. Normalize $v_2(2)=1$. The discriminant transformation forces $v_2(u_0)=3/4$. Also $r$ is integral. Take any nonzero three-torsion point over a further extension. Its abscissa in the original integral model is integral, by the three-division polynomial with leading coefficient the unit $3$. In the good model the point specializes away from the origin by injectivity of prime-to-two torsion and so also has integral abscissa. The change of variables then gives the claim.

Apply this same change to $E$. Only the two starting coefficients $a_2,a_4$ differ, by multiples of $32$. Their contribution to the difference of the transformed equations comes from
$$
 u_0^{-6}\big(\Delta a_2\,(u_0^2x'+r)^2+\Delta a_4\,(u_0^2x'+r)\big).
$$
Every coefficient here has positive valuation since $r$ is integral and $5-6(3/4)>0$. Thus both transformed curves have integral equations and the identical good special fibre. The descent actions on this fibre coincide. For each Galois element the coordinate transformations between the two conjugate good models are built from the same original change and its conjugate; their coefficients, as isomorphisms in both directions on good models, are integral with unit leading scalings. One can verify that integrality directly: on an affine admissible transformation between good models the abscissa translation is integral by a three-point as above; for the ordinate, two prime-to-two torsion points with distinct reduced abscissas establish integrality of its linear coefficient and translation from their integral ordinate values. Such points exist on the good geometric fibre, and lift by prime-to-two torsion specialization. Consequently the reduced affine transformations are identical on the two fibres. Specializing prime-to-two torsion is a Galois-equivariant bijection with these descent actions, preserving Weil pairings. This proves the dyadic comparison without a list of inertial types.

The fixed comparison with $F$ uses the sign $+1,-1,-1,+1$ in the order of columns shown, namely $\epsilon_2=(-1)^{(z-1)/2}$. This equals $e$. Indeed at every odd prime $r\mid z$ the original equation gives $3^j=(Y/X)^{4P}\bmod r$ with $r\nmid 6XY$, so $(3/r)=1$. Consequently $(3/z)=1$, taking the positive original $z$ of the denominator factorization (or checking the two signs simultaneously). Quadratic reciprocity gives $1=(z/3)(-1)^{(z-1)/2}$. In the last two columns the five-isogeny yields the stated squareclass for the comparison with $F^{(e)}$; its inverse on $T_p$ has multiplier $1/5$ and the same squareclass. This gives an explicit available local comparison. It need not be the unique local symplectic type when the endomorphism centralizer has other determinants.

## At three and at a tested pole

At three $E$ has minimal multiplicative reduction, $v_3(\Delta_E)=2j$ and splitting character $e=(z/3)$ by the tangent lines at the node of $y^2=x^2(x+4z)$. The fixed $F^{(e)}$ has the same splitting character and $v_3(\Delta)=2$. Therefore their full $T_p$ over $\mathbf Q_3$ are isomorphic, with an available Weil-pairing multiplier of squareclass $j$. To check the units and twists, use the common unramified quadratic character removing the splitting sign. The two resulting Tate periods at three have precisely the indicated valuations. All units of $\mathbf Z_3^\times$ have unique compatible $p^n$th roots there, since the residue field unit group has order two and $p>37$. The Kummer classes of the periods on the two split Tate modules therefore differ by the factor $j$ in $H^1(\mathbf Q_3,\mathbf Z_p(1))$. In compatible bases the inertia exponents and full extension cocycles differ by this factor (up to a coboundary). The diagonal comparison with determinant $j$, a $p$-adic unit, identifies the two modules. Twisting both back by the same sign preserves this calculation. This also recovers the earlier determinant comparison modulo $p$.

At any $q\mid b$, the full finite $P$-level of the true curve $E$ has the following explicit local description. Set
$$
 (\varepsilon,c)=
 \begin{cases}
 ((z/q),\,2^{-12}3^{2j}) & q\mid X,\\
 ((-2z/q),\,-2^{-6}3^{-j}) & q\mid Y.
 \end{cases}
$$
Take the split Tate curve over $\mathbf Q_q$ with parameter $c q^P$, and twist by its unramified sign $\varepsilon$. Its $P$-torsion and that of $E$ are symplectically isomorphic. The model is multiplicative since $c_4=32(U-4V)$ is a unit here. At $X=0\bmod q$ the tangent slopes at the node are the two square roots of $4z$; at $Y=0\bmod q$ the nodal cubic is $y^2=x(x+2z)^2$, giving slopes with square $-2z$. These yield the exact twist signs in the two rows.

For the period use $w=j(E)^{-1}(1+O(j(E)^{-1}))$. Principal units at $q\ne p$ are $P$th powers. Since $j(E)^{-1}=\Delta/c_4^3$ with $\Delta=-2^9 U^2 V$, its unit-and-valuation class modulo $P$th powers equals $c$ in the indicated row: at $q\mid X$ replace $U-4V$ by $-4V$ up to a principal unit, and at $q\mid Y$ replace it by $U$. The other factors are integral powers of $X^{4P},Y^{4P}$ and hence have trivial class globally. This proves $w/(c q^P)\in\mathbf Q_q^{\times P}$. Equal period classes yield the marked symplectic Tate isomorphism by using the same primitive root of unity and matched $P$th roots of the periods. At every $M$-inert tested pole $q=-1\bmod p$ the unit group is already $P$-divisible, so this twisted local module splits as the two cyclotomic and trivial lines. For $M$-split poles with true original Cartan containment at level $P$, one also has $q=1\bmod P$ and $4[2]+3[3]=0$ at that level, as in the [original Tate proof](R2117-exact-opposite-pole-valuations-and-simultaneous-power-residues.md). The two classes become respectively $-(36+8j)[2]/3$ and $(4j-18)[2]/3$, with coefficients units modulo $p$. Thus the full $P$-level is scalar up to the indicated twist exactly when $2$ is a $P$th power. The global common-exponent theorem transfers this entire $P$-level criterion to $F^{(e)}[P]$.

## At the opposite pole, including its own residue characteristic

Let $q\mid a$ and $n=P v_q(a)$. These primes exceed $5$ by the original signed congruence. Put
$$
 B:y^2=x^3+8x^2-2x,\qquad B':y^2=x^3-16x^2+72x ,
$$
rationally two-isogenous. At the actual pole the [exact opposite valuation](R2117-exact-opposite-pole-valuations-and-simultaneous-power-residues.md) gives exactly one of the following comparisons:
$$
 \begin{array}{c|c|c|c}
 \text{reduction}&\text{comparison curve}&
       a_2(E)-a_2(\text{comparison})&a_4(E)-a_4(\text{comparison})\\\hline
 U=9V\bmod q & (B')^{(-z/4)}&0&(9V-U)/4\\
 9U=V\bmod q & B^{(z/2)}&0&(9U-V)/4 .
 \end{array}
$$
Each entry in the last column has valuation **exactly** $n$. The models have good reduction at $q$, as $q\nmid6b$, and both twisting parameters are units. Consequently the comparison with the indicated model is symplectic on the **full Tate module at every $\ell\ne q$**, by good specialization to their identical reduced elliptic curve. At $\ell=q$ the good-model lemma above gives the finite but deep symplectic comparison on the full $q^{\,n-1}$-torsion over $\mathbf Q_q$. This last local depth uses the actual exponent of the opposite prime in $a$; mere equality of the curves modulo $q$ would not suffice. It is a lower bound on the torsion level of comparison.

There is a uniform signed consequence at all the $M$-split primes of $a$. Here $(3/q)=1$ by the fourth-power argument and $q=1\bmod3$, hence $q=1\bmod4$. In the first row $z/Y^{2P}=\pm2\bmod q$, so $-z/4$ is in the squareclass of $2$. In the second row $z/Y^{2P}=\pm2i/3$ for $i^2=-1$, so the quadratic character of the unit $z/2$ equals $(i/q)=(2/q)$; indeed $(3/q)=(-1/q)=1$ and $i$ is a square exactly for $q=1\bmod8$. Thus both twists are locally isomorphic to the twist by **the same rational number $2$** of the appropriate one of $B,B'$. The signs $e=\pm1$ are squares locally at such $q$. The common-exponent theorem, including its trace comparison when $q\mid D$, therefore gives the signed relation
$$
                        a_q(F)=(2/q)\,a_q(B)\bmod 4D                \tag{1}
$$
and identifies the actual residual modules restricted to $G_{\mathbf Q_q}$ (the two-isogeny has invertible degree). In particular the sign in the comparison is positive for $q=1\bmod24$ and negative for $q=13\bmod24$. If $q<D^2$ the congruence is an equality of integers: the [two-primary comparison](../notes/2026-12-08-the-five-isogeny-and-the-fourth-power-bound-for-each-original-pole-factor.md) gives the traces the same even residue modulo four, also for the indicated sign; their difference is thus a multiple of $4D$, of absolute value at most $4\sqrt q<4D$.

At an $M$-inert prime of $a$ one has $q=3\bmod4$ from $(3/q)=1$, so only the first row can occur. The true choice of sign in place of $(2/q)$ in (1) is now $e(-z/q)$, since $(e/q)=e$. In both split and inert cases the high-level comparisons directly proved above are with the indicated fixed local $B$-model or its quotient and its true twist. For $q\nmid D$ the full $D$-modules of the local fixed curves are also identified by the global theorem. For the $q$-primary part at $q\mid D$, combine that theorem with the good-model lemma up to $q^{\min(v_q(D),n-1)}$; the integral trace congruence at $q\mid D$ independently retains its full modulus as proved in the common-exponent theorem.


## Appendix A. A rational degree-five map with its complete polynomial certificate

This appendix makes the fixed model in the \(j=5\) branch explicit without depending on an unpublished kernel description. On
\[
 F:\quad y^2=f(x)=x^3+4x^2+6x
\]
put
\[
 \begin{aligned}
 D_0(x)&=x^2+4x+2,\\
 H(x)&=x^5+8x^4+52x^3+112x^2+68x-64,\\
 Q(x)&=D_0(x)H'(x)-2D_0'(x)H(x)\\
 &=x^6+12x^5+22x^4+48x^3+108x^2+432x+648.
 \end{aligned}
\]
Thus
\[
 h(x)=H(x)/D_0(x)^2
 =x+\frac{32(x+1)}{D_0(x)}
       -\frac{64(x^2+2x+2)}{D_0(x)^2},
 \qquad h'(x)=Q(x)/D_0(x)^3 .
\]
The exact polynomial identity
\[
 f(x)Q(x)^2
 =H(x)^3+4H(x)^2D_0(x)^2
       -154H(x)D_0(x)^4+608D_0(x)^6
\]
proves that \((x,y)\mapsto(h(x),y h'(x))\) maps \(F\) to
\(y_1^2=x_1^3+4x_1^2-154x_1+608\).
The numerator \(H\) and \(D_0\) are coprime: reduction modulo \(D_0\) gives \(H\equiv128x\), and \(D_0(0)=2\). Consequently the degree is five. The map extends to the smooth projective curves, sends the origin to the origin, and is an isogeny. Translating \(x_2=x_1+16\) gives
\[
                  y_1^2=x_2^3-44x_2^2+486x_2=F_{5,-1}.
\]
The identity of invariant differentials
\(d h/(2yh')=dx/(2y)\) fixes its normalization. Its nonzero kernel abscissas are \(-2\pm\sqrt2\). Quadratic twisting by \(-s\) therefore supplies the degree-five isogeny \(F^{(-s)}\to F_{5,s}\). An isogeny of degree five multiplies the Weil pairing by five, which proves the available multiplier used at two.

## Scope and verification

The local statements concern the actual common half and its actual two endpoint factors. They do not assert that every point of the fixed comparison curve produces an exceptional original elliptic curve. The global \(D\)-module is used only with the hypotheses already proved in the common-exponent theorem; its own-residue-characteristic trace comparison is not replaced by an assertion of an unrestricted \(q\)-adic isomorphism.

The complete source is [the immutable local comparison note](https://github.com/Rogerhu12/math-research-public/blob/eca105446ed53feac86d054833be7a677baaf02d/topics/serre-uniformity/notes/2026-12-08-full-local-frey-torsion-at-the-original-prime-two-and-the-endpoints.md). The good-model lifting argument, the integrality and descent of the common dyadic change, and each twist sign have been read in full and checked independently. The displayed degree-five polynomial identity has additionally been evaluated coefficient by coefficient in exact integer arithmetic. The exact opposite valuations used here are the formally registered [opposite-endpoint theorem](R2117-exact-opposite-pole-valuations-and-simultaneous-power-residues.md).
