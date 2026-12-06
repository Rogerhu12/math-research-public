# Six sigma factors and the six exceptional cones of the original central derivative

Date: 2026-12-07 (Asia/Taipei). Research note. On a fixed split ray, the original contribution from all six near-cancellation cones is calculated modulo \(p\), with its entire higher-order correction. The remaining double-unit integral is unknown.

## 1. The original section and its equal-degree factors

Use \(E:y^2=x^3+B\), \(B=17\), \(K=\mathbf Q(\delta)\), \(\delta^2=-3\), and the R295/R297 normalization \(\sigma(z)=z+\cdots,\ x=z^{-2}+\cdots,\ y=-z^{-3}+\cdots\) for \(dz=dx/(2y)\). Put \(X=x^3,\ \lambda=2+\delta\). The original section is
\[
 S=\sigma^{34}x^2(X+B)(X-8B)(X^2-4BX/7+16B^2/7).
\]
R297 computed the actual norm-seven division product and the full torsion zero divisor. R300 §6 already regarded its eight displayed factors as an **additive** convolution. R759 §5 handled the different two-input product \(\sigma\cdot(S/\sigma)\), including its mixed unit test.

In the same frame the division formulas are
\[
 \sigma(\delta z)=\delta x\sigma^3,\qquad
 \sigma(2z)=-2y\sigma^4,\qquad
 \sigma(\lambda z)\sigma(\bar\lambda z)=
 7\sigma^{14}(X^2-4BX/7+16B^2/7).
\]
The first two follow from the nonzero \(\delta\)-kernel \(x=0\), the nonzero two-torsion \(y=0\), and the leading terms. Their ratios are elliptic by the equianharmonic quasi-period relation \(\eta_{a\gamma}=\bar a\eta_\gamma\) and the sigma sign rule. The last is the R297 norm-seven product: \(\lambda\) and its conjugate differ from the two generators there by opposite units and interchange. For a direct divisor check use \(x(2P)=x(X-8B)/(4(X+B))\) and \(x([\delta]P)=-(X+4B)/(3x^2)\). Equality gives \(7X^2-4BX+16B^2=0\) and \(2P=\pm[\delta]P\). The leading term fixes the factor \(7\).

Group the six factors as
\[
\begin{split}
 U(z)&=\sigma(\delta z)\sigma(\lambda z)\sigma(\bar\lambda z)
     =\delta\sigma^{17}x(7X^2-4BX+16B^2),\\
 V(z)&=\sigma(z)\sigma(2z)\sigma(2\delta z)
     =4\delta\sigma^{17}x(X+B)(X-8B),\\
 S(z)&=-U(z)V(z)/84.                                      \tag{1}
\end{split}
\]
Indeed, applying the first division identity to \(2z\) gives the expression for \(V\), and \(4\delta^2=-12\) fixes the constant in (1). The degrees are \(3+7+7=1+4+12=17\). For every \(\zeta\in\mu_6\), \(U(\zeta z)=\zeta^3U(z)\) and \(V(\zeta z)=\zeta^3V(z)\). Both lie in \(\sigma^{17}\langle x,x^4,x^7\rangle\).

## 2. The original test on two additive variables

Use the R295 ordinary Amice convention
\[
 \int(1+Z)^x\,d\nu_F(x)=F(\Omega_p\log(1+Z))
\]
for every factor, with the **same** unit period. The ordinary sigma is integral in the formal parameter. All six CM multipliers preserve the integral formal group, and \(p>7,\ p\equiv1\bmod3\); hence the factors define bounded integral measures. Write \(G=\mathbf Z_p^\times\), \(\gamma=1+p\), \(\ell(w)=\log_p(w)/\log_p\gamma\) for \(w\in G\), with the logarithm zero on the Teichmüller factor. Put \(\mu=\nu_U\otimes\nu_V\). By (1),
\[
 J:=G'_S(0)=-\frac1{84}\int1_G(x+y)\ell(x+y)\,d\mu(x,y),\qquad
 \int_G d\nu_S=0.                                           \tag{2}
\]
The zero mass follows from the original R300 unit Euler formula.

The multiplier \([\zeta]_*\nu_U=\zeta^3\nu_U\) permits replacing the test in (2) by
\[
 K(x,y)=\tfrac16\sum_{\zeta\in\mu_6}\zeta^3
            1_G(y+\zeta x)\ell(y+\zeta x).
\]
Each nonunit summand means zero. Write \(R(t)=(1+t^3)/(1-t^3)\). For \(x,y\) units with \(t=x/y\bmod p\notin\mu_6\), all six sums are units. Products over \(\zeta^3=\pm1\) give \(K=\ell(R(x/y))/6\). The same formula holds on the mixed locus with \(t\) the smaller coordinate divided by the unit coordinate: if \(y\) is smaller, use \(R(1/t)=-R(t)\). This interpretation also covers a coordinate equal to zero. Here \(t\in p\mathbf Z_p\), so \(K\in p^2\mathbf Z_p\). If both coordinates are nonunits the test vanishes.

On the exceptional cone \(x/y\equiv-1\bmod p\), set \(s=-x/y\). Only \(\zeta=1\) is omitted. The positive terms in the signed product give \(1+s+s^2\); the negative terms give \(1+s^3\). Their count differs by minus one. Thus with \(d=x+y,\ e=x-y,\ z=d/e\),
\[
 K=-\tfrac16\{\ell(y)+\ell((1+s^3)/(1+s+s^2))\}
   =-\tfrac16\{\ell(e)-\ell(3)+\ell((1+3z^2)/(1+z^2/3))\}.   \tag{3}
\]
In fact \(s=(1+z)/(1-z)\) and \(y(1+s^3)/(1+s+s^2)=-e(1+3z^2)/(3+z^2)\). The cone is exactly \(d\in p\mathbf Z_p,\ e\in G\). The other five cones have the same **integral**: \(x\mapsto\zeta x\) changes \(K\) by \(\zeta^3\) and the measure by the same character. Their combined contribution to (2) is therefore \(-6/84\) times the integral of (3) on this cone.

## 3. Partial \(p\)-core on the marked cone

Choose rational primes splitting completely in the normal closure over \(\mathbf Q\) of the ray class field of \(K\) of modulus \(68\cdot34\delta\). This gives a fixed positive-density set. Retain \(p>7,\ p\ne13,17\). With the R300 actual \(\pi=\psi(\mathfrak p)\) of valuation one, its finite character formula gives \(\pi,\bar\pi\equiv1\bmod68\): take a generator congruent to one modulo that ray modulus. Put
\[
                 c=1/\bar\pi,\qquad \kappa=p/\bar\pi^2.
\]
For \(\mathcal S_{34}=\sigma^{34}L(34O)\), R300 (9), (12), (16) give a genuine CM core on the whole space and its intertwining with the Heisenberg group including half phases. Since \(\pi/\bar\pi\equiv1\bmod68\), the operator commutes with every Heisenberg translation. Irreducibility makes it scalar on the **whole** space; R300 (6) evaluates that scalar using the original \(S\). In the above Amice convention this gives, for every \(F\in\mathcal S_{34}\),
\[
                  \nu_F|_{p\mathbf Z_p}=c[\kappa]_*\nu_F.       \tag{4}
\]

The Amice transform after \((x,y)\mapsto(d,e)\), in the two additive logarithm arguments \(u,v\), is \(U(u+v)V(u-v)\). This is a finite sum of separated sections \(A(u)C(v)\) with \(A,C\in\mathcal S_{34}\). Indeed translation \(u\mapsto u+h\) by a period contributes \(\exp(34\eta_h(u+h/2))\) and translation \(v\mapsto v+h\) contributes \(\exp(34\eta_h(v+h/2))\). The cross terms cancel because the original two degrees equal 17, and the two identical sigma signs square to one. Dividing by \(\sigma(u)^{34}\sigma(v)^{34}\) gives poles only along the two origin divisors, of order at most 34 in each coordinate. The tensor product description of the global sections now proves separation. One can use the usual \(x^i,x^iy\) bases in both variables: their Laurent expansions have distinct leading orders, so the separated coefficients belong to \(K\) by the original Laurent expansions. The equality therefore transports with the single ordinary period. Applying (4) in the first coordinate, for every \(j\ge0\) and bounded continuous \(f\) in the second coordinate, gives
\[
  \int_{d\in p\mathbf Z_p}d^j f(e)\,d\mu
                  =c\kappa^j\int d^j f(e)\,d\mu.                \tag{5}
\]
This partial-core calculation preserves the marked complementary coordinate. It does not require that either degree-17 section be an eigenvector. The full \(e\)-marginal has transform \(U(v)V(-v)=84S(v)\). Hence the terms \(\ell(e)\) and \(\ell(3)\) in (3), after (2), contribute respectively \(cJ\) and zero to the sum over six cones.

## 4. The remaining term

Set
\[
 I_{\rm gen}=-\frac1{504}\int_{\substack{x,y\in G\\(x/y)\bmod p\notin\mu_6}}
          \ell(R(x/y))\,d\mu,\qquad
 I_{\rm mix}=-\frac1{504}\int_{\text{exactly one of }x,y\in G}
          \ell(R(t))\,d\mu,
\]
using the mixed convention of §2. Expanding the last logarithm of (3) and using (5) gives the exact identity
\[
 (1-c)J=I_{\rm gen}+I_{\rm mix}+
 \frac{c}{84\log_p\gamma}\sum_{k\ge1}
  \frac{(-1)^{k+1}(3^k-3^{-k})}{k}\kappa^{2k}
  \int 1_G(e)\,d^{2k}e^{-2k}\,d\mu.                           \tag{6}
\]
The \(k\)-th term has valuation at least \(2k-1-v_p(k)\); all unscaled moments here are integral. This justifies termwise integration on the cone and convergence of (6). We have \(I_{\rm mix}\in p^2\mathcal O\), so on the specified ray
\[
                         (1-c)G'_S(0)\equiv I_{\rm gen}\pmod p. \tag{7}
\]
Equations (3)–(7) pay the marked near-cancellation terms using the actual two-input measure. For primes with \(1-c\) a unit, a nonzero reduction of the displayed generic double-unit integral detects the original derivative. Neither the calculation nor a nonzero value of the logarithm at a chosen ratio establishes nonvanishing of this integral for infinitely many primes. No additional finite computation or CI receipt is used in this note.
