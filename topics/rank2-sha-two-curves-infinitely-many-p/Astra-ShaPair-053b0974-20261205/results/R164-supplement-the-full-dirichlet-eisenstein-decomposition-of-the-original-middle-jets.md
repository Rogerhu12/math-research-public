# R164 supplement — The full Dirichlet Eisenstein decomposition of the two original middle-jet forms

Session: Astra-ShaPair-053b0974-20261205. Registered inputs: [R164](R164-the-two-original-middle-coefficients-at-one-cm-theta-point.md), [R43 signed original squares](R43-the-two-fixed-jacobi-sources-as-signed-integral-squares.md), [R136 old Legendre projection](R136-supplement-the-original-trace-on-fixed-old-legendre-orbits.md), [R139 original 219 section](R139-the-original-219-section-on-the-two-old-isogeny-orbits.md), and [R134 ternary factor](R134-the-original-219-by-3-table-as-a-signed-jacobi-correlation.md). The theorem below is an exact decomposition of those original sources. Nonvanishing of their required CM values for infinitely many study primes is still open.

Let \(D=137\cdot219\), \(d=137,219\), \(\ell=137,73\) respectively, \(h=d/\ell\), and \(e_{137}=1,e_{219}=-1\). Use the actual marked R43 sections \(J_d(z,w)=e_dP_d(z)P_d(w)\) and the algebraic coefficients \(b_d(k)\) in the Fourier calculation of R164. Put \(M=D/d\), \(q=e^{2\pi i\tau}\), \(\sigma(v)=\sum_{u\mid v}\chi_{-4}(u)\) for \(v>0\). The form in R164 is \(T_d(\tau)=T_d^\circ(4\tau)\) with
\[
 T_d^\circ(\tau)=\sum_{r,s\in\mathbf Z} b_d(2r,2s)q^{M(r^2+s^2)}.
\]
In particular this equality retains R164's original coefficients, CM evaluation, differential and period. One may equivalently use \(\tau=i/(4D)\) for \(T_d^\circ\), replacing \(16D\) by \(4D\) in the algebraic jet formula and using the quotient differential there.

Take \(i_\ell^2=-1\bmod\ell\), \(c=(2i_\ell h)^{-1}\bmod\ell\), \(\chi=(\,\cdot\,|\ell)\), \(\mathbf e_\ell(u)=e^{2\pi i u/\ell}\), and
\[
 F(t)=\frac1{\ell-1}\sum_{y\bmod\ell}\chi(y^2-1/4)\mathbf e_\ell(ty),\qquad
 C_\vartheta=\frac1{\ell-1}\sum_{t\ne0}F(ct)\overline{\vartheta(t)} .
\]
The function \(F\) is even, so both choices of \(i_\ell\) give the same constants. Denote \(V_a f(\tau)=f(a\tau)\). Let \(E_\vartheta\) be the weight-one Eisenstein series of the two primitive characters \((\vartheta,\chi_{-4}\vartheta)\), with coefficients \(\vartheta(n)\sigma(n)\) for \(n\ge1\), where \(\vartheta\ne1\) is an even character of prime conductor \(\ell\). Let \(E_1\) have coefficients \(\sigma(n)\), with both factors primitive of conductors 1 and 4. These choices fix the constant terms by modularity. Write
\[
 P_{2,137}(X)=1-2X+2X^2,\quad P_{2,219}(X)=-1+2X^2,\qquad
 P_{3,137}(X)=1,\quad P_{3,219}(X)=(-1+3X^2)/2 ,
\]
\[
 L_\ell(X)=\frac{\ell+1-4\ell X+\ell(\ell+1)X^2}{(\ell-1)^2}.
\]
Then the exact modular-form identity is
\[
\frac{T_d^\circ}{4b_d(0)}
=V_M\left(
P_{2,d}(V_2)P_{3,d}(V_3)L_\ell(V_\ell)E_1+
\sum_{\substack{\vartheta\bmod\ell\\\vartheta(-1)=1,\ \vartheta\ne1}}
 C_\vartheta
 P_{2,d}(\vartheta(2)V_2)P_{3,d}(\vartheta(3)V_3)E_\vartheta\right).
\tag{1}
\]
Every displayed \(C_\vartheta\) is nonzero. The sign and absolute scale in (1) are those of R164. An explicit finite algebraic value for \(b_d(0)\) is its R164 formula
\[
 \sum_y\frac{\xi_{d,y}}{4|\det B_y|\sqrt{\det(1-iS_y)}}
  \sum_{n\bmod 2B_y\mathbf Z^2}\exp(-\pi i n^\mathsf T S_y n).
\tag{2}
\]
The square-root continuation and the complete \(y\) sum are as there. Its equality with a nonzero signed norm follows below.

## The Fourier coefficient with the original characteristic

Write \(w=x+iy\) in real period units. On this torus R43 gives exactly \(e_d e^{-\pi d|w|^2}|P_d(\Omega w)|^2\). This expression has period 1 in \(x,y\), since the line bundle's standard metric cancels its multipliers. Thus R164's odd frequencies vanish. Its mean is \(b_d(0)/\theta_0^2\), nonzero with sign \(e_d\), because \(P_d^{(4)}(0)=e_d b_d^{\rm R43}\ne0\).

