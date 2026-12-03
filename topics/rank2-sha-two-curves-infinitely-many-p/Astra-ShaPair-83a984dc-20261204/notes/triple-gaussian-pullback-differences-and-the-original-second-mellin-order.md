# Actual Gaussian isogeny differences and a second-order obstruction for the two original rows

Write \(E=E_1\), \(K=\mathbf Q(i)\), \(\mathcal O=\mathbf Z[i]\), and identify its complex torus with \(\mathbf C/\mathcal O\) using the marked Gaussian basis. Let \(R_d\) and \(f_d=d\log R_d/\omega\) be the original marked rational function and logarithmic derivative in [the integral Robert formula, divisor (4)](../../Astra-2Sha-a091f83b-20261203/results/R28-original-integral-robert-system-and-quadratic-anticyclotomic-moment.md). Here \(d=137,219\). The two statements below distinguish universal tests using simple poles from a special feature of these two actual functions.

## A fixed function with simple poles and identically vanishing low auxiliary moments

Put \(A=[5]^*\), where the operator on functions sends \(g(P)\) to \(g([5]P)\). The fixed rational function
\[
 \widetilde R_d(P)=\prod_{j=0}^3R_d([5]^jP)^{\binom3j(-5)^{3-j}}
\]
has logarithmic derivative \(\widetilde f_d=125(A-1)^3 f_d\), since the differential contributes \(5^j\) to the \(j\)-th factor. It is even, vanishes at the origin and has the same tame quadratic Galois sign as \(f_d\). It has a genuine simple pole: take an inverse image by \([125]\) of a marked old pole, with exact Gaussian denominator \(125\mathfrak f_d\), where \(\mathfrak f_d=d\overline{(1+i)^3}\). The point exists by the Chinese remainder theorem. The three earlier pullbacks have no pole there. Rotation through \(i\) carries its 125-multiple to the \(i\)-rotate of the old pole, whose dyadic tag is not \(\pm1\); this rotate is regular at all four levels. There are only finitely many bad reduction primes for the labeled divisor, residues and 5. At all others the displayed reduced pole has order one. In particular \(\widetilde f_d\) is not \(g^p-g\) over the algebraic function field: every pole of such a nonzero difference has order divisible by \(p\).

At any Gaussian auxiliary \(\lambda\nmid5\mathfrak f_d\), a \(\lambda\)-division generator \(S\) satisfies \(f_d([5]S)=\sigma_5 f_d(S)\) in the full primary multiplier field over the tame field, with \(\sigma_5\) the multiplier 5. After Hall trace the same identity holds with its image in \(P=C_p\). The full vector of translated Hall evaluations therefore changes by the group-ring factor \(125(\sigma_5-1)^3\) (or its inverse-generator version in the dual coordinate convention). It has its first three Hasse coefficients zero modulo \(p\), including orders one and two, for **every** permitted auxiliary. The identical verification applies on any composite auxiliary group and every cyclic quotient. The fixed complex simple-pole argument of the [Hall theorem](large-factor-hall-traces-share-a-primitive-residual-place.md) applies to these two modified rows as well: the new marked conductor is fixed, the indicated pole and its negative have equal function values at opposite nearby points, their \(i\)-rotates are regular, and \(C\) is enlarged to clear the fixed denominator and all bad primes. The bound for every other grid point only uses the finite fixed pole set, with common denominator \(125\mathfrak f_d\). Thus these modified rows also have actual nonzero Hall values at a common residual prime for infinitely many study primes. The auxiliary norm distribution of their evaluations is obtained by applying the same fixed commuting operator to that of the originals. Consequently testing arbitrary closed points for an Artin–Schreier equation cannot be substituted for testing the two low moments of the actual Hall circles.

## The original functions cannot themselves be triple horizontal differences

For \(P=z\bmod\mathcal O\) and \(\Re s>3/2\) define
\[
 Z_s(P)=\sum_{w\in z+\mathcal O}'\frac{\overline w}{|w|^{2s}},
 \qquad \mathcal L_s(g)=
 \sum_P\operatorname{res}_P(g\omega)Z_s(P)
\]
for a meromorphic elliptic function \(g\). The prime omits \(w=0\). The kernel is odd. Its continuation is entire in \(s\): insert the Mellin integral of \(\overline w\exp(-\pi t|w|^2)\); at \(t\to0\) Poisson summation gives exponential decay times a fixed inverse power of \(t\), because the Fourier transform of the odd Gaussian weight vanishes at frequency zero. At \(t\to\infty\) the sum decays exponentially, including when the coset contains zero. Multiplication by \(\pi^s/\Gamma(s)\) is entire.

For every \(a\in\mathcal O\setminus0\) the union of all lattices representing \([a]^{-1}P\) is \(a^{-1}(z+\mathcal O)\). Thus
\[
 \sum_{[a]Q=P}Z_s(Q)=\frac{N(a)^s}{\bar a}Z_s(P),
 \qquad
 \mathcal L_s([a]^*g)=N(a)^{s-1}\mathcal L_s(g).
\]
For the second identity the residue of \(([a]^*g)\omega\) at \(Q\) is \(a^{-1}\operatorname{res}_P(g\omega)\). These equalities continue to every \(s\). Hence a finite sum of terms
\(\prod_{j=1}^3([a_j]^*-1)g\), with arbitrary meromorphic \(g\) and nonzero Gaussian \(a_j\), always has a zero of order at least three for \(\mathcal L_s\) at \(s=1\).

