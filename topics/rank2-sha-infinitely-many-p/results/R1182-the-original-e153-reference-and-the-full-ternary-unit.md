# R1182 — A rank-zero reference with the same genuine binary and 17-adic theta vectors as the original section

Use $K=\mathbf Q(\delta)$, $\delta^2=-3$, $\omega=(-1+\delta)/2$ with positive imaginary $\delta$. Write $S$ for [R290](R290-jzero-original-schwartz-local-weil-and-full-weight-square.md)'s original source on $E_{17}:y^2=x^3+17$. The new fixed curve is $E_{153}:y^2=x^3+153$. Its normalized theta section $R$ and the actual pullback $S(3z)$ belong to the same degree $306$ on the same curve with the same algebraic differential. They have exactly the same factors of the finite theta representation at 2 and 17. The other factor is given below by an explicit operator on $E[9]$. The new reference satisfies $R(0)=1$.

## Character, Hermitian datum and the ramified ternary place

Let $\psi_D$ be the analytic CM-type Hecke character of $E_D$, and $\chi_D=\psi_D|\cdot|_K^{-1/2}$. The sextic-twist formula and reciprocity convention are those of [R306 §1](R306-jzero-three-sextic-original-local-data-and-full-weight-squares.md). At 2 and 17 the twist ratio $153/17=9$ is a sixth power: write $9=(\sqrt[3]{3})^6$, using the unit cube map on $\mathbf Q_2$ and $\mathbf Q_{17}$, respectively. Thus the entire local characters, including uniformizers, coincide with $\chi_{17}$. The two characters have the same infinity type. Outside $2,3,17$ they are unramified.

Use $\vartheta_\delta(t)=\mathrm{rec}_{K_3}(t)(\sqrt[3]\delta)/\sqrt[3]\delta$ of [R389 §3](R389-e24-primitive-wild-local-data-and-actual-hermitian-class.md). Since $9=\delta^4$, the sextic Kummer generator for this twist is the square of the cubic generator for $\delta$. Hence
$$
 \chi_{153,3}=\chi_{17,3}\vartheta_\delta^{-2}
             =\chi_{17,3}\vartheta_\delta=\overline{\chi_{24,3}}.
$$
For the last equality, on units $\chi_{17,3}$ and the base character $\chi_{1,3}$ are the same real quadratic character. On $\delta$ their values are $-i$ and $i$, and $\vartheta_\delta(\delta)=1$. R389 gives $\chi_{24,3}=\chi_{1,3}\vartheta_\delta^{-1}$, with exact conductor $\delta^4$, so the new local character has this conductor too. The global center has sign $+1$. In fact for the same additive $\psi_{K,3}/2$, R389 computes $\epsilon(\chi_{24,3})=-i$. Conjugating the character gives $\epsilon(\overline\chi)=\chi(-1)\overline{\epsilon(\chi)}$, by conjugating the Gauss sum and changing the summation variable to its negative. Here $\chi_{24,3}(-1)=-1$, so the result is $-i$, the original $\chi_{17,3}$ local root number. Together with $\chi_{153,3}(\delta)=-i$, Yang's root-number condition at 3 is still $-1$. The other local conditions and all global root factors agree with R290, including the unramified good places. R290's positive Hermitian representative $\alpha=17$ therefore works without any change of the Gaussian or additive character; its Hilbert-symbol product and the principal idèle $\delta$ give sign $+1$. The conductor is
$$
               \mathfrak f=(2\cdot17)\delta^4,\qquad
              N(E_{153}/\mathbf Q)=|\operatorname{disc}K|\,N\mathfrak f
                                =4\cdot3^5\cdot17^2=280908 .
$$

We identify the full local Schwartz function in the original polarization $X=\mathbf Q\delta$. Take $c=\sqrt{-17}\in\mathbf Z_3^\times$ with $c\equiv1\bmod9$, which exists by Hensel lifting. For $g=x+y\delta$, the original Rao Fourier kernel for the embedding $\iota_\alpha(g)=((x,9\alpha y),(-y/(3\alpha),x))$ has quadratic phase proportional to $\alpha$. Its splitting factor is
$$
 \chi(\delta(g-1))\,\gamma_3(\alpha y(1-x)\psi_3)
                         (-3,-2y(1-x))_3.
$$
These are the normalizations of R290 (10),(20) and [R391 (3),(7)](R391-e24-original-wild-three-schwartz-and-heisenberg-transport.md). Replacing $(\alpha,\chi)=(1,\chi_{24,3})$ by $(17,\chi_{153,3})=(-c^2,\overline{\chi_{24,3}})$ conjugates the Fourier kernel after scaling each variable by $c$, preserves its absolute normalization and conjugates the splitting factor: the Weil index ignores square scalings and is conjugated on negating its additive character, whilst the Hilbert symbol has no $\alpha$ in its argument. This verifies the equality of operators for R391's generators $\omega,-\omega,g_*$ and hence on the whole norm-one torus. The pullback by $c$ fixes each $e_a=1_{a/9+\mathbf Z_3}$ because $c\equiv1\bmod9$.

Put $\zeta=e^{2\pi i/9}$ and take $f$ supported on the six units of $\mathbf Z/9$ with $f(-a)=f(a)$ and
$$
 f(1)=3+\delta(\zeta-\zeta^8),\quad f(2)=-\delta(\zeta^5-\zeta^4),
                        \quad f(4)=\delta(\zeta-\zeta^8).
$$
These are the real entries of R391 (14). Its complete norm-one invariance and the preceding equality of operators give the actual $\phi_{153,3}=\sum_a f(a)e_a$, with squared norm $18f(1)$. At 2 and 17 take literally the old functions, and at every other finite place the standard sphere. For $6\mid m$ the same finite functions apply to $\chi_{153}^{2m+1}$: the wild unit part at 3 has order three, its uniformizer value has order four, and the original restrictions at 2 and 17 are unchanged.

## Fourier series, central certificate and the common line bundle

Set $\tau_0=\delta/3,\ s_0=(1+\tau_0)/2,\ \Lambda=\mathbf Z+s_0\mathbf Z,\ \eta_1=2\sqrt3\pi,\ \kappa=51\sqrt3$. Let $v_2=(1,(1+\sqrt3)/\sqrt2,-1,(1+\sqrt3)/\sqrt2)$, and $f_{17}$ be the actual R290 array. The new finite support is $x=n/306$, with $3\nmid n$. Indeed $2x=n/153\equiv n\bmod4,\ 17x=n/18\equiv n\bmod17,\ 9x=n/34\equiv4n\bmod9$. Define
$$
 a'_n=v_2(n\bmod4)\, f_{17}(n\bmod17)\,f(4n\bmod9),\qquad
 F'(Z)=\sum_{n\in\mathbf Z}a'_n
             e^{\pi i\tau_0 n^2/612+2\pi i nZ}.
