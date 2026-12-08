# The two separately divisible primitive trilinear periods in each physical second digit

Use \(K=\mathbf Q(\sqrt{-3})\), \(p\) large inert, \(e=p+1\), \(1\le t\le p-3\), \(r=p-1-t\), \(n=te\), \(h=t+2\) and \(w=h(p-1)+2\). The [interval of primitive Petersson periods](2026-12-08-an-interval-of-primitive-cm-petersson-periods-with-one-physical-second-digit.md) uses \(\Psi_t=\theta(\varphi_{75}^{n+1})\), the normalized newform of weight \(n+2\), and the physical first digit \(\Lambda_p=-12e\delta\tau_p M_{ij,p}\) of each mixed row. Write
\[
      [F]_t=\frac{\langle F,\Psi_t\rangle}{\langle\Psi_t,\Psi_t\rangle}.
\]
All levels needed here are fixed and supported on \(2,3,5\), and may be enlarged at those primes. The Petersson ratio is independent of an enlargement of the common level. We combine the weight interval with [the single old frequency](2026-12-08-each-individual-old-frequency-and-one-primitive-theta-product-give-the-full-signed-series.md); the argument below needs its finite class-space projector, and an exact finite-depth comparison. We give the latter explicitly. In particular the result retains the physical place at the study prime.

## Statement for a single original basis element

For a surviving old character pair on a pair of gcd strata, use any array \(J(x,y)=A_h h_{\rm old}(x,y)\) from equations (1)–(3) of the single-frequency note. More generally use one of its primitive-dilation arrays from (6), including its selected scalar in \(J\). For such a \(J\), let
\[
 c(J)=\frac{\int_D J(z)\overline{W(z)}\,dz}{\int_D|W(z)|^2\,dz}
\]
where \(D\) is the old-unit reduced-norm locus. It is a fixed nonzero algebraic number for \(A_h h_{\rm old}\), and at least one primitive-dilation pair for that stratum has \(c(J)\ne0\). We fix a pair with this property when using the primitive version. Thus \(c(J)\) is a unit at every sufficiently large physical prime. The original old table is \(W=-f^B_{75}(\bar z)\) on \(D\) and zero outside. All external algebraic coefficients are retained in the indicated complex embedding and then in the chosen \(p\)-adic embedding. 

For \(G=x^n,\bar x^n,y^n,\bar y^n\) write \(T_G(J)=\sum J(x,y)G(x,y)q^{Nx+Ny}\). In contrast with the complete \(W\), \(J\) need not be invariant under right multiplication by \(j\). The four individual \([T_G(J)]_t\) are integral algebraic numbers at the physical prime and satisfy
\[
                     [T_G(J)]_t\equiv0\bmod p.                       \tag{1}
\]
In the first row \((225,25)\), \(G=x^n,\bar y^n\) give zero exactly, and in the second row \((-1800,-200)\), \(G=\bar x^n,y^n\) give zero exactly. These are the four frequencywise low factors in the CM projection note. The two remaining second digits have the precise aggregate
\[
 \begin{array}{ll}
 \displaystyle c(J)\Lambda_p=
       {t+1\over 2t}
       \frac{[T_{y^n}(J)]_t+[T_{\bar x^n}(J)]_t}{p}\pmod p
                       &(225,25),\\[6pt]
 \displaystyle c(J)\Lambda_p=
       -{t+1\over 2t}
       \frac{[T_{x^n}(J)]_t+[T_{\bar y^n}(J)]_t}{p}\pmod p
                       &(-1800,-200).
 \end{array}                                                        \tag{2}
\]
For a primitive-dilation array each summand on the right is one genuine trilinear period divided by the primitive target norm, with the actual source theta functions at their two specified dilations. In the stratum version keep the full two Euler polynomials as in that note. We do not assert equalities between the two terms of either line of (2). For example the two gcd strata exchanged by \(j\) need not coincide. Equation (1) gives separately defined second digits, so (2) does not divide a cancellation of potentially nonintegral terms.

## The fixed projector acts on the finite spheres

First enforce the old unit-norm restriction by using \(J_D=\mathbf1_DJ\). In harmonic theta series this is the output depletion \({\rm dep}_M=\prod_{\ell\mid M}(1-V_\ell U_\ell)\) on indices divisible by the old primes. It can later be removed inside \([\,]_t\). Indeed \(\Psi_t\) is new of primitive conductor \(N_0\) containing each of \(2,3,5\), with all these local Euler factors one. On a fixed higher level, the Petersson inner product of \(\Psi_t\) with \(V_\ell F\) vanishes for any lower-level cusp form \(F\) when the higher level is chosen to contain the indicated degeneracies and \(F\) is defined at a level divisible by \(N_0\). Decompose \(F\) by its good Hecke system. Every other primitive system is orthogonal. For the \(\Psi_t\) oldspace the assertion is exactly the vanishing of \(\langle V_{\ell d}\Psi_t,\Psi_t\rangle\) by the oldform trace formula used in the interval note. This also applies after prior \(U_\ell,V_\ell\) operations, upon taking a common level. Therefore
\[
                   [T_G(J_D)]_t=[T_G(J)]_t .                        \tag{3}
\]
The same conclusion applies if a possible Eisenstein summand occurs before a dilation, by unfolding against the cusp form. In the actual single-frequency products the two source unaries are cuspidal.

Let \(u_J\) be the definite class function obtained from \(-J_D(z)\), in the variable \(g=\bar z_{\rm old}\), by averaging over the global projective order units. On the finite good-spherical class space the single-frequency theorem gives \(P_{75}u_J=c(J) f^B_{75}\), with a fixed rational polynomial in good Hecke operators. Increase the finite exceptional set to omit its denominators and the fixed primes used by that polynomial. On the output mod \(p\) use the same polynomial for weight \(2\) Hecke operators. On any characteristic-zero weight \(w\) lift apply the same polynomial to \(T_{\ell,w}\), reducing to the weight-two coefficient formula since \(w\equiv2\bmod p-1\). The complete forms have trivial combined tame diamond; for the chosen stratum or the individual primitive products the product of central characters is also trivial by \(\chi\chi'=\Lambda\) anticyclotomic and trivial on rational ideles. The harmonic powers \(n=te\) are multiples of 6 and the determinant normalization on principal rational scalars does not change this nebentype.

To justify the fixed projector at finite depth take any \(q^{p^{2+a}m_0}\)-coefficient with \((p,m_0)=1\), and an angular weight \(\kappa(v)\) which is either 1 or the original \(k_1\) at its distance-two ancestor \(v\). Only generators primitive at \(p\) are used. These two weights are invariant under all twelve order units: \(zj\) replaces \(y/x\) by \(-1/\overline{y/x}\), which agrees with \(y/x\) modulo \(p^2\) at norm \(-1\bmod p^2\). Scalar sixth roots of unity leave the slope unchanged. Consequently the sums of \(J_D(z)\kappa(v)\) in this coefficient equal the sums for its averaged class function. With the same global sign as for \(W\), they are twelve times the full away-from-\(p\) operator \(T_{m_0}\) applied to \(u_J\), summed at the distance-\((2+a)\) vertices above their indicated ancestors. All integral right ideals occur at the other primes. Their multiplicativity and chain relation \(T_\ell T_{m_0}=T_{\ell m_0}+\ell T_{m_0/\ell}\) show that the good polynomial on these coefficient sums applies exactly \(P_{75}\) to \(u_J\), also when a prime repeats in \(m_0\). At norms divisible by an old prime the coefficient remains zero. This is the finite-level version, with both indicated weights, of the ancestor intertwining. It does not require \(u_J\) itself to satisfy the \(T_p=0\) recurrence.

Thus the projected \(k_1\)-weighted sum is \(c(J)\) times the original one at every coefficient. The projected sum with \(\kappa=1\) is **zero**, including the further \(p\)-divisible output indices. To check the bottom value, the complete torus integral of the chosen full-character old vector with its inverse right character equals its value at the base vertex: \(h_K=1\), every finite class has old unit representatives after rational scaling, the spherical vectors away from the old primes are unit-invariant, and the infinity representation is trivial. With the matching torus character its integrand is constant on those representatives. That toric period is zero since one of its actual two CM central factors is the rank-two curve's vanishing central value. This also follows from the zero bottom mass in the projective mixed table. Hence \(f^B_{75}(v_0)=0\). The sum over each sphere about \(v_0\) is a polynomial in \(T_p\) applied to \(f^B_{75}\) at \(v_0\), by the regular tree recurrence. It vanishes at every distance since \(T_p f^B_{75}=0\) and the base value vanishes. Applying \(T_{m_0}\) multiplies by the original weight-two eigenvalue and preserves the zero. This proves the assertion for the constant weight.

## Four individual first digits and their divided combination

Use the bracket kernels \(K_+(a,b),K_-(a,b)\) in the interval note for \(a=Nx,\ b=Ny\). First use one **undivided** harmonic, for example
\[
                       S^x=\sum J_D(x,y)K_+(a,b)x^n q^{a+b}.
\]
The other three choices use the appropriate bracket and the indicated conjugation on the monomial only. At indices divisible by \(p\) all are coefficientwise divisible by \(p\): each kernel term of \((a+b)\)-degree \(<r\) already has a \(p\)-factor and the last has \((a+b)^r\). Thus \(H^x=T_{p,w}S^x/p\) is integral. At \(p^2\mid a+b\) the only contribution modulo \(p\) to \(U H^x\) comes from \(j=0\). For primitive generators
\[
       a^r x^n\equiv a^{p-1}=1\bmod p,\qquad
       a^r y^n\equiv(-1)^t\bmod p .
\]
The same holds for the conjugates; nonprimitive generators contribute zero. The constants \((-1)^r C_0/p\) in front are units. Hence the output polynomial \(P_{75}\) kills all four \(U H\) modulo \(p\), by the **constant** sphere calculation. At the input, \(S^x\equiv(-1)^t\vartheta^r T_{x^n}(J_D)\bmod p\), and analogously with unit \(+1\) for \(K_-\) and unchanged unit for conjugation.

Apply the integral high Hecke projector \(P_t\) to these inputs as in the interval note, with operator conversion \(T_{\ell,n+2}\leftrightarrow \ell^tT_{\ell,w}\). The already inserted good polynomial \(P_{75}\) corresponds at the high input to replacing each \(T_{\ell,w}\) by \(\ell^{-t}T_{\ell,n+2}\); its value on the \(\Psi_t\)-space is one modulo \(p\) because \(a_\ell(\Psi_t)\equiv\ell^t a_\ell(E_{75})\). All good operations commute with each other and with the divided \(p\)-trace. The high projection is integral, every mod \(p\) input-lift ambiguity contributes only a simple-pole differential of zero Cartier trace, and the benchmark scalar on \(\mathcal A^h V_d f_0\) is \((h-1)r_d\). Here \(r_1=1,\ r_d=0\) for \(d>1\), and \(h-1=t+1\) is a unit. Thus the zero output gives \([T_G(J_D)]_t=0\bmod p\) for each of the four individual harmonics. Together with (3) this proves (1).

Next put \(\ell_t(z)=(z^n-\bar z^n)/p\), integral at the inert prime. Define the genuine characteristic-zero integral bracket sum
\[
  S_{1,t}(J)=\frac12\sum J_D(x,y)
        \big(K_+(a,b)\ell_t(x)-(-1)^t K_-(a,b)\ell_t(y)\big)q^{a+b}.
\]
This definition works directly without any right-unit invariance of \(J_D\). It is the same old finite sum of brackets of the integral divided unary differences. The output norm mask by itself is a fixed finite congruence function and is included before forming the brackets. The Tate reduction of \(2S_{1,t}(J)\) is
\[
 (-1)^{t+1}\vartheta^r
   \left(\frac{T_{y^n}(J_D)-T_{\bar y^n}(J_D)-T_{x^n}(J_D)+T_{\bar x^n}(J_D)}{p}\right).
\]
All \(p\)-multiple coefficients are divisible by \(p\) because \(r>0\). In \(U T_{p,w}S_{1,t}(J)/p\bmod p\) at each primitive generator with \(p^2\mid a+b\), the leading kernel is the original one:
\[
  {a^r\over2}\big(\ell_t(x)-(-1)^t\ell_t(y)\big)
                                \equiv -te\delta\tau_p k_1\bmod p .
\]
Indeed the \(x^n-(-1)^ty^n\) part after dividing by \(p\) gives the displayed negative value, and its conjugate gives the opposite value since \(\bar\delta=-\delta\), while \(a^r x^n,a^r\bar x^n\) both reduce to 1. The linear and higher powers of \(a+b\) vanish after the prescribed division, including at nonprimitive generators. The ancestor calculation with \(\kappa=k_1\) therefore gives the whole projected output \((-1)^{t+1}t c(J)\Lambda_p f_0\). Applying the same high projector and benchmark, and removing (3), gives the divided sum
\[
 c(J)\Lambda_p={t+1\over2t}\,
 \frac{[T_{y^n}(J)]_t-[T_{\bar y^n}(J)]_t-
                 [T_{x^n}(J)]_t+[T_{\bar x^n}(J)]_t}{p}\pmod p .
\]
The exact characteristic-zero low-factor vanishing for this one Fourier pair removes the two indicated slots, also after either old Euler deletions or primitive dilations. Equation (2) follows.

If the prime-to-\(p\) primitive-dilation pair is selected with \(c(J)\ne0\) as above, its two surviving periods involve one pair of fixed finite characters and one pair of fixed degeneracies for every study prime and every \(t\) in the interval. Their primitive theta harmonic factors include the scalar powers of the true old dilation generators, e.g. \(a^{te}\) or \(\bar a^{te}\) when \(x=au\); omitting them would alter the second digit. With these constants the Old Fourier factor multiplying \(J\) is exactly the one in the integral defining \(c(J)\). Even if each remaining central product is nonzero as a complex number, the sum of the two specified second digits still has to be controlled at infinitely many physical primes.
