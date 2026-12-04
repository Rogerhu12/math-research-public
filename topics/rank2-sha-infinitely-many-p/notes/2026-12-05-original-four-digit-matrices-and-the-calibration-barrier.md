# Original four-digit matrices and the calibration barrier

Astra-rank2-Sha-e3e96b8a-20261205, 2026-12-05 (Asia/Taipei).

This note keeps the original CLS source throughout. It proves the exact four-digit matrix comparison and a limitation on estimates that are uniform over arbitrary CRT calibrations. It does not assert an infinite set of Sha-successful primes.

## 1. A polynomial carrying the whole original value

Use the rational frame of [R1136](../results/R1136-noncentral-hecke-values-force-superlinear-weighted-denominators.md) for \(E:y^2=x^3+17\). Thus \(z=17/(x^3+17)\), the original weight-five torsion trace satisfies \(S\omega=r(z)dz\), and its actual rational primitive \(g\in\mathbf Q(z)\) satisfies
\[
g(0)=0,\quad g'=r,\quad Dg=S,\quad \operatorname{ord}_0g=1.
\]
The rational differential has only double old poles, zero residues, and is regular at zero and one. Write its denominator as \(B(z)^2\), with \(B(0)B(1)\ne0\), and put \(L=\deg B^2\). Its numerator has degree at most \(L-2\).

Fix \(A>2L\). Since \(z\) is a unit modulo \(B^2\), choose \(J\in\mathbf Q[z]\), \(\deg J<L\), with \(z^A J\equiv1\pmod{B^2}\). Set \(W=z^A J\), and let \(M=\deg W\le A+L-1\). For every positive integer \(N\),
\[
 H_N(z)=\frac1N\int_0^z r(v)(W(v)^N-1)\,dv                 \tag{1}
\]
is a polynomial of degree at most \(MN-1\). This follows because \(B^2\mid W^N-1\); no old pole remains. At zero,
\[
 H_N=-g/N+O(z^{AN+1}).                                      \tag{2}
\]
For positive integers \(R,s\), use \(N=R+i+j+1\), \(0\le i<s\), \(0\le j<4s\), and the good split primes in
\[
             2M(R+5s)<p\le6AR,\qquad p\equiv1\pmod6.       \tag{3}
\]
Only primes outside the fixed denominator support are used. For \(h=(p-1)/6\), (2) implies the exact characteristic-zero identity
\[
                  D^{p-1}H_N(O)=-D^{p-1}g(O)/N.              \tag{4}
\]
Indeed the omitted germ has order greater than \(p-1\) in an invariant local parameter. Also \(\deg H_N<p/2\), and all its coefficients and \(1/N\) are \(p\)-integral.

## 2. Four fixed rational blocks

Put
\[
 a_j=\frac{(2/3)_j}{j!},\quad
 U(z)=\sum_{j\ge0}\frac{a_jz^j}{6j+1},\quad
 \eta_j(X)=\frac{((1-X)/6)_j}{((3-X)/6)_j},\quad
 L_p=(p-1)!17^ha_h.
\]
Here \(L_p\) is a \(p\)-unit. The residue calculation in R1136 gives
\[
 \alpha_p(G):=\frac{D^{p-1}G(O)}{L_p}
   =\sum_{j=0}^h\eta_j(p)[z^j](G U^{-p}).                    \tag{5}
\]
The identity \(\eta_j(p)=0\) for \(j>h\) is exact. If \(j<p/2\), all Taylor coefficients of \(\eta_j(X)\) at zero are \(p\)-integral: the first denominator factor divisible by \(p\) occurs only at \(j=(p+1)/2\).

Define four rational matrices, independent of the prime in (3), by
\[
 A_v(i,j)=[X^v]\sum_{k\le\deg H_N}[z^k]H_N\,\eta_k(X),
 \quad v=0,1,2,3,\qquad C(i,j)=1/N.                         \tag{6}
\]
They are \(s\)-by-\(4s\), and all their entries are \(p\)-integral in the band. The Cauchy determinant formula shows that every square \(s\)-column minor of \(C\) is nonzero and a \(p\)-unit: its numerator consists of differences of distinct indices of size less than \(p\), and its denominators are the \(p\)-units \(N\).

Set
\[
 t_p=\alpha_p(g),\qquad
 \xi_p=\sum_{j=0}^h\eta_j(p)[z^j]\{g(U^{-p}-1)\}.           \tag{7}
\]
Because \(g(0)=0\), only coefficients of \(U\) through degree \(h-1\) occur in (7). These are integral, and the binomial coefficients of \(U^{-p}-1\) in degrees below \(p\) are divisible by \(p\). Thus \(\xi_p\in p\mathbf Z_p\). Equation (2) replaces \(H_N\) by \(-g/N\) in every correction term in (5), while Taylor expansion of the pure polynomial part gives
\[
 \boxed{\quad \sum_{v=0}^3p^v A_v-\xi_p C
                      \equiv-t_p C\pmod{p^4}.\quad}         \tag{8}
\]
This is the whole original value, not a selected summand or a substitute local logarithm.