Let \(F_0=d\overline{(1+i)^3}\) as a specified Gaussian number and \(T=1/F_0\bmod\mathcal O\) in the marked uniformization. By (4) the residues of \(f_d\omega=d\log R_d\) are given by \(2\sum_g\chi_d(Ng)([gT]-[-gT])\), with \(g\) running over the \((\mathcal O/d)^\times\) classes and with full dyadic tag \(1\bmod\overline{(1+i)^3}\). Oddness doubles this to \(4\sum_g\chi_d(Ng)Z_s(gT)\). Expanding the lattices gives exactly once each Gaussian primary generator \(\alpha\) prime to \(2d\). Since \(\chi_d(N\alpha)\bar\alpha\) is the conjugate Hecke character \(\bar\psi_d((\alpha))\), this proves
\[
  \mathcal L_s(f_d)=4\,\frac{N(F_0)^s}{\overline{F_0}}\,
                           L_K(\overline{\psi_d},s).
\]
Complex conjugation on ideals permutes this Dirichlet series into that of \(\psi_d\), which is \(L(E_d/\mathbf Q,s)\). The integral check below gives its exact order two at the center for each label. Thus the original marked \(f_d\) is not any finite sum of triple Gaussian pullback differences. Its second Mellin derivative is \(4N(F_0)L''(E_d,1)/\overline{F_0}\ne0\).

There is as yet no implication from low Hasse moments zero for infinitely many varying residual primes (or for every auxiliary above each such prime) to a characteristic-zero expression as a finite sum of three pullback differences. Such an implication would require an arithmetic separation theorem for the original finite Hall evaluations.

## Integral verification of the analytic orders

The congruent-number newform \(E_1\) has conductor 32. The twists use the odd fundamental characters \(137,-219\), so \(N=32d^2\). The untwisted sign is \(+1\) and \(\chi(-32)=1\) in both cases (\(\chi_{-219}(-1)=\chi_{-219}(2)=-1\)). Thus the completed function has even functional equation. Since the given rational rank is two, the analytic rank-zero theorem for modular elliptic curves gives \(L(E_d,1)=0\). The following finite inequalities prove the upper bound two independently of a database rank.

With \(c=2\pi/\sqrt N=\pi/(2\sqrt2 d)\) and \(\Lambda(s)=c^{-s}\Gamma(s)L(E_d,s)\), splitting the newform Mellin integral at the Fricke fixed point gives
\[
 \Lambda''(1)=2\sum_{n\ge1}a_n\int_1^\infty e^{-cnt}(\log t)^2\,dt.
\]
We have \(1.110/d<c<1.111/d\) and \(c>1/200\). For odd \(n\) prime to \(d\), the Gaussian theta coefficients are
\[
 a_n=(n/d)\sum_{\substack{a^2+b^2=n\\a\ {\rm odd},\ b\ {\rm even}\\a+b\equiv1\bmod4}}a .
\]
For even or noncoprime \(n\) the coefficient is zero. The formula gives \(|a_n|\le \tau(n)\sqrt n\le 2n\). The prime-to-conductor Hecke expansion and the vanishing bad Euler factors give the same identity at every index, including prime powers.

The [integer calculation](../scripts/certify-original-second-mellin-derivatives.js) truncates to \(n\le6000\), splitting \(1\le t\le (101/100)^{837}\) into 837 intervals with endpoints \(t_j=(101/100)^j\). A factor \(2(\log(101/100))^2\) is common; the lower logarithmic weight is \(j^2\) for a positive term and the upper weight is \((j+1)^2\) for a negative one. For \(x=ct\) it bounds \(e^{-x}\) between \((1-x/4096)^{4096}\) and \((1+x/4096)^{-4096}\), valid here since \(0\le x<4096\). Each bound is computed by 12 outward-rounded squarings and applied to the full positive and negative coefficient polynomials by outward-rounded Horner evaluation. Endpoint widths are \(t_j/100\). All scaled bounds are integers with common denominator \(10^{12}\). Since the lower signed total is positive, it is finally multiplied by the lower bound \(2(99/10000)^2\) for the common factor. Integer output (floors) is \(4519,5876\) respectively; the lower endpoint for \(t_{837}\) exceeds 4139.

For the coefficient tail \(n>6000\) extend the integral down to 1 and use \((\log t)^2\le t^2\) and \(\int_1^\infty t^2e^{-cnt}dt \le 2e^{-cn}/(cn)\) when \(cn>30\). Its absolute contribution is bounded by \(8c^{-1}e^{-6001c}/(1-e^{-c})<1\), using \(c>1/200\). For the \(t\)-tail beyond \(t_{837}>4096\), sum \(4n e^{-cnt}\) over all \(n\); its sum is at most \(8e^{-t/200}\) there. The resulting integral \(8\int_{4096}^\infty t^2e^{-t/200}dt<100\). These two tails leave strictly positive lower bounds \(4400\) and \(5700\). Therefore \(\Lambda''(1)>0\) for both curves, proving their asserted exact analytic orders.