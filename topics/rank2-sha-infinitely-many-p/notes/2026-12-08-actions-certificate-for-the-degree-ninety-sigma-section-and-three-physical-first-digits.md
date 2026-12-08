# Actions certificate for the six sigma factors in degree ninety and the first physical digits of three rank-two curves

On \(E_1:y^2=x^3+1\) take \(dz=dx/(2y)\), \(\sigma'(0)=1\), \(\delta^2=-3\) and \(\omega=(-1+\delta)/2\). In the exact integral normalization with first term \(35z^6\), the certificate verifies
\[
 \sigma(z)^{90}P_{225}(x(z)^3)
 =-\frac1{36\delta}\sigma(3\delta z)\sigma(2\delta z)^2\sigma(5z)
             \sigma((2+3\omega)z)\sigma((2+3\omega^2)z).
\]
Here \(P_{225}=X(X+1)(X-8)^2(X+4)L\Psi_5(7X^2-4X+16)\), with \(L=X^3-96X^2+48X+64\) and \(\Psi_5=32(X+1)^2(X^2+20X-8)-27X(X+4)^3\). The finite local calculations identifying this section with the physical \(E_{225}\) row are in the [two-axis comparison](../results/R1406-the-third-fixed-rank-two-cubic-curve-and-the-two-positive-binary-axes.md) and [six-factor proof](2026-12-08-the-six-sigma-factors-of-the-degree-ninety-section-and-the-fixed-ratio-of-the-two-physical-axes.md).

## Exact series and global equality

The code builds the two sides independently. Put \(t=z^6\) and \(x=z^{-2}a(t)\). The Laurent expansion has \(a_0=1,\ a_1=-1/7\). For \(j\ge2\) the differential equation \(x''=6x^2\) gives
\[
  ((6j-2)(6j-3)-12)a_j=6\sum_{i=1}^{j-1}a_i a_{j-i}.
\]
The program checks the first integral \((x')^2=4x^3+4\) throughout the computed range. Twice integrating \(-(\log\sigma)''=x\) gives \([t^j]\log(\sigma(z)/z)=-a_j/((6j)(6j-1))\). The left side of the certificate uses the polynomial \(P_{225}\) and this \(x,\sigma\) pair. The right side uses the power sums of the six multipliers in \(\log(\sigma(\alpha z)/(\alpha z))\). The two multipliers of norm 7 are the roots of \(Y^2-Y+7\), so their power sums are integers obtained by the trace recurrence. The product of all six multipliers is \(-1260\delta\).

The computed coefficients of the two series agree over \(\mathbf Q\) through order 252. All exponents in these two sections are divisible by six. Both sections lie in the same degree-90 line on \(E_1\). The sum of the six norms is 90. Four multipliers have odd norm and preserve the sigma semicharacter modulo 2, and the two copies of \(2\delta\) contribute trivial signs. The total semicharacter is trivial. The polynomial side also has trivial semicharacter and is holomorphic since \(\deg P_{225}=14\). Any nonzero difference in this line has at most 90 zeros with multiplicity. The exact agreement at the single origin through order 252 therefore proves the displayed global identity.

## Three physical readings

With \(s_d=\sigma^{m_d}P_d(x^3)\) in the integral polynomial normalizations, the next table gives \(s_d^{(p+1)}(0)/p\bmod p\). The degrees are \(m_{-648}=72,\ m_{-200}=120,\ m_{225}=90\). The first two polynomials are those of [the original degree-72 computation](2026-12-08-two-integral-polynomials-for-the-complete-old-theta-row-and-its-first-physical-carry.md) and [the original degree-120 computation](2026-12-08-the-five-adic-old-vector-and-the-six-sigma-factors-for-the-second-rank-two-curve.md). Each row uses the same physical invariant variable \(z\).

| \(p\) | \(d=-648\) | \(d=-200\) | \(d=225\) |
|---:|---:|---:|---:|
| 11 | 9 | 3 | 2 |
| 23 | 21 | 11 | 4 |
| 47 | 31 | 29 | 44 |
| 59 | 19 | 55 | 49 |
| 71 | 37 | 36 | 43 |
| 83 | 55 | 2 | 23 |
| 107 | 21 | 20 | 91 |
| 131 | 48 | 28 | 43 |
| 167 | 144 | 127 | 67 |
| 191 | 90 | 157 | 36 |
| 227 | 127 | 214 | 34 |
| 239 | 40 | 68 | 161 |
| 251 | 59 | 149 | 150 |

For each of these primes \(p=6\ell-1\equiv11\bmod12\) the certificate computes the full rational Taylor coefficient in \(z\), includes the factor \((p+1)!/p\) and verifies that the denominator is invertible modulo \(p\). An independent check uses \(v=x^{-1/2}\sim z,\ u=v^6,\ h=(1+u)^{-1/2},\ z=v A(u),\ \sigma(z(v))=vB(u)\). For \(V_d(u)=u^{m_d/6}P_d(1/u)\) and \(n=p+1\), it proves at each listed weight the equality in \(\mathbf Q\)
\[
 [z^n]s_d=[u^\ell]V_d B^{m_d}h A^{-n-1},
\]
and checks the reduced digit against \(-[u^\ell]V_d B^{m_d}h A^{-2}\). All three residues are nonzero for each of these thirteen primes. The analytic and Selmer comparisons keep their original local normalization and their stated hypotheses at each prime. This finite computation leaves the infinitude of primes with a nonzero physical digit open.

GitHub Actions run 48060219713, job 147456098172, completed successfully in the certificate workflow. The run used Python 3.12 and SymPy 1.13.3. The script commit is `9a4948934258ddc1f25e0afc22f43baeb2c51c4d`, its SHA-256 is `d6e9fe85fd5e9c3bbe2c0a3e378f50ddb00752fa03f633c2a1c2344a76fcd7a8`, and the workflow ran at commit `163940760e068344b17f7c9733e6d92f5d669446`. [Certificate script](../scripts/check_225_sigma_and_three_physical_carries.py), [workflow](../../../.github/workflows/rank2-225-sigma-and-three-carries.yml), [complete job log](https://github.com/Rogerhu12/math-research-public/actions/runs/48060219713/job/147456098172).