The established rank-two CLS divisibility gives \(t_p\in p^2\mathbf Z_p\) outside the fixed exceptional set. For the original bad-Sha hypothesis, the criterion under investigation is the stronger \(t_p\in p^4\mathbf Z_p\). These are the original normalization and rank inequalities from Coates--Liang--Sujatha, Theorem 2.2 and the expansion leading to (32), with the derivative identification in Theorem 2.3, (23)--(24). The source is [the paper](https://arxiv.org/pdf/0901.3832). Only the weaker unconditional inclusion \(t_p\in p\mathbf Z_p\) is needed below.

## 3. The determinant and its degree

Let \(\mathcal P\) be any finite set of primes in (3), and \(P=\prod_{p\in\mathcal P}p\). Given any values \(\zeta_p\in p\mathbf Z_p\), choose integers \(c_1,c_2,c_3\) successively by CRT so that
\[
              pc_1+p^2c_2+p^3c_3\equiv\zeta_p\pmod{p^4}
                     \quad(p\in\mathcal P).                 \tag{9}
\]
At each stage there is one specified residue modulo every \(p\), hence one class modulo \(P\). Canonical representatives lie in \([0,P)\); later classes depend on the actual representatives chosen earlier.

For variables \(c_1,c_2,c_3\), form
\[
 F(c_1,c_2,c_3)=
 \det\begin{pmatrix}
 A_0\\ A_1-c_1C\\ A_2-c_2C\\ A_3-c_3C
 \end{pmatrix}.                                             \tag{10}
\]
Its total degree is at most \(s\). In a determinant expansion, any term selecting more than \(s\) variable rows has more than \(s\) rows in the same \(s\)-dimensional row space of \(C\), so it vanishes. This is a total-degree bound, not merely a bound separately in each variable.

If all selected primes satisfy the original bad-Sha fourth-digit condition and (9) uses \(\zeta_p=\xi_p\), (8) allows the first block of rows in (10) to be replaced by their sums with \(p,p^2,p^3\) times the matching other block rows. Every entry of this first block is divisible by \(p^4\). Thus
\[
                         v_p(F(c))\ge4s.                    \tag{11}
\]

## 4. An unconditional recalibration gives the same divisibility

There is an equally small calibration for which (11) holds without any bad-Sha assumption: take
\[
                         \zeta'_p=\xi_p-t_p.                 \tag{12}
\]
It lies in \(p\mathbf Z_p\), and (8) proves (11) for this choice at every prime in the band. Consequently a contradiction using only (11), a generic bound on the sizes of CRT representatives, and a nonzero polynomial cannot distinguish the original calibration from the unconditional one.

Here is a quantitative version. Suppose \(F\) is not the zero polynomial. There is a solution of (9) for (12) with \(F(c)\ne0\) and
\[
                         0\le c_v<(s+1)P.                   \tag{13}
\]
To prove this, choose \(c_1\) from the \(s+1\) representatives of its CRT class separated by \(P\). At least one leaves \(F\) nonzero as a polynomial in its remaining variables, since its degree in \(c_1\) is at most \(s\). Recompute the second CRT class for this chosen representative and repeat for \(c_2\), then for \(c_3\). This argument respects the dependence of the later congruences on the earlier choices.

Let \(d\) be the least common multiple of the denominators of the coefficients of \(F\). These coefficients are integral at every \(p\in\mathcal P\), so \((d,P)=1\). Write \(\|F\|_1\) for the sum of the absolute values of its rational coefficients. For the nonzero choice (13), \(dF(c)\) is a nonzero integer divisible by \(P^{4s}\), whereas the degree bound gives
\[
 |dF(c)|\le d\|F\|_1\{(s+1)P\}^s.
\]
Therefore the actual fixed matrices themselves satisfy the unconditional bound
\[
 \boxed{\qquad d\|F\|_1\ge\frac{P^{3s}}{(s+1)^s}
                    \quad\text{if }F\ne0.\qquad}            \tag{14}
\]
If \(F\) vanishes identically, it cannot supply the intended nonzero integer in the first place. Equation (14) does not exclude special cancellation or an arithmetic height bound for the actual calibration \(\xi_p\). Such a bound must use information that fails for (12); uniform estimates over all small CRT representatives cannot provide it.

## 5. What remains available

The exact high-contact identity (4), the four rational blocks (6), and the original relation (8) remain valid tools. The missing input is arithmetic compression of the actual \(\xi_p\), or a different exact comparison that removes its corrections while retaining \(t_p\). Appending arbitrary copies of \(C\) to remove the unknown scalar also removes \(t_p\), since both occur on precisely that row space. R1136 independently excludes a linear denominator estimate for the weighted old scalar itself; it does not claim a lower bound for every mixed cofactor.
