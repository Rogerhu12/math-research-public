# R1 — One-shift weak Euler measures and odd-factorial strengthening of the SAME original mixed minors

2026-12-14. Complete determinant/measure proof relative to the already registered original local arithmetic inputs. G1/G2 remain open. This improves CentralFactorial R1 and NativeKernel R1 on the identical characteristic-zero raw mixed determinant, not a new sideband or locally chosen minor.

## 1. Fixed statement

Keep exactly the fixed original centered even Robert functions \(f_d(z)=\sum_{n\ge2}A_{d,n}z^n\) on \(E_1:y^2=x^3-x\), \(d=137,219\), \(t=-x/y\), \(z=z(t)\), \(D=d/dz\), \(L=\mathbf Q(i,\sqrt{137},\sqrt{219})\), and
\[
 V_{j,d}(t)=\sum_{n\ge2}A_{d,n}(B_n/n)^j z(t)^n,\qquad
 M_{j,d}(n)=n!A_{d,n}(B_n/n)^j
\]
for positive even \(n\), with \(j=0\) denoting the unmodified coefficients. Fix \(k\) distinct original types \((j_a,d_a)\), \(1\le j_a\le4\); in particular the four types \((3,137),(4,137),(3,219),(4,219)\). Write \(J_*=\sum_a j_a\), \(I=\{0,\ldots,m-1\}\), \(S\subset I,\ |S|=m-k\). The OLD determinant is
\[
 \Delta_{m,S}=\det[(M_{0,137}(2i+2s+2))_{i\in I,s\in S}\mid
 (M_{j_a,d_a}(2i+2))_{i\in I,a}].
\]
All indices in sets are increasing. Previous normalization
\[
 F_{m,k}=\prod_{i<m}(2i)!\prod_{l<m-k}(2l)!,\qquad
 \delta_{m,S}=\Delta_{m,S}/F_{m,k}.
\]
Use the new exact normalization
\[
 F'_{m,k}=\prod_{i<m}(2i+1)!\prod_{l<m-k}(2l+1)!,\qquad
 \delta'_{m,S}=\Delta_{m,S}/F'_{m,k}.
\]
Set \(P_m=\prod_{i<m}(2i+1)\), \(w_{m,S}=2\sum_{i\in I}i+2\sum_{s\in S}s\), and \(b_p(N)=0\) if \(N<p-1\), otherwise \(1+\lfloor\log_p(N/(p-1))\rfloor\).

**Theorem.**
1. At every eligible ordinary place with the registered original order-\(r\) measure input for the selected types, \(r\ge\max_a j_a\), \(\delta'_{m,S}\) is integral for every \(m,S\). In particular this holds for \(j_a\le2\) unconditionally in the registered range; it holds for \(j_a\le4\) if both original usual primary groups are infinite at \(p\). The statement is at all places above \(p\).
2. Outside a fixed finite geometric exceptional set, at inert primes,
\[
 v_p(\delta'_{m,S})\ge
 -\frac{2k(2m-k-1)}{p^2-1}-J_* b_p(2m).
\tag{1}
\]
At any fixed additional ordinary exceptional prime the bound is \(-O_{p,k}(m)\). One fixed geometric rescaling \(C^m B^{w_{m,S}}\), with positive rational integers \(B,C\), makes the expressions integral at all fixed geometric exceptions.
3. If G1 fails, there is one rational clearing integer \(Q_m\), independent of \(S\), with \(\log Q_m=O(m)\), such that
\[
 Q_m C^m B^{w_{m,S}}\delta'_{m,S}\in\mathcal O_L.
\tag{2}
\]
Consequently the SAME previously normalized \(\alpha_{m,S}=Q_m C^m B^{w_{m,S}}\delta_{m,S}\) has the additional rational-integer divisor
\[
 P_mP_{m-k}\mid \alpha_{m,S}\quad\text{in }\mathcal O_L,\qquad
 \log(P_mP_{m-k})=2m\log m+O_k(m).
\tag{3}
\]
The same \(\Delta_{m,S}\) is nonzero at the infinitely many characteristic-zero normal indices of CentralFactorial R1. At each complex embedding and for a nonzero minor, the logarithm of the absolute value in (2) is exactly that for \(\alpha_{m,S}\) minus \(\log(P_mP_{m-k})\). In particular the added normalization removes \(2m\log m+O_k(m)\) of archimedean budget, without increasing the order of the moving denominators. The remaining archimedean estimate is still only \(O(m^2)\).

## 2. One-shift Euler inversion: bounded weak measure, not norm convergence

Use the exact original ordinary input of CentralFactorial R1 (4), originating in MomentVandermonde R1 (4) and 93e R32:
\[
 \int_{\mathbf Z_p^\times}x^n\,d\mu_{j,d}^\times(x)
 =\Omega^n(1-u_d\pi^n)(1-p^{n-1})^j M_{j,d}(n)
\tag{4}
\]
for positive even \(n\ge2\). Here the common period \(\Omega\) and \(u_d\) are units, \(\pi\) is the chosen ordinary CM prime element in \(\mathbf Z_p\) with \(v_p(\pi)=1\), and the measure is bounded integral in the complete coefficient ring (one can work in the completed unramified extension of the ordinary completion). This is the inherited original arithmetic input, not deduced anew from a weaker local condition.

The previous two-shift construction used \(x^2\mu\) and absolute convergence in the measure norm. We instead use a one-shift construction with weak convergence on continuous tests.

For any bounded integral measure \(\eta\) on \(\mathbf Z_p\) and any scalar \(c\in\mathbf Z_p\), define the integral mass-zero measure
\[
 {\cal T}_c(\eta)=(x\mapsto cx)_*\eta-\eta(\mathbf Z_p)\delta_0,
\]
where \(\delta_0\) is the point mass at zero. For every continuous \(g:\mathbf Z_p\to{\cal O}\),
\[
 {\cal T}_c(\eta)(g)=\int(g(cx)-g(0))\,d\eta(x).
\]
As \(c\to0\) this tends to zero uniformly in the integrand, by continuity at zero. The norm of each \({\cal T}_c(\eta)\) is at most one if \(\eta\) is integral. Thus sums with bounded integral scalar coefficients and \(c\to0\) off finite subsets converge on every fixed continuous test; their limits are bounded integral linear functionals. Equivalently, evaluating on a clopen subset gives a finitely additive measure (the terms are eventually exactly zero on each such subset); continuous tests follow by uniform approximation by locally constant functions. No convergence in the sup norm of measures is required or claimed.

For \(j\ge1\) put \(\eta=x\mu_{j,d}^\times\), extended by zero outside the units, and define
\[
 \tau_{j,d}=\sum_{a,b\ge0}(u_d\pi)^a {b+j-1\choose j-1}
             {\cal T}_{\pi^a p^b}(\eta).
\tag{5}
\]
For \(a+b\to\infty\), \(\pi^ap^b\to0\); all the scalar coefficients are integral. The preceding argument proves that (5) is a genuine bounded integral measure, with no uniform measure-norm convergence assertion. For \(n=2h+2\), evaluate at \(x^{n-1}\), which vanishes at zero. Formula (4) gives
\[
 \begin{aligned}
 \int x^{n-1}\,d\tau_{j,d}
 &=\sum_{a,b\ge0}u_d^a\pi^{an}p^{b(n-1)}
 {b+j-1\choose j-1}\int x^n d\mu_{j,d}^\times\\
 &=\Omega^n M_{j,d}(n).
 \end{aligned}
\tag{6}
\]
The two scalar geometric/binomial sums converge because \(n\ge2\); they cancel both Euler factors exactly. This works also for \(j=0\) by using \(b=0\) alone.

For the base columns we need a different measure, unshifted for \(j=0\). It is available directly from the original integral Amice measure (CentralFactorial R1 §2). Alternatively use (4) for \(j=0\) and the same mass-zero argument:
\[
 \rho_{0,d}=\sum_{a\ge0}u_d^a {\cal T}_{\pi^a}(\mu_{0,d}^\times).
\]
This is bounded integral, with \(\int x^n\,d\rho_{0,d}=\Omega^n M_{0,d}(n)\) for all positive even \(n\ge2\). In particular no unshifted full measure for the high Bernoulli layers is asserted. The mass subtraction, and the distinction between one-shift and unshifted inversion, are essential: the missing \(p^b\) norm-decay in (5) is NOT being supplied by an unproved integrality claim.

## 3. Exact odd integer-valued polynomial lattice for the old matrix

Define \(Q_i(x)=x\prod_{l=1}^{i}(x^2-l^2)\), \(i\ge0\). It is odd monic of degree \(2i+1\), and
\[
 Q_i(x)/(2i+1)!= {x+i\choose 2i+1}\in\mathbf Z_p
 \quad(x\in\mathbf Z_p).
\tag{7}
\]
The equality follows by factoring the product of the \(2i+1\) consecutive terms \(x-i,\ldots,x+i\); integrality follows by density of integers and continuity.

Multiply each row of the old determinant by \(\Omega^{2i+2}\) and each base column by \(\Omega^{2s}\). These are units. Its entries are now exactly
\[
 \int x^{2i+1}x^{2s+1}\,d\rho_{0,137},
 \qquad
 \int x^{2i+1}\,d\tau_{j_a,d_a}.
\]
Apply the monic triangular row change from \(x^{2i+1}\) to \(Q_i(x)\); its determinant is one. Extract \((2i+1)!\) from row \(i\). By (7) the entries are integral. In each base column expand \(x^{2s+1}\) in the monic odd basis \(Q_l(x)\), \(0\le l\le s\), with integer coefficients. Multilinearity kills repeated \(l\), and in every remaining term the distinct ordered indices \(l_h\) satisfy \(l_h\ge h\) for \(0\le h<m-k\). Their odd factorials can be extracted from the base columns because products of the two integer-valued polynomials are integral against \(\rho_{0,137}\). The product of those factorials is divisible by \(\prod_{h<m-k}(2h+1)!\). Hence the entire old determinant is divisible by \(F'_{m,k}\) at the ordinary place. This proof keeps exactly the old \(\Delta_{m,S}\), with arbitrary \(S\), not a new locally optimal choice.

The Galois covariance of the fixed original \(f_d\) and rational Bernoulli multipliers is the one in BernoulliNative R1 §3 and CentralFactorial R1 §3: conjugation changes the rows by sign/root units and a common root-unit rotation of \(z\). The sum of the raw moment degrees over each determinant term is \(2\sum i+2\sum s+2m\). Thus every conjugate of the determinant differs by a root unit. This gives the same integrality at all ordinary places of \(L\).

For scope, the factorial in (7) is sharp as a universal leading-coefficient bound for integer-valued polynomials of degree \(2i+1\): taking the \(2i+1\)-st forward difference at zero gives \((2i+1)!\) times the leading coefficient, an integer if the polynomial is integral-valued. The statement is only about the individual polynomial lattice, not an upper bound for every possible additional divisibility of the actual coupled determinants.

## 4. Odd-odd native kernel and exact recovery of the same raw minors

We must not merely divide the preceding inert estimate by the extra factorials, which would lose the \(m\log m\) saving. Instead take the actual native kernel WITHOUT the two derivatives, and its odd-odd part:
\[
 \widehat K_{i,l}=[t^{2i+1}u^{2l+1}]f_{137}({\cal F}(t,u)),\quad
 \widehat v_{a,i}=[t^{2i+1}]D V_{j_a,d_a}(t).
\tag{8}
\]
Here the kernel argument denotes the genuine native addition law. The original fixed function is regular and integral at the formal origin outside a fixed geometric exceptional set, and the addition law is integral; thus \(\widehat K_{i,l}\) is integral there, including at good inert primes. Put
\[
 T'_{i,h}=[t^{2i+1}]z(t)^{2h+1}/(2h+1)!,\quad
 c'_{s,l}=[z^{2s+1}]t(z)^{2l+1}.
\]
The diagonal of \(T'\) is \(1/(2i+1)!\); \(c'\) is unit lower triangular. With \(H_m=(M_{0,137}(2i+2s+2))_{i,s<m}\) and \(v_a=(M_{j_a,d_a}(2i+2))_{i<m}\), the formal addition/logarithm identity gives exactly
\[
 \widehat K_m=T'H_m(T')^{\mathsf t},\qquad
 \widehat v_a=T'v_a,\qquad (T')^{-1}_{s,l}=(2s+1)!c'_{s,l}.
\tag{9}
\]
Indeed the odd-odd Taylor terms of \(f(z(t)+z(u))\) have derivatives \(M_0(2h+2s+2)\) and the odd Taylor terms of \(D V\) have derivatives \(M_j(2h+2)\). No analytic convergence of the high Bernoulli series is used.

As in NativeKernel R1 §3, transform the rows by \(T'\) and expand the base columns by Cauchy–Binet. For \(L'\subset I,\ |L'|=m-k\) let \(\widehat{\cal D}_{m,L'}=\det[\widehat K_{:,l}\ (l\in L')\mid\widehat v_a]\). Then
\[
 \delta'_{m,S}=
 R'_S\sum_{L'}\det(c'_{s,l})_{s\in S,l\in L'}\,\widehat{\cal D}_{m,L'},
 \qquad
 R'_S=\frac{\prod_{s\in S}(2s+1)!}{\prod_{l<m-k}(2l+1)!}\in\mathbf Z .
\tag{10}
\]
This is an exact identity, including all selected-column factors. Nonzero terms in the inverse-coordinate determinant have total displacement
\[
 0\le\sum_{s\in S}s-\sum_{l\in L'}l\le k(m-k).
\tag{11}
\]

## 5. Same linear moving-prime denominator bound

At good inert \(p\) let \(\varpi^{p^2-1}=p\). JetWeight R1 Lemma 1 proves the integral scaled coordinate and inverse \(z(\varpi T)/\varpi,\ t(\varpi Z)/\varpi\). Thus \(v_p(c'_{s,l})\ge-2(s-l)/(p^2-1)\) for \(s\ge l\). The same lemma and the Bernoulli bound of BernoulliNative R1 §§2,4 show that \(\varpi^{-2}V_{j,d}(\varpi T)\) through degree \(2m\) is integral after multiplication by \(p^{jb_p(2m)}\). Indeed the original \(f_d\) starts in degree at least two and is integral in the native coordinate; \(v_p(B_n/n)\ge-\mathbf1_{p-1\mid n}(1+v_p(n))\). These are exactly the scaled bounds used in NativeKernel R1.

The derivation is \(D=\varpi^{-1}(z'(\varpi T))^{-1}d/dT\) in the scaled coordinate. Its nonconstant differential factor is integral and its constant is one. ONE derivative therefore gives
\[
 v_p(\widehat v_{a,i})\ge -2i/(p^2-1)-j_a b_p(2m),\qquad i<m.
\tag{12}
\]
Here degree \(2i+1\) in \(D V\) needs only degree \(2m\) of \(V\). Since every permutation of \(\widehat{\cal D}\) uses \(k\) high columns and its other entries are integral, (12) gives lower bound \(-2k(m-1)/(p^2-1)-J_* b_p(2m)\). Combine with (10),(11) to obtain precisely (1), with no extra moving-prime loss despite the larger factorial normalization.

For fixed geometric exceptions the linear coefficient bounds of NativeKernel R1 §5 apply to \(f_{137}\), \(D V_{j,d}\), and the inverse coordinate. Choose a positive integer \(B\) supported at these fixed primes so that \(t(Bz)/B\), \(f_{137}(Bt)\), and \(D V_{j,d}(Bt)\) are integral after a fixed coefficient multiplier for the functions; these bounds follow by rescaling the analytic original and logarithm, and the Bernoulli valuations add at most \(O_{p,j}(\log n)\) to the exponent in degree \(n\). The addition law \({\cal F}(Bt,Bu)/B\) is integral on the integral Weierstrass model. Enlarge a fixed multiplier \(C\) to absorb also \(B^2\), so the scaled kernel entries \(C B^{2i+2l}\widehat K_{i,l}\), high entries \(C B^{2i}\widehat v_{a,i}\), and inverse entries \(B^{2(s-l)}c'_{s,l}\) are integral at these primes. The exponent equality in (10) gives integrality of \(C^m B^{w_{m,S}}\delta'_{m,S}\). This scale is independent of any hypothetical successful study-prime set. At fixed additional ordinary exceptional primes outside it, the base kernel is integral and the high columns and inverse coordinate have fixed linear valuation losses; (11) and fixed \(k\) bound the loss by \(O_{p,k}(m)\).

Under failure of G1, both original usual primary groups are infinite at every sufficiently large study prime; hence the registered ordinary high-type input applies except at finitely many primes. At the moving inert primes the required logarithmic clearing cost is at most
\[
 2k(2m-k-1)\sum_{p\equiv3(4)}\frac{\log p}{p^2-1}
 +J_*\sum_{p\le2m+1}b_p(2m)\log p=O(m).
\]
The first sum converges and the second is \(O(m)\) by Chebyshev's prime-power bound. At \(p>2m+1\) the Bernoulli term vanishes and the coordinate term in (1) is less than one for fixed \(k\) and all sufficiently large \(m\); the valuation is integral at unramified places, so no such moving denominators occur. The finitely many small \(m\) can be absorbed in the constant. Ceilings for the finitely many active moving primes cost at most \(O(m)\). Add the finitely many additional ordinary linear losses. This proves (2) with one \(Q_m\) for all \(S\). One may enlarge \(B,C,Q_m\) to the common choices in NativeKernel R1 without affecting the asymptotic linear cost, so that the comparison with the previous \(\alpha_{m,S}\) is literal.

## 6. Exact improvement and what is still open

By definition \(F'_{m,k}/F_{m,k}=P_m P_{m-k}\). Stirling's estimate or \(P_m=(2m)!/(2^m m!)\) gives (3) for fixed \(k\). Since \(\Delta_{m,S}\) itself has not changed, the infinitely many nonzero minors proved by the normal-index argument in CentralFactorial R1 §6 remain nonzero. Its old complex upper estimate \(O(m^2)\) applies to \(\delta\); the new normalized value in (2) has exactly the same logarithmic absolute value minus \(\log(P_mP_{m-k})\), after using common scales. This is a genuine extra \(2m\log m+O(m)\) budget, with no local switching of minors. In contrast to a purely formal odd-factorial division, (5)–(12) preserve actual ordinary integrality AND the linear inert clearing cost.

The improvement remains below the currently uncontrolled quadratic archimedean term. It does not prove any new infinite set of successful primes, nor force ordinary denominator support of the actual normalized determinants. It also does not show that the higher Bernoulli layers admit an unshifted bounded measure, or that increasing the integer-valued degree arbitrarily would be free. A subsequent advance must control the actual base-kernel contribution to the complex determinant, or obtain another genuine divisibility lower bound sufficient to dominate it. The G1 quantifier (every finite set of research primes can be escaped by an original usual-primary success) and the G2 quantifier (same curve, all but finitely many primary groups zero and all exceptions finite) are unchanged.

Sources (relative to this topic): GPT62-ShaPair-CentralFactorial-20261214-d41a/results/R1-central-factorial-mixed-hankel.md §§1–6; GPT62-ShaPair-NativeKernel-20261214-9c51/results/R1-native-addition-kernel-linear-inert-denominators.md §§2–6; GPT62-ShaPair-BernoulliNative-20261214-a61e/results/R1-fixed-bernoulli-native-series-and-linear-denominators.md §§2–4; GPT62-ShaPair-JetWeight-20261214-f6b4 Lemma 1 as cited and used in those full proofs. The original ordinary comparison (4) is inherited. The weak Euler inversion and odd-odd exact determinant strengthening are proved here, rather than assuming them as a local theorem.
