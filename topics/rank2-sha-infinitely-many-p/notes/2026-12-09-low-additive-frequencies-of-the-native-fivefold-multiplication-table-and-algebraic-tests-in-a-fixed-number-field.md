# Genuine low additive frequencies of the fivefold multiplication table and fixed-field algebraic tests for them

Let $E:y^2=x^3+225$, $K=\mathbf Q(\delta)$, $\delta^2=-3$, $\mathcal O=\mathcal O_K$, $\Lambda=\Omega\mathcal O$, $A=\operatorname{area}(\Lambda)/\pi$, and $M=90$. Use the original $G,DG,J$, the raw multiplicative convolution $R_m$ of their five additive transforms (one $DG$, four $J$), and the primitive finite character $\chi$ as in [the native denominator comparison](2026-12-09-the-denominator-at-the-opposite-ordinary-place-and-the-archimedean-size-of-the-native-fivefold-fourier-coefficient.md). For a large good split rational prime $p=\pi\rho$, the marked place is $(\pi)$ and $\rho=\bar\pi$. Set $N=p^m$, $U_N=(\mathbf Z/N)^\times$, $\epsilon_p=(5/p)$, and
$$
 C_p^{\rm ax}=\epsilon_p\chi(\pi)(\rho/\pi)^3,\qquad
 e_a(z)=\exp(2\pi i\,\operatorname{Tr}_{\mathbf C/\mathbf R}(\bar a z/(\Omega\delta))).
$$
The trace here is $w\mapsto w+\bar w$. The characters $e_a$, $a\in\mathcal O$, are the full dual lattice. Take $Q_m=\Omega/\rho^m$ on the transposed line, **after** the $[M]^{-1}$ in the opposite comparison. This choice is allowed in the original finite pairing. Namely choose the original $P_m$ coherently under $[p]$ and define the root by pairing $P_m$ with $[M]Q_m$ with the original minus sign. The resulting primitive roots are coherent since $[\rho]Q_m=Q_{m-1}$ and the norm is $p$. Define the finite measure and its Fourier coefficients
$$
 \mathcal D_{p,m}=\frac{(C_p^{\rm ax})^m}{N}
      \sum_{s\in U_N}R_m(s^5)\,\delta_{[s]Q_m},\qquad
 \Gamma_{p,m}(k)=\int\overline{e_k(z)}\,d\mathcal D_{p,m}(z).
                                                                    \tag{1}
$$
Here fifth powers retain their multiplicities. The normalizer has complex modulus one.

## All genuine frequencies, including those of lower conductor

Uniformly in $p,m,k$, one has
$$
                 |\Gamma_{p,m}(k)|\ll (1+\log N)^5.                  \tag{2}
$$
For $m\ge2$ one has the exact recurrence
$$
 \Gamma_{p,m}(\pi k)=(C_p^{\rm ax}/p)\Gamma_{p,m-1}(k),\qquad
             \Gamma_{p,m}(0)=0 .                                    \tag{3}
$$
Indeed $e_{\pi k}(z)=e_k(\rho z)$. For each unit modulo $p^{m-1}$ the fifth powers of its $p$ lifts range once over the lifts of its fifth power. Raw pushforward is exact. For the zero frequency, $DG$ and $J$ are odd and there are five factors, so $s$ and $-s$ cancel. This argument also applies when $k$ annihilates $E[\rho^m]$.

For $\pi\nmid k$ the inner additive character in multiplicative inversion is primitive. In fact writing $e_k(Q_m)=\exp(2\pi i l_m(k)/N)$ gives
$$
 l_m(k)=(\bar k\pi^m-k\rho^m)/\delta,\qquad
        l_m(k)\equiv k l_m(1)\pmod{\pi^m},\quad p\nmid l_m(1).
$$
Identify $\mathbf Z/p^m$ with $\mathcal O/\pi^m$ in this congruence. The sum over $s$ for the multiplicative character $\vartheta$ is a Gauss sum for $\bar\vartheta^5$ with this additive character. At $m\ge2$ it vanishes unless $\vartheta$ has conductor $N$, and otherwise has modulus $\sqrt N$. Indeed fifth powers preserve primitivity on the last wild layer. At $m=1$ the exceptional trivial Gauss sum has modulus one, still within the same bound. Multiplicative inversion supplies $1/\varphi(N)$ and (1) supplies $1/N$.

