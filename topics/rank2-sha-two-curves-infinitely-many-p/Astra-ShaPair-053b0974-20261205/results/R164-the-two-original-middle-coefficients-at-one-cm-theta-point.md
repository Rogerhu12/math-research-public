# R164 — The two original middle coefficients as Maass derivatives at one CM point

Session: Astra-ShaPair-053b0974-20261205. This proves an exact comparison for the two original sources. The required infinitely-many-study-prime nonvanishing is not yet proved.

Registered inputs: [R40 native source, (J2)](R40-native-quadratic-digit-in-the-ordinary-cm-weight-two-p-lattice.md), [R42 theta section](R42-one-integral-theta-vector-for-both-original-ordinary-periods.md), [R42 all ordinary multiples](R42-supplement-original-digits-on-every-multiple-of-the-ordinary-weight.md), and [R43 signed squares](R43-the-two-fixed-jacobi-sources-as-signed-integral-squares.md).

Let \(K=\mathbf Q(i)\), \(D=137\cdot219\), \(\tau_0=i/(16D)\), \(q_0=\exp(2\pi i\tau_0)\). Use the positive real period \(\Omega\) and the section \(U\) of R42 on \(E_1:y^2=x^3-x\). Let \(\theta_0=\sum_{j\in\mathbf Z}e^{-\pi j^2}\). Take precisely the Gaussian matrices and signed integer weights \(\xi_{d,y}\) in R40 (J2), for \(d=137,219\). Write \(M_y\) for the transpose of the matrix in (J2), so its columns are the coefficient vectors of \(L_y\) and \(M_y^{\rm lin}\) in the native polynomial \(G_{d,m}\). Then \(M_y^*M_y=dI\) and
\[
 \Phi_d(Z)=\sum_y\xi_{d,y}U((M_yZ)_1)U((M_yZ)_2),\qquad
 A_{d,m}=(m!)^2[Z_1^m Z_2^m]\Phi_d .
\]
We use the coefficient formula also to define \(A_{d,0}\).

**Theorem.** There are two explicit fixed holomorphic weight-one binary theta series \(T_d\) with algebraic Fourier coefficients and a common finite congruence level such that for every \(m\ge0\),
\[
 d^{-m}A_{d,m}
  =\theta_0^{-2}\left(-\frac{\pi^2}{4D\Omega^2}\right)^m
     \delta_1^{(m)}T_d(\tau_0).                                      \tag{1}
\]
Here \(\delta_k=\frac1{2\pi i}\partial_\tau-\frac{k}{4\pi\Im\tau}\), and the product of the \(m\) raising operators starts at weight \(1\). The same \(T_d\) gives the original allowed split ordinary digit as a divided theta value at the ordinary CM mark underlying \(\tau_0\).

**The actual two theta series.** Write \(w=x+iy,\ t=(x,y)^\mathsf T\) and
\[
 M_y(w,\bar w)^\mathsf T=A t+iB t .
\]
In this definition the old index \(y\) on \(M_y\) is fixed. The matrices \(A,B\) are integral. They satisfy \(A^\mathsf T A+B^\mathsf T B=2dI\), and \(A^\mathsf T B=B^\mathsf T A\), since the imaginary Hermitian pairing vanishes on \((w,\bar w)\). Multiplying either complex output coordinate by \(i\) preserves \(U\), by the R42 square-lattice Fourier identity. Use these two independent choices to arrange \(\det B\ne0\). To justify the choice, in each output take the pair of real linear forms given by its real and imaginary parts. Neither pair is identically zero, and the union spans the dual of \(\mathbf R^2\) by the norm identity. Thus some row from each pair makes an independent pair. Set
\[
 S=A B^{-1},\qquad H=B^{-1}(I-iS)^{-1}B^{-\mathsf T}.
\]
The matrix \(S\) is symmetric, \(H\in M_2(\mathbf Q(i))\), and \(\Re H=I/(2d)\). With the Gaussian square root defined by continuation from \(I\) to \(I-iS\), put
\[
 b_y(k)=\frac{\exp(-\pi i k^\mathsf T(\Im H) k/4)}
 {4|\det B|\sqrt{\det(I-iS)}}\!
 \sum_{n\in\mathbf Z^2/2B\mathbf Z^2}
    \exp\left(-\pi i n^\mathsf T S n+\pi i k^\mathsf T B^{-1} n\right).
\]
The finite sum is independent of the choice of representatives: the change \(n\mapsto n+2Bl\) changes the first quadratic exponent by an even integer and \(k^\mathsf T B^{-1}n\) by \(2k^\mathsf Tl\). Its values are algebraic. Clearing the rational denominators of \(B^{-1}\) and \(\Im H/4\) and doubling yields a period lattice for \(k\mapsto b_y(k)\). Define
\[
 b_d(k)=\sum_y \xi_{d,y}b_y(k),\qquad
 T_d(\tau)=\sum_{k\in\mathbf Z^2} b_d(k)
    \exp\left(2\pi i\tau\, (D/d)(k_1^2+k_2^2)\right).
\]
These are finite linear combinations of positive even lattice-coset theta series. For example, take a common period \(N\) for both coordinates, take the lattice \(N\mathbf Z^2\) with quadratic form \((D/d)|k|^2\), and sum its cosets \(k+N\mathbf Z^2\). These cosets are in the dual lattice. The theta transformation law on the finite discriminant module gives weight one on a common principal congruence subgroup. This applies also if a linear combination is zero.

**Fourier calculation.** The entire function \(\widetilde\Phi_d(Z)=\exp(-\pi dZ_1Z_2/\Omega^2)\Phi_d(Z)\) restricts at \(Z=(\Omega w,\Omega\bar w)\) to a function of period \(2\mathbf Z^2\). For each old summand R42 gives this restriction as
\[
 \theta_0^{-2}\sum_{n\in\mathbf Z^2}
 e^{-\pi|n+Bt|^2}\,
 e^{2\pi i n^\mathsf T At+\pi i t^\mathsf T A^\mathsf T B t}.
\]
The norm and symmetry identities prove the equality. Its \(k\)th Fourier coefficient is computed against \(e^{-\pi i k^\mathsf Tt}\) over \([0,2]^2\) with normalized area \(1/4\). Split \(n\bmod 2B\mathbf Z^2\) and put \(v=Bt+n\). The translated parallelograms tile \(\mathbf R^2\) and the quadratic phase in \(t,n\) becomes \(\pi i(v^\mathsf T S v-n^\mathsf T S n)\). The absolutely convergent Gaussian integral is
\[
 \det(I-iS)^{-1/2}
 \exp(-\pi k^\mathsf T H k/4).
\]
Thus the coefficient is \(\theta_0^{-2}b_y(k)\exp(-\pi|k|^2/(8d))\). All real derivatives converge absolutely. On this plane \(\partial_{Z_1}\partial_{Z_2}=\Delta_t/(4\Omega^2)\). Writing \(\widetilde A_{d,m}=(m!)^2[Z_1^m Z_2^m]\widetilde\Phi_d\), \(\Theta=q\partial_q\), and \(C=-\pi^2/(4D\Omega^2)\), we obtain
\[
 d^{-m}\widetilde A_{d,m}=\theta_0^{-2}C^m(\Theta^mT_d)(\tau_0).
\]
Undoing the exponential multiplies the middle jet by the triangular sum with coefficients \((m!)^2(\pi/\Omega^2)^r/(r!(m-r)!^2)\) after division by \(d^m\). The identity \((\pi/\Omega^2)/C=-1/(4\pi\Im\tau_0)\) converts it into the weight-one expansion of \(\delta_1^{(m)}\). This proves (1).

