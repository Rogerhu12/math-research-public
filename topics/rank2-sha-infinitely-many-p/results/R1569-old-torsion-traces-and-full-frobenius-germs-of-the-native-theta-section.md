# R1569 — Old torsion traces and full Frobenius germs of the native theta section

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-the-two-torsion-trace-of-the-native-degree-ninety-section-and-its-full-frobenius-germs.md)。以下保留全部证明正文。

# The two-torsion trace of the native degree-ninety section and its full Frobenius germs

On $E_1:y^2=x^3+1$ use $dz=dx/(2y)$, $x=\wp(z)$, $y=\wp'(z)/2$, $\sigma'(0)=1$, $\delta^2=-3$ and $\omega=(-1+\delta)/2$. Write $\gamma=2+3\omega$. The physical section for the arithmetic curve $E_{225}$ is
$$
 U(z)=\sigma(z)^{90}P_{225}(x(z)^3)
     =D\prod_{a\in\mathcal I}\sigma(az),\qquad
 \mathcal I=(3\delta,2\delta,2\delta,5,\gamma,\bar\gamma),
                 \qquad D=-1/(36\delta).                            \tag{1}
$$
The division divisor and $P_{225}$ are those of [the fixed original polynomial, (2)](../notes/2026-12-09-the-fixed-degree-fourteen-polynomial-of-the-coefficient-225-theta-section-and-its-full-inert-order.md). Both expressions have the same automorphy factors and divisor; their leading coefficients agree since $D\prod a=35$. We study the three actual nonzero two-torsion marks which occur in the ordinary residue, retaining the distinguished origin separately. Every formula for the individual Frobenius constants below uses the generator $\pi$ inducing $p$-power Frobenius on this oscillator curve at a good split prime $p=6k+1$; $\pi\bar\pi=p$.

## The fixed rational functions at the three marks

For $e^3=-1$, let $T_e=(e,0)$. Define the rigidified translated section in the original degree-ninety chart by
$$
 U_e(z)=\sigma(z)^{90}(x(z)-e)^{45}
        P_{225}\left(\left(e+\frac{3e^2}{x(z)-e}\right)^3\right).    \tag{2}
$$
There is no pole from $x=e$ in the factor multiplying $\sigma^{90}$: $P_{225}$ has degree fourteen and the apparent denominator has degree at most 42. The elliptic addition formula gives the displayed Möbius argument. If $b$ is a half-period for $T_e$, put $\sigma_e(v)=e^{-\zeta(b)v}\sigma(b+v)/\sigma(b)$. The sigma addition formula and $2\zeta(b)=\eta(2b)$ give $\sigma_e(v)^2=\sigma(v)^2(\wp(v)-e)$. Consequently (2) is exactly $e^{-90\zeta(b)z}U(b+z)/\sigma(b)^{90}$. It is independent of the lift.

At $e=-1$ the expansion starts with
$$
               U_{-1}(z)=3^{20}z^2\big(1-315z^4+O(z^6)\big).
                                                                    \tag{3}
$$
In fact $x(b+z)=(2-x)/(x+1)$. Its cube is $-1+9/(x+1)+O(x^{-2})$ at the origin. From the factors of $P_{225}$ one obtains $P_{225}'(-1)=3^{18}$: the nonvanishing factors at this root are $-1,81,3,-81,729,27$. This gives the leading coefficient $3^{20}$. For the next two terms use (1). The two factors with $a=2\delta$ contribute $\sigma(az)/(az)$ to the normalized germ, each with first correction of order six. The four other factors, after centering at the marks, contribute $\sigma_{e_a}(az)$ with $e_a=x(aT_{-1})$. This follows directly from the sigma translation law; its linear exponential factors cancel after the rigidification in (2), or by evenness of both sides and their value one after normalization. The four marks for $a=3\delta,5,\gamma,\bar\gamma$ are $T_{-1}, T_{-1}, [\omega]T_{-1},[\bar\omega]T_{-1}$. For $\log\sigma_{e_a}(az)$ the quadratic and quartic coefficients are $-a^2e_a/2$ and $-a^4 e_a^2/4$, since $\zeta'=-\wp$ and $\wp''=6\wp^2$. The four numbers $a^2e_a$ are $27,-25,h,\bar h$ with $h=-\omega\gamma^2$, $h+\bar h=-2$ and $h\bar h=49$. Their sum is zero. Their squared sum is $729+625+4-98=1260$. This proves (3).

## The entire sixfold angular component

There is an equality of full characteristic-zero sections
$$
          \sum_{e^3=-1}U_e(z)=-3^{23}U(z).
                                                                    \tag{4}
$$
Here is a derivation which also distinguishes the other two angular components of an individual $U_e$. Rotate the four nonzero two-adic slots of (1) to the ordered quartet
$$
 \mathbf b=(3\delta,5,\bar\omega\gamma,\omega\bar\gamma)
           =(3+6\omega,5,1-2\omega,3+2\omega).
$$
Their product of sigmas is unchanged because $\sigma(\omega v)=\omega\sigma(v)$. Every $b_i$ is one modulo $2\mathcal O_K$. The orthogonal Hadamard matrix with rows $(++++),(++--),(+-+-),(+--+)$ divided by two sends this quartet to
$$
             (6+3\omega,\ 2+3\omega,\ -2+\omega,\ 5\omega).
$$
These are $-\omega(3\delta),\gamma,\omega^2\bar\gamma,\omega 5$ in that order. Hence the odd sigma product on this transformed quartet is $-\omega$ times the original product.

