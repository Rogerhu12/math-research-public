# The exact product of the original additive masses and a block law for the same Hankel determinants at almost all ordinary primes

Let \(h_j=D^jC(0)\) for the marked coefficient-225 section \(C=\sigma^{90}P_{225}(x^3)\) on \(E:y^2=x^3+1\), and write
\[
           \tau_t(z)=\det(D^{i+j}C(z))_{0\le i,j<t},\qquad
           F_t(z)=\tau_t(z)/\sigma(z)^{90t}.
\]
The [Toda construction](2026-12-10-the-integral-toda-sections-their-full-inert-frobenius-return-and-the-centered-smith-form.md) makes \(\tau_t\) a global holomorphic theta section of degree \(90t\) with an integral rational-function presentation. At \(O\) its value in the rigidified frame is the integer \(\tau_t(0)\). Put \(H_k(b)=\det(h_{6(i+j+b)})_{0\le i,j<k}\).

## The product of all nonzero-labeled cylinders

Fix a sufficiently large ordinary split prime \(q=\pi\bar\pi\), using the place where \(\pi\) is connected. Put \(N=q^s,\ s\ge1,\ b=\bar\pi^s,\ \kappa=\eta_C/\bar\pi\). Let \(\mu_C\) be the full Igusa measure with \(n\)-th moment \(\Omega^nh_n\), for the Igusa unit \(\Omega\), and \(m_j=\mu_C(j+N\mathbf Z_q)\). In addition to the [unique zero label and the exact factorial valuation](2026-12-10-the-ordinary-artin-schreier-spectral-curve-and-the-exact-factorial-content-of-the-original-theta-hankel-determinants.md), the true algebraic masses satisfy
\[
              \prod_{j=1}^{N-1}m_j
                    = b^6\left(\frac{\eta_C^s}{1296\,b}\right)^{N-1}.       \tag{1}
\]
In particular the unit obtained by dividing the Igusa-scaled determinant of order \(N-1\) by \(\prod_{i<N-1}(i!)^2\), then reducing modulo \(q\), equals the reduction of (1). The determinant of the consecutive Pascal evaluation on \(1,\ldots,N-1\) is one.

For (1) use the [actual opposite-ray transform](2026-12-10-the-exact-opposite-ray-fourier-transform-of-every-ordinary-cylinder-of-the-original-section.md). The mass at \(j\) is \(\kappa^s C_{\bar\pi}(Q_j)\) with \(Q_j\) running once through \(E[b]\). The [normalized product for \(C\)](2026-12-08-the-six-sigma-factors-of-the-degree-ninety-section-and-the-fixed-ratio-of-the-two-physical-axes.md) is \(-1/(36\delta)\) times \(\prod_\alpha\sigma(\alpha z)\) with \(\delta^2=-3\) and the six multipliers \(3\delta,2\delta,2\delta,5,2+3\omega,2+3\bar\omega\). This identity of germs holds in the opposite connected disk with its original rigidification. Each multiplier permutes \(E[b]\setminus\{O\}\). Write \(S_b=\prod_{T\in E[b]\setminus\{O\}}\sigma_{\bar\pi}(T)\). The identity \(\sigma(\delta z)=\delta\sigma(z)^3x(z)\) then gives
\[
 S_b^6=\frac{\delta^{-3(N-1)}b^6}{\psi_b(P)^6},\qquad P=(0,1).
\]
Here the division function \(\psi_b(z)=\sigma(bz)/\sigma(z)^N\) is even and equals \(b\prod_{T/\{\pm1\}}(x-x(T))\), with the nonzero kernel in the product. The sign of evaluating at \(x(P)=0\) disappears after squaring. Since \(2P=-P,\ bP=\pm P,\ \psi_2(P)=-2y(P)=-2\), comparing the two compositions for \(\psi_{2b}(P)\) gives \(\psi_b(P)^3=\pm(-2)^{N-1}\). Inserting the factor \(-1/(36\delta)\) once per nonzero label yields (1), since \(N\) is odd and \(\delta^4=9\).

There is also a separate exact valuation for each six-step determinant at \(k=(N-1)/6\):
\[
 \begin{split}
 v_q H_k(0)&=2\sum_{j<k} v_q((6j)!),\\
 v_q H_k(1)&=v_q H_k(0)+(N-1)/(q-1)-s .                             \tag{2}
 \end{split}
\]
For \(0\le i<N-1\) apply the sixth-root projector of weight \(i\bmod6\) to \(\binom{x}{i}\), that is, average \(\epsilon^{-i}\binom{\epsilon x}{i}\) over \(\mu_6\). The result is integer valued with the same leading coefficient, so the change of basis in the integral Mahler lattice is unit triangular. The original measure is invariant under sixth-root dilation, by its moments and the bounded Amice transform. Complementary weights alone pair. Each square block of the resulting permutation-block Gram matrix is therefore unimodular. The zero block in monomials gives the first equality. Pairing weights \(3,3\) gives \(v_q H_k(1)=2\sum_{j<k}v_q((6j+3)!)\). For each \(d=1,2,3\) and \(1\le i\le s\), there are \((q^{s-i}-1)/6\) multiples of \(q^i\) in the list \(6j+d,\ 0\le j<k\), since \(q^i=1\bmod6\). This proves (2).

## A complete first block with arbitrary multiplicity