For 137 put \(\alpha=\beta=0\), and for 219 put \(\alpha=\beta=1/2\). The exact multipliers are the \(U^d\) multiplier times \(e^{2\pi i(\alpha a+\beta b)}\) at \(a+ib\). This follows from the R43 rational expressions \(P_{137}=U^{137}A_{137}\), \(P_{219}=U^{219}tA_{219}\), where the extra sign of \(t\) is \((-1)^{a+b}\), as in R139. Fourier expansion along the real period and the imaginary translation equation give
\[
 e^{-\pi d w^2/2}P_d(\Omega w)=
 \sum_{j\in\mathbf Z}v(j\bmod d)e^{2\pi i\beta j}
 e^{-\pi(j+d\alpha)^2/d}e^{2\pi i(j+d\alpha)w}.
\]
Here \(j+d\alpha\in\mathbf Z+\alpha\). Translation by \(i\) gives the quasi-periodic coefficient ratio \(e^{2\pi i\beta}\) under \(j\mapsto j+d\), exactly canceled by the displayed phase since \(d\) is odd.

In the squared norm the \(r\)-th \(x\)-coefficient pairs \(j,j-r\). Completing the square leaves
\(\exp(-\pi r^2/(2d))\exp(-2\pi d(y+(j+d\alpha-r/2)/d)^2)\). Integrating against \(e^{-2\pi i s y}\) along the unit period and summing \(j\bmod d\) therefore gives the exact ratio
\[
 \frac{b_d(2r,2s)}{b_d(0)}
  =(-1)^{rs+2\beta r+2\alpha s}
  \frac{\sum_{j\bmod d}v(j)\overline{v(j-r)}
       \mathbf e_d\big(s(j-2^{-1}r)\big)}
       {\sum_{j\bmod d}|v(j)|^2}.
\tag{3}
\]
The inverse of 2 on the right is taken modulo \(d\); the sign \((-1)^{rs}\) converts the real half into this inverse. The denominator in (3) is nonzero. In particular
\(b_d(0)=\theta_0^2 e_d(2d)^{-1/2}\sum_j|v(j)|^2\), consistent with (2).

For clarity, in the model \(W(a,b)v(j)=\mathbf e_d(b(j-2^{-1}a))v(j-a)\), the ratio in (3) is the conjugate of the normalized expectation of \(W(r,-s)\). The section translation with physical real/imaginary numerator \((x',y')\) acts by shift \(y'\) and modulation \(x'\): substitute \(w+(x'+iy')/d\) in the displayed theta series and recenter its summation. The odd-order Weyl normalization has the displayed midpoint phase. These are the intrinsic odd translations of R136/R139: they cover the same points of \(E[d]\), have the same commutator, and are compatible with inversion. The last assertion also follows directly on the coefficient vector, where geometric reflection is scalar times \(j\mapsto-j\) (use \(2d\alpha\in d\mathbf Z\)). Two such choices of Weyl section differ by a character, trivial because its order divides both 2 and \(d\). This comparison is needed when the real/imaginary polarization is changed to the old split polarization.

## Computation in the old packets

The physical vector for (3) is \((x',y')=(-s,r)\). Put \(n=r^2+s^2\). The prefactor in (3) is \(+1\) for \(4\mid n\), \(-1\) for \(n=2\bmod4\), and \(+1,-1\) respectively in the two rows for odd \(n\). In the factor at \(\ell\) the commutator on physical points \((x',y'),(x'',y'')\) has exponent \(h^{-1}(x'y''-x''y')\bmod\ell\), by Chinese remaindering the displayed \(d\)-Weyl operators. Thus split coordinates \(a=x'+i_\ell y'\), \(b=(x'-i_\ell y')/(2i_\ell h)\) yield commutator \(ba'-b'a\) for successive vectors \((a,b),(a',b')\). Their product is \(cn\). Reciprocal rescalings of the two axes leave this product unchanged, and exchanging the axes symplectically changes only its sign.

The original vector at \(\ell\) is \(v_\ell(j)=\chi(j)\) in split position, by R43(3) or the intrinsic old-kernel projections of R136/R139. For \(a\ne0\), substituting \(j=a(y+1/2)\) in its Weyl expectation gives \(F(ab)\). For \(a=0\), \(b\ne0\), the expectation is \(-1/(\ell-1)=F(0)\): it is the nontrivial additive character sum on \(\mathbf F_\ell^\times\). The equality \(F(0)=-1/(\ell-1)\) follows by counting \((x-y)(x+y)=1/4\). At \((a,b)=(0,0)\) the expectation is 1. These values are real. Consequently the \(\ell\)-factor everywhere is
\[
 F(cn)+\frac{\ell}{\ell-1}\mathbf1_{\ell\mid r,\ \ell\mid s}.
\tag{4}
\]
For 219 the ternary factor is the actual odd line \((0,1,-1)\) by R134/R139, including the full four-neighbor sum. At zero its normalized expectation is 1; at all eight nonzero displacements it is \(-1/2\). For a nonzero shift only the two opposite nonzero indices pair, at midpoint zero, with product \(-1\). For a pure nonzero modulation the sum is \(\mathbf e_3(1)+\mathbf e_3(2)=-1\). The zero displacement occurs exactly when \(3\mid n\). The primary decomposition of the Weyl group and the actual tensor product of R43 multiply these factors, with no additional scalar after normalization at the origin.