The four-variable Riemann theta identity expresses the odd product on the transformed arguments as a sum of four equal-character products on the original arguments. The odd coefficient has absolute value $1/2$. One can see the exact factor in the Fourier series: write the four summation indices as $m\in\mathbf Z^4+(\tfrac12,\ldots,\tfrac12)$. After applying this Hadamard matrix they are either all integral or all half-integral, in either case with odd total sum. The original sign is positive on the integral part and negative on the half-integral part. Within each part the odd-sum cutoff contributes the factor $1/2$, and the quadratic form is preserved. In passing from theta functions to sigmas all four products have the same Gaussian factor by orthogonality. The three even products are constant multiples of $\prod_i\sigma_e(b_i z)$ for the three values of $e$. See also [the Riemann identity with characteristics](https://dlmf.nist.gov/21.6.E4). Only the nonzero coefficient of the resulting odd section is needed here: $|-\omega|=1$ whereas the odd coefficient on the other side has absolute value $1/2$.

Multiplying by the two original $\sigma(2\delta z)$ factors gives a nonzero multiple of $U$ in the span of the three $U_e$. Indeed $\sigma(2\delta z)^2\prod_i\sigma_e(b_i z)$ has the translated divisor of $U$ at $T_e$: the two even slots are unchanged, and each $b_iT_e=T_e$. It also has the same automorphy factors as (2). The possible extra character of each co-sigma relative to sigma is a two-torsion character of the period lattice. Pullback by $b_i\equiv1\bmod 2$ preserves it and the four copies cancel. Thus equality of divisors identifies each product up to a constant, with no residual linear exponential. The rotation $z\mapsto\omega z$ fixes $U$ and cyclically permutes all three $U_e$ without factors, by (2) and $3\mid45$. Averaging the span identity therefore gives a nonzero scalar multiple of $\sum_e U_e$ equal to $U$. By (3) the coefficient of $z^6$ in that sum is $-3\cdot315\cdot3^{20}$; the original coefficient is $35$. This proves (4). In particular, with the rigidifications of (2),
$$
         [z^{6j}]U_e=-3^{22}[z^{6j}]U \qquad(j\ge0,\ e^3=-1).       \tag{5}
$$
This includes all positive Hermite weights after applying their ordinary factorials. It holds before interpolating them at a study prime.

## The leading terms of every canonical Frobenius power

For $n\ge1$ write $q=p^n$, $\lambda=\pi^n$, and let
$$
        R_n(z)=U(\lambda z)/U(z)^q
                =D^{1-q}\prod_{a\in\mathcal I}\psi_\lambda(az),\quad
        \psi_\lambda(v)=\sigma(\lambda v)/\sigma(v)^q.
$$
This is a rational function on $E_1$. Suppose that $T$ is a fixed old torsion point, $[\pi]T=T$, and write $m_T=\#\{a\in\mathcal I:aT=O\}$, with multiplicities. Denote the Laurent leading coefficient in the additive parameter $u$ around $T$ by $\lambda^{m_T}c_{n,T}$. Then
$$
 c_{n,T}=\left(D\prod_{aT=O}a\right)^{1-q}
                     \prod_{aT\ne O}\psi_\lambda(aT).               \tag{6}
$$
The Laurent degree is $(1-q)m_T$. Formula (6) follows by using the leading coefficient $\lambda$ of each division function at zero. For a fixed positive integer $b>1$ congruent to one modulo the order of $T$, define $c_{b,T}$ by the same formula with $(q,\lambda)$ replaced by $(b^2,b)$. Commutation of the normalized $\psi_\lambda,\psi_b$ as division functions gives
$$
                         c_{n,T}^{\,b^2-1}=c_{b,T}^{\,q-1}.          \tag{7}
$$
For each nonzero $aT$ this uses $[b](aT)=[\lambda](aT)=aT$, so that $\psi_\lambda(aT)^{b^2-1}=\psi_b(aT)^{q-1}$. No division value in this equality vanishes. In particular (7) is at all precisions and simultaneously at all the selected marks. A fixed ray fixing $E[630]$ suffices for all marks of (1), including those of order seven.

The origin and $T_{-1}$ require no extra ray. The latter is rational of order two, so $[\pi]T_{-1}=T_{-1}$. The constants relevant to these two marks are
$$
             c_{n,O}=35^{\,1-q},\qquad
             c_{n,T_{-1}}^8=3^{20(q-1)} .                           \tag{8}
$$
For the second take $b=3$ in (7). Here $D(2\delta)^2=1/(3\delta)$, and the four nonzero evaluations of $\psi_3=3x(x^3+4)$ on two-torsion give product $9^4$; the two extra cubic phases cancel. Thus $c_{3,T_{-1}}=(3\delta)^8 9^4=3^{20}$. With $\log_p(p)=0$, (8) gives the complete logarithms of both leading scalars, involving only $\log_p35$ and $\log_p3$ after removing the indicated $\lambda^{m_T}$.

For clarity, the Frobenius primitive of the fixed coordinate unit $x$ in the [canonical-coordinate calculation](../notes/2026-12-10-both-coordinates-of-the-canonical-cm-frobenius-and-the-native-ordinary-residue.md) has the same feature. With its $t=x^{-3}$ and $\xi=-y/x$,
$$
 R=(t^{-k}Q+\kappa)/H
       =\frac1{2p}\log\frac{x^p}{x\circ[\pi]}\pmod\pi,\qquad
 dR=(\xi^p/H-\xi)\,dz .
$$
The logarithm here only uses the first principal-unit term at the generic point. At any fixed old $T$ of good reduction at which $x(T)$ is a unit and $[\pi]T=T$, the specialization of this rational function is thus $(x(T)^{p-1}-1)/(2p)\bmod\pi$. At $T_{-1}$ it is zero. The reciprocal numerator of that calculation gives $N_\pi(-1)=-q_p(3)/4$: here $x([\pi]T_{-1})=-1$, $\psi_\pi(T_{-1})^8=(-9)^{p-1}$ and its square is one modulo $\pi$.

## The part left after these logarithms

Put $G(u)=U_{-1}(u)/(3^{20}u^2)$. In characteristic zero the entire normalized Laurent germ at $T=T_{-1}$ is
$$
 \frac{u^{2(q-1)}R_n(T+u)}{\lambda^2c_{n,T}}
                =\frac{G(\lambda u)}{G(u)^q}.                       \tag{9}
$$
For a lift $b_0$ of $T$ the quasi-period of $(\lambda-1)b_0$ is $(\bar\lambda-1)\bar b_0/A_\Lambda$, with $A_\Lambda=\operatorname{area}(\Lambda)/\pi_{\mathbf R}$. Also $\zeta(b_0)=\bar b_0/A_\Lambda$ for the half-period. Therefore all the linear exponential terms cancel in (9), since $\lambda\bar\lambda=q$. The constant is fixed by (6). Equivalently one can obtain (9) directly by centering each factor in (1) at its half-period. From (3) one gets the exact divided coefficient
$$
  [u^4]\,\frac1q\log
      \left(\frac{u^{2(q-1)}R_n(T+u)}{\lambda^2c_{n,T}}\right)
            =315(1-\pi^{4n}/p^n).                                  \tag{10}
$$
It is a unit at every split $p>7$. In (10) the distinguished place is the one where $\pi$ has positive valuation. More generally the coefficient in every degree $j\ge1$ is $(\pi^{nj}/p^n-1)[u^j]\log G(u)$.

Thus (8) determines the constants to arbitrary depth, and (10) exhibits a nonzero elliptic term at precisely the mark used in the single-mark residue. Its raw section coefficient is the $z^6$ term of (3), which (5) identifies with the original $35$ after normalization. The complete angular readings of (2) return the original sixfold coefficients at every degree. The rational kernel in the native ordinary residue also has a pole whose order grows with $p$ and includes the Witt logarithm. Taking the value at the mark or the single coefficient (10) does not compute that residue. These formulas do not imply its nonvanishing at infinitely many study primes.


## 补证：The scalar old theta trace and a global polynomial primitive for the native residue

完整补证原稿见 [来源笔记](../notes/2026-12-10-the-scalar-theta-trace-and-a-global-polynomial-primitive-for-the-native-ordinary-residue.md)。以下保留全部证明正文。

# The scalar theta trace and a global polynomial primitive for the native ordinary residue

Let $d=90$, $E=E_1:y^2=x^3+1$, $\omega=dx/(2y)$ and $f=P_{225}(x^3)$, with the complete polynomial and arithmetic target $E_{225}$ of [the degree-fourteen section](../notes/2026-12-09-the-fixed-degree-fourteen-polynomial-of-the-coefficient-225-theta-section-and-its-full-inert-order.md). We use the full split ray on which the actual generator $\pi$ inducing Frobenius on $E$ satisfies $\pi\equiv \bar\pi\equiv1\bmod 2d\mathcal O_K$. We take $p=6k+1>110$, $\pi\bar\pi=p$, $H=\bar\pi\bmod\pi=d_k\bmod p$, and $d_k=\binom{-1/2}{k}$. The coordinate on the double cover is $w=x^{-1/2}$ with $Y^2=1+w^6$, $y=-Y/w^3$, $t=w^6$ and $\tau=-x/y=w/Y$. The chart at the marked origin uses $Y=+1$. We work in the residue field $\mathbf F_p$ after specifying the characteristic-zero scalar.

## The full action on the fixed old theta space

For $L=\mathcal O_E(d[O])$ consider the actual operator
$$
             A_\pi=\operatorname{Tr}_{[\pi]}[\bar\pi]^*
                              \quad\text{on }H^0(E,L),
$$
using the common rigidified line of the two pullbacks. It satisfies
$$
               A_\pi=\varepsilon_\pi\,\pi\,\mathrm{Id},
                     \qquad\varepsilon_\pi\in\mu_6.                  \tag{1}
$$
In particular its action on $f$ is known up to a sixth root of unity. We retain this unit in the primitive below.

Here is the effect of the full ray on central lifts, not just the permutation of $d$-torsion. In the complex sigma frame let $\Lambda$ be the period lattice and $A_\Lambda=\mathrm{area}(\Lambda)/\pi_{\mathbf R}$. On degree-$D$ sections use the translation
$$
 T_v^{(D)}s(z)=
 \exp\!\left(-D(\bar v z+|v|^2/2)/A_\Lambda\right)s(z+v)
 \qquad(v\in D^{-1}\Lambda).
$$
For even $D$ adding an element of $2\Lambda$ to $v$ leaves this operator unchanged, by sigma automorphy and integrality of the alternating form $D\,\mathrm{Im}(\bar v\ell)/(\pi_{\mathbf R}A_\Lambda)$ for $\ell\in\Lambda$. Pullback $S_\beta s(z)=s(\beta z)$ satisfies $T_v^{(Dp)}S_\beta=S_\beta T_{\beta v}^{(D)}$ for $N\beta=p$ whenever the translations are defined. The pullback of the trace defining $A_\pi$ is the sum of the descent lifts $T_a^{(dp)}S_{\bar\pi}$ on $a\in\pi^{-1}\Lambda/\Lambda$. At these $a$, $T_{\pi a}^{(d)}$ is the identity. The descent lifts therefore fix the pullback by $[\pi]$ and do not depend on the choices of $a$; indeed $pa\in\Lambda$ and $d$ is even, so changing $a$ by a period adds the trivial sign. For $v\in d^{-1}\Lambda$, $T_v^{(dp)}$ commutes with all those descent lifts: the exponent of their commutator pairing is $dp E(v,a)=d E(\pi v,\pi a)\in\mathbf Z$ for the normalized symplectic form $E$. By the full ray $\pi v-v,\bar\pi v-v\in2\Lambda$. These facts show that $A_\pi$ commutes with every $T_v^{(d)}$. The degree-$d$ theta representation is irreducible; for example in a symplectic theta basis one generator has $d$ distinct characters and the other cyclically permutes their lines. Hence $A_\pi$ is scalar, in $K$ since the curve, rigidified comparison and both isogenies descend to $K$.

Conjugation exchanges $A_\pi$ and $A_{\bar\pi}$. Their product is $p\,\mathrm{Id}$ by the perfect commutator pairing between the complementary two kernels on $L^p$, as in [the étale-cover calculation, (9)](../notes/2026-12-10-the-etale-cover-for-the-native-sigma-germ-and-one-marked-residue-for-the-ordinary-test.md). The scalar of $A_\pi/\pi$ consequently has complex absolute value one. It is also an algebraic integer. At each finite place pass if needed to a finite extension providing good reduction of this CM curve. Both isogenies extend. For degree $d$ even, on the resulting elliptic model each $\beta^*L$ is isomorphic to $L^{N\beta}$ after rigidification. Indeed the symmetric line gives the same polarization; the possible symmetric two-torsion discrepancy is killed by the even degree, or one may use $L=(\mathcal O(2[O]))^{d/2}$ and the kernel-sum divisor formula. The line comparison between the two equal-norm pullbacks is integral: on a good model the difference is fiberwise trivial, comes from the base, and its pullback by the origin identifies the two identical origin fibers. This also shows that a change of Néron scale in passing to good reduction has no effect on that comparison. The finite-flat trace on functions divided by $\pi$ is the integral trace on relative dualizing differentials in the common invariant frame, since $[\pi]^*\omega=\pi\omega$. The projection formula gives this assertion with the stated line twist. Thus the scalar of $A_\pi/\pi$ is integral also at the place dividing $\pi$, and its integrality descends from each good-reduction extension. The units of the imaginary quadratic field $K$ of absolute value one that are algebraic integers are $\mu_6$. This proves (1).

Identify the special fiber of $[\pi]$ with relative Frobenius and let $V=[\bar\pi]:E'\to E$ be the étale Verschiebung, with $E'=E$ in this $\mathbf F_p$ model. Use $\omega'$ in the identical Néron scale on $E'$, so $V^*\omega=H\omega'$. Let $\psi$ be the reduction of the CM division function $\sigma(\bar\pi z)/\sigma(z)^p$; its leading coefficient is $H$ on $E'$. In the rational function frame the two pullbacks are multiplication by their respective division functions to the $d$th power followed by composition. The connected division function to the $d$th power reduces to one, as in [the common numerator and denominator calculation, (2)](../notes/2026-12-10-both-coordinates-of-the-canonical-cm-frobenius-and-the-native-ordinary-residue.md). In this convention (1) says for the complete Cartier operator $\mathcal C$
$$
                  \mathcal C\big(\psi^d(f\circ V)\omega'\big)
                         =\bar\varepsilon_\pi f\,\omega.              \tag{2}
$$
Here and below $\bar\varepsilon_\pi$ means the residue of that sixth root, not complex conjugation. All coefficients are in $\mathbf F_p$, so the identifications between the coefficients of the relative and absolute Cartier operators are the identity.

## A global primitive in the affine coordinate ring

On $E'$ consider the differential
$$
 \left(\psi^d(f\circ V)-\frac{\bar\varepsilon_\pi}{H}f^p\right)\omega'
                              =dF.                                   \tag{3}
$$
Such an $F$ exists as a polynomial in the affine coordinates. Indeed $\mathcal C(f^p\omega')=H f\omega$, so (2) kills the complete left side of (3). The expression is regular off $O'$: at every other point of the kernel of $V$ the zero of $\psi^d$ absorbs the pole of order 84 of $f\circ V$. On the smooth affine $E'\setminus\{O'\}$ the kernel of Cartier on global differentials is the image of the global derivation, by the Cartier exact sequence pushed through Frobenius and vanishing of higher coherent cohomology on an affine curve. Project an initial primitive to rotation weight one; $6$ is invertible. Then $F=x y F_0(x^3)$. The only possible pole of the left side of (3) has order at most $d(p-1)+84=90p-6$. A pole of $F$ of larger order than $90p-7$ must have order divisible by $p$. Its $p$th root pole order is then at least 90. One may remove the top term using a $p$th power of a polynomial with that pole order and the same rotation weight. More explicitly the basis terms are $x^{3j+1}y$ with pole orders $6j+5$; if $p\mid(6j+5)$ then $(6j+5)/p$ is again $5\bmod6$ and is realized by the same family. Descending on $j$ one may require zero coefficient at all of these divisible pole orders. This gives a unique primitive in this convention, with
$$
                       \operatorname{pole}_{O'}F\le90p-7.
$$
For an explicit coefficient recurrence, if the scalar on the left of (3) is $\sum a_jx^{3j}$ and $F=\sum b_jx^{3j+1}y$, then $a_j=(6j+2)b_j+(6j-1)b_{j-1}$ with $b_{-1}=0$. This follows from $D_E x=2y$ and $D_E y=3x^2$.

For $V^*w$ near $O'$ the principal coefficient in the upper additive parameter is $H$. Thus the normalization of $s_*=c\,\tau^p\psi$ with $s_*/w=1$ at the marked origin gives $c=H^{-1}$. In expressions on the fiber product with the double cover, $w,\tau,Y$ are pulled back from the base. Put
$$
 G=c^d H (\tau^d/w)^p F .
$$
The differential $\Lambda=C_*dw/w^p$ of the native residue calculation now has the decomposition
$$
                \Lambda=dG+c^d\bar\varepsilon_\pi
                                (\tau^d f/w)^p\omega'.               \tag{4}
$$
This is (3) multiplied by the $p$th-power coefficient from [the étale-cover calculation, (10)](../notes/2026-12-10-the-etale-cover-for-the-native-sigma-germ-and-one-marked-residue-for-the-ordinary-test.md). At its distinguished origin the second term has a zero of order $5p$, since $d-1-84=5$. The pole order of $G$ there is at most $p-7$.

## Removing the Witt polynomial from the complete local reading

Use the polynomials $Q,\kappa$ of the common-coordinate calculation and put $Q_c=Q+\kappa t^k$, $B_c=Y^{-p}Q_c$, $J(B)=\sum_{i=1}^k(-1)^{i-1}(B-1)^i/i$. At the positive marked origin the original $y_p$ is the residue of
$$
             \Lambda\left(B_cw^{-(p-1)}-HJ(B_c)\right).
$$
This is the same native test, because replacing $Q$ by $Q_c$ leaves it unchanged by $C_k=C_0=0\bmod p$. The correction term of (4) contributes zero. Integration by parts on $dG$ permits replacing $dJ(B_c)$ by $dB_c/B_c$: the difference has order at least $6k+5$ since $B_c=1+O(w^6)$, while $G$ has pole order at most $p-7$. We obtain
$$
       y_p=-\operatorname{res}_{O',+} G
             \left(Y^{-p}d(t^{-k}Q_c)-H\,d\log Q_c\right).            \tag{5}
$$
In particular the logarithm in this formula is a rational logarithmic differential. The other differential is explicit as $d(t^{-k}Q_c)=(\xi^p-H\xi)\omega$ for $\xi=-y/x=Y/w$.

One can take the entire field trace of (5), keeping the finite angular factors. Write
$$
             \operatorname{Tr}_V F=x y B_0(x^3),\qquad \deg B_0\le15p-2 .
$$
The trace has only a pole at $O$ and has the same rotation weight. In fact the displayed degree bound is attained. In the local upper coordinate $u$ at $O'$, the left side of (3) starts with $35H^6u^{6-90p}du$, whereas the subtracted term has pole order only $84p$. The primitive starts with $5H^6u^{7-90p}$. In the base coordinate $w=Hu+\cdots$ this coefficient becomes $5H^{90p-1}=5H^{89}$; the other kernel lifts are regular. Since $xy$ starts with $-w^{-5}$, the leading coefficient of $B_0$ is exactly $-5H^{89}$. In particular neither the primitive nor its complete trace disappears. Multiply the differential in (5) by $e_+=(1+Y^p)/2$. Its residue at the distinguished positive origin is unchanged, since $e_+-1$ vanishes there to order at least $6p$. At the negative origin the same zero of $e_+$ kills the whole pole; above every non-origin kernel lift $F$ is regular and $(\tau^d/w)^p$ vanishes to order $89p$. Thus the sum above $t=0$ still gives exactly (5). Now $xy=-Yw^{-5}$ and $(\tau^d/w)^p=w^{89p}/Y^{90p}$. In the first term of (5) the two $Y$-signs retain $Y^{1-91p}$, while in the second they retain $Y^{1-89p}$. The other terms are odd and their sign sums vanish. All six $w$-rotations agree. Taking residues after the full trace gives
$$
 y_p=6 c^d H\operatorname{res}_{t=0}
 t^{(89p-5)/6}B_0(1/t)
 \left\{(1+t)^{(1-91p)/2}\,d(t^{-k}Q_c)
       -H(1+t)^{(1-89p)/2}\,d\log Q_c\right\}.                      \tag{6}
$$
This has no truncated exponential or truncated logarithm. The polynomial primitive and its trace in (3) and (6) still depend on $p$.

For example the genuine extra logarithmic locations in (6) have a direct description. $Q_c$ has degree $3k$, constant one and a root at $-1$ by the canonical division-function normalization. It satisfies
$$
        6t Q_c'+Q_c=(1+t)^{3k}-Ht^k .                              \tag{7}
$$
The root at $-1$ is simple. At every other nonzero root of multiplicity $m$, $m<p$ and the right side of (7) has multiplicity $m-1$ when $m\ge2$. Away from $0,-1$ that right side is $t^k(((1+t)^3/t)^k-H)$. Its only possible multiple root is $t=1/2$, of multiplicity at most two by differentiation. Thus among the remaining $3k-1$ roots counted with multiplicity each has multiplicity at most two, apart from the possible triple root at $1/2$. In particular the support of $d\log Q_c$ outside $-1$ grows with $p$. At such a root $\alpha$, (6) has the potential simple-pole contribution from the second term proportional to
$$
 \operatorname{mult}_{\alpha}(Q_c)\,
   \alpha^{(89p-5)/6}(1+\alpha)^{(1-89p)/2}B_0(1/\alpha).
$$
These are the zeros of the divided canonical Frobenius of $x$ away from its divisor. Evaluation of (6) by the global residue theorem must keep these weights as well as the residues at the other poles. Neither the number of locations nor the fixed old torsion values of the leading Frobenius scalars determine whether their total vanishes. A nonzero (6) implies finiteness of the whole usual primary group of $E_{225}$ at this prime. A result giving infinitely many such primes is still open.


## 补证：Persistent Frobenius marks and complete primitive traces

完整补证原稿见 [来源笔记](../notes/2026-12-10-the-persistent-frobenius-marks-and-the-exact-centered-trace-on-the-native-etale-division-grid.md)。以下保留全部证明正文。

# The persistent Frobenius marks and the exact centered trace on the native étale division grid

Let $E:y^2=x^3+1$ be the fixed oscillator curve, $K=\mathbf Q(\delta)$, $\delta^2=-3$, and $p=6k+1>7$. Use the marked ordinary generator $\pi$ giving Frobenius on $E\bmod p$ and the unit $\alpha=\bar\pi$ at the chosen place. On the complement of $O$ and $x=0$, the canonical coordinate regulator of [the native residue calculation](../notes/2026-12-10-the-scalar-theta-trace-and-a-global-polynomial-primitive-for-the-native-ordinary-residue.md) is
$$
 R^x_p(P)=\frac1{2p}\log_p\frac{x(P)^p}{x([\pi]P)},\qquad
 \overline{R^x_p}=t^{-k}Q_c(t)/H,\quad t=x^{-3},\quad
                  H=\alpha\bmod p,\quad \deg Q_c=3k .              \tag{1}
$$
We take $\log_p(p)=0$. Where $x$ is a good unit the quotient in (1) is a principal unit. The reduction in (1) is the actual divided Frobenius used in the rational logarithmic differential for $E_{225}$. We identify its persistent marks, its first reduction on the entire primitive étale tower, and an exact nonzero centered reading of the same regulator on that tower.

## An elementary global classification on the coordinate curve

For a torsion point $P\ne O$ of $E(\overline{\mathbf Q})$,
$$
 x(P)\in\mu_\infty
        \quad\Longleftrightarrow\quad
                  P\in E[2]\setminus\{O\}.                          \tag{2}
$$
Indeed even $x(P)\in\mathbf Q^{\mathrm{ab}}$ forces $P\in E[4]\cup E[2\delta]$. To prove this stronger bound use the commuting action on this abelian coordinate of complex conjugation and an arithmetic Frobenius in $G_K$ at a prime above 7. On all prime-to-7 torsion that Frobenius acts by its CM generator $\pi_7$, and complex conjugation changes this to $\bar\pi_7$. The group commutator fixes $x(P)$, hence sends $P$ to $P$ or $-P$. On the prime-to-7 part of $P$ this forces multiplication by $\pi_7-\bar\pi_7$ or $\pi_7+\bar\pi_7$ to annihilate the point. Likewise the commutator at 13 gives the same alternative for the 7-primary part, now with $\pi_{13}$. These comparisons need no assertion about the ramified action of either Frobenius on torsion of its own residue characteristic.

At 7 and 13 all three nonzero two-torsion points are rational, as is the point $(0,1)$ of order three. The Hasse intervals and divisibility by 12 therefore give order 12 in each field. Thus $\pi_7=-2\pm\delta$ and $\pi_{13}=1\pm2\delta$. Neither $2$ nor $4\delta$ has norm divisible by 7, so the 7-primary part vanishes. The calculation at 7 gives the claimed alternatives $E[4]$ and $E[2\delta]$. To finish (2), the coordinates on $E[\delta]\setminus\{O\}$ have $x=0$. On $E[2\delta]$ the other points outside $E[2]$ are obtained by adding $(0,\pm1)$ to $T_e=(e,0)$, $e^3=-1$, giving $x=-2e$. On $E[4]\setminus E[2]$ set $x=e u$ with $[2]P=T_e$. The duplication formula is $(x^4-8x)/(4(x^3+1))$; it gives $(u^2-2u-2)^2=0$. Neither $1+\sqrt3$ nor $1-\sqrt3$ has absolute value one. The three values $e$ are roots of unity, proving (2).

## Lifting the roots of the divided coordinate

Every point $P_0\in E(\overline{\mathbf F}_p)$ has its canonical torsion lift $\widetilde P_0$ over the integers of the maximal unramified extension. For the prime-to-$p$ part this is the usual étale lift. For the $p$-primary part use the étale summand of the split CM $p$-divisible group, i.e. the $\bar\pi$-primary summand at the marked place. Over each finite residue extension splitting a point and its endomorphism action these lifts are unique in the indicated summands. In particular $[\pi]\widetilde P_0=\varphi\widetilde P_0$ for Witt Frobenius $\varphi$, by the corresponding relation after reduction. The lift is an algebraic torsion point; the finite local extensions here do not change the global classification (2).

Suppose $x(P_0)\ne0,\infty$, write $u=x(\widetilde P_0)$, and let $[x(P_0)]$ denote its Teichmüller representative. For every $n\ge0$ one has
$$
 v_p\big(R^x_p(\widetilde P_0)\big)\ge n
           \quad\Longleftrightarrow\quad
             u/[x(P_0)]\in1+p^{n+1}\mathcal O_{\mathrm{nr}}.         \tag{3}
$$
In fact $2pR^x_p=(p-\varphi)\log_p u$, and $v_p((p-\varphi)b)=v_p(b)$ for $b\ne0$ since $\varphi$ is isometric. The ordinary logarithm is an isometry on the principal units in this unramified ring. The same valuation identity holds for $\log_p(x(\widetilde P_0)^{p^j}/x([\pi]^j\widetilde P_0))/(2p)$ at every $j\ge1$, using $p^j-\varphi^j$ in place of $p-\varphi$. Thus the points remaining in (3) for every $n$ are precisely the three nonzero two-torsion marks, by (2). For a fixed $p$, already the $n=1$ locus off $x=0,\infty$ is finite by (1). Taking the maximum of the finitely many finite valuations shows that for sufficiently large $n$ the locus in (3) consists just of these three marks.

This assertion concerns the same canonical torsion lifts at every depth. Roots of a lift of the single polynomial $Q_c$ in an unspecified formal disk can deform with depth. Its simple roots lift without imposing the canonical torsion condition, so that procedure by itself gives no such exclusion.

## Every sufficiently deep primitive disk

Let $P$ have exact order $\bar\pi^m$ on the original étale tower. One may also add any fixed old prime-to-$p$ torsion mark $A$. Put
$$
                       e_p=v_p(\alpha^{p-1}-1).
$$
Then for $m>e_p$ all the $t(A+P)$ avoid the entire zero set of $Q_c$ after reduction, and
$$
                   v_p(\log_p x(A+P))=1 .                          \tag{4}
$$
Indeed the fiber of $t=x^{-3}$ on the elliptic curve is a single orbit under $\mu_6$; none of these points meets a branch with stabilizer or $x=0,\infty$ since its residue has a nonzero $p$-primary component. If $f$ is the residue degree of $t(A+P)$, Frobenius to the $f$th power sends $A+P$ to a sixth-root multiple. Projecting to the $p$-primary part gives $\pi^fP=\zeta P$. On the étale CM summand this requires $\alpha^{6f}\equiv1\bmod p^m$, under the conjugate marking on that summand. The order of the principal-unit part of $\alpha\bmod p^m$ is $p^{m-e_p}$ when $m>e_p$. Thus $p\mid f$, impossible for a root of $Q_c$ of degree $3k<p$. Applying (1) and (3) proves (4) on all these disks. There is an explicit depth bound $e_p\le k$. Choose $\zeta\in\mu_6$ congruent to $\alpha^k$ at the marked place. Since $p\nmid6$, $v_p(\alpha^k-\zeta)=e_p$. Its nonzero integral norm has absolute value at most $(p^{k/2}+1)^2<p^{k+1}$. This proves the bound, without a non-Wieferich assumption.

## A complete primitive sum at the actual two-torsion mark

Write $\lambda_m=\bar\pi^m$ and $P\in E[\bar\pi^m]^{\mathrm{prim}}$ for the difference of the full kernel and its parent. The original $x$ has divisor $[(0,1)]+[(0,-1)]-2[O]$. Both CM generators preserve it; they fix $(0,1)$ since this is rational, Frobenius fixes it, and $p\equiv1\bmod3$. The norm under $[\lambda_m]$ is consequently a scalar times $x$. The scalar is fixed by the original CM division polynomial:
$$
       \prod_{P\in E[\lambda_m]}x(Z+P)
                        =\psi_{\lambda_m}(0)^2\,x([\lambda_m]Z),
             \qquad \psi_{\lambda_m}(0)^3=2^{p^m-1}.                \tag{5}
$$
For the first equality compare leading coefficients at $Z=O$. The even division polynomial $\psi_{\lambda_m}(x)$ has leading coefficient $\lambda_m$ and its simple roots are the signed pairs of nonzero kernel points. Thus $\prod_{P\ne O}x(P)=\psi_{\lambda_m}(0)^2/\lambda_m^2$. For the second equality commute the normalized $\psi_{\lambda_m}$ with $\psi_2=-2y$ at $(0,1)$ as in [the canonical-coordinate calculation](../notes/2026-12-10-both-coordinates-of-the-canonical-cm-frobenius-and-the-native-ordinary-residue.md), using $2(0,1)=-(0,1)$.

Take $T=(-1,0)$, which is fixed by $\bar\pi$. Taking logarithms and subtracting consecutive levels in (5) gives
$$
 \begin{aligned}
 \sum_{P\ {\rm prim}}\log_p x(T+P)
       &=\tfrac23(p^m-p^{m-1})\log_p2,\\
 \sum_{P\ {\rm prim}}\log_p x(P)
       &=\tfrac23(p^m-p^{m-1})\log_p2-2\log_p\bar\pi.
 \end{aligned}                                                       \tag{6}
$$
The first formula holds also at every fixed old mark regular for $x$ which is itself fixed by $\bar\pi$. The same equations at $m=1$ use the singleton kernel at level zero, with the product excluding the origin equal to one. Since all the sums in (6) belong to $\mathbf Q_p$ at the marked split place, applying $(p-\varphi)/(2p)$ yields the exact nonzero difference
$$
 \sum_{P\ {\rm prim}}
       \big(R_p^x(T+P)-R_p^x(P)\big)
               =\frac{p-1}{p}\log_p\bar\pi \ne0 .                  \tag{7}
$$
The unit $\bar\pi$ is an algebraic number of complex absolute value $\sqrt p$, so it is not a root of unity and its $p$-adic logarithm does not vanish.

More generally let $g$ be a fixed rational function on $E$ with divisor supported on old torsion fixed by $\bar\pi$, and take two such fixed centers $A,B$. In every complete primitive sum the translated evaluations are defined and nonzero, since they have a nontrivial $p$-primary component. In the Laurent parameter at a center of order $r=\operatorname{ord}_A(g)$, taking the leading term of the norm identity $\prod_Pg(Z+P)=C_m g([\lambda_m]Z)$ gives $\prod_{P\ne O}g(A+P)=C_m\lambda_m^r$. The leading coefficient of $g$ itself cancels also for $r=0$. The scalar $C_m$ is common at every center. Hence the complete primitive $\log g$ sums at $A$ minus those at $B$ equal $(\operatorname{ord}_A g-\operatorname{ord}_B g)\log_p\bar\pi$. Equation (6) is the instance with orders zero and $-2$.

Equations (4) and (7) concern all the indicated primitive points with their actual multiplicities. The final ordinary second Cartier reading additionally weights moving poles by the polynomial trace of the primitive and has a separate differential term, as in (6) of the scalar theta trace. Its weights are not the unweighted sums in (6)–(7). Infinite nonvanishing of that reading, or of the ordinary derivative for $E_{225}$, remains open.


## 补证：A second regulator and the exact sigma logarithm of all moving marks

完整补证原稿见 [来源笔记](../notes/2026-12-10-the-second-coordinate-regulator-and-the-exact-sigma-logarithm-of-all-moving-marks.md)。以下保留全部证明正文。

# The second coordinate regulator and the exact sigma logarithm of all moving marks

Retain the marked full split ray, the oscillator $E_1:y^2=x^3+1$, $p=6k+1>110$, $H=\bar\pi\bmod p$ and the arithmetic curve $E_{225}$ from [the scalar theta trace and global primitive](../notes/2026-12-10-the-scalar-theta-trace-and-a-global-polynomial-primitive-for-the-native-ordinary-residue.md). Write $\omega=dx/(2y)$, $D_E=d/\omega$, $r=p-1$ and $t=x^{-3}=w^6$. In characteristic zero put $D(t)=(1+t)^{-1/2}$, $V(t)=z/w$, $L(t)=\sigma(z)/w$, $U(z)=L(t)^{90}P(t)$ and $C(t)=P(t)L(t)^{90}D(t)$, with the complete original degree-fourteen $P$. Set $u_j=[z^j]U(z)$ and $C_j=[t^j]C(t)$, so $u_0=C_0=0$ and $u_r=C_k=0\bmod p$. All $u_j$ used below with $j\le r$ are integral at $p$.

Define the rational function on the reduced oscillator
$$
        R=t^{-k}Q_c(t)/H,\qquad
        R\equiv\frac{1}{2p}\log_p\frac{x^p}{x\circ[\pi]}\pmod\pi .
$$
The normalization is the one in [the canonical Frobenius calculation](../notes/2026-12-10-both-coordinates-of-the-canonical-cm-frobenius-and-the-native-ordinary-residue.md). We compute the complete contribution of the moving divisor of $R$ to the original ordinary test $y_p$. A nonzero $y_p$ implies finiteness of the whole usual $p$-primary group at this prime.

## A primitive whose own differential coefficient is exact

Use the differential $\Lambda$, the Verschiebung $V_E$, and $g=\psi^{90}(f\circ V_E)-(\bar\varepsilon_\pi/H)f^p$ in (2)–(5) of the scalar theta trace, with $f=P_{225}(x^3)$ and $\mathcal C(g\omega')=0$ on the upper curve. There is a particularly useful choice of the primitive in that calculation:
$$
                 F_{\mathrm{can}}=H^{-1}D_{E'}^{p-2}g .
$$
Indeed $g=D_{E'}F$ for some affine polynomial $F$ by Cartier exactness. Since the invariant derivation satisfies $D_{E'}^p=HD_{E'}$, one has $D_{E'}F_{\mathrm{can}}=g$. Also $F_{\mathrm{can}}\omega'$ itself is exact. This choice preserves the sharp pole bound $90p-7$. Direct differentiation at most $p-2$ times gives an affine polynomial with possible pole at most $91p-8$. A larger pole than $90p-7$ would have to be divisible by $p$, since its derivative has pole at most $90p-6$. The rotation weight of $F_{\mathrm{can}}$ is one, so its pole order is $5\bmod6$. The only candidates would be $np$ with $90p-7<np\le91p-8$ and $n=5\bmod6$. There are none.

Take $G=c^{90}H(\tau^{90}/w)^p F_{\mathrm{can}}$ as before, with functions pulled up to the fiber product and $c=H^{-1}$, $\tau=w/Y$, $Y^2=1+w^6$. Now $G\omega$ is exact as well: the factor is a $p$th power up to a constant, and $\omega$ pulls back to $H\omega'$ on the upper elliptic curve. The residue formula (5) of the scalar theta trace becomes
$$
                       y_p=H\operatorname{res}_{O',+}G\,d\log R.      \tag{1}
$$
To check this, $Y^{-p}$ in that formula may be replaced by one at the marked positive origin, because $Y^{-p}-1$ vanishes to order $6p$, $G$ has pole at most $p-7$, and $d(t^{-k}Q_c)$ has pole at most $p$. Put $\xi=-y/x=Y/w$, so $dt/(6t)=\xi\omega$. Since $d(t^{-k}Q_c)=(\xi^p-H\xi)\omega$ and $d\log Q_c=d\log R+k\,dt/t=d\log R-\xi\omega$, the remaining differentials combine to $\xi^p\omega-Hd\log R$. The product $G\xi^p\omega$ is exact and has zero residue. This proves (1).

A second rational operation on the same coordinate suffices. With $\delta_R=D_E R/R$, put
$$
             R_2=H^{-1}D_E^{p-2}\delta_R .
$$
The equality $D_E^{p-1}\delta_R=H\delta_R-\delta_R^p$ follows from the characteristic-$p$ identity $(D_E+\delta_R)^p=D_E^p+D_E^{p-1}\delta_R+\delta_R^p$ for an invariant derivation plus multiplication, conjugating $D_E$ by $R$. Equivalently it is the Cartier identity for $d\log R$. Hence $dR_2=d\log R-H^{-1}\delta_R^p\omega$. Multiplication by $G$ again kills the extra term in the residue. Integrating (1) by parts then gives
$$
                         y_p=-H\operatorname{res}_{O',+}\Lambda R_2. \tag{2}
$$
Indeed $dG$ differs from $\Lambda$ by a term of order $5p$ there, whereas $R_2$ has pole order at most $p-1$. This $R_2$ is a global rational choice of a primitive for the displayed corrected logarithmic differential. At any zero or pole of $R$ of order prime to $p$, it has a pole of exact order $p-1$. This follows already by differentiating the local simple pole of $\delta_R$ in a parameter with unit invariant differential. In particular the growing support exhibited by (7) of the scalar theta trace survives in the second rational operation itself.

## Transferring the entire divisor before evaluating

For each geometric point $T$ put $n_T=\operatorname{ord}_T R$. The polar terms of $D_E\delta_R$ are those of $-\sum_T n_T x(P_E-T)$, where $P_E$ is the running elliptic argument. To see this choose the local translate of the origin parameter, in which the invariant differential has constant one and no terms in degrees one through five. The principal part of $\delta_R$ is $n_T/w$ and $x(P_E-T)=w^{-2}$. Thus the difference is regular everywhere and is constant; it disappears on differentiating $p-3$ times. Formula (2) becomes
$$
 y_p=\sum_T n_T Y_p(T),\qquad
 Y_p(T)=\operatorname{res}_{O',+}\Lambda\,D_E^{p-3}x(P_E-T).        \tag{3}
$$
All the zeros of $Q_c$, all the points with $x=0$, and the origin are included in (3), with their actual ramification multiplicities.

Define fixed polynomials over $\mathbf Q$ by
$$
        B_h(X)=\frac{D_E^{6h-2}x}{(6h)!},\qquad X=x^3,\quad h\ge1 .
$$
Their degree is $h$. The leading coefficient is $1/(6h)$ by the double pole of $\wp$, and rotation invariance and the invariant derivation give the polynomial assertion. For $1\le h\le k$ the coefficients are $p$-integral.

At each $T\ne O$ one has the finite identity
$$
            Y_p(T)=H\sum_{h=1}^{k-1}u_{6(k-h)}B_h(x(T)^3)
                           \quad\text{in }\overline{\mathbf F}_p.   \tag{4}
$$
Here the function evaluated against $\Lambda$ is regular at the distinguished origin, so only degrees up to $p-1$ enter. The integral change to the additive coordinate through degrees strictly below $p$ is sufficient in this residue: replace it by the truncation of $\int dw/Y$ through $w^{p-1}$ with linear term $w$. Its differential first differs in degree $p-1$, killed for the residue by the order six zero of $U$, and the $p$th power of its ratio with $w$ differs from one only in degrees at least $6p$. The translated Taylor coefficients of $D_E^{p-3}x$ through degree $p-7$ are $D_E^{p-3+j}x(-T)/j!$ with unit factorials. The $j=0$ contribution is multiplied by $u_r=0\bmod p$. For $j=6h$, $1\le h\le k-1$, the identity $D_E^{p-1}x=Hx$ gives $D_E^{p-3+6h}x=HD_E^{6h-2}x$. These polynomials are even, so their value is the same at $T$ and $-T$. The original comparison of $C_*$ with $C$ through $2k$ on the marked sheet now proves (4).

For the exceptional term at $O$, no nonsingular translated Taylor expansion is needed. $D_E^{p-3}x=(p-1)!\,B_k(x^3)$ is the reduction of this integral polynomial. Thus, since $n_O=-(p-1)\equiv1$,
$$
                      n_OY_p(O)=-[t^k]C(t)B_k(1/t)\pmod p .         \tag{5}
$$
The polar factor in (5) requires the available comparison through $2k$, rather than just through $k$.

## The fixed moment functional and its sigma integral

For all $b\in\mathbf Z_{(p)}[X]$ of degree $<k$,
$$
 \sum_{T\ne O}n_T b(x(T)^3)=-\mu(b)\pmod p,\qquad
                 \mu(X^j)=[t^j]D(t)/V(t)\quad(j\ge0).              \tag{6}
$$
First $\sum_{T\ne O}n_T=-n_O\equiv-1$. For positive $j$ the two points $x=0$ give zero. Each root $\alpha$ of $Q_c$, counted with multiplicity, gives $6\alpha^{-j}$: the divisor of the fiber of $t=x^{-3}$ has total multiplicity six also at the two-torsion mark. Newton's identities express the sum as $-6j[t^j]\log Q_c$. For $j<k$ the polynomial $Q_c$ agrees with $V(t)$ modulo $p$ through degree $j$. Since $6tV'+V=D$, (6) follows. The statement is about the whole weighted divisor, not separately chosen Frobenius orbits.

This fixed functional is in fact integration against a positive probability measure on $[-1,0]$. One verification uses the Stieltjes representation on the cut $(-\infty,-1]$. Indeed
$$
 \frac{V(t)}{D(t)}
    =\int_0^1\left(\frac{1+t}{1+s^6t}\right)^{1/2}\,ds .
$$
Each ratio under the square root has positive imaginary part in the upper half-plane for $s<1$; the chosen square root has positive real and imaginary parts. The reciprocal $D/V$ therefore has negative imaginary part there and is positive on $(-1,\infty)$. The Stieltjes representation, or the Cauchy integral over its cut, yields $D/V=\int_{[-1,0]}(1-Xt)^{-1}\,d\mu(X)$. More explicitly the Herglotz measure for $-D/V$ is supported on the indicated cut by real analytic continuation; positivity on the positive axis and the limit zero at positive infinity give the pure Stieltjes transform there. The limit follows from $V(t)\asymp t^{-1/6}$ as $t\to+\infty$ by scaling $s$. Changing the variable on the cut from $-a$, $a\ge1$, to $X=-1/a$ gives the stated probability normalization since $(D/V)(0)=1$. The coefficient proof of (6) is independent of this real interpretation.

The entire transform of the polynomials in (4) admits an exact evaluation over $\mathbf Q$:
$$
  \sum_{h\ge1}B_h(X)z^{6h}
      =-\log L(t)-\tfrac16\log(1-Xt),\qquad t=x(z)^{-3},            \tag{7}
$$
$$
           \sum_{h\ge1}\mu(B_h)z^{6h}=\log\frac{z}{\sigma(z)} .      \tag{8}
$$
For (7) take a regular complex point with $x(T)^3=X$ and the translated normalized sigma germ $\theta_T(z)$ of value one, formed from $\sigma(z+z_T)/\sigma(z_T)$ by any linear exponential correction. Its logarithmic second derivative is $-x(z+z_T)$, so the negative sixfold rotational average of its logarithm has coefficients $B_h(X)$. In the product over all six rotations the linear exponential cancels. Pair each rotation with its negative and use sigma addition; the three pairs give exactly $\sigma(z)^6(x(z)^3-X)=L(t)^6(1-Xt)$. This proves (7) for general $X$ and therefore coefficientwise as a polynomial identity. Formula (6) in characteristic zero gives $\mu(\log(1-Xt))=-6\log V(t)$ on differentiating the two formal series and comparing their constant terms. Substitution in (7) proves (8).

Combining (3)–(8) computes the complete part away from the exceptional origin:
$$
 \boxed{\quad
 \sum_{T\ne O}n_TY_p(T)
       =H[z^{p-1}]U(z)\log\frac{\sigma(z)}{z}\pmod p .
 \quad}                                                             \tag{9}
$$
Only the coefficients of the logarithm through degree $p-7$ occur, since $U$ vanishes to order six. Thus its possibly nonintegral isolated coefficient of degree $p-1$ is not used.

## The two complementary parts of the native test

In (7), Lagrange inversion for $z^6=t V(t)^6$ gives
$$
       [X^j]B_k(X)=\frac1{6k}[t^{k-j}]V(t)^{-6k}
                   \equiv-[t^{k-j}]V(t)\pmod p,\quad 1\le j\le k.
$$
Only degrees below $k$ occur here, so the characteristic-$p$ simplification $V^{1-p}=V$ in this range is integral. The constant term of $B_k$ pairs with $C_k=0\bmod p$ in (5). Therefore the origin contributes exactly
$$
                  n_OY_p(O)=\sum_{j=1}^k C_{k+j}[t^{k-j}]V .
                                                                    \tag{10}
$$
For comparison, in (9) the same coefficient change gives $H[t^k]C(\log L-\log V_0)$, where $V_0=V-d_kt^k/p$. The $p$th power of the coordinate unit does not change this coefficient, by $P(0)=0$ and the vanishing constant of the logarithm. For $1\le i\le k$ the [reciprocal-numerator identity, (6)](../notes/2026-12-10-both-coordinates-of-the-canonical-cm-frobenius-and-the-native-ordinary-residue.md) gives $H[t^i]\log L=[t^{k+i}]V\bmod p$. Thus (9) is the low half of the same convolution, including the original subtracted logarithm. Together (9) and (10) recover the whole $y_p$ with both halves in the original normalization.

The function in (8) also identifies the term remaining after evaluations of fixed old Frobenius constants. It cannot as a germ be replaced by a finite sum of logarithms of elliptic rational units, a polynomial in $z$, and a multiple of $\log z$. Indeed on differentiating, the elliptic rational terms are periodic meromorphic functions. The quasi-periods of $\zeta(z)$ are $\bar\lambda/A_\Lambda$ on lattice translations $\lambda$. Comparing its differences with those of the resulting polynomial rules out degrees higher than one in that derivative, and the possible $1/z$ term must cancel by its nonperiodic polar difference. The remaining linear slope cannot equal $\bar\lambda/(A_\Lambda\lambda)$ on two noncollinear periods. This obstruction is for a full fixed germ; it does not assert that a particular coefficient at a particular prime is nonzero. Equations (9) and (10) leave open the infinitude of nonzero native ordinary readings.


## 补证：One fixed curvature correction at both reduction types

完整补证原稿见 [来源笔记](../notes/2026-12-10-the-same-curvature-corrected-two-weight-coefficient-at-ordinary-and-inert-primes.md)。以下保留全部证明正文。

# The same curvature-corrected two-weight coefficient at ordinary and inert primes

Let $E_1:y^2=x^3+1$ with its Néron coordinate $z$ at the origin, $x=\wp(z)$, and $\sigma'(0)=1$. Use the original degree-$90$ unary section
$$
             U(z)=\sigma(z)^{90} P_{225}(x(z)^3)
                        =35z^6+O(z^{12})
$$
for the arithmetic curve $E_{225}:y^2=x^3+225$. For $j\ge0$ set $u_j=[z^j]U(z)$; these are ordinary Taylor coefficients without a factorial. For every $k\ge1$ define a single characteristic-zero rational number
$$
 \mathcal Z_k=u_{12k}
       -2\,\left(90[z^{6k}]\log\frac{\sigma(z)}{z}\right)u_{6k}.
                                                                    \tag{1}
$$
Both summands have the same scaling weight. For example with $G_{6k}$ the lattice Eisenstein sum in $\log(\sigma(z)/z)=-\sum_{j\ge1}G_{6j}z^{6j}/(6j)$, the correction in (1) is $+(30/k)G_{6k}u_{6k}$. Rationality follows from the fixed oscillator differential equations and the rational polynomial for the old section. The degree $90$ in (1) is the actual index of this theta line.

For all sufficiently large primes $p$, write $r=p-(\frac{-3}{p})$ and $k=r/6$. Then
$$
             v_p(\mathcal Z_k)<1
               \quad\Longrightarrow\quad
                   \#\Sha(E_{225}/\mathbf Q)[p^\infty]<\infty .      \tag{2}
$$
On the specified ordinary splitting ray, $\mathcal Z_k$ reduces to an explicit nonzero scalar times the original residue test. At inert primes the same rational number reads the signed first derivative with one more digit than the test $[z^{p+1}]U\bmod p$. The proof uses the two distinct local interpolation results in their own settings.

## The ordinary reduction

Here $p=6k+1$, $r=p-1$, $w=x^{-1/2}$, $t=w^6$, $D(t)=(1+t)^{-1/2}=\sum d_it^i$, $V=z/w$, $L=\sigma(z)/w$, and $H=d_k\bmod p\ne0$. From [the two-weight comparison](../notes/2026-12-10-two-ordinary-taylor-coefficients-of-the-native-unary-section-and-a-test-with-denominators-prime-to-the-study-prime.md),
$$
   u_r\in p\mathbf Z_{(p)},\qquad
   u_r/p\equiv x_p,\qquad u_{2r}\equiv y_p+Hx_p\pmod p.            \tag{3}
$$
An infinite usual primary group forces both $x_p$ and $y_p$ to vanish. These are the primitive ordinary comparisons for the original $U$ and its marked arithmetic curve. On the fixed completely split ray one additionally has $y_p=Hx_p$ by [the third positive weight](../notes/2026-12-10-the-third-ordinary-weight-and-the-exact-sign-of-the-original-residue-test.md).

In the same Néron frame the curvature coefficient satisfies
$$
       p[z^r]\log(\sigma(z)/z)\equiv-H\pmod p .                     \tag{4}
$$
Indeed $\sigma(z)/z=L(t)/V(t)$, and $\log L(t)$ is integral through degree $k$ by $6t(\log L)'=D(w\zeta)-1$ and the absence of denominators divisible by $p$ in $w\zeta=-\sum_i d_it^i/(6i-1)$ in this range. The only possible polar contribution in $\log V$ through degree $k$ is $d_k t^k/p$, since $V=\sum_i d_i t^i/(6i+1)$, $V(0)=1$ and $k<p$. For conversion to the additive coordinate, $w(z)$ is integral through degree $p-1$ by series inversion; every positive power $t^i=w^{6i}$ contributing to degree $r=p-1$ therefore uses only integral coefficients. Moreover $[z^r]t^k=1$. This proves (4) including its sign.

Equations (1), (3), and (4) give
$$
       \mathcal Z_k\in\mathbf Z_{(p)},\qquad
       \mathcal Z_k\equiv y_p+181H x_p\pmod p .                     \tag{5}
$$
In particular (2) follows for all sufficiently large ordinary primes. On the fixed splitting ray the right side is $182H x_p=182y_p$, so its nonvanishing is exactly the nonvanishing of that original residue for $p>13$.

## The supersingular reduction

For $p=6k-1$ put $r=p+1$ and retain the actual curvature and corrected coefficients of [the degree-fourteen section, (1), (5), (6)](../notes/2026-12-09-the-fixed-degree-fourteen-polynomial-of-the-coefficient-225-theta-section-and-its-full-inert-order.md):
$$
       b=90p[z^r]\log(\sigma(z)/z)\in\mathbf Z_p^\times,\qquad
       w_j=[z^j]\exp(-b z^r/p)U(z).
$$
That comparison proves $v_p(w_j)\ge-\lfloor j/(5(p-1))\rfloor$ and identifies finiteness of the entire usual primary group with the nonvanishing of $M_p'(0)$, where
$$
               M_p(X)=\sum_{l\ge0}(X)_l(p/b)^l w_{lr}.
$$
This uses the signed comparison at the supersingular prime in its Newton normalization, the actual primitive reference unit, and the signed Bockstein criterion as in that source. The notation $(X)_l$ is the falling factorial.

The vanishing constant of $U$ gives $w_r=u_r$ and $w_{2r}=u_{2r}-(b/p)u_r$ exactly. In particular $w_r,w_{2r}\in\mathbf Z_p$. The derivatives of $(X)_1$ and $(X)_2$ at zero are $1$ and $-1$. For $l\ge3$ the derivative is $(-1)^{l-1}(l-1)!$, and
$$
       l-\left\lfloor\frac{l(p+1)}{5(p-1)}\right\rfloor\ge3
$$
for all sufficiently large inert $p$; the bound tends to infinity with $l$. For $l=3$ the floor is zero, and for $l\ge4$ this follows already from $(p+1)/(5(p-1))\le1/4$ at $p\ge11$. The entire tail is therefore in $p^3\mathbf Z_p$ upon termwise differentiation at zero. Consequently
$$
 \begin{aligned}
 M_p'(0)&=(p/b)u_r-(p/b)^2w_{2r}+O(p^3),\\
 \mathcal Z_k&=w_{2r}-(b/p)u_r
              \equiv-(b/p)^2 M_p'(0)\pmod{p\mathbf Z_p}.            \tag{6}
 \end{aligned}
$$
The last congruence is valid in $p^{-1}\mathbf Z_p$; it does not assert that its two entries are always integral. Thus $v_p(\mathcal Z_k)=-1$ or $0$ proves that $M'_p(0)\ne0$. In the case $v_p(\mathcal Z_k)=-1$, reduction after multiplication by $p$ gives the original first-residue test $-b\,u_r\bmod p$. When $u_r\in p\mathbf Z_p$, (6) also retains the next digit. This proves (2) at the inert primes.

Formula (1) uses the same section and the same curvature coefficient in both reductions. It gives a necessary common divisibility for an infinite usual primary group and does not prove that this divisibility fails for infinitely many primes.


## 补证：The rational matrix, both local slopes, and independent arithmetic rows

完整补证原稿见 [来源笔记](../notes/2026-12-10-a-rational-matrix-for-both-reductions-and-the-growth-of-its-arithmetic-rows.md)。以下保留全部证明正文。

# A rational matrix for both reductions and the growth of its arithmetic rows

Let $E:y^2=x^3+225$. On its scalar-five coordinate curve $E_1:y^2=x^3+1$ keep the Néron parameter $z$, the sigma function with $\sigma'(0)=1$, and the degree-ninety unary theta section
$$
 U(z)=\sigma(z)^{90}P_{225}(\wp(z)^3)=\sum_{n\ge0}u_nz^n .
$$
Here $P_{225}$ is the [degree-fourteen polynomial, (2)](../notes/2026-12-09-the-fixed-degree-fourteen-polynomial-of-the-coefficient-225-theta-section-and-its-full-inert-order.md). It specifies the dyadic, ternary and quinary tests of the primitive curve. The section is invariant under $\mu_6$, starts with $35z^6$, and has the full lattice $\Lambda$ of the indicated Néron differential as its theta lattice. For each $k,m\ge1$ set
$$
 \begin{aligned}
  r&=6k,\qquad D_k=r^2-1,\qquad c_k=90[z^r]\log(\sigma(z)/z),\\
  Z_{k,m}&=\frac{D_k^{2m-2}}2\left((2m)!\,u_{2mr}
                                  -4m!\,c_k^m u_{mr}\right).
 \end{aligned}                                                     \tag{1}
$$
These are rational numbers defined before a prime is chosen. The first column is the [two-weight curvature correction](../notes/2026-12-10-the-same-curvature-corrected-two-weight-coefficient-at-ordinary-and-inert-primes.md). If $p=6k\pm1$ is a sufficiently large prime and the entire usual $\Sha(E/\mathbf Q)[p^\infty]$ is infinite, then for **every** $m\ge1$,
$$
 v_p Z_{k,m}\ \ge\
 \begin{cases}
  1+3v_p(m), &p=6k-1,\\
  1+2v_p(m)+v_p(m!), &p=6k+1 .
 \end{cases}                                                       \tag{2}
$$
All finite collections of distinct rows of (1) are linearly independent over $\mathbf C$, even after discarding any finite set of columns. In both types of reduction the growth of the entries at $m=p^a$ determines whether the entire usual primary group is finite. We specify the factorial at the ordinary prime below. The dependence on the curve in this statement includes its rank two, the original comparison of primitive central values, and the nonvanishing of its mixed height at the split primes.

## The signed difference at an inert prime

Suppose $p=6k-1$. Write $b=pc_k$. The [full inert-order formula, (1), (5)](../notes/2026-12-09-the-fixed-degree-fourteen-polynomial-of-the-coefficient-225-theta-section-and-its-full-inert-order.md) gives $b\in\mathbf Z_p^\times$ and a restricted series $M(X)$ such that
$$
 M(m)=m!c_k^{-m}u_{mr},\qquad
 M(0)=0,\qquad
 M'(0)\ne0\ \Longleftrightarrow\ \#\Sha(E/\mathbf Q)[p^\infty]<\infty .
$$
The full comparison uses the original signed Bockstein and the rank-zero reference in the signed square. In particular finiteness concerns the usual group, including when its order is divisible by $p$. Formula (1) becomes the exact identity at every $m$,
$$
 Z_{k,m}=\frac12D_k^{2m-2}c_k^{2m}\{M(2m)-4M(m)\}.                \tag{3}
$$
The multiplier outside the braces has valuation $-2$, since $D_k=p(p+2)$ and $v_p(c_k)=-1$.

In the Newton series for $M$ the term indexed by $j$ is $(X)_jc_k^{-j}w_{jr}$, where $w_i=[z^i]\exp(-c_kz^r)U$ and $v_p(w_i)\ge-\lfloor i/(5(p-1))\rfloor$. For $j\ge3$ the coefficient $c_k^{-j}w_{jr}$ has valuation at least three. Indeed $j=3$ has zero floor, and for $j\ge4$ the ratio $(p+1)/(5(p-1))$ is at most $1/4$ for $p\ge11$. The valuations tend to infinity with $j$. Each falling factorial has integral monomial coefficients, so every monomial of degree at least three in the entire $M$ has coefficient in $p^3\mathbf Z_p$. The contribution of degree two cancels identically in (3). It follows that for a restricted integral $H_p$ one has
$$
 M(2X)-4M(X)=-2M'(0)X+p^3 X^3H_p(X).                              \tag{4}
$$
This proves the first bound in (2). If the usual primary group is finite, (3)–(4) give for every sufficiently large $a$
$$
                v_p Z_{k,p^a}=a+v_p(M'(0))-2.                       \tag{5}
$$
Conversely the infinite-primary bound at $m=p^a$ is at least $3a+1$. Thus the distinction in (5) requires no a priori unit assumption about $M'(0)$.

## The primitive ordinary row and its two factorials

Now $p=6k+1$. The additive-coordinate calculation of [the first curvature digit, (4)](../notes/2026-12-10-the-same-curvature-corrected-two-weight-coefficient-at-ordinary-and-inert-primes.md) gives $pc_k\equiv-90d_k\bmod p$, with $d_k=[t^k](1+t)^{-1/2}$ an ordinary unit. Also $D_k=p(p-2)$. We use the [ordinary interpolation in the original Néron frame, (5)](../notes/2026-12-10-two-ordinary-taylor-coefficients-of-the-native-unary-section-and-a-test-with-denominators-prime-to-the-study-prime.md). For $j>0$ put $h_{jr}=(jr)!\,u_{jr}$. There is one fixed bounded integral Katz series $A(T)$ for this prime and an argument $v$ satisfying $v_p(v-1)=1$ such that
$$
                     v_p A(v^j-1)=2v_p h_{jr}.                       \tag{6}
$$
The CM period is a unit. The two terms subtracted from one in the primitive Euler factors have positive valuation $jr$ at the chosen ordinary place. The fixed algebraic scale and its fixed geometric power are units after omitting finitely many primes. Equation (6) holds for all positive $j$ at each remaining split prime. It does not use complete splitting of the scale field.

The original rank gives $A\in(T)^2$, and if the usual primary group is infinite one has $A\in(T)^4$. Thus $v_p h_{jr}\ge 2+2v_p(j)$ in the latter case. Write $s_p(n)$ for the sum of base-$p$ digits of $n$. Since $j(p-1)>0$ is divisible by $p-1$, its digit sum is a positive multiple of $p-1$. Legendre's identity gives
$$
                  v_p((jr)!)=j-\frac{s_p(jr)}{p-1}.                  \tag{7}
$$
Before combining the two terms, their valuations in (1) are precisely
$$
 \begin{aligned}
 &v_p((2m)!)-2+\frac{s_p(2mr)}{p-1}+v_p h_{2mr},\\
 &v_p(m!)-2+\frac{s_p(mr)}{p-1}+v_p h_{mr}.
 \end{aligned}                                                       \tag{8}
$$
The term $-2$ in the second line includes $v_p(c_k^m)=-m$. Substitution of the infinite-primary bound into each line proves (2).

Write $d_p=\operatorname{ord}_0 A$. This order is finite. In fact the complex argument below shows some $u_{jr}\ne0$ on every positive multiple progression of $r$, and (6) gives a nonzero value of $A$. By the [ordinary mixed-height comparison, (10)](../notes/2026-12-09-the-mixed-height-of-two-rational-points-and-the-ordinary-hamilton-derivative-of-the-coefficient-225-curve.md), $d_p=2$ precisely for a finite usual primary group. The $p$-adic analytic order at zero now gives
$$
 v_p h_{p^a r}=v_p h_{2p^a r}
      =\tfrac12d_p(a+1)+\tfrac12v_p([T^{d_p}]A)
$$
for all sufficiently large $a$, using $v_p(v^{p^a}-1)=v_p(v^{2p^a}-1)=a+1$. Both digit sums in (8) then equal $p-1$. The first factorial in (8) has strictly larger valuation than the second for $a\ge1$. The valuation of their difference equals that of the second term. Consequently
$$
 v_p\left(\frac{Z_{k,p^a}}{(p^a)!}\right)
    =\frac{d_p}{2}(a+1)+\frac12v_p([T^{d_p}]A)-1
                  \quad(a\ \text{sufficiently large}).              \tag{9}
$$
Thus the asymptotic slope after removing the displayed factorial is one precisely when the usual primary group is finite. For the inert prime, (5) uses $Z_{k,p^a}$ itself.

## The complex order on every fixed progression

We prove the needed archimedean fact directly for the original theta section. The quasi-periods of the hexagonal lattice satisfy $\eta(\lambda)=\pi\bar\lambda/\operatorname{area}(\Lambda)$. This follows from the cubic automorphism and Legendre's period relation. For $a\in\mathbf C$ write
$$
 (T_aF)(z)=\exp\left(-c\bar a z-c|a|^2/2\right)F(z+a),\qquad
               c=90\pi/\operatorname{area}(\Lambda)>0 .
$$
The sigma translation formula and the ellipticity of $P_{225}(\wp^3)$ give $T_\lambda U=\chi(\lambda)U$ for $\lambda\in\Lambda$, with $|\chi(\lambda)|=1$. Thus $e^{-c|z|^2/2}|U(z)|$ is bounded and periodic. The same statement holds for $F_j(z)=U(\zeta_r^j z)$ with lattice $\Lambda_j=\zeta_r^{-j}\Lambda$. The $\mu_6$ symmetry makes the arithmetic-progression projector
$$
 P_k(z)=\frac1k\sum_{j=0}^{k-1}F_j(z)
                  =\sum_{m\ge0}u_{rm}z^{rm}.                        \tag{10}
$$
For $0\le i<j<k$, the rational spans of the two rotated lattices intersect only at zero. Indeed the ratio of any two nonzero elements of $\Lambda$ belongs to $K=\mathbf Q(\sqrt{-3})$. A coincidence would put $\zeta_r^{j-i}$ in $K$, whose roots of unity form $\mu_6$.

Here are details ensuring that (10) has order two, even if values on individual rays cancel. For each $i$ consider finite sums of translates $T_bF_i$. The operators $T_\lambda$, $\lambda\in\Lambda_i$, act on each summand through eigenvalues of modulus one, because their commutator with $T_b$ is the scalar $\exp(\pm2ic\,\mathrm{Im}(\bar b\lambda))$. Operators from two basis vectors of $\Lambda_i$ commute, since $c\,\operatorname{area}(\Lambda_i)=90\pi$. Any such finite sum therefore decomposes in the simultaneous eigenspaces of the lattice basis. Eigenspaces with different pairs of eigenvalues are linearly independent.

Choose a nonzero $a\in\Lambda_j$ with $i\ne j$. The character of the commutator with the two basis vectors of $\Lambda_i$ has infinite order. If it had finite order, both symplectic pairings $c\,\mathrm{Im}(\bar a\lambda)/\pi$ would be rational. Expressing $a$ in the real basis of $\Lambda_i$ and using $c\,\operatorname{area}(\Lambda_i)/\pi=90$ would put $a$ in its rational span. On the simultaneous lattice eigencharacters $T_a$ therefore acts by a translation of infinite order. No nonzero finite sum of these eigencomponents can be a $T_a$-eigenvector, because its finite nonempty support would have to be invariant under that translation. In particular $T_a-s$ is injective on this space of finite sums for every $s\in\mathbf C$.

To isolate the term from $\Lambda_0$ in (10), treat $j=1,\ldots,k-1$ successively. After the previous operators are applied, each summand is still a finite sum of translates for its own lattice. For $a\in\Lambda_j$ the finitely many eigenvalues on its current $j$-sum may be killed by the product of the corresponding $T_a-s$. On the current $\Lambda_0$-sum every one of these factors is injective. After this finite procedure the resulting function consists of nonzero $\Lambda_0$-terms alone. Use polynomials in the translations for the two basis vectors of $\Lambda_0$ to isolate a single nonzero simultaneous eigencomponent. This result has unitary automorphy on $\Lambda_0$. Its absolute value multiplied by $e^{-c|z|^2/2}$ is periodic and nonzero somewhere. Evaluation at translates of that point shows that it has order two. The initial function $P_k$ has order at most two by its Gaussian bound. Finite translations, multiplication by exponentials of linear functions, and finite sums preserve the bound of order at most $\max(1,\rho)$ for functions of order at most $\rho$. Consequently $P_k$ also has order exactly two.

The coefficient formula for the order of an entire function now yields
$$
 \limsup_{m\to\infty}\frac{\log|u_{rm}|}{m\log m}=-\frac r2,
 \qquad
 \limsup_{m\to\infty}\frac{\log|u_{2rm}|}{m\log m}=-r,               \tag{11}
$$
with $\log 0=-\infty$. To see that $c_k\ne0$, put $\wp(z)=z^{-2}+\sum_{n\ge1}a_nz^{6n-2}$. On $E_1$, $a_1=g_3/28=-1/7$. For $n\ge2$, the equation $\wp''=6\wp^2$ gives
$$
 ((6n-2)(6n-3)-12)a_n=6\sum_{i=1}^{n-1}a_i a_{n-i}.
$$
The multiplier on the left is positive, so $(-1)^n a_n>0$ for every $n$. From $(\log(\sigma/z))''=-\wp+z^{-2}$ one obtains $c_k=-90a_k/((6k)(6k-1))\ne0$.

In the first term of (1) Stirling's formula and (11) give upper logarithmic slope $2-r$, measured relative to $m\log m$. For the second the exact upper slope is $1-r/2$. The factors $D_k^{2m-2}$ and $c_k^m$ contribute only $O_k(m)$. Since $r\ge6$, the second slope is strictly greater than the first. Along a subsequence approaching the second upper slope the first term has a negligible ratio. Thus
$$
           \limsup_{m\to\infty}\frac{\log|Z_{k,m}|}{m\log m}
                            =1-3k .                                  \tag{12}
$$
In any nontrivial finite linear combination of distinct rows, take the smallest row index with a nonzero coefficient and a subsequence realizing its upper slope. Every other term is smaller by an exponential in $m\log m$ along that subsequence. The combination cannot vanish eventually. This proves the asserted row independence and shows that a nonzero finite minor exists on every finite row set, even with all column indices above any prescribed cutoff.

The local divisibilities in (2) cover the entire row attached to each prime. The complex proof furnishes no uniform upper bound on the column indices of a witnessing minor as the row set grows. In particular (12) and the row divisibilities alone do not give infinitely many primes with finite usual primary group.


## 补证：One explicit minor at many study primes and the actual external denominators

完整补证原稿见 [来源笔记](../notes/2026-12-10-one-explicit-rational-minor-at-any-finite-collection-of-study-primes-and-its-denominators-at-the-other-primes.md)。以下保留全部证明正文。

# One explicit rational minor at any finite collection of study primes and its denominators at the other primes

Let $U(z)=\sigma(z)^{90}P_{225}(\wp(z)^3)=\sum u_nz^n$ be the Néron-marked unary section on $E_1:y^2=x^3+1$ for the arithmetic curve $E:y^2=x^3+225$. For positive multiples $r$ of six write $D_r=r^2-1$, $c_r=90[z^r]\log(\sigma(z)/z)$ and
$$
 Z(r,m)=A(r,m)-B(r,m),\qquad
 \begin{aligned}
 A(r,m)&=\tfrac12D_r^{2m-2}(2m)!\,u_{2rm},\\
 B(r,m)&=2D_r^{2m-2}m!c_r^m u_{rm}.
 \end{aligned}                                                       \tag{1}
$$
Thus $Z(r,m)$ is the row indexed by $r/6$ in the [matrix for both reductions](../notes/2026-12-10-a-rational-matrix-for-both-reductions-and-the-growth-of-its-arithmetic-rows.md). We retain the primitive Katz and signed interpolations in that proof. Choose distinct integers $r_1<\cdots<r_d$ in $[R,2R-12]$ divisible by six. For each $i$ choose a sufficiently large prime $p_i=r_i+1$ or $r_i-1$. Fix $1\le n_1<\cdots<n_d<\min_i p_i$. Our single minor is
$$
                  \Delta(L)=\det\bigl(Z(r_h,n_jL)\bigr)_{h,j=1}^d .   \tag{2}
$$
The scale $L$ is an ordinary positive integer. We take it through common multiples of all $r_i$ for which $v_{p_i}(L)\longrightarrow\infty$ at each of the chosen primes. This is an explicit cofinal sequence, for instance $L=\operatorname{lcm}(r_i)(\prod_i p_i)^a$. There is no appeal to a choice of column indices witnessing complex linear independence. For all sufficiently large $L$ in this sequence, $\Delta(L)\ne0$.

At each $p_i$ the unique term of least valuation in the determinant pairs the $i$th row with the *smallest* column $n_1L$, and pairs all remaining rows and columns in increasing order. After division by specified rational factors, each one of the $d$ matched rows reads the local order of the **same** original curve. The slope against $v_{p_i}(L)$ equals $d$ if the entire usual primary group is finite. If it is infinite, the slope is at least $2d$ in ordinary reduction and at least $2d+1$ in supersingular reduction. We also compute the actual linear denominator cost at any finite set of other sufficiently large primes on the same minor.

## An integral sigma estimate on the entire interval

The original $c_r$ are nonzero and rational by the $\wp''=6\wp^2$ recurrence in the preceding matrix proof. They satisfy, for any sufficiently large prime $q$ and $r<2q-2$,
$$
     v_q(c_r)\ge-1,\qquad v_q(c_r)\ge0\quad\text{if }r<q-1.          \tag{3}
$$
Indeed [Ônishi, *Universal elliptic functions*, Theorem 2.10](https://arxiv.org/pdf/1003.2927) gives Hurwitz integrality of $\sigma$ over $\mathbf Z$ for the model $y^2=x^3+1$; its full Weierstrass coefficients are $a_1=a_2=a_3=a_4=0,\ a_6=1$. Its invariant bidifferential uses the same sigma here. In particular the possible quadratic exponential change of analytic sigma is one in the cubic-invariant normalization. The coefficient of $z^j$ in $\sigma(z)/z$ has denominator dividing $(j+1)!$. The first nonconstant exponent is six. In a term of its logarithm up to $r<2q-2$, at most one factor has exponent at least $q-1$. Its factorial has just one $q$. The number of factors is at most $r/6<q$, so the logarithmic denominator is a unit. This proves (3).

We record also a bound covering **all** rational primes. Since $\wp\sigma^2=(\sigma')^2-\sigma\sigma''$, the integers $b_j$ in $P_{225}(X)=\sum_{j=0}^{14}b_jX^j$ give
$$
 U=\sum_j b_j\sigma^{90-6j}\big((\sigma')^2-\sigma\sigma''\big)^{3j}.
$$
The Hurwitz-integral series are closed under differentiation and multiplication. Thus $h_s=s!u_s\in\mathbf Z$ for every $s$. Write $t_r=\operatorname{den}(c_r)>0$ in lowest terms. If all columns are at most $M$, one integral multiplier for row $r$ through $M$ is
$$
                 2t_r^M\frac{(2rM)!}{(2M)!}.                         \tag{4}
$$
In fact $(rm)!/m!$ divides $(2rm)!/(2m)!$, since $(2rm)!/(rm)!$ is a multiple of $(rm)!$ and $rm\ge2m$. Further, $(2rm)!/(2m)!$ divides $(2r(m+1))!/(2(m+1))!$: the numerator in the quotient contains $r(2m+1)$ and $r(2m+2)$. Formula (1) now proves (4). Using $M=n_dL$ and taking a product of (4) over the rows clears the entire determinant in $\mathbf Z$. This upper bound makes no assertion that all its factors are needed.

## The two leading terms at a general place

Write $\chi(q)=1$ for a split prime of $K=\mathbf Q(\sqrt{-3})$ and $\chi(q)=-1$ for an inert one. Define
$$
 \gamma_q=\begin{cases}1/(q-1),&\chi(q)=1,\\ q/(q^2-1),&\chi(q)=-1.\end{cases}
$$
Suppose $q-\chi(q)$ divides $L$ and $v_q(L)\to\infty$. For fixed $r$ and $j$, and $s=r n_j L$ or $2r n_jL$, the original local formulas give
$$
                       v_q u_s=-\gamma_q s+O_{q,r,n_j}(\log L).      \tag{5}
$$
For split $q$ write $s=b(q-1)$. The [ordinary primitive interpolation, (5)](../notes/2026-12-10-two-ordinary-taylor-coefficients-of-the-native-unary-section-and-a-test-with-denominators-prime-to-the-study-prime.md) gives $2v_q h_s=v_q\mathscr A_q(v^b-1)$, where all period, scale and Euler factors are units and $v_q(v-1)=1$. The order of this nonzero analytic series at zero is finite by the original nonzero Taylor progressions. Hence $v_q h_s=O_q(1+v_q b)$ for $q$-adically small $b$. Together with Legendre's digit formula for $s!$ this proves (5). For inert $q$ put $s=b(q+1)$. The actual [signed Newton series, (1), (5)](../notes/2026-12-09-the-fixed-degree-fourteen-polynomial-of-the-coefficient-225-theta-section-and-its-full-inert-order.md) gives
$$
                u_s=c_{q+1}^{\,b}M_q(b)/b!,\qquad v_q c_{q+1}=-1.
$$
Again $v_q M_q(b)=O_q(1+v_q b)$ at sufficiently small nonzero $b$; $M_q$ is nonzero by the same Taylor progressions. Applying the factorial formula now gives the other value of $\gamma_q$.

For $m=n_jL$, (1) and (5) show
$$
 \begin{aligned}
 v_q A(r,m)&=\big(2v_q D_r+2/(q-1)-2\gamma_q r\big)m+O(\log L),\\
 v_q B(r,m)&=\big(2v_q D_r+1/(q-1)-\gamma_q r+v_q c_r\big)m+O(\log L).
 \end{aligned}                                                       \tag{6}
$$
The constants can depend on the fixed row and place. At a study place $q=p_i$, every row $h\ne i$ has $v_q D_{r_h}=0$. In fact the interval contains no other multiple of six equal to $q-1$ or $q+1$, and $r_h+1<2q$. On a row $r_h<q-1$, (3) makes the first rate in (6) strictly smaller. On a row $r_h>q+1$, one has $\gamma_q r_h>1+1/(q-1)$ in both reductions, and (3) gives the same strict inequality. These two cases cover all $h\ne i$. Consequently $A$ is the unique term of least valuation on every such row. Its rate $2/(q-1)-2\gamma_q r_h$ is negative and strictly decreasing in $r_h$.

For $r_i=q-1$, $v_q D_{r_i}=1$ and $v_q c_{r_i}=-1$ in the original curvature comparison. The two rates in (6) for this row are $2/(q-1)$ and $1/(q-1)$, respectively. Thus the $B$ term has strictly smaller valuation and the row rate is positive. For $r_i=q+1$ the two rates coincide. Here (1) has the exact value
$$
 Z(r_i,m)=\tfrac12D_{r_i}^{2m-2}c_{r_i}^{2m}J_q(m),\qquad
                         J_q(X)=M_q(2X)-4M_q(X).                     \tag{7}
$$
The outside factor has valuation $-2$ independently of $m$. The series $J_q$ is nonzero. If it vanished identically, then the entire row would vanish at the positive integers by (7), contradicting the complex growth of that same row proved in the matrix source. Its finite order at zero gives $v_q Z(r_i,m)=O(\log L)$ on these columns. Thus the rate of this row is zero. In each reduction the study row has larger rate than all the others.

## Exact local normalization of the one determinant

For $q=p_i$, write $m_h$ for the column index paired to row $h$ by the permutation described after (2). The rearrangement inequality gives a strict minimum for the rate of the product at this permutation. The rates of the rows are all distinct, and so are the $n_j$. The gap to every other permutation grows linearly with $L$, whereas all errors in (6) and (7) grow at most logarithmically. It follows that the valuation of $\Delta(L)$ is exactly that of the selected product for sufficiently large $L$. This proves nonvanishing over $\mathbf Q$ and identifies the local reading without a cancellation estimate.

For split $q=p_i$, the following rational number contains all factors in that product other than the marked $h_s$:
$$
 E_{q,L}=
 \left(\frac{2D_{r_i}^{2m_i-2}m_i!c_{r_i}^{m_i}}{(r_i m_i)!}\right)
 \prod_{h\ne i}\frac{D_{r_h}^{2m_h-2}(2m_h)!}{2(2r_hm_h)!}.         \tag{8}
$$
Write $d_q=\operatorname{ord}_0\mathscr A_q$, $a_q=[T^{d_q}]\mathscr A_q(T)$ in the indicated primitive normalization. All $r_h$ and $n_j$ are $q$-units: $r_h$ is a positive multiple of six strictly below $2q$, different from $q$. Thus the arguments $b=r_i m_i/(q-1)$ and $b=2r_hm_h/(q-1)$ have precisely $v_q(L)$ as their valuation. Evaluating the leading analytic term at $v^b-1$ in (5), and accounting for every row, gives
$$
           v_q(\Delta(L)/E_{q,L})
              =\frac d2\{d_q(1+v_q L)+v_q a_q\}.                     \tag{9}
$$
This is an equality for all sufficiently large indices of the same sequence of $L$. In particular the normalization (8) contains the entire factorial of each selected entry.

For inert $q=p_i$, put $b_h=2r_hm_h/(q+1)$ for $h\ne i$. Use instead
$$
 E_{q,L}=\tfrac12D_{r_i}^{2m_i-2}c_{r_i}^{2m_i}
       \prod_{h\ne i}
        \frac{ D_{r_h}^{2m_h-2}(2m_h)!c_{r_i}^{b_h} }{2b_h!}.
                                                                         \tag{10}
$$
Let $e_q=\operatorname{ord}_0 M_q$ and $e_q^\Delta=\operatorname{ord}_0 J_q$; write $a_q,b_q'$ for their respective first nonzero monomial coefficients. Combining the matched $M_q(b_h)$ with (7) gives the exact equality
$$
 \begin{split}
 v_q(\Delta(L)/E_{q,L})={}&((d-1)e_q+e_q^\Delta)v_q(L)\\
                         &+(d-1)v_q(a_q)+v_q(b_q').
 \end{split}                                                         \tag{11}
$$
Here $v_q(b_h)=v_q(m_i)=v_q(L)$. When the usual primary group is finite, $e_q=1$ and $e_q^\Delta=1$. If it is infinite, $e_q\ge2$ and $e_q^\Delta\ge3$, because the quadratic cancels exactly in (7). On the ordinary side $d_q=2$ is equivalent to finiteness of that group, and otherwise $d_q\ge4$, by the mixed-height comparison. These facts give the slopes in the statement. If a single rational scaling for all chosen places is desired, $\prod_i p_i^{v_{p_i}E_{p_i,L}}$ has exactly the local valuations in (8) and (10).

## Sharp denominator costs on any other finite set

Let $S$ be any finite set of additional sufficiently large primes $q>\max(r_d+1,n_d)$, outside the fixed exclusions of the two comparisons. Impose at the same time $(q-\chi(q))\mid L$ and $v_q(L)\to\infty$ for every $q\in S$. Multiplying the initial fixed least common multiple and the base of its growing powers by the corresponding integers suffices. Every row at $q\in S$ has $v_qD_r=0$, $v_q c_r\ge0$, so $A$ again has strictly smaller rate. The unique minimizing permutation is now the increasing pairing $r_h\leftrightarrow n_h$ for all $h$. In particular
$$
 \lim_{L\to\infty}\frac{-v_q\Delta(L)}{L}
            =2\gamma_q\sum_h r_h n_h-\frac2{q-1}\sum_h n_h>0
                       \qquad(q\in S).                               \tag{12}
$$
These are actual denominators of the same rational minor. For example take $S$ to contain all eligible external primes up to $B$. Writing $\gamma_q=1/(q-1)-\mathbf1_{\chi(q)=-1}/(q^2-1)$, the sum of (12) with weights $\log q$ is
$$
                 2\sum_h(r_h-1)n_h\log B+O_{r,n}(1)                 \tag{13}
$$
by the elementary Mertens estimate for $\sum_{q\le B}\log q/(q-1)$ and the convergence of the quadratic correction. Taking increasingly large $B$ and then sufficiently deep $L$ for each $B$ proves that the denominators of these minors have no bound of the form $\exp(C_{r,n} L)$ along all the allowed scales. This lower bound uses neither a finiteness nor an infinitude assumption on any usual primary group.

Thus (9) and (11) measure a common global minor at arbitrarily many prescribed primes, with one arithmetic order contribution from each row. The scales enforcing simultaneous positive-weight interpolation may be very large. Formula (4) pays for every external prime, while (12)–(13) show part of the cost is unavoidable for these raw minors. These comparisons do not establish that their normalized study valuations contradict their global height, or that there are infinitely many finite usual primary groups.
