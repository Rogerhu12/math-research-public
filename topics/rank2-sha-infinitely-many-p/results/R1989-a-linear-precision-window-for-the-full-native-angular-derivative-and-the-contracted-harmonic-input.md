# R1989 — A linear precision window for the full native angular derivative and the contracted harmonic input

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-a-linear-precision-window-for-the-full-native-angular-derivative-and-the-contracted-harmonic-input.md)。以下保留全部证明正文。

# A linear precision window for the full native angular derivative and the contracted harmonic input

Use the notation of [the uniform overconvergence and unprojected pairing](../notes/2026-12-11-uniform-overconvergence-and-the-unprojected-supersingular-class-of-the-entire-original-angular-differential.md) for \(E:y^2=x^3+225\). This result concerns the **entire** characteristic-zero first derivative \(F'(0)\) at every sufficiently large inert \(p\). The required precision \(a\ge1\) is arbitrary and can grow with \(p\). Write
\[
 \beta_p=2\log_p(g_p)\frac{-24D_{\rm old}(p+1)}{p\delta}F'(0),
 \qquad t=2a-1,\qquad c=p^a\bmod180.
\]
The multiplier of \(F'(0)\) is a unit. We construct a linear calculation of \(\beta_p\bmod p^a\) with the following two versions of the arithmetic input.

1. It uses \(O(ap)\) of the **fixed** products \(u_{j,c'}\) of [the multiplicative primitive](../notes/2026-12-10-the-complete-eichler-primitive-and-a-fixed-cm-frobenius-encoding-of-the-original-multiplicative-coefficients.md), with \(j=pn\) or \(n/p\) and \(n\le C ap\). A single integer product with specified exponents suffices. In particular the largest product index is \(O(ap^2)\).
2. Alternatively it uses \(O(a)\) divided binary harmonic rows on each fixed old label, with **binary norm indices only up to \(C' ap\)**. The required divisors from the truncated logarithm are given below. The reconstruction retains all old masks, with no assumption that a coordinate or an old residue is primitive at a tame prime.

The constants depend only on the fixed levels. The proof uses a coefficient at exponential index to certify a linear system. Construction and application of the system do not require expanding a modular form or a product to that index.

## A uniform pole allowance at every precision

Take a fixed sufficiently large fine \(\Gamma_1(N)\) level for the expansions in question, with Tate cusp of width one, and a fixed coefficient field including the old cusp data and \(K\). Outside a finite set take the unramified coefficient DVR \(\mathcal O\) at \(p\). Let \(d\) be the degree of the Hodge line \(\mathcal L\) on this fixed smooth compact curve. Use \(A_0=E_{p-1}\) and \(\mathcal S=(A_0=0)\) on the integral model. Its special fiber is simple. All bounds can be checked after an unramified extension splitting this divisor.

By [the fixed Jacobian comparison, (2)–(4)](../notes/2026-12-10-removing-the-complete-cm-euler-factor-with-a-single-fixed-jacobian-logarithm.md) and the normalized limit in the full primitive proof, the complete CM vector is \(\mathbf b=\beta_p\mathbf f\) for fixed rational cusp forms \(f_c\), with
\[
          [q] f_1=1,\qquad U f_c=-p V f_{c/p}.
\]
In particular \(\beta_p\) is integral by integrality of \(\mathbf b\). Put \(Y_c=UD_c/p,\ Z_c=UP_c\), where \(\mathbf P\) is the normalized primitive of \(\mathbf D-\mathbf b\). Then
\[
       Y_c=\theta Z_c-\beta_p V f_{c/p}.                            \tag{1}
\]
All three forms \(Y_c,Z_c,V f_{c/p}\) are integral on the closed ordinary locus in their respective weights. The two weight-two forms \(Y_c,V f_{c/p}=-U f_c/p\) have valuation at least \(-2\) on \(X(1/12)\) by the trace estimate in the linked uniform proof. In the local parameter of \(\mathcal S\) the coefficient of exponent \(-j\) in \(Z_c\) has valuation at least \(j/12-2-v_p(j)\) by the same proof.

We may take
\[
                k=36(t+3),\qquad
                L=\big(2+(k+1)(p-1)\big)d .                        \tag{2}
\]
At precision \(p^t\), \(Z_c\) is represented by a section of \(\mathcal O_X(k\mathcal S)\) and \(Y_c,V f_{c/p}\) by sections of \(\mathcal L^2(k\mathcal S)\). Indeed \(v_p(j)\le j/(p-1)\), and for \(p>37\) the displayed bound for \(Z_c\) is at least \(j/18-2\). The bound for each weight-two section in the Hodge frame is \(j/12-2\) by the annular estimate. All negative coefficients beyond \(k\) vanish modulo \(p^t\). On the formal complement of \(\mathcal S\) these are integral sections, and at each deleted section the punctured expansion therefore extends at this precision with the allowed pole. This is the usual local test for extending a section, applied after completion at a point of the smooth model modulo \(p^t\). Equivalently multiply by \(A_0^k\) and use the absence of negative powers to glue the extensions. Sections of all these positive twists lift integrally because the degrees exceed \(2g-2\), giving the vanishing of \(H^1\) on the special fiber. Thus one works with classical integral weights \(k(p-1)\) and \(2+k(p-1)\), divided by the same \(A_0^k\).

The operator \(\theta\) on functions is the logarithmic Fourier derivative corresponding to \(d\) by Kodaira–Spencer. It lands here in \(\mathcal L^2((k+1)\mathcal S)\), allowing one additional pole. A section of this last bundle modulo \(p^t\) is determined by its coefficients from \(0\) through \(L\). Over the residue field this follows from the degree, and successively dividing an integral lift by \(p\) after a zero reduction proves it at every precision. This argument uses one connected geometric component and an actual width-one parameter.

## One row independent of the angular numerator

In \((\mathcal O/p^t)^{L+1}\) take the columns given by the first \(L+1\) coefficients of
\[
       \theta(H/A_0^k),\qquad H\in H^0(X,\mathcal L^{k(p-1)}).
\]
Use an integral basis before reduction. Adjoin the single column \(v\) of the same coefficients of \(V f_{c/p}\). There exists a row \(\lambda=(\lambda_0,\ldots,\lambda_L)\) over \(\mathcal O/p^t\) satisfying
\[
       \lambda\theta(H/A_0^k)=0,\qquad
       \lambda v=(-p)^{a-1}\pmod {p^t}.                             \tag{3}
\]
Here each action uses the indicated truncation. These are the equations to solve, using no \(D_c\) or unknown target.

Indeed take the functional extracting the coefficient of \(q^{p^{2a-1}}\) on the full section space of \(\mathcal L^2((k+1)\mathcal S)\). It factors through the first \(L+1\) entries by (2), even integrally. To see the extension to the ambient free module, the reduction of the truncation map is injective, so some maximal minor on a lifted basis is a unit. Its inverse gives a left inverse. The high coefficient of the derivative columns vanishes modulo \(p^t\), while
\[
             [q^{p^{2a-1}}]V f_{c/p}
                   =[q]U^{2a-2}f_{p^{a-1}}
                   =(-p)^{a-1}.
\]
This proves consistency of (3). Now discard that high coefficient and solve the short equations by elementary divisor reduction over the DVR. Every solution gives
\[
                \lambda Y_c=-(-p)^{a-1}\beta_p\pmod{p^{2a-1}}.       \tag{4}
\]
This follows from the true integral representation (1)–(2). In particular the right side recovers exactly the requested \(a\) digits after division by \(-(-p)^{a-1}\).

For \(n>0\) put
\[
     r_n=\frac{u_{pn,c}}
               {u_{n/p,c/p}}\quad(p\mid n),\qquad
     r_n=u_{pn,c}\quad(p\nmid n).
\]
The logarithmic coefficient identity of the multiplicative primitive gives \([q^n]Y_c=\log_p(r_n)/p\). The constant term is zero. Take integer representatives \(e_n\) of the normalized coefficient traces of \(\lambda_n\) to \(\mathbf Z_p/p^t\). One can take a fixed unramified coefficient extension of bounded degree prime to \(p\) for this purpose. The coefficients of \(Y_c\) divided by \(\delta\) lie in \(\mathbf Q_p\), since the products have norm one. The same holds for \(\beta_p/\delta\) by (1) of the full primitive proof and \([q]f_1=1\). Taking normalized traces after dividing (4) by \(\delta\) proves
\[
   \boxed{\displaystyle
      \log_p\!\left(\prod_{n=1}^L r_n^{e_n}\right)
               \equiv (-p)^a\beta_p\pmod{p^{2a}} .}                 \tag{5}
\]
The sign uses \(-p(-p)^{a-1}=(-p)^a\). In particular \(F'(0)\notin p^a\mathcal O\) if and only if this norm-one product raised to \(p+1\) differs from one modulo \(p^{2a}\). This uses inertness, the principal-unit logarithm isometry, and \(p\nmid p+1\). No \(p\)-divisible output index has been omitted.

## Linear binary norm indices even at increasing precision

Here is a different evaluation of (4) limiting the binary arithmetic data. For every old class \(z\bmod180\mathcal O_K\), set
\[
 H_{z,j}=\sum_{\alpha\equiv z}
  \frac{\alpha^{j(p+1)}-\bar\alpha^{j(p+1)}}p q^{N\alpha},
              \qquad 1\le j\le J=2t+2 .
\]
These are integral forms of weights \(1+j(p+1)\) by the binary harmonic transformation and inertness. On expansions write \(I_j\) for retaining only positive indices \(n\) prime to \(p\) and multiplying by \(n^{-j}\). Put
\[
 d_j=[X^j]\sum_{s=1}^{J}\frac{(-1)^{s+1}}s(X-1)^s.
\]
Then coefficientwise modulo \(p^t\)
\[
 \sum_{\substack{\alpha\equiv z\\p\nmid\alpha}}
          \frac{\log_p(\alpha/\bar\alpha)}p q^{N\alpha}
     \equiv\frac{1}{p+1}\sum_{j=1}^{J}d_j I_j H_{z,j}.              \tag{6}
\]
Indeed on a unit insert \(X=\alpha^{p+1}/N\alpha\) and its conjugate into the truncated logarithm. Both arguments are \(1\bmod p\). The difference of the exact logarithms is \((p+1)\log_p(\alpha/\bar\alpha)\), and the discarded terms after division by \(p\) have valuations at least \(s-1-v_p(s)\ge t\) for \(s>J\). The constant terms cancel. Inertness identifies nonunit coordinates exactly with nonunit norms. In particular no inverse of a nonunit index occurs. The \(d_j\) cost at most \(\lfloor\log_p J\rfloor\) digits, so the divided \(H_{z,j}\) may be taken to precision \(t+\lfloor\log_p J\rfloor\).

To form \(D_c/p\), multiply (6) by the fixed weight-one series \(g_{z'}\) on its unit indices, include the opposite slot and contract by \(w_c(z,z')\). On these binary series the unit mask is exactly \(g_z-V^2g_{z/p}\), including removal of any constant term. Apply \(U\) and truncate to \(L\) to obtain \(Y_c\) in (4).

Each \(H_{z,j}\) is determined to the stated precision by its coefficients through \((1+j(p+1))d\), by the same degree and integral minor argument on the tame curve. For this argument the lattice of holomorphic forms is taken in the integral model, so the first coefficients determine a combination of a basis with no loss of \(p\)-adic precision. The degree estimate is valid at any precision by successive reductions. This proves the claimed \(O(ap)\) bound on the input norm for all the varying binary rows. To multiply the reconstructed series one can expand the basis through \(pL\); that larger bound concerns formal series arithmetic. It does not require additional binary sums or arithmetic logarithms.

Thus (5) gives a test using the same fixed products at all primes, while (6) evaluates the same derivative by short varying harmonic rows. An infinite usual primary requires (5) to vanish at every depth. Proving a nonzero evaluation at some depth for infinitely many distinct study primes remains open.