$$
With $R_{\rm raw}(Z)=e^{153\eta_1 Z^2}F'(Z)$ the Hermite generating function is exactly $R_{\rm raw}(\sqrt\kappa T/(612\pi i))=\sum b'_m T^m/m!$; the equality follows by inserting $x=n/306$ in the original Hermite kernel. The new entire series is even and only weights divisible by six survive, by the local invariances and the same global $\omega$ argument as R290. The coefficients $a'_n$ have period 612 and $(-1)^n a'_{n+306}=-a'_n$. This gives the half-period descent on $\Lambda$ exactly as R292, now to $\mathcal O(306[O])$ with zero characteristic. For $6\mid m$ the full square is
$$
  L(\psi_{153}^{2m+1},m+1)
      =\frac{C_{17}^{(0)}}{6 f(1)}\frac{(4\pi)^m}{m!}\,(b'_m)^2 .
$$
Indeed the ratio of squared finite norms to R290 is $18f(1)/3$. The $S_1$-factor $c(0)=17/27$ is identical: 3 is ramified in $K/\mathbf Q$ and does not enter $S_1$, independently of the wild conductor (see also R393). The class number, fixed infinity vector, additive measures, and volume ratio 6 are unchanged.

The central value is nonzero also without the numerical certificate. Use the nonzero point-normalized functions $A_T$ in (5) below, whose definition requires only the explicit value $P_S(x_T)=72^2\,17^4x_T^2/7$. Before normalizing the unknown central value, the Weyl formula writes $R_{\rm raw}(z/(3\Omega))=\sum_i d_i A_{T_i}(z)$ with complex constants $d_i$. All sixfold derivatives of $A_T$ agree throughout the primitive three-torsion orbit by the symmetry proved below, and $A_T(0)=1$. Thus if the raw value at zero vanished then every derivative of degree divisible by six would vanish, and all remaining derivatives already vanish by the angular symmetry. This would make the raw theta function identically zero. Its Fourier array has a nonzero entry: choose $n\equiv0\bmod4,\ n\equiv0\bmod17,\ 4n\equiv1\bmod9$ by CRT. The entry is $v_2(0)f_{17}(0) f(1)\ne0$ by R290 and R391. Uniqueness of Fourier coefficients gives the contradiction. The exact square now proves $L(E_{153},1)>0$; its nonzero central value gives Mordell–Weil rank zero by the CM rank-zero theorem. This geometric proof does not use any asserted central value to construct the point-normalized functions or establish their angular symmetry.

The independent [fixed central-value certificate](../scripts/check-e153-original-central-value.py) uses the functional equation with the conductor and sign proved above. For $q=\exp(-2\pi/\sqrt{280908})$, splitting the Mellin integral of the weight-two newform at the Fricke fixed height gives $L(E_{153},1)=2\sum_{n\ge1}a_n q^n/n$. The exact $a_n$ in that certificate come from point counts, the good-prime Hecke recurrences, and zero coefficients at the three additive places. Since $|a_n|\le d(n)\sqrt n\le2n$, the omitted absolute tail is at most $4q^{2049}/(1-q)$. All bounds in the certificate use rational or scaled integer arithmetic: Machin's identity with alternating arctangent bounds, the square-root integer remainder, and alternating exponential bounds enclose $q$, after which the geometric powers and terms are rounded outwards. Its positive lower endpoint proves $L(E_{153},1)>0$, hence $R_{\rm raw}(0)\ne0$ by the displayed square. The Mordell–Weil rank is then zero by the CM rank-zero theorem.

The public Actions run [47580206482](https://github.com/Rogerhu12/math-research-public/actions/runs/47580206482), job 145862678016, at commit 451cf802de6efa39484a2a9ff88f1d7a4f3a7542 completed successfully. Its exact enclosure is
$$
\frac{5456720264961803195506969800963975517976719243299}{10^{48}}
 \le L(E_{153},1)\le
\frac{5456720284124347347259546461857344813605390300227}{10^{48}},
$$
and the omitted absolute tail is at most
$9581272075876288330446684647814335527240/10^{48}$.
The certificate stdout SHA256 is
$\texttt{abdf8d7988704090eab457635aaf9e08df476631c63275d9e4a4299552993f53}$.
This independent finite certificate verifies the center, not any claim about infinitely many study primes.

Write the old raw R292 section as $S_{\rm raw}$. The Fourier coefficients of $e^{-153\eta_1 Z^2} S_{\rm raw}(3Z)$, at the same index $612$, are
$$
                a^0_n=v_2(n\bmod4)f_{17}(n\bmod17)1_{3\mid n}.
$$
Indeed it is the original term with index $n/3$, and $v_2(k)=v_2(3k)$. Thus the two degree-306 sections agree in their *actual* 2- and 17-primary Heisenberg factors. This statement also follows from the explicit translation below, which uses only 9-torsion.

For $N=612$ use the following finite Weyl lifts in the displayed unframed Fourier model:
$$
 W_{j,k}F(Z)=e^{\pi i\tau_0 j^2/N+2\pi i j Z+\pi i j k/N}
                 F\bigl(Z+(\tau_0j+k)/N\bigr).
$$
The new coefficient at $n$ is $e^{2\pi i(nk-jk/2)/N}a_{n-j}$ by completing the square. Conjugate these operators by $e^{153\eta_1 Z^2}$ to act in the common reduced sigma frame. For each $t\in(\mathbf Z/9)^\times$ choose $l_t\equiv2t\bmod 9$, so $68l_t\equiv t\bmod9$. The exact relation is
$$
 R_{\rm raw}
 =\frac13\sum_{t\in(\mathbf Z/9)^\times} f(4t)
                 \sum_{h=0}^2 \zeta^{-34l_th}
                         W_{68l_t,68h}\,[3]^* S_{\rm raw}.
$$
Indeed $3^{-1}\sum_{h=0}^2 W_{0,68h}$ selects $9\mid n$ on the old support $3\mid n$. Following by $W_{68l_t,0}$ selects $n\equiv t\bmod9$, without changing its 2/17 entries. The two operators compose to the displayed phase times $W_{68l_t,68h}$. Their underlying points are $(\tau_0 l_t+h)/9\in E[9]$; their ninth powers are the identity by the coefficient formula and the period 612. They preserve the descended bundle and commute with its 2/17 theta factors by coprimality of their underlying orders. In particular the common factor statement applies in the finite theta representation itself and does not require comparisons of names for the characters.

Choose the same period $\Omega$ with $\mathrm{Per}(E_{17},dx/(2y))=\Omega\Lambda$ as R292. In the common physical tangent $z=\Omega Z$ normalize the reference by $R(z)=R_{\rm raw}(z/\Omega)/R_{\rm raw}(0)$, and choose the original physical normalization of $S$. These are sections over a fixed finite number field: the starting physical section is algebraic in its reduced sigma frame, and the translated bundle isomorphisms are algebraic after adjoining the 9-torsion and finitely many ninth roots. Indeed their ratios with rational divisor-function lifts are scalars, and taking ninth powers gives algebraic scalars because the analytic lifts have finite order. Dividing by the nonzero value at zero removes the overall scalar of the starting raw section. For every $m$ the physical numerator is precisely
$$
                  h_m([3]^*S)=3^m h_m(S).
$$
This derivative scaling is distinct from the $1/3$ in the coefficient projection. Thus there is no change of ordinary $p$-adic orientation or complex tangent hidden in the index match.

For applications of the fixed-radius common-vector interpolation at 2 and 17 the physical charge is $306=9\cdot34$; its quotient from the original charge is a unit at both these primes. The input vanishes at the chosen origin, the reference takes value one there, and both local vectors are the same by the 9-torsion formula. The final section below proves the fixed analytic windows for these two *actual* sections, with the bounded inverse on a single common radius and all logarithm-zero fibers retained. The different wild 3-direction has been kept in the ratio; it is not removed by the common-vector identification at 2 and 17.

## An exact ternary central window for the actual comparison

For a physical section $U$ put $h_m(U)=U^{(m)}(0)$, with the tangent $dz=dx/(2y)$ used above. At each prime above $3$ normalize $v(3)=1$. There is one integer $a$ such that for every positive $m$ with $6\mid m$, $3^a\mid m$,
$$
 v(h_m(R))=\frac m2,\qquad
 v\left(\frac{h_m(S(3z))}{h_m(R)}\right)
 =\frac m2+v_3(m!)-(m/6-1)-v_3((m/6-1)!)
 =\frac{3m}{4}+O(\log(m+1)).
 \tag{1}
$$
One may take the same $a$ at every conjugate prime above $3$. The exact expression in the middle uses the normalization $[z^6]S=1$.

To prove this, let $F(z)=R(z/3)$, take the 18 Weyl terms already constructed, and put $t=(\tau_0 l+h)/9$ in the raw lattice. Conjugation of $W_{68l,68h}$ by the degree-306 reduced frame makes its $Z$-linear exponential precisely $-306\eta_1\bar t Z$. Indeed the coefficient is $2\pi i(68l)-306\eta_1 t$, and $\eta_1(\tau_0-\bar\tau_0)=4\pi i$. Consequently after $z\mapsto z/3$ and passage from $\Lambda$ to $\Omega\Lambda$, the individual terms in $F(z)$ are constant multiples of
$$
       e^{-34\eta(T) z}\sigma(z+T)^{34}P_S(x(z+T)),
       \qquad T=\Omega(\tau_0l+h)/3,
       \qquad S=\sigma^{34}P_S(x).
 \tag{2}
$$
Here $\eta$ is the real-linear extension of the quasi-period map of the physical equianharmonic lattice, so $\eta(u)$ is a constant times $\bar u$; the Legendre relation in the preceding calculation ensures this is the reduced magnetic translation. One can use arbitrary lifts of $T$ to the universal cover, changing only the constant in (2).

All the points in (2) belong to $E[3]\setminus E[\delta]$. Indeed $\Lambda=s_0\mathbf Z[\omega]$ with $1=(1-\omega)s_0$, and $3T/\Omega=2l s_0+(h-l)$ is $2l s_0\ne0$ modulo $\delta\Lambda$. Their primitive classes are one $\mu_6$-orbit: the six possibilities $l\bmod3=\pm1,\ h\bmod3=0,1,2$ are distinct modulo $3\Lambda$, and $(\mathbf Z[\omega]/3)^\times=\mu_6\bmod3$. The 3-division polynomial on $y^2=x^3+17$ is $3x(x^3+68)$. Thus each point has $x_T^3=-68,\ y_T^2=-51$; these formulas also follow from the tangent law $2T=-T$ and $x_T\ne0$.

For the logarithmic linear coefficient put $\ell_T=\zeta(T)-\eta(T)$, where $\zeta=\sigma'/\sigma$. The zeta duplication formula gives
$$
 2\zeta(T)+\frac{\wp''(T)}{2\wp'(T)}
       =\zeta(2T)=-\zeta(T)+\eta(3T),\qquad
 \ell_T=-\frac{x_T^2}{2y_T}.
 \tag{3}
$$
Hence $v(\ell_T)=-1/2$ and $\ell_{\epsilon T}=\epsilon^{-1}\ell_T$ for $\epsilon\in\mu_6$. Both sides of (3) are independent of the lift.

Write each term of (2) as $C_T e^{34\ell_T z} H_T(z)$, allowing repeated $T$, where
$$
 H_T(z)=\left(e^{-\zeta(T)z}\frac{\sigma(z+T)}{\sigma(T)}\right)^{34}
                     P_S(x(z+T)).
$$
All $C_T$ are algebraic. In fact the translated degree-306 sections before $z\mapsto z/3$ were algebraic in the same physical frame after removal of their one common raw scalar; this was proved using the finite-order Weyl lifts. The Taylor coefficients of $e^{34\ell_T z}H_T(z)$ are algebraic by (3) and the differential system below. This is a nonzero series, so comparison of any one nonzero coefficient proves the assertion for each normalized term, including its displayed Fourier weight. The finitely many constants lie in one number field.

For every $T$, the sequence $h_j(H_T)$ is bounded below in $v$, uniformly in $j$. In detail, write $X=x(z+T)$, $Y=y(z+T)$, $L=\zeta(z+T)-\zeta(T)$, $V=(e^{-\zeta(T)z}\sigma(z+T)/\sigma(T))^{34}$. These functions satisfy
$$
 X'=2Y,\quad Y'=3X^2,\quad L'=-X,\quad V'=34LV,\qquad
       (X,Y,L,V)(0)=(x_T,y_T,0,1).
$$
This is an integral polynomial vector field with integral initial coordinates at $3$. It preserves the polynomial ring over the local integers, so every ordinary derivative at zero of a polynomial in these four functions with integral coefficients is integral. Multiplying the fixed polynomial $P_S$ by a constant clears its denominators, proving the bound since $H_T=V P_S(X)$.

Fix one primitive point $T_*$. For $m$ a nonnegative multiple of six the product rule gives exactly
$$
 \frac{h_m(F)}{(34\ell_{T_*})^m}
 = \sum_T C_T\sum_{j=0}^m {m\choose j}
                     \frac{h_j(H_T)}{(34\ell_T)^j}.
 \tag{4}
$$
Here the ratios $(\ell_T/\ell_{T_*})^m$ are one. The right side extends to a continuous function on $\mathbf Z_3$ by letting $j$ go to infinity. Indeed ${w\choose j}$ is integral for $w\in\mathbf Z_3$ by density of nonnegative integers, and the lower bound on the valuation of its coefficient in (4) grows at least $j/2-O(1)$. Its value at $w=0$ is $F(0)=R(0)=1$. Hence it is a unit in a fixed neighborhood $3^a\mathbf Z_3$. Applying (3), putting back $h_m(R)=3^m h_m(F)$, and using [R1152 (1)](R1152-the-fixed-and-inert-content-of-the-actual-theta-toda-polynomials.md) for the numerator gives (1); the last estimate follows from Legendre's formula. There are finitely many primes of the constant field above three, so taking the maximum of their finitely many neighborhood depths proves the uniform assertion.

## A rational formula using one primitive three-torsion point

There is a direct rational expression for every normalized coefficient, including a uniform bound on its possible denominator primes. Fix just one $T\in E[3]\setminus E[\delta]$ and define
$$
 A_T(z)=\frac{e^{34\ell_Tz}V_T(z)P_S(X_T(z))}{P_S(x_T)},\qquad
 B_m=\frac{3^m h_m(S)}{h_m(R)} .
$$
Here $V_T,X_T$ are the functions in the preceding section. In [R297 (2)](R297-jzero-actual-cm13-mass-kernel-cm7-product-and-angular-source.md),
$$
 7P_S(x)=x^2\big(7X^4-53bX^3-12b^2X^2-80b^3X-128b^4\big),\qquad
              X=x^3,\quad b=17.
$$
At $X=-4b$ the parenthesis is $5184b^4=72^2 b^4$. Thus $P_S(x_T)\ne0$, and the polynomial $P_S(X_T(z))/P_S(x_T)$ in the translated $x$-coordinate has coefficients integral at every prime outside $2,3,17$, including $7$. The coordinates $x_T,y_T$ are integral and both are units at those same primes. So is $\ell_T$; incorporating its linear exponential in the displayed integral vector field shows that every $h_m(A_T)$ is integral there.

For $\epsilon\in\mu_6$ the identities for sigma and zeta under CM give $V_{\epsilon T}(\epsilon z)=V_T(z)$, $X_{\epsilon T}(\epsilon z)=\epsilon^{-2}X_T(z)$ and $\ell_{\epsilon T}=\epsilon^{-1}\ell_T$. Here $P_S(\epsilon^{-2}x)=\epsilon^{-4}P_S(x)$. Hence $A_{\epsilon T}(\epsilon z)=A_T(z)$. The derivatives at every $6\mid m$ consequently coincide for all the primitive points, as do their values at zero. The true sum of the translated sections was normalized to one at zero, so for every $6\mid m$
$$
           h_m(R)=3^m h_m(A_T),\qquad B_m=\frac{h_m(S)}{h_m(A_T)}
                  \quad\text{when the denominator is nonzero}.       \tag{5}
$$
The differential system and the rational functions defining $\ell_T$ and $P_S(x_T)$ have rational coefficients, so every Galois conjugate of $h_m(A_T)$ is its value at another primitive three-torsion point. The preceding equality on the whole orbit proves $h_m(R)\in\mathbf Z[1/102]$. In particular the ratio in (5) is rational. This argument also gives a rational algorithm using only iteration of the four-dimensional polynomial vector field at the flex $T$. It does not require evaluating theta periods.

In fact the three-adic assertion holds for every $6\mid m$, without any further congruence condition. Write $x=X_T(z)=x_T+\delta u$, $y=Y_T(z)=\delta v$. Then $u'=2v,\ v'=-\delta x^2$, with $u(0)=0,\ v(0)=y_T/\delta$ integral, and $x^3=-4b+3\delta U$ with $U$ an integral polynomial in $u$ since $\delta^3=-3\delta$. The actual factorization in R297 is
$$
          7P_S(x)=x^2(x^3+b)(x^3-8b)(7x^6-4b x^3+16b^2).
$$
At $x=x_T$ the last three factors are respectively $-3b,-12b,144b^2$. The two linear factors, each divided by its value at $x_T$, are integral polynomials in $u$. The change of the quadratic factor is $-60b(3\delta U)+7(3\delta U)^2$, both terms of valuation at least two. Its quotient by $144b^2$ is integral as well. Thus $P_S(x_T+\delta u)/P_S(x_T)$ is an integral polynomial in $u$. Apply the integral vector field in $u,v,L,V$ above to obtain $h_j(V_TP_S(X_T)/P_S(x_T))$ integral for every $j\ge0$. The constant is one. The product rule now gives
$$
      \frac{h_m(A_T)}{(34\ell_T)^m}\equiv1\pmod{\delta}
                 \qquad\text{for every integer }m\ge0 ,
$$
since each term with $j\ge1$ has valuation at least $j/2$. As $\ell_T^6=-4b/27$, this yields the rational statement
$$
     \frac{h_{6n}(R)}{(-108b\,34^6)^n}\in1+3\mathbf Z_3
                   \qquad(n\ge0).                              \tag{6}
$$
In particular every reference coefficient on its sixth angular weights is nonzero. The exact square therefore also proves $L(\psi_{153}^{12n+1},6n+1)>0$ for every integer $n\ge0$. Formula (1), with its exact valuation, holds at every positive multiple of six.

## The same physical height and the common finite-place factors

Fix $m=6n>0$, $F(z)=R(z/3)$, and write $b_m=h_m(S)/h_m(F)$. These two compared entire functions have the same physical Gaussian $\gamma=\gamma_{34}(E_{17})=34\sqrt3\pi/|\Omega|^2$: the former is a section for $\Omega\Lambda$, the latter is a section on $3\Omega\Lambda$ in degree $306$, or equivalently a finite sum of unitary translates of the former in degree $34$. In particular both satisfy
$$
  \log |h_m(U)|
   \le \tfrac12\log m!+\tfrac m2\log(2\gamma)+O(\log(m+1)).
 \tag{7}
$$
Indeed $e^{-\gamma|z|^2}U(z)$ is bounded; Cauchy's inequality on the circle of squared radius $m/(2\gamma)$ gives (7) by Stirling. Constant factors at fixed primes are absorbed below by one fixed integer independent of $m$.

Let $\mathcal I$ be the primes $q\equiv5\bmod6$ other than $17$, and set
$$
 B_q(m)=\sum_{i\ge1}\lfloor m/q^{2i}\rfloor,\qquad
 L_q(m)=\sum_{i\ge0}\lfloor m/q^{2i+1}\rfloor,\qquad
 C_{\mathcal I}=\sum_{q\in\mathcal I}\frac{\log q}{q^2-1}.
$$
Both actual raw coefficients are divisible up to a fixed denominator by the same integer
$$
 H_m=2^{v_2(m!)}
 17^{m/6+v_{17}(m!)-\lfloor m/288\rfloor}
                  \prod_{q\in\mathcal I}q^{B_q(m)} .
 \tag{8}
$$
Here and below divisibility at $3$ is handled separately. We justify (8) for the individual coefficients, without inferring it from a polynomial determinant content. At 2, (5) of R1152 makes $(\sigma/z)^2$ integral in the physical tangent, as is $z^2x$. Both relevant charges are even, and $z\mapsto z/3$ is a unit rescaling. The fixed polynomial of either section can be cleared once. In the unit model $b=1$, the scaled charge-$34$ sigma $(\sigma(\tau z)/(\tau z))^{34}$ and $(\tau z)^2x(\tau z)$ have integral coefficients at $17$ for $\tau^{288}=17$, as proved by the critical-radius factorization in R1160. Raising the first series to its ninth power handles charge $306$; the finite polynomial again costs only a fixed denominator. The homothety $z\mapsto17^{1/6}z$ contributes $m/6$ in both cases, up to the fixed $17^{-1}$ for $S$; for $F$ this follows directly from $x_{17}=17^{1/3}x_1(17^{1/6}z)$, $y_{17}=17^{1/2}y_1(17^{1/6}z)$, the homogeneity of $P_S$, and $\ell_{17}=17^{1/6}\ell_1$ in (5). Coefficients before this homothety are rational. Hence $[\!z^m]$ has valuation at least $-\lfloor m/288\rfloor$ up to a fixed constant. This yields exactly the stated one-place lower bound.

At a good inert $q$ let $h=q+1$, $c=[z^h]\log(\sigma/z)$ on the unit model. In R301, §§2–4 (and R1163 for $q=5$), $v_q(c)=-1$, the factor $(\sigma/z)^d\exp(-dc z^h)$ has bounded integral Gauss norm on the radius $q^{-1/(2q)}$ for each of the integer charges $d=34,306$; so does each fixed polynomial in $z^2x$ after its fixed denominators are cleared and the appropriate nonnegative powers of $z$ are included. The physical factors $17^{1/6}$ and $1/3$ are units. Each resulting remainder coefficient of degree $j$ has valuation at least $-\lfloor j/(2q)\rfloor\ge-L_q(j)$. The coefficients of the removed exponential also satisfy this latter bound because
$$
 L_q((q+1)k)\ge\sum_{i\ge0}\big(\lfloor k/q^{2i}\rfloor+
                     \lfloor k/q^{2i+1}\rfloor\big)=k+v_q(k!).
$$
Superadditivity of $L_q$ preserves the bound under multiplication. Finally $v_q(m!)=L_q(m)+B_q(m)$, giving (8). Only finitely many fixed $q$ need denominators, since the polynomials of both fixed rational sections are fixed. At good ordinary primes $F$ has integral raw derivatives by (5); $S$ has integral moments up to its fixed denominator by the ordinary sigma theorem and the unit ordinary period, including $7$ after clearing its factor in $P_S$.

The dominant term of $\sum_{q\in\mathcal I} B_q(m)\log q$ is $mC_{\mathcal I}+o(m)$ by dominated convergence; the dominating normalized denominator is $\log q/(q^2-1)$. Consequently
$$
 \log H_m=
 \big(\log2+(1/6+17/288)\log17+C_{\mathcal I}\big)m+o(m).
$$
Put $a_m=v_3(m!)-(m/6-1)-v_3((m/6-1)!)$, the exact valuation for $S$ from R1152. Up to one common integer $J$ independent of $m$, the two primitive integers under this particular common normalization are
$$
    Z_{S,m}=\frac{J h_m(S)}{3^{a_m}H_m},\qquad
    Z_{F,m}=\frac{J3^{m/2}h_m(F)}{H_m}.
$$
They are integers by (6), (8) and the fixed denominator allowances above. Their possible additional common factors are not discarded in any argument about the reduced fraction. In particular
$$
       b_m=3^{a_m+m/2}\frac{Z_{S,m}}{Z_{F,m}},\qquad
 \log |Z_{F,m}|-(a_m+m/2)\log3
 \le \tfrac12m\log m+
 \left(\tfrac12\log(2\gamma)-\tfrac12-\log2
 -(1/6+17/288)\log17-C_{\mathcal I}-\tfrac14\log3\right)m+o(m).
 \tag{9}
$$
The right side is precisely the archimedean upper bound for $\log|Z_{S,m}|$ under the same normalization. Passing to $b=1$ cancels $+\tfrac16\log17$ in $\tfrac12\log(2\gamma)$ against the homothety in (9). The $(3/4)m\log3+O(\log m)$ forced at $3$ therefore contributes no extra net saving against the archimedean height of the rank-zero reference. This is a statement about this proved upper estimate, not a lower bound for the actual reduced height or for a determinant. A further saving would require an additional common divisor of the two displayed integers, an improved signed archimedean estimate, or control of the off-central prime factors of $Z_{F,m}$.


## Noncentral denominator mass

For every finite set of primes $\mathcal P$ and every fixed positive integer $D_0$ there are infinitely many $D_0\mid m$ such that
$$
   \sum_{\substack{q\notin\mathcal P\\v_q(b_m)<0}}
            -v_q(b_m)\log q
      \ \ge\ (a_m+m/2)\log3-O_{\mathcal P,D_0}(1).
 \tag{10}
$$
The rational numbers in (10) are nonzero. We record why the archimedean comparison can be imposed simultaneously with all the fixed local conditions.

For each ordinary $q\ge7$, use $N=306$, $a=\pi=\psi_{17}(\mathfrak q)$. The physical operator $U_a=\bar a I_a^\dagger I_{\bar a}$ in the common degree-$N$ frame is the actual unit-moment operator of R300 (9)–(12) for arbitrary even $N$; here $I_a$ is pullback. It intertwines finite Heisenberg translations by $t\mapsto a\bar a^{-1}t\bmod 2N$ by R300 (15)–(16). It is unitary in the complex theta metric: $I_a I_a^\dagger$ is the average of the translations in $E[a]$, and the image of $I_{\bar a}$ is fixed by the compatible $E[\bar a]$ lifts. Each nonidentity $E[a]$-translate of this image is orthogonal to it because the perfect pairing with $E[\bar a]$ has a nontrivial character, as $q\nmid N$. Hence $I_{\bar a}^\dagger I_a I_a^\dagger I_{\bar a}=q^{-1}\mathrm{id}$. The original degree-34 $S$ is an eigenvector by R300, including at $q=7$ by commutation of the two prime-to-each-other traces for $7,13$ and the simple $S$-line of R297 on the invariant block. Pullback by $[3]$ commutes with $U_a$: $[3]$ bijects each fiber of $[a]$ with the fiber over its triple because $q\ne3$, and the multipliers are compatible by the literal compositions $G(3z)$, $G(az)$ and $G(\bar a z)$ in their reduced even-degree bundles. Equivalently the norm-one lift of each $E[a]$ translation through $[3]$ is the unique lift at its preimage in $E[a]$, which preserves the invariant average. Thus $S(3z)$ is an eigenvector on degree $306$.

The six lines of the primitive translates $W_t S(3z)$, $3t=T\in E[3]\setminus E[\delta]$, are distinct. Translation by $E[3]$ acts on these lines through distinct characters: $S(3z)$ is fixed by the descended $E[3]$-action, and the pairing of $t$ with $E[3]$ depends faithfully on $3t$, since $306/9=34$ is prime to three. Each line depends only on $T$. By the Heisenberg intertwining they are permuted by $U_a$, and their sum has a one-dimensional rotation-invariant subspace, since $\mu_6$ freely permutes the six point-normalized translates by (5). This line contains $R$, and $U_a$ commutes with rotation, so $U_a R=u_q R$ with $|u_q|_\infty=1$. The multiplier is algebraic by the algebraic trace formula and $R(0)=1$. The mass of the actual ordinary unit measure associated to $R$ is exactly $1-u_q/\bar\pi$, nonzero since $|\bar\pi|_\infty=\sqrt q$. The ordinary measure is bounded after clearing the denominators of its fixed polynomial, also at $7$ by the ordinary sigma integrality in R1163. On a progression of positive $m$ divisible by $(q-1)q^j$ for fixed large $j$, the unit moments have the valuation of this nonzero mass by uniform continuity, and the complementary nonunit moments tend to zero in valuation norm as $m\to+\infty$. The ordinary period and the factors $3^m$ are $q$-units. This proves a fixed lower bound for $v_q(b_m)$ throughout this progression for large $m$.

At any good inert $q$ use the analytic factor of the proof of (8) for the actual $R$, writing the remainder as $g(z)$, $g(0)=1$, and $A=d c$ with $v_q(A)=-1$. For $m=(q+1)k$ the pre-factorial coefficient is $A^k/k!$ times
$$
      J_R(k)=\sum_{i\ge0} [z^{(q+1)i}]g\, A^{-i}(k)_i .
$$
The coefficients of the falling factorials tend to zero $q$-adically at least at rate $i(q-1)/(2q)-O(1)$. This gives a continuous function of $k\in\mathbf Z_q$ with value one at zero. The numerator has the same formula with charge $306$ for $S(3z)$, so its corresponding function is bounded. Thus for $k$ in some fixed neighborhood of zero, $v_q(b_m)$ is bounded below. At 2 and 17 the fixed-radius common-vector comparison applies to the actual pair $S(3z),R(z)$ by the Weyl identity and the unit charge ratio; it gives a fixed central progression on which the ratio has bounded negative valuation. Formula (6) handles 3 itself. Choose one common progression $D\mid m$ for these finitely many conditions, with $12D_0\mid D$.

On this progression the mean of $|h_m(F)|^2/((2\gamma)^m m!)$ is positive and finite, as is the corresponding mean for $S$, by R1171's circle energy proof for any section of a fixed Eisenstein lattice and any fixed congruence among the sixth weights. For one comparison constant $C$, therefore, $|h_m(S)|\le C|h_m(F)|$ infinitely often on the progression: otherwise the former mean would exceed the latter by a factor larger than the quotient of the two means. These coefficients of $S$ are nonzero: the R295 integral measure at $13$ has principal constant zero and $v_{13}(h_{12}(S))=1$ by its explicit coefficient. Its principal linear coefficient is a unit since $v_{13}(14^{12}-1)=1$ and the nonunit twelfth moment is divisible by $13^{12}$. Hence on every positive $12\mid m$ the unit moment has valuation $1+v_{13}(m)<m$, and the nonunit moment cannot cancel it. Finally the product formula for the nonzero rational $b_m$, together with the bounded negative valuations at the fixed places, (6) and the bounded real ratio proves (10).


## Fixed analytic windows for the two actual common local vectors

Here is the precise interpolation asserted above, with its fixed-radius
argument. There are constants $a_2,a_{17},C_2,C_{17}$ and convergent
functions $A_q(s)$ on $q^{a_q}\mathbf Z_q$, valued in a fixed finite
extension, such that $A_q(0)=0$ and
$$
 3^m h_m(S)=A_q(m)h_m(R),\qquad
 v_q\!\left(\frac{3^m h_m(S)}{h_m(R)}\right)
                  \ge v_q(m)-C_q.                           \tag{11}
$$
At $q=2$ this is asserted for positive $6\mid m$, $2^{a_2}\mid m$;
at $q=17$ it is asserted for positive $18\mid m$, $17^{a_{17}}\mid m$.
The reference coefficients are nonzero by (6). The constants do not
depend on the weight. Finitely many conjugate local fields can be
handled by enlarging $a_q,C_q$.

At 2 use the cover and the actual quaternionic lifts of
[R1179](R1179-analytic-interpolation-of-the-original-binary-ratio.md).
The charge is multiplied by the square unit $9$, so its exponential
parameter still has valuation one. Pullback by $[3]$ transports the
actual binary vector, and the displayed 9-torsion operators commute
with that factor. Thus the two sections select the same left line in
the quaternionic Schrödinger factor. On the logarithm-zero fiber the
rotation-invariant part of this left summand is one-dimensional. The
point with logarithm zero and origin sheet detects it, since $R(0)=1$.
The proof of R1179, including its bounded inverse on one common radius,
therefore applies to this actual pair.

For completeness the corresponding argument at 17 is given explicitly.
Pass to the unit model, put $\tau^{288}=17,\ Z=z/\tau$, and use the
coordinate of [R1180](R1180-the-original-charge-prime-logarithmic-primitive.md):
$$
 Z=x+\ell x^{289},\quad Y^{17}=1+C x^{18},\quad
 C=17d,\quad v_{17}(d)=1/16 .
$$
A charge-306 section is a strict factor times $Y^9$. Its analytic
exponential frame is $\exp(9d x^{18})$, up to a strict unit with strict
inverse. The norm-one rotations form $\mu_{18}$. Let $\mathscr M_R$
be, on one sufficiently small fixed radius $R>1$, the closed subspace
selected by this central character, the common actual left
Schrödinger vector, and the rotation-invariant projection. We use the
norm on its analytic factors in the exponential frame. The rotations
and the canonical symmetric 17-torsion lifts act boundedly after one
common choice of $R$; this follows by strict convergence of their
coordinate maps and their inverses on the closed radius-one disk,
and the finiteness of these operators.

The finite covering over $Z=0$ is the regular torsor for the
order-$17^3$ Heisenberg group, so its component with the chosen
central character is $V_{17}\otimes V_{17}^{*}$. The prescribed left
line is an eigenline of the nonsplit torus, of multiplicity one and
different from the missing character. Consequently the
rotation-invariant part of its fiber is one-dimensional. This uses
only the finite fiber, not an assertion that all overconvergent
functions form a 17-dimensional space. The actual 9-torsion formula
and pullback by $[3]$ identify the two left lines. Evaluation at the
origin is nonzero on this one-dimensional fiber because $R(0)=1$.
It follows that $F\in\mathscr M_R$ with $F(0)=0$ vanishes at
every point above $Z=0$.

Write $D=Z\,d/dZ$. In the exponential frame it has the form
$$
 D=M(x)\nabla,\qquad
 M(x)=\frac{1+\ell x^{288}}{1+289\ell x^{288}},\qquad
 \nabla=x\frac d{dx}+162d x^{18}.                            \tag{12}
$$
In particular $M$ is not a unit. Its numerator vanishes exactly at
the nonzero logarithm-zero points. Once $F$ vanishes on that fiber,
division by $M$ is bounded on its vanishing ideal, by ordinary
Weierstrass division; the denominator is a unit on our sufficiently
small radius $R>1$. The remaining origin condition is part of the
primitive equation.

The backward inverse for $\nabla B=f$, writing $f_j,B_j$ for the
ordinary Taylor coefficients of the factors in this frame, is
$$
 B_j=\sum_{k\ge1}(-1)^{k-1}(162d)^{-k}
       \left(\prod_{l=1}^{k-1}(j+18l)\right)f_{j+18k}.
$$
Because 18 is a 17-adic unit, each arithmetic progression in the
product has at least $\lfloor(k-1)/17^r\rfloor$ multiples of $17^r$.
Therefore its coefficient has valuation at least
$$
 v_{17}((k-1)!)-k/16
       =-\frac{1+s_{17}(k-1)}{16}.
$$
Its norm grows at most polynomially in $k$, while the fixed-radius
coefficient norm contributes $R^{-18k}$. Thus this inverse is
bounded on that same radius. The possible compatibility conditions
in the first eighteen coefficients are retained; they are not
discarded in writing the backward formula.

Those compatibility conditions hold whenever $F(0)=0$.
Indeed set $\pi^{16}=-17$, $v=(Y-1)/\pi$, $T=x^{18}$, and
$W=Z^{18}$. The $\mu_{18}$-quotient is the affine dagger line
with
$$
 T=\frac{(1+\pi v)^{17}-1}{C},\qquad
 W=T(1+\ell T^{16})^{18}.
$$
On it the differential $F\,dW/(18W)$ is regular: every residue
and apparent pole at $W=0$ disappears because $F$ vanishes on
the full logarithm-zero fiber. An overconvergent differential on
the affine line has a primitive after a possibly smaller radius
still larger than one; integrating its coefficients loses only
the valuation of a positive integer. Project that primitive back
to the central character, the common left factor and the rotation
invariant space. Its central character is nontrivial, so a
horizontal constant in this space is zero. It is the unique
solution of $DB=F$. The backward formula then restores the
original radius $R$, because its coefficients are uniquely
determined there by $F$. This proves a bounded inverse
$$
 D:\mathscr M_R \longrightarrow
                  \{F\in\mathscr M_R:F(0)=0\}.
$$
The evaluation fiber and the preceding vanishing argument also
show this map is onto exactly the displayed subspace.

Finally $(c,B)\mapsto cR+DB$ is a bounded isomorphism on these
Banach spaces. For $s$ in a sufficiently small fixed
17-adic disk, the same is true of $cR+(D-s)B$ by its convergent
Neumann inverse. Apply it to the actual rotation projection of
$S(3z)$, obtaining
$S(3z)=A_{17}(s)R+(D-s)B_s$ on that projection.
At $s=0$, evaluation gives $A_{17}(0)=S(0)=0$.
The $m$-th coefficient of $(D-s)B_s$ is
$(m-s)h_m(B_s)$. Set $s=m$ and retain $18\mid m$, exactly
the coefficients preserved by the rotation projection, to get
(11). The same final argument applies at 2. Rescaling from the
unit and critical tangent to the physical tangent multiplies
both compared coefficients by the same nonzero factor and
does not alter (11).