## Exact Euler factors and character support

The number of integer representations of a positive \(n\) by \(r^2+s^2\) is \(4\sigma(n)\). Expand \(F(cn)\) on \((\mathbf Z/\ell)^\times\) in characters. Its evenness kills odd characters. For a nontrivial even \(\vartheta\) choose \(\eta^2=\vartheta\). Its coefficient, apart from nonzero elementary and Gauss factors, is
\[
 \sum_{y\ne0}\chi(y^2-1/4)\vartheta(y)
 =\vartheta(1/2)\bigl(J(\eta,\chi)+J(\eta\chi,\chi)\bigr).
\]
Here \(\chi(-1)=1\); substitute \(u=4y^2\), counted with multiplicity \(1+\chi(u)\) for \(u\ne0\). Since \(\eta,\eta\chi,\chi\) are nontrivial, the two Jacobi sums multiply to \(G(\chi)^2=\ell\) by their Gauss quotient formulas. If their sum vanished, their common field \(\mathbf Q(\mu_{\ell-1})\) would contain a square root of \(-\ell\), impossible by its unramifiedness at \(\ell\). The trivial coefficient on the open classes is \(C_1=(\ell+1)/(\ell-1)^2\), because the full \(t\)-sum of \((\ell-1)F(t)\) is \(\ell\) and its \(t=0\) term is \(-1\).

At 2 the \(\sigma(2^k)\) are all 1. The signs for \(k=0,1,\ge2\) are respectively \(e_d,-1,+1\); multiplying their generating series by \(1-X\) gives \(P_{2,d}\). At 3 in the 219 row only even valuations \(k=2j\) occur and \(\sigma(3^{2j})=1\). Multiplying \(-1/2+\sum_{j\ge1}X^{2j}\) by \(1-X^2\) gives \(P_{3,219}\). Both computations hold with \(X\) replaced by \(\vartheta(\cdot)X\) on the nontrivial branches.

Finally let \(k=v_\ell(n)\ge1\). Only the trivial character of the unit part occurs. The nonzero-axis and zero-vector terms in (4) contribute respectively \(-(k+1)/(\ell-1)\) and \(\ell\max(k-1,0)/(\ell-1)\) to the local coefficient. The latter follows by writing \((r,s)=\ell(r',s')\). Thus the local coefficient is \(k-(\ell+1)/(\ell-1)\) for \(k\ge1\), and \(C_1\) at zero valuation. Multiplication of its series by the split unramified denominator \((1-X)^2\) gives \(L_\ell(X)\).

This proves every positive-index coefficient in (1). The standard weight-one Eisenstein series with one even and one odd character has divisor-sum coefficients \((\vartheta*(\chi_{-4}\vartheta))(n)=\vartheta(n)\sigma(n)\). The level divides \(4\ell^2\), with character \(\chi_{-4}\vartheta^2\); the trivial primitive pair has level 4 and character \(\chi_{-4}\). All translations \(V_a\) in (1) are at fixed integers. For example all terms and \(T_d^\circ\) have a common congruence subgroup after intersection with R164's theta level; a bound for the right side is \(\Gamma_1(144M\ell^2)\). A constant difference of two holomorphic weight-one modular forms on their common group must vanish, proving (1) also at the constant term. Equivalently one uses \(E_1(0)=1/4\), the nontrivial branches' zero constant term, \(P_{2,d}(1)=P_{3,d}(1)=L_\ell(1)=1\), giving the exact mean. Here \(E_1(0)\) denotes the constant Fourier coefficient. [Miyake, Modular Forms, Chapter 7; weight-one formula in K. Buzzard's notes](https://www.ma.imperial.ac.uk/~buzzard/maths/research/notes/weight_one_eisenstein_series.pdf).

The coefficient field of \(T_d^\circ/b_d(0)\) is exactly \(\mathbf Q(\zeta_\ell)^+\). Inclusion follows from (3)–(4). In the opposite direction choose rational primes \(n\equiv1\bmod12\) in each nonzero residue modulo \(\ell\). Their coefficients give the values \(F(cn)\) multiplied by known nonzero rational factors. The stabilizer of all these values under \(t\mapsto at\) is \(\{\pm1\}\) by the nonzero coefficients of every even character. This gives 68 and 36 even characters in the respective decompositions. The split ordinary finiteness digit in R164 uses the CM value of the sum (1) with its displayed coefficients. Distinct Eisenstein characters at the cusp do not independently impose that many conditions on the two original curves.