We use the original multiplicative transforms, with the Fourier denominators included. For primitive $\vartheta$ the double-pole lattice count gives $\max|\Theta_{DG,N}|\ll\sqrt N(1+\log N)$. The fourth moment of the single-pole transform has the slightly more precise bound
$$
        \sum_{\operatorname{cond}\vartheta=N}|\Theta_{J,N}(\vartheta)|^4
                             \ll N(1+\log N)^4.                        \tag{4}
$$
For clarity, in the unfolding in equations (13)–(15) of the opposite comparison the old congruences and the quotient by the six units give finitely many Hecke angular/old types. Each surviving coefficient of the resulting primitive central $L$-values is bounded uniformly. For each type use the two smoothed sums for the square of a central value. Their ideal coefficients are bounded by $\tau_K(\mathfrak a)/\sqrt{\mathrm N\mathfrak a}$ and their weights by $O_B((1+\mathrm N\mathfrak a/N)^{-B})$ for arbitrary $B$. Use the two sums separately since the dual phase depends on the character. In the disk of norm at most $2^jN$ each residue class modulo $\pi^m$ has $O(1+2^j)$ generators from a fixed list of one generator per ideal. By orthogonality and Cauchy–Schwarz inside a class, the square root of the normalized mean square on the block of norms between $2^{j-1}N$ and $2^j N$ is
$$
 \ll_B (1+2^j)^{1/2-B}(1+\log(2^jN))^2 \quad(j\ge1).
$$
The entire first disk of norm at most $N$ contributes $O((1+\log N)^2)$. Here $\sum_{\mathrm N\mathfrak a\le X}\tau_K(\mathfrak a)^2/\mathrm N\mathfrak a\ll(1+\log X)^4$: coefficientwise $\tau_K^2\le d_{4,K}$ and one can use $\zeta_K(1+1/\log X)^4$. Summing the block bounds in the mean-square norm proves (4). This uses the same original central Hecke values and approximate functional equation as the cited comparison. Inserting the bounds and the Gauss sum in (1) proves (2) in the primitive case. Equation (3) gives all other cases. The native height-gap estimate for the same coefficients, (5), also gives the averaged bound
$$
 \frac1N\sum_{k\bmod\pi^m}|\Gamma_{p,m}(k)|^2
       \ll_\varepsilon N^{-4\Delta+\varepsilon},\qquad
             \Delta=(1-2\theta)/16
$$
by additive Parseval and the at most five preimages of the fifth-power map. It does not give this power saving for a prescribed $k$.

## A coefficient computed with the order of limits specified

Write $H,L$ for the two *completed* functions in the finite transposition, equations (4),(5) of the opposite comparison. For the chosen $Q_m$ formula (1) uses
$$
 (C_p^{\rm ax})^mR_m(s^5)
   =\frac{\epsilon_p^m}{N^2}
      \sum_{\prod u_i=s^5} H(u_0Q_m)\prod_{i=1}^4 L(u_iQ_m).
                                                                    \tag{5}
$$
All $u_i$ here are units. With normalized complex Haar measure there are fixed nonzero constants $c_H,c_L$ such that, for $a\ne0$,
$$
 \widehat H(a)=c_H\frac{\chi(a)}{a^2},\qquad
 \widehat L(a)=\frac{c_L}{a}
      \left(\mathbf1_{M\mid a}-\frac13\mathbf1_{M/\bar\delta\mid a}\right).
                                                                    \tag{6}
$$
Both constant coefficients vanish by rotation. To check the first identity, $\partial_{\bar z}H=-cM G/A$, with the sign $c=\pm1$ of the complete old Fourier transform. The identity holds distributionally since $H$ is locally bounded at each puncture and the small-circle boundary term goes to zero. The simple poles of $G$ give the primitive old Gauss transform of its residues upon taking $\partial_{\bar z}G$. The Fourier multiplier of this derivative is a fixed nonzero constant times $a$. At $(a,M)=1$ the marked argument $\bar a$ contributes $\chi(\bar a)^{-1}=\chi(a)$; at the other frequencies primitivity gives zero. The second formula follows from $L=\frac32(Z(Mz)-\delta^{-1}Z((M/\delta)z))$, $\widehat Z(a)=\mathrm{constant}/a$ and the pullback of characters. The $-1/3$ is the factor at the actual ramified old prime.

First truncate both Fourier series to a finite set of nonzero frequencies, then take $m\to\infty$, and finally let the truncation exhaust $\mathcal O\setminus\{0\}$. The result at every fixed $k\ne0$, with $t=v_\pi(k)$, is
$$
 \Gamma_p^{\rm reg}(k)=(1-p^{-1})(\epsilon_p p^2)^t
      \sum_{\substack{\prod_{i=0}^4 a_i=(k/5)^5\\
                          v_\pi(a_i)=t\ \text{for all }i}}
               \widehat H(a_0)\prod_{i=1}^4\widehat L(a_i).
                                                                    \tag{7}
$$
The empty sum is zero. Indeed for any fixed five additive characters the inner sum in (5) is the five-variable Kloosterman sum of the opposite comparison, with frequencies $l_m(a_i)$. Once $m$ exceeds all their marked valuations by at least two, this sum vanishes unless these valuations are all equal, say $t'$. After division by $p^{t'}$ in the frequencies, lifting four independent unit variables contributes $p^{4t'}$. The primitive formula at level $m-t'$ contributes $\epsilon_p^{m-t'}p^{2(m-t')}$ times the sum over fifth roots of additive phases. This formula uses $p>5$; the four-variable Hessian determinant is $5$ times a fourth power up to squares. Including the outer $\epsilon_p^m/N^2$ leaves $(\epsilon_p p^2)^{t'}$. On writing $u_i$ with product $s^5$, the roots are all $s$ times the roots obtained with product one. Averaging their phases against $\overline{e_k(sQ_m)}$ is a normalized Ramanujan sum. It is zero eventually unless $t'=t$ and the phase $5$ times a root agrees with $l_m(k)/p^t$ in the limit. Dividing out the unit $l_m(1)$ makes this the equality $\prod a_i=(k/5)^5$ in $K_\pi$. The factors and $k/5$ belong to $K$, so it is an equality of algebraic numbers. If it holds, one root agrees exactly through all the required digits and the average is $1-1/p$. The other roots differ already in their unit residues. For a fixed $k$ the exact product has only finitely many factorizations in nonzero Eisenstein integers, including all unit choices. This proves the stated ordered limit.

The coefficient in (7) can be nonzero and depends on the selected tower in more than a common scalar. Put $k_0=5M$. Then $\prod a_i=M^5$, so the valuation choice $t=0$ is automatic for $p>5$. Write $a_i=(M/\bar\delta)z_i$ in the four $L$ slots. At $2$ and $5$ the exponent left to distribute among the $z_i$ is one at each prime; $a_0$ is a unit at both. At $\delta$ the exponent is eight, and the signed distribution factor is
$$
 [X^8]\left(\frac{X-1/3}{1-X}\right)^4=\frac{16}{27}.
$$
There are no other primes left for $a_0$, which is therefore a global unit. The units contribute with a common phase since $\chi(v)=v$, and there are $6^4$ compatible choices for any factorization by ideals. Thus $\Gamma_p^{\rm reg}(k_0)\ne0$. At $k=\pi k_0$, within the same tower the quotient of (7) by its value at $k_0$ is $C_p^{\rm ax}/p$, also the ratio in the exact recurrence (3). At another sufficiently large split prime $\ell\ne p$ both frequencies are primitive. In its (7) the quotient is instead
$$
           \pi^{-5}\sum_{i=0}^5\binom{8-i}{3}(\chi(\pi)/\pi)^i.
                                                                    \tag{8}
$$
This time the exponent of $\pi$ in $a_0$ can be any $i=0,\ldots,5$, with the other $5-i$ freely distributed among the four $L$ slots. All old factors from $k_0$ are preserved since the product fixes their common phase. After multiplication by $\pi^5$ the within-tower quotient has absolute value $p^{3/2}$, while the expression from (8) stays bounded as $p$ grows. Consequently no choice of nonzero scalar for each tower makes these two-frequency ratios agree for all towers.

For the *raw* arrays, heat summation of the Fourier series at each fixed $m$ recovers (5), because the sampled points of positive $p$-power order avoid all punctures. Formula (7) takes the tower limit before removing the cutoff. Condition (2) on the actual atomic measures is a frequency bound of polylogarithmic size; it has not justified interchanging these limits. In particular (8) describes the corresponding regularized coefficients, not an incompatibility theorem for limits of (1).

## Approximation by traces in a fixed number field

There is a way to test a prescribed low frequency arithmetically without adjoining the growing cyclotomic field to the value of the sum. Fix $k\ne0$. Choose an integer $d>2|k|$ prime to the study prime, and put $F_d=K(E[d],\mu_d)$. For an integer $b\ge3$ define
$$
 F_b^c(z)=[w^{b-1}]
     e^{-w\bar z/A}\frac{\sigma(z+w)}{\sigma(z)\sigma(w)},\qquad
 T_{b,a,d}(z)=\frac1{d^2}\sum_{B\in E[d]}
                         \overline{e_a(B)}\,F_b^c(z+B).
$$
The first function has a continuous value at the origin: the possibly singular term there is $(-\bar z/A)^{b-1}/((b-1)!\,z)$, which tends to zero, while the remainder has an ordinary limit. Differentiating the completed kernel gives $-A\partial_{\bar z}F_b^c=F_{b-1}^c$ for $b\ge2$. For $b=2$ the germ is bounded on the punctured disk, enough to discard the small-circle boundary term when using its distributional derivative. Since $F_1^c=Z$, this proves
$$
                       \widehat F_b^c(a')=c_b/(a')^b
                                   \qquad(a'\ne0)
$$
with $c_b\ne0$ independent of $a'$. Absolute convergence for $b\ge3$ identifies this Fourier expansion with the continuous function. Any constant term is killed by the $d$-projection for $a=\pm k$. The surviving frequencies are $a'\equiv a\bmod d\mathcal O$. In that coset $a$ is uniquely shortest, and there exists $0<\theta_{k,d}<1$ such that
$$
 \sum_{\substack{a'\equiv a\bmod d\\a'\ne a}}|a/a'|^b
                            \ll_{k,d}\theta_{k,d}^{\,b}.
$$
One may use the maximal ratio raised to $b-3$ and sum the cubes. Therefore $T_{b,a,d}(0)\ne0$ for all sufficiently large $b$, and the function $T^*_{b,a,d}=T_{b,a,d}/T_{b,a,d}(0)$ differs from $e_a$ by an absolutely summable Fourier series of norm $O_{k,d}(\theta_{k,d}^{\,b})$.

All values of $F_b^c$ at torsion are algebraic in their coordinate fields over $K$, with the original differential. Away from the origin use the rational connection functions $L_i$ and the completed torsion value $Z(S)$ in the expansion $\sum_{i=0}^b L_i(S)Z(S)^{b-i}/(b-i)!$; see [Bannai–Furusho–Kobayashi, Proposition 3.7](https://www.math.nagoya-u.ac.jp/~furusho/paper/BFK.pdf) and the division identity in [the original-character distribution](2026-12-09-a-finite-order-distribution-with-the-original-marked-character-and-the-spectral-test-distinguishing-the-native-five-factors.md). At the origin the continuous value is the $w^{b-1}$ coefficient of $\zeta(w)$: expand $\Theta(z,w)=1/z+\zeta(w)+O(z)$ first in $z$ and use the estimate for the singular term above. This Laurent series has coefficients in $K$ for the chosen algebraic uniformization. All $e_a(B)$ for $B\in E[d]$ are $d$-th roots of unity. Thus the normalizing value belongs to the *fixed* field $F_d$. Galois over $F_d$ acts on $T^*_{b,a,d}(S)$ by moving $S$.

It follows that the following approximation uses an algebraic number in $F_d$ for every $m,p$, with compatible complex marking:
$$
 \begin{split}
 Y_{p,m,b}
    &=\frac{(C_p^{\rm ax})^m}{N}
           \sum_{s\in U_N} R_m(s^5)\,T^*_{b,-k,d}([s]Q_m)
                                                \in F_d,\\
 |\Gamma_{p,m}(k)-Y_{p,m,b}|
    &\ll_{k,d}(1+\log N)^5\,\theta_{k,d}^{\,b}.                      \tag{9}
 \end{split}
$$
For the field assertion, the scalar by which an automorphism over $F_d$ acts on $E[\rho^m]$ reindexes $s$ in both entries of the summand. The original $R_m(s^5)$ transforms by its *fifth* power. All prefactors in (9) are in $K$. For the inequality expand the difference of the two tests in its absolutely convergent Fourier series and apply (2) at every frequency. In particular taking $b$ a sufficiently large fixed multiple of $\log(2+\log N)$ makes the error tend to zero.

The normalizing value also has controlled arithmetic cost in $b$. For fixed $a,d$ there is a bound $h(T_{b,a,d}(0))\ll_d b^2\log(2b)$ in absolute logarithmic height. Here is an elementary denominator estimate. Put $t=x^{-1/2}$ with $t=z+O(z^2)$. In this coordinate $z(t)=\int_0^t (1+225t^6)^{-1/2}dt$. Also $d\zeta/dt=-t^{-2}(1+225t^6)^{-1/2}$, with Laurent leading term $1/t$ and zero constant. Up to degree $b+O(1)$ their coefficients have a common denominator dividing a power of $2$ of exponent $O(b)$ times $(b+O(1))!$. Inverting a series with leading term $t$ to this degree and composing the Laurent series gives a common denominator of logarithm $O(b^2\log(2b))$: for a coefficient of degree $j$ the powers of the common denominator cost at most $O(j)$, by the formal inverse coefficient formula. More precisely this estimate also applies to products of several such coefficients whose degrees have sum at most $b+O(1)$, since their required denominator powers are bounded by a constant times the sum of their positive degrees. For a fixed nonzero $B\in E[d]$ the coefficient of $w^b$ sought is that of the exponential of the integral of
$$
 Z(B)+\zeta(B+w)-\zeta(B)-\zeta(w)+1/w .
$$
Indeed this is the logarithmic derivative of $w e^{-w\bar B/A}\Theta(B,w)$. The positive Taylor coefficients of $\zeta(B+w)-\zeta(B)$ are derivatives of $-x$ divided by factorials. Using $Dx=2y$, $Dy=3x^2$ introduces only fixed denominators from $x(B),y(B)$ to an exponent linear in the total degree, in addition to the factorials. Integration and exponentiation up to order $b$ add at most $O(b\log(2b))$ to the logarithmic denominator bound by clearing factorials in each product. The same bound for the torsion origin follows from the Laurent calculation alone. There are only finitely many old conjugate marks. At each archimedean embedding their Taylor coefficients are $O_d(C_d^b)$ by Cauchy's estimate in a fixed disk, treating the origin by its regular Laurent part. Clearing the fixed Fourier denominator $d^2$ proves the height bound. In particular if $p$ grows and $b=O(\log\log p)$, every nonzero such normalizing value is a unit at all primes above $p$ once $p$ is large: both numerator and denominator ideals have norm at most $\exp(O_d(b^2\log(2b)))$, since the number field is fixed.

At an independent marked place, the corresponding mixed test retains the integrality from the full residue array. Fix $p\ne q$, $p,q\nmid d$ good split, a level $p^m$, an index $u\bmod p^m$ (possibly nonunit), and a primitive transposed $q^n$-point $Q_n^{(q)}$. In the mixed system of [integral interpolation](2026-12-09-integral-interpolation-of-every-mixed-fourier-coefficient-from-the-native-condition-at-one-ordinary-prime.md), form
$$
 \frac{(C_q^{\rm ax})^n}{q^n}\sum_{s\in U_{q^n}}
       R_{p^m q^n}(u,s^5)\,T^*_{b,-k,d}([s]Q_n^{(q)}).             \tag{10}
$$
CRT notation retains the fixed $p$ index. Choose the transposed generators compatibly with the raw additive pairings, including their unit changes from CRT. Galois on the two opposite torsion lines acts by the same respective scalars on the raw indices to the fifth power. Thus (10) belongs to $F_d(E[\bar\pi_p^{\,m}])$, independently of $q,n$. At a marked place above $p$ with $h_p\ge4$, the valuations in (10) are bounded below independently of $q,n$ for fixed $b,d$. They are nonnegative away from the primes dividing fixed denominators of the test and its normalization. In fact the raw terms are all integral by the mixed interpolation. The arguments $[s]Q_n^{(q)}+B$ are nonzero torsion of order prime to $p$, with nonzero reductions. The curve has good reduction. The rational connection coefficients have poles only at the identity and coefficients in a fixed number field independently of $q,n$. The completed torsion $Z$ at a nonzero such point is $p$-integral: take an integer $l\equiv1$ modulo its order with $l,l-1$ both $p$-units. The division identity expresses $(1-l)Z$ as $D\log\psi_l/l$, which is integral since both the point and its $l$-multiple reduce off the identity and $l$ is a unit. Finally $q$ and $C_q^{\rm ax}$ are units at the independently chosen $p$. This argument pays the fixed test normalization at $p$ and does not imply integrality of (9) at its own moving prime.

## Fixed degree of the completed zeta in arbitrarily fine tests

One can keep both $F_d$ and $b$ fixed as the accuracy increases. Take $d\ge3$ and first target the frequency $1$. For each nonzero ideal $\mathfrak u$ prime to $d$, choose a generator $u$. With $\mu_K$ the ideal Möbius function, put
$
 V_X(z)=
   \sum_{\substack{(u,d)=1\\ |u|\le X}}^{\rm ideals}
       \frac{\mu_K((u))}{u^b}\,
                   T_{b,u^{-1}\bmod d,d}([\bar u]z).
                                                                    \tag{11}
$
The residue index in the old projector may be represented by any lift in $\mathcal O$. From the actual Fourier expansion the full coefficient of $V_X$ at $a$ is zero unless $a\equiv1\bmod d$, and otherwise equals
$
                  \frac{c_b}{a^b}\sum_{\substack{\mathfrak u\mid(a)\\
                                                  \mathrm N\mathfrak u\le X^2}}
                                                   \mu_K(\mathfrak u).
$
In particular (11) is independent of the choices of generators. For $0<|a|\le X$ only $a=1$ survives: the full divisor sum vanishes away from units, and for $d\ge3$ the only unit congruent to one is one. The divisor bound and a two-dimensional lattice count bound the complete tail in Fourier $\ell^1$ by $O_{b,d,\varepsilon}(X^{2-b+\varepsilon})$. Thus $V_X(0)\to c_b\ne0$. Normalize by $V_X(0)$ and precompose by $[-\bar k]$ for the test approximating $\bar e_k$. Its error in (9) is now
$
                     O_{b,d,\varepsilon}((1+\log N)^5 X^{2-b+\varepsilon}).
                                                                    \tag{12}
$
The normalized test has its values at torsion in exactly the same coordinate-field sense as (9). In (11) the old normalizing values at zero range over a fixed finite set in $F_d$. A common denominator for the coefficients of (11), including those fixed values, has logarithm $O_{b,d}(X^2\log(2X))$ by multiplying the norms of the ideals to the power $b$. At all complex conjugates the unnormalized value at zero is bounded independently of $X$, since $\sum |u|^{-b}<\infty$. Hence $h(V_X(0))\ll_{b,d}X^2\log(2X)$ as well. For example $b=16$ and $X=(1+\log N)^{2/5}$ give an error tending to zero in (12), with all these logarithmic costs $o(\log N)$. Constants in this choice can depend on fixed $k,d$. The actual degree of every term in its moving completed $Z$ is at most $b-1$ after taking the old projector.

Here are explicit finite-place costs for this version of (9). Fix $k\ne0$, $b,d$ as above and take $p$ outside their fixed bad set. Take $m$ large enough that $|k|X<\sqrt N$, or take $N=p$ with $p$ sufficiently large. At the marked place under $h_p\ge4$, an individual value of $T_{b,u^{-1}\bmod d,d}$ in the sum has valuation $\ge-(b-1)m$. Indeed its input $S=[-\bar u\bar k s]Q_m$ is nonzero, of order dividing $p^m$ on the étale line; it and its translates by the $d$-torsion have nonzero reduction. The rational connection functions in that formula are integral there for fixed $b$ and large $p$. The division identity with $l=1+dp^m$ gives $v_p Z(S)\ge-m$. Addition writes $Z(S+B)=Z(S)+Z(B)$ plus an integral rational slope for $B\ne0$. In the old projected sum the coefficient of $Z(S)^b$ is $\sum_{B\in E[d]}\overline{e_{u^{-1}}(B)}/(b!d^2)=0$. This proves the stated cost. The raw factor on all units is integral, while $(C_p^{\rm ax})^m/N$ has valuation $-4m$. Writing $Y^X_{p,m}$ for (9) with the normalized test (11), we obtain
$
            v_{\mathfrak p}(Y^X_{p,m})
                \ \ge\ -(b+3)m-O_{b,d}(X^2\log(2X)/\log p).          \tag{13}
$
This is a lower bound on the valuation; cancellation could improve it. The field containing $V_X(0)$ has fixed degree, which is essential in paying its inverse by the height estimate.

At the opposite place the valuation bound is stronger and is independent of the marked vanishing hypothesis:
$
      v_{\bar{\mathfrak p}}(Y^X_{p,m})
                  \ \ge\ -1-O_{b,d}(X^2\log(2X)/\log p).             \tag{14}
$
First $(C_p^{\rm ax})^m R_m(s^5)$ is integral by the native opposite-place bound for $m\ge2$. At fixed $b$ the value of $T_{b,a,d}$ at a point of the connected $p$-power line is integral for all large $p$. For the nonzero old translates use the ordinary sigma germ in the fixed differential and the rational connection formula as above. At the unshifted origin use the coefficient in the second variable of the ordinary theta quotient. In more detail let $t$ be an integral formal parameter, $\Sigma(t)$ the ordinary sigma with $\Sigma(t)/t$ an integral unit, and $t_w=\exp_{\widehat E}(w)$ the parameter of additive logarithm $w$. Then
$
              \frac{\Sigma(t+_{\widehat E}t_w)}
                   {\Sigma(t)\Sigma(t_w)}
$
has coefficients up to order $w^{b-1}$ in $t^{-1}\mathcal O^{\rm nr}[[t]]$ for $p>b+2$. Indeed the fixed-order changes of parameter there use only the first $b+2$ coefficients in characteristic zero, with factorials prime to large $p$. The pole in $t$ has coefficient independent of $w$, by setting $t=0$ in the numerator before division by $\Sigma(t)$. Thus for $b\ge2$ the indicated coefficient is integral in the entire formal disc. Its values at formal torsion agree with $F_b^c$ by the ordinary translated comparison for $Z$ and the rational connection coefficients. This also gives its value by continuation at the identity. All old places in these fixed data have been excluded. Consequently all terms of the unnormalized (11) are integral after the displayed common denominator is cleared.

For the average over $s$, pass to the completed maximal unramified base at $\bar{\mathfrak p}$. The ordinary connected formal group identifies there with the multiplicative group. The primitive connected $p^m$-torsion field is totally ramified of degree $e=\varphi(p^m)$, and inertia acts on the summands in (9) by the same index $s$ in both slots. The sum over units is the full trace, also when a summand has smaller orbit. The cyclotomic different exponent is $me-p^{m-1}$, so the trace of the integer ring is contained in $p^{m-1}$ of the unramified base. This follows equivalently by duality with the inverse different and the integrality of the normalized valuation on the base. After division by $p^m$ only the one unit of valuation in (14) is lost. Clearing the test coefficients and normalization in the fixed field gives the displayed general estimate. In particular when $m=1$, $p\to\infty$ and $X=(1+\log p)^{2/5}$, these arithmetic denominators are eventually prime to $p$, since their norms are $\exp(o(\log p))$.

The normalized fixed-field tests therefore approximate (1) at the stated accuracy, with explicit separate costs at its two places. The independently marked integrality of (10) can be used with them as well, after paying the fixed list of denominators appearing in each finite (11). Equations (2) and (9) concern the unmodified arithmetic array. Equations (7) and (8) give the exact coefficients for the stated regularization. A common limit of the raw arrays at all CM primes, or a comparison forcing finiteness of the usual primary group for infinitely many study primes, has not been deduced.
