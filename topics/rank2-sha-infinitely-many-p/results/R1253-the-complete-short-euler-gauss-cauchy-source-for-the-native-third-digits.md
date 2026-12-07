# R1253 — A complete short Euler–Gauss–Cauchy source for the two native third digits

Use $p\equiv5\bmod222$, $p>223$, $P=p-1$, and the actual horizontal weight-$p$ form $X_1=m_{\rm flex}^pP_p^-(\lambda)$ on $\Gamma(2)\cap\Gamma_1(3)$. Its two projected values divided by $p^2$ give the [genuine third-digit test](../notes/2026-12-07-the-automatic-second-digit-and-the-weight-p-test-for-the-third-tame-digit.md). The ordered marked variables are $M=m_{\rm flex}\lambda$, $t=\lambda^{-1}$, $Z=1-t^6$ and $m=(p-2)/3$ (this last integer is unrelated to the flex slope). Let $Q=e^{2\pi i\tau/6}$ at the cusp specified below. This note gives the two readings in characteristic zero from one explicit Dirichlet value and only the positive Fourier coefficients of index at most $m$, all prime to $p$. It also identifies exactly which of these coefficients can survive modulo $p^3$. All powers of the six fixed CM numbers in the Cauchy kernel are retained.

## The genuine cusp and its regular period

Use $\delta=\sqrt{-3}$, $\omega=(-1+\delta)/2$, $\xi=(1+\delta)/2$. In $(a,b)=(a\tau+b)/6$ coordinates put $R=(2,0)$ and $D_0=(0,3), D_1=(3,0), D_2=(3,3)$. This is an actual width-six cusp on the old marked curve. In the Tate differential put $e_{a,b}=\mathcal E_1^*((a\tau+b)/6)/(2\pi i)$ for the lattice $\mathbf Z\tau+\mathbf Z$. For $0<a<6$ its series is
$$
 {a\over6}-{1\over2}
 -\sum_{\substack{h>0\\h\equiv a(6)}}\sum_{v\ge1}\xi^{bv} Q^{hv}
 +\sum_{\substack{h>0\\h\equiv-a(6)}}\sum_{v\ge1}\xi^{-bv} Q^{hv}.
$$
This is the cotangent or Jacobi product expansion, with $a/6$ from the completed torsion coordinate. At this cusp the three actual sections give
$$
 m_{\rm flex}=-3 e_{2,0}=\tfrac12+O(Q^2),\qquad
 M=e_{2,3}+\omega e_{5,0}+\omega^2 e_{5,3}
      =-\tfrac12+\delta Q+O(Q^2),\qquad Z=-12\delta Q+O(Q^2).
$$
Thus $M_0=-1/2$ is a unit, and $Q=Q(Z)$ is a fixed integral inverse away from $2,3$.

The exact cusp period in this coordinate is
$$
                 M(Q)=M_0\,H(Z(Q)),\qquad
 H(Z)={}_2F_1\!\left(\tfrac12,\tfrac13;1;Z\right).                 \tag{1}
$$
Indeed the differential of the [normalized short target](../notes/2026-12-07-a-fixed-picard-fuchs-equation-for-the-native-divided-hasse-jet.md) is $(M/3)$ times the Tate differential before the constant coordinate rescaling is reversed. Its period on the fixed horizontal lattice generator is therefore a constant multiple of $M$. Apply the proven Picard–Fuchs equation $((1-t^6)\partial_t^2-6t^5\partial_t-6t^4)M=0$. In $Z=1-t^6$ it becomes $Z(1-Z)H''+(1-\tfrac{11}6 Z)H'-\tfrac16 H=0$. The normalized regular solution at $Z=0$ is the displayed Gauss series. No ordinary canonical subgroup is required at the CM evaluation points.

## The complete Euler factors and the exact constant

Write $\chi=\chi_{-3}$, extended by zero at multiples of $3$, and $z_0=-\delta^{1-p}$, so $z_0^2=3^{-P}$ and $z_0\equiv1\bmod p$. The [original signed divisor formula](../notes/2026-12-07-the-first-fermat-quotients-determine-both-original-third-coefficient-readings.md) simplifies at this precise cusp. If $n=2^s3^t h$ with $(h,6)=1$, its coefficient $a_n=[Q^n]X_1$ equals
$$
 {2\over3}\big(3^{tP}-z_0\chi(2^s h)\big)D_s(2^P)
      \prod_{\ell^v\parallel h}\ \sum_{i=0}^{v}\chi(\ell)^i\ell^{(v-i)P},
                                                                    \tag{2}
