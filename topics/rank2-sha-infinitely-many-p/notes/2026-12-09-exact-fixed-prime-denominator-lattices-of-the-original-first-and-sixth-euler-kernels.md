# Exact fixed-prime denominator lattices of the original first and sixth Euler kernels

Keep the fixed coefficient-225 degree-90 theta section of [the polynomial computation](2026-12-09-the-fixed-degree-fourteen-polynomial-of-the-coefficient-225-theta-section-and-its-full-inert-order.md). The finite statements below concern the actual rational coefficients of [the fixed even Euler kernel](2026-12-09-one-fixed-even-euler-operator-detects-the-pole-lattice-change-at-both-reductions.md), with precisely its original change of variable. They use no hypothesis about an infinite usual primary group.

For a rational matrix \(H\), write \(D_p(H)=\sum_i\max(0,-e_i)\) and \(A_p(H)=\sum_i\max(0,e_i)\), where the \(e_i\) are its Smith exponents over \(\mathbf Q_p\), with respect to the indicated standard integral source and target lattices. Thus \(v_p(\det H)=A_p(H)-D_p(H)\) for a nonsingular square matrix. No row scaling is left in the reported exponents.

Let \(H_m(F)=([v^{i+j}]F)_{0\le i,j<m}\). The following exact values hold. Here \(P_1=P_{1,+}\) at \(p=17,23\) and \(P_1=P_{1,-}\) at \(p=19,31\), whereas \(\mathcal B=v^{-2}(D_Z^2-1)^{-6}Y\) is the same fixed germ in every row.

| \(p\) | \(m\) | \(D_p(H_m(\mathcal B))\) | \(A_p(H_m(\mathcal B))\) | \(D_p(H_m(P_1))\) | \(A_p(H_m(P_1))\) |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 17 | 16 | 111 | 0 | 25 | 0 |
| 17 | 32 | 347 | 0 | 57 | 0 |
| 17 | 48 | 646 | 0 | 89 | 0 |
| 19 | 16 | 86 | 0 | 25 | 10 |
| 19 | 32 | 357 | 0 | 57 | 11 |
| 19 | 48 | 653 | 0 | 89 | 1 |
| 23 | 16 | 90 | 0 | 23 | 0 |
| 23 | 32 | 290 | 0 | 55 | 0 |
| 23 | 48 | 546 | 0 | 87 | 0 |
| 31 | 16 | 68 | 0 | 21 | 6 |
| 31 | 32 | 229 | 0 | 53 | 22 |
| 31 | 48 | 495 | 0 | 85 | 23 |

All these matrices are nonsingular. The negative exponents of the first kernel in this table consist of exactly the \(h=(p+\epsilon)/3\) exponents of its first pole circle. The remaining exponents in the displayed first-kernel columns are either zero or one. The sixth kernel has many additional negative exponents; its first pole contribution cannot be substituted for its entire denominator lattice. These are finite assertions, not an asymptotic lower bound.

## Recovering the exact original coefficients

There is a short construction over \(\mathbf Q\) which does not involve a numerical theta value. On \(y^2=x^3+1\) put \(w=x^{-1/2}\), \(s=w^6\), \(D=(1+s)^{-1/2}\), \(z=wV\), \(H=w\zeta(z)\), and \(L=\sigma(z)/w\). The already established equations give, coefficient by coefficient,
\[
 V_j=\frac{D_j}{6j+1},\qquad H_j=-\frac{D_j}{6j-1},\qquad
 (L^{90})_j=\frac{15}{j}\sum_{k=1}^j(DH)_k(L^{90})_{j-k}\quad(j>0).
\]
All constant terms are one. Use the complete fixed polynomial \(P(s)=s^{15}P_{225}(s^{-1})\), where
\[
\begin{split}
P_{225}(X)={}&X(X+1)(X-8)^2(X+4)
 (X^3-96X^2+48X+64)\\
&\cdot\{32(X+1)^2(X^2+20X-8)-27X(X+4)^3\}
 (7X^2-4X+16).
\end{split}
\]
The coefficient \(a_{6j}=[z^{6j}]S(z)\) of the original section
\(S=\sigma^{90}P_{225}(x^3)\) is exactly
\[
 a_{6j}=[s^j]\;P(s)L(s)^{90}D(s)V(s)^{-6j-1}.
\]
This is the coefficient-residue change \(dz=D\,dw\), so it includes the complete divisor and old factors. In particular \(a_6=35\). Put
\[
 C=35^2\,6!\,540^{-6},\qquad
 y_{6j}=C^{-1}540^{-6j}(6j)!\,a_{6j}^{\,2}.
\]
These are the coefficients of the original \(Y(Z)\); \(y_6=1\).