**Algebraic and ordinary evaluations.** Put \(E_0=\mathbf C/\Omega(\mathbf Z+\tau_0\mathbf Z)\). This is the quotient of \(E_1\) by the fixed cyclic subgroup generated by \(i\Omega/(16D)\); take the differential \(\omega_0\) whose pullback is \(dz\), together with the level structure defining the chosen Fourier expansion. All of these data are defined over a fixed finite extension. A weight \(k\) form on this lattice and differential has algebraic normalization \((2\pi i/\Omega)^k\) times its analytic value. For \(\wp_{4,0}\), the difference of the extreme cubic roots gives \(2=(\pi/\Omega)^2\theta_0^4\). Hence, with \(\kappa=1/(2\sqrt2 i)\) and \(\mathcal D\) denoting the algebraic differential operator followed by the CM splitting at the evaluation,
\[
 d^{-m} A_{d,m}
   =\kappa(16D)^{-m}(\mathcal D^m T_d)(E_0,\omega_0,\mathrm{level}). \tag{2}
\]
At an ordinary split prime outside all fixed levels and denominators the CM splitting is both the archimedean Hodge splitting and the \(p\)-adic unit-root splitting. The curve has CM by an order of conductor \(16D\), which is prime to the study prime. Equivalently the two summands can be transported using the displayed prime-to-\(p\) isogeny to the maximal-order curve. The Katz operator on the ordinary Igusa tower has \(q\)-expansion \(q\partial_q\); these comparisons apply to weight one by the Gauss–Manin and Kodaira–Spencer constructions. [Bertolini–Darmon–Prasanna, Duke Math. J. 162 (2013), §§1.2–1.4, equations (1.3.4) and (1.4.1)](https://www.math.mcgill.ca/~darmon/pub/Articles/Research/51.BDP1/duke-publishedversion.pdf).

Fix an Igusa trivialization with canonical differential \(\omega_{\rm can}=\xi\omega_0\), \(\xi\in W(\overline{\mathbf F}_p)^\times\), and call the resulting CM point \(x_0\). For \(G=T_d^{[p]}\), retain only indices prime to \(p\) in its \(q\)-expansion. The operations \(U,V\) give \(G=(1-VU)T_d\) integrally on ordinary Katz forms. Write \(R=\Theta^{p-1}-1\). For \(r\ge1\), \(R^rG/p^r\) is integral on the tower. Its \(q\)-expansion is obtained by multiplying each coefficient of \(G\) at \(n\) by \(((n^{p-1}-1)/p)^r\). This follows from the integral \(q\)-expansion principle on the chosen connected component, or its full-level versions at the component cusps. All fixed cusp widths are prime to \(p\). The complementary part satisfies \(\Theta^m(T_d-G)\in p^m\) for \(m>0\).

For ordinary positive integers \(k\), let \(f(k)=(\Theta^{k(p-1)}G)(x_0)\). Formula (2) identifies this modulo \(p^{k(p-1)}\) with
\[
 \kappa^{-1}\xi^{-1-2k(p-1)}(16D/d)^{k(p-1)} A_{d,k(p-1)}.           \tag{3}
\]
No limit of the frame factor is required. The expansion \(f(k)=\sum_{r\ge0}\binom kr (R^rG)(x_0)\) defines an analytic function on \(\mathbf Z_p\), since \(R^rG\in p^r\) and \(v_p(r!)\le r/(p-1)\). R42's multiple-weight theorem applied at \(k=p^t\), then (3), show \(v_p f(p^t)\ge2+2t\). Thus \(f(0)=f'(0)=0\). Now \(f(0)=G(x_0)\), and
\[
 f'(0)= (RG)(x_0)-\tfrac12(R^2G)(x_0)
 +\sum_{r\ge3}(-1)^{r-1}(R^rG)(x_0)/r .
\]
For \(p\ge5\) the sum is in \(p^3\). Therefore
\[
 p^{-2}f(1)\equiv\tfrac12\big(p^{-2}R^2G\big)(x_0)\pmod p.         \tag{4}
\]
For \(k=1\) the known unit in (3) and the original \(2a_p(E_1)\bar\pi\,s_d\equiv -A_{d,p-1}/p^2\bmod p\) recover the actual quadratic digit. In particular the nonzero reduction of (4) is a sufficient test for finiteness at this original curve and prime. The \(q\)-expansion in (4) involves the squared Fermat quotient of the integer \((D/d)|k|^2\) at each non-depleted frequency, with all of the fixed old coefficients \(b_d(k)\) retained. Evaluation here is at \(x_0\) on the Igusa tower. It does not substitute the complex nome \(q_0\) into a \(p\)-adic \(q\)-expansion. A nonzero coefficient at a cusp alone gives no nonvanishing assertion at that point.