$$
where $D_0=\delta$, and for $s>0$,
$$
 D_s(x)=2(x^s+(-1)^s)-\frac{x^{s+1}-(-1)^{s+1}}{x+1}.
$$
For verification the real ordered weight in the old formula has $2$-part $w_2(D_i)=\omega^{-i}$ and $3$-part supported with signs on $\pm R$. The ternary component of $(a,v)/6$ is $-(a\tau+v)/3$, so $w_3=-\chi(a)$ when $3\mid v$ and zero otherwise. Summing over $v=0,3$ shows $L(a,b)=\chi(a)d_2(a,b)$, where the symmetric factor $d_2$ is $\delta$ for two odd arguments, $1$ for exactly one even argument, and $-1$ for two even arguments. Substitution in the ordered divisor sum proves (2), including the switched second sum.

The constant is
$$
 c_p=[Q^0]X_1
 =\frac{\delta^{-p}}3\left(\operatorname{Li}_{1-p}(\xi)
                         -\operatorname{Li}_{1-p}(\xi^{-1})\right)
 =\frac{\delta^{1-p}}3(1+2^p)L(1-p,\chi).                          \tag{3}
$$
Here the polylogarithms are rational functions at sixth roots of unity, so (3) is an exact algebraic value. The original ternary line has no multiplicative-axis argument. For the switched kernel the finite symplectic Fourier relation gives $L_\perp(0,b)=\delta\,L(b,0)$. Finite inversion shows that on the multiplicative axis its only values are $+1,-1$ at $v=1,5$, respectively. For example $L(b,0)$ at $b=1,2,4,5$ is $1,1,-1,-1$. The zero cotangent row on this axis gives the displayed $1/3$ after the $-4\zeta^*$, $1/6$, isogeny and parity factors. Finally $\xi^v-\xi^{-v}=\delta(-1)^{v+1}\chi(v)$. Separating the even terms in the Dirichlet series and continuing it gives (3).

For $1\le n\le2m+1$, let $r$ be the number of inert rational primes in $\mathbf Q(\sqrt{-3})$ occurring in $n$ to odd exponent, including $2$. If $r\ge2$ then $a_n=0\bmod p^3$. If $r=1$, $a_n$ is the product of a $p$-unit and $\ell^P-1$ for that unique inert prime. If $r=0$, it is a $p$-unit times $3^P-1$. Indeed a split local sum reduces to $v+1$, a unit in this range. An inert prime of even exponent gives a unit and one of odd exponent gives precisely one factor $\ell^P-1$ times a unit, as seen by differentiating its geometric sum at $1$. For $2$ the same check gives $D_s(1)=3$ for even positive $s$ and $D_s'(1)=(3s-1)/2$ for odd $s$, a unit since $s\le\log_2(2m+1)$ and $p>223$. The remaining factor in (2) is a unit for odd $r$. For even $r$ it has the valuation of $3^P-1$ because $3^{tP}/z_0=(3^P)^{t+1/2}$, with the principal-unit square root, and $2t+1<p$. This assertion classifies valuations only; the unit multipliers in (2) matter at the next digit.

## The fixed six-pole kernel and all digits

On the native old chart one has $X_1=M^p \mathcal P_p(Z)$ for a polynomial in $Z$ of degree at most $m$. This follows directly from the exponent bounds and parity, or from $X_1=(4/3)M^p(1+pL_p(1-Z))$. Hence characteristic-zero equality (1) and the inverse $Q(Z)$ give
$$
 \mathcal P_p(Z)=M_0^{-p}\left[
        H(Z)^{-p}\left(c_p+\sum_{n=1}^m a_n Q(Z)^n\right)
                         \right]_{\le m}.                            \tag{4}
$$
The truncation retains powers of $Z$ through $m$, before any CM value is substituted. In particular the evaluations do not use an analytic continuation of $Q(Z)$ to a supersingular point.

Write $Z_i=1-\tau_i^{-1}$ at the six actual $37$-quotient classes, $b_i^3=Z_i$, $A_i=M_i b_i$ in a fixed finite algebraic extension. None of the $Z_i$ is zero because $t^6=1$ is a cusp. If $\epsilon=\zeta_6$ and $i$ follows the actual Kummer rotation $d\mapsto\epsilon^i d$, the $j$th *coordinate term* of the original scalar is
$$
 \pi_j X_1=\frac{M_0^{-p}}6[Z^m]H(Z)^{-p}
   \left(c_p+\sum_{n=1}^m a_n Q(Z)^n\right)
   \sum_{i=0}^{5}
       \epsilon^{-ij}\frac{A_i^p b_i^{-2}}{1-Z/Z_i}.                 \tag{5}
$$
For each $i$, convolution with $(1-Z/Z_i)^{-1}$ implements the evaluation of the whole polynomial in (4) after multiplication by $Z_i^m$. Its coefficient is $M_i^pZ_i^m=A_i^p b_i^{-2}$ since $3m=p-2$. This expression is independent of the cube root chosen for $b_i$. The six coordinates can first be computed in the complete marked algebra before selecting a local embedding. The [fixed modular units](../notes/2026-12-07-the-supersingular-finite-part-of-the-ordinary-level-thirty-seven-logarithm.md) actually occur here:
$$
               A_i^3=M_i^3(1-\tau_i^{-1})=
                  639-1215d_i-36d_i^2+153d_i^4,\quad d_i=\epsilon^i d .
$$
Their powers in (5) multiply the complete period and Eisenstein coefficient. The nonzero full logarithm of one of their products does not determine this residue.

There is also an inversion using **only** the positive coefficients in (2). Among $m<n\le2m+1<p$ some $n$ has $v_p([Z^n]H^{-p})=1$. In fact Euler transformation gives $H=(1-Z)^{1/6}{}_2F_1(1/2,2/3;1;Z)$. Through degree $2m+1$ the reduction of the last series equals a polynomial $B$ of degree $m$, because $(2/3)_{m+1}$ first has a factor $p$ and all these factorial denominators are units. Thus the coefficients of $(\log H)'$ in that window are those of $-1/(6(1-Z))+B'/B$. This rational function has denominator of degree at most $m+1$, unit constant, and a nonzero residue at $Z=1$: the multiplicity of a root of $B$ there is at most $m$, whereas the integer representative of $-1/6$ modulo $p$ is $p-(p+1)/6>m$. Its Taylor coefficients cannot have $m+1$ consecutive zeros at indices $m,\ldots,2m$. Otherwise the linear recurrence forces all following coefficients to vanish, making the rational function a polynomial despite the pole. Since these indices plus one are units, some $[Z^n]\log H$ in the asserted interval is nonzero. Now $H^{-p}=1-p\log H\bmod p^2$ through this interval, proving the valuation statement.

At this $n$, the degree bound gives the exact equation
$$
 c_p[Z^n]H^{-p}=-[Z^n]H^{-p}\sum_{k=1}^{n}a_k Q(Z)^k .            \tag{6}
$$
If the positive coefficients are known modulo $p^h$, $h\ge2$, this recovers $c_p\bmod p^{h-1}$. An uncertainty by $p^{h-1}$ in (4) has value modulo $p^h$ proportional to $p^{h-1}M_i^p$, because $H^{-p}$ is the constant $1$ modulo $p$ through $m<p$. Both native character projections kill its last residue. Thus (5) gives those projected values to the full requested depth. The exact constant in (3) instead uses only the first $m$ positive coefficients.

## Scope of reverse interpolation

The six complete CM values alone impose only reduction modulo the fixed degree-six polynomial $\prod_i(Z-Z_i)$ on the polynomial in (4), even before discarding its even Kummer components. Away from fixed discriminant and cusp-resultant primes, multiplication by this polynomial is invertible on the truncated cusp jets at $Z=0$ because its constant is nonzero. For any fixed $k$ and $m\ge k+6$, adding $M^p\prod_i(Z-Z_i)B(Z)$ with $\deg B\le k$ keeps all six evaluations and permits arbitrary changes through cusp degree $k$; multiplication by $M(Q)^p$ and the parameter $Z(Q)$ are both invertible on that jet space. This explains why a reverse implication to a particular fixed rational-prime Fermat quotient needs further use of the actual arithmetic factors (2). The construction is a fact about the ambient marked linear system and makes no replacement of the native Eisenstein series in (5). A quantitative nonvanishing of (5) on infinitely many primes remains open.


## Reproducible check of the normalizations at the original prime

Run `node scripts/check_original_tame_eisenstein_cauchy.js` from the topic directory. The [standalone certificate](../scripts/check_original_tame_eisenstein_cauchy.js) works in the integral ring $(\mathbf Z/227^3)[\omega]$, using $(1,\omega)$ coordinates. It constructs the three Tate series from the displayed expansion, compares every Euler product with the ordered divisor sum through degree $151$, checks the Picard–Fuchs period through the same degree, and obtains the constant independently from the two rational polylogarithms. The normalized polynomial computed using only the positive rows has vanishing coefficients from $76$ through $151$ modulo $227^3$. The reported final coordinates are the coefficients after removal of $d^1,d^3$ and division by $227^2$. With the original six marked branches the output is

```json
{"p":227,"positive_cutoff":151,"degree":75,"first_invertible_row":76,"cusp_constant_mod_p3":[10031659,0],"reconstructed_constant_mod_p2":[35033,0],"native_third_digits":[170,176]}
```

This checks the ordered source through two independent coefficient constructions at the previously used prime.


## Independent verification of the characteristic-zero cusp constant

There is a direct check of (3) using only the already fixed Laurent recurrence, with no change of Fourier normalization. Write \(H_r=D^r x\) on the normalized quotient and take an odd \(p\ge5\). At \(\lambda=-1\), the three \(s_i\) are \(-1,0,0\), and all their corresponding points coalesce at the singular point \((1/3,0)\) of
\[
 y^2=x^3-x/3+2/27.
\]
The odd derivatives \(H_{p-2}\) vanish there. Thus \(P_p(-1)=0\).

At \(\lambda=1\), the three \(s_i\) are \(1/3,-2/3,-2/3\). The curve and the one nonsingular argument are
\[
 y^2=(x-2/9)(x+1/9)^2,\qquad S=(11/9,-4/3).
\]
The common term from the flex in the three weighted branches cancels. The remaining two singular branches have zero odd derivative, so the exact recurrence gives
\[
 P_p(1)={4\over3}H_{p-2}(S),\qquad
 P_p^-(-1)=-{2\over3}H_{p-2}(S).
\]
Put \(v=y/(x+1/9)\), \(a=\delta/3\), and \(w=(v-a)/(v+a)\). Then
\[
 Dv=v^2+1/3,\qquad
 D=2a\,w\partial_w,\qquad
 x=-1/9-{4\over3}{w\over(1-w)^2},\qquad w(S)=\xi.
\]
It follows that
\[
 H_{p-2}(S)=-{4\over3}(2\delta/3)^{p-2}
                   \operatorname{Li}_{1-p}(\xi).
\]
Since the actual cusp has \(m_{\rm flex}=1/2\),
\[
 [Q^0]X_1
 =2^{-p}P_p^-(-1)
 ={2\delta^{p-2}\over3^p}\operatorname{Li}_{1-p}(\xi)
 ={2\delta^{-p}\over3}\operatorname{Li}_{1-p}(\xi).
\]
The last equality uses \(\delta^{2p-2}=3^{p-1}\). For the negative even polylogarithm index, inversion gives
\(\operatorname{Li}_{1-p}(\xi^{-1})=-\operatorname{Li}_{1-p}(\xi)\).
This recovers exactly the first value in (3). Finally
\(\xi^n-\xi^{-n}=\delta(-1)^{n+1}\chi_{-3}(n)\);
separating the even terms gives the stated factor \(1+2^p\).
This proof fixes the signs and the factor \(1/3\) directly in the original Laurent source.

The root independently executed the standalone certificate quoted above, obtaining its full output, and checked two characteristic-zero polynomial identities without reduction at a prime. First the Picard–Fuchs differential identity of the linked normalized-target note was verified by clearing denominators in \(\mathbf Z[x,t]\):
\[
 4f C_x-6f_xC
 =(1-t^6)(3f_t^2-2ff_{tt})+12t^5ff_t-24t^4 f^2.
\]
All residual coefficients were zero. Second, writing \(\tau=N/41430528\) with the original six radical coefficients, reduction of
\[
 M^3(N-41430528)-V N
\]
modulo \(d^6-37\) gave six exact zero integer coefficients, where
\(V=639-1215d-36d^2+153d^4\).
These checks validate the fixed period frame and the actual algebraic units in (5), in addition to the separate finite \(227^3\) coefficient constructions.

The new expression retains the whole source and improves its finite reconstruction; it is not an assertion of its nonvanishing at infinitely many primes. The fourth-digit criterion in [R1252](R1252-an-exact-selmer-bound-from-the-native-tame-coordinates.md) must retain its additional high terms and does not follow by replacing \(p^3\) with \(p^4\) in the single-column test.