Set \(x_0=-4/27\), and use the two fixed Gauss periods
\[
 A={}_2F_1(1/12,7/12;2/3;v),\qquad
 B={}_2F_1(5/12,11/12;4/3;v),\qquad Z=tB/A,\quad v=x_0t^3.
\]
For each positive integer \(j\), the term \(Z^{6j}/v^2\) is exactly
\(x_0^{-2j}v^{2j-2}(B/A)^{6j}\). Therefore the three germs calculated are
\[
\begin{split}
\mathcal B&=\sum_{j\ge1}
 \frac{y_{6j}x_0^{-2j}v^{2j-2}(B/A)^{6j}}{((6j)^2-1)^6},\\
P_{1,+}&=\frac{x_0^2}{(1-v)B^2}
 \sum_{j\ge1}\frac{y_{6j}x_0^{-2j}v^{2j-2}(B/A)^{6j}}{6j-1},\\
P_{1,-}&=\frac{x_0^2}{(1-v)A^2}
 \sum_{j\ge1}\frac{y_{6j}x_0^{-2j}v^{2j-2}(B/A)^{6j}}{6j+1}.
\end{split}
\]
The constants of the last two are respectively \(1/5\) and \(1/7\).
Only \(j\le48\) is required for the complete coefficient window through
\(v^{94}\), which contains every matrix in the table. Thus these formulas
give finite rational operations with no discarded relevant tail.

## The finite valuation certificate

The [complete script](../scripts/check_original_fixed_prime_euler_budgets.py), committed as
\(\mathtt{b66c344a1c866de3d9d86e7512cd6862b2d994f8}\), performs all coefficient operations with exact rational numbers. Its execution occurred solely in [Actions run 48429218560, job 148750975784](https://github.com/Rogerhu12/math-research-public/actions/runs/48429218560/job/148750975784), triggered by
\(\mathtt{d31195cde003cff295bc271b45d0f0be00ff1cf2}\).
The complete output and JSON artifact also contain sizes \(8,12,24,40\), together with every individual Smith exponent.

For clarity, the modular part gives exact exponents, not a floating-point estimate. For each matrix choose \(S\) so that \(p^S H\) is integral, and reduce its exact rational entries modulo \(p^{160}\). In the remaining square block choose an entry of minimum valuation \(b\), divide the entire block by \(p^b\), lower its working modulus by that same power, and use this unit pivot to clear its column with integral elementary operations. Repeating gives the Smith exponents of the scaled matrix. Subtract \(S\) from every exponent at the end. Every selected pivot was nonzero at the remaining precision. Accordingly its valuation and all the resulting invariant factors are determined by the finite reduction and agree with those of the exact rational matrix over \(\mathbf Q_p\). A zero block at the available precision would instead stop the script without a certificate.

There is an independent, already proved local check of the reconstruction at every displayed \(p>17\) and \(m\ge2h\). If
\[
 2m-h-1=qh+b,\qquad 0\le b<h,
\]
the first \(h\) exponents of \(H_m(P_1)\) must be \(-q-1\), \(b\) times, and \(-q\), \(h-b\) times, by [the full analytic tail theorem](2026-12-09-the-full-second-disk-tail-and-the-surviving-first-pole-smith-factors-of-the-native-kernels.md). The script checks these exact exponents, and every such check passed.

The arithmetic still requiring a proof is a usable all-prime estimate for one and the same nonzero determinant under the hypothesized extra native divisibilities. The table supplies exact original data for that problem. In particular it does not replace the fixed-prime logarithmic parts of the sixth kernel by the finite-rank pole part of the first kernel, and it does not infer any infinite set of study primes from the finite matrix computations.