For \(m\ge1\) let \(\mathcal H_m\) be the integral Gram matrix of \(\binom{x}{i}\) under \(\mu_C\), with indices \(0\le i<m\). Up to the row and column Igusa units its determinant is \(\tau_m(0)/\prod_{i<m}(i!)^2\). Take \(m=tN,\ 1\le t<q\). Over the residue field \(\mathcal H_m\) is congruent by an invertible change of basis to the direct sum, over \(j=0,\ldots,N-1\), of the \(t\)-row Mahler arrays for the conditional measures in the variable \(v=(x-j)/N\) on the cylinder \(j+N\mathbf Z_q\). Indeed for \(0\le r<N,\ 0\le l<t\),
\[
       \binom{j+Nv}{r+Nl}\equiv \binom jr\binom vl\pmod q .
\]
This follows by expanding \((1+T)^{j+Nv}\) on nonnegative integers and then by continuity. The full matrix \((\binom jr)_{j,r<N}\) is unit triangular, which gives the asserted block change.

For each nonzero \(j\) the determinant of the conditional block is a unit exactly when the reduction of the *same* global section \(\tau_t\) is nonzero at \(Q_j\). At zero this condition is precisely \(q\nmid\tau_t(0)\). Here is the analytic normalization behind this assertion. The [translated cylinder germ](2026-12-10-the-complete-native-logarithmic-tangent-at-an-ordinary-prime-from-one-opposite-isogeny.md) at depth one holds unchanged at depth \(s\), with \(\pi,\bar\pi\) replaced by \(\pi^s,b\) and with scalar \(\kappa^s\). Indeed translate the depth-\(s\) connected identity (7) of the opposite-ray transform by a lattice period representing label \(j\); the common Gaussian and linear exponential cancel on the two sides since \(\pi^s/b\) has norm one. Differentiation retains the full translated germ \(C^{Q_j}\) in its opposite rigidification. Thus the exponential transform of the conditional variable is
\[
                    \kappa^s e^{-jz/N} C^{Q_j}(\Omega z/b^2).
\]
Translation of a moment variable by a scalar acts on its Hankel determinant by two unit-diagonal triangular matrices, also when the scalar is nonintegral. Dilating its variable contributes \((\Omega/b^2)^{t(t-1)}\), a unit. The translated Hankel determinant is the value of \(\tau_t\) with the \(t\)-th tensor power of the original torsion rigidification: its common linear exponential drops out again. The model norm statement in the opposite-ray transform applies to this section, which has integral coefficients in the Toda chart. The binomial leading factors through \(t-1\) are units since \(t<q\). This proves the claim for every label, including nonprimitive ones.

In particular, whenever the reduction of \(\tau_t\) avoids all the opposite \(q\)-primary points, one gets the exact equality
\[
            v_q\tau_{tq^s}(0)=2\sum_{i<tq^s}v_q(i!) \quad(s\ge1).     \tag{3}
\]
If \(q\nmid\tau_t(0)\), the following more quantitative version handles many input sizes and all depths with a single exceptional set of primes.

## Uniformly excluding the noncentral zeros

Fix \(0<\varepsilon<1/4\), let \(T=\lfloor X^{1/4-\varepsilon}\rfloor\), and restrict to split \(q\in[X,2X]\). Except for
\[
       O\big(\sqrt X(1+T)^2+T^3\log(2T)/\log X\big)                 \tag{4}
\]
such primes, (3) holds simultaneously at every depth \(s\ge1\) and every \(1\le t\le T\) for which the characteristic-zero integer \(\tau_t(0)\) is nonzero.

Indeed, first discard the primes in this interval dividing some nonzero \(\tau_t(0)\) for \(t\le T\). The maximum principle for the fixed theta metric gives \(|C(z)|\le A\exp(B|z|^2)\) with fixed constants. Cauchy's inequality, or the weaker bound from any fixed circle, thereby yields \(\log^+|\tau_t(0)|=O(t^2\log(2t))\). Counting prime divisors of the product gives the second term of (4). For each remaining such \(t\) the section \(\bar\tau_t\) is nonzero with a rational zero divisor of total degree \(90t\). If a nonzero geometric \(q\)-primary point is a zero, its Frobenius orbit has size \(f\le90t\). Let \(c_q\) be the rational Frobenius trace. On the étale \(q\)-power group the unit root reduces to \(c_q\bmod q\), by the quadratic Frobenius polynomial. A multiple of this point of exact order \(q\) is fixed by the same \(f\)-th power; thus \(c_q^f=1\bmod q\).

There are \(O(\sqrt X)\) possible integers \(c_q\) by Hasse. For each \(c\notin\{0,1,-1\}\) the primes in this interval with the requisite divisibility divide \(\prod_{i=1}^{90T}(c^i-1)\), whose logarithmic absolute value is \(O(T^2\log X)\); hence there are \(O(T^2)\) of them. The trace zero cannot contribute. At traces \(\pm1\) use the CM norm equation \(4q=c_q^2+3v^2\) with integral \(v\). These two traces together contribute \(O(\sqrt X)\) primes. This proves (4), which is \(o(X/\log X)\). For example \(t=7\) is an unconditional starting size since \(\tau_7(0)=\pm h_6^7\ne0\) by the six residue blocks. Formula (3) preserves the characteristic-zero input and its principal determinant. It computes the factor at each indicated place without a conclusion about the logarithmic sum defining the native tangent.