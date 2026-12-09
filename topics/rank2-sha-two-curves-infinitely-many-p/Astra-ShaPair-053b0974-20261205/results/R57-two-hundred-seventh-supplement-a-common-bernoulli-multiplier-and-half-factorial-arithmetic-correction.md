# A common Bernoulli multiplier for the two original native disks and a half-factorial arithmetic correction

We keep the actual R195 old quaternionic vector, the two \(H_\lambda(z)=\sum H_{\lambda,n}z^n\), \(H_{\lambda,n}=h_{\lambda,n}/n!\), and the same \(\mathfrak l(X)\) as R204. Here \(\lambda=a,c\); both \(H_{\lambda,n}\) are zero unless \(4\mid n,\ n>0\). Outside fixed bad places the \(h_{\lambda,n}\) are integral in a fixed number field. At the archimedean embeddings \(|H_{\lambda,n}|\le C^{n+1}\). The two distinguished complex series have natural boundaries of radii \(R,\sqrt3R\). For every sufficiently large ordinary \(p\) the genuine two-slot measure of R204 on \(\mathbf Z_p\) has \(n\)-th moment \(\Omega_p^{2n}h_{\lambda,n}\), zero total and unit mass, and zero first logarithmic moment on units whenever the usual-group test \(D_\lambda\) is zero. These are the precise ordinary inputs. In particular if the original usual \(p\)-primary group is infinite, \(D_\lambda=0\). We shall not assume that a unit-domain vanishing also holds on every punctured nonunit shell.

Put \(D_0=5(L+1)\) for the number of columns, \(0\le s\le L\) for the shifts. We construct rational scalars \(C_{j,n},\ j=1,2\), independent of both the prime and the row \(\lambda\), with the following properties. The four new series and the constant are
\[
         Z_{\lambda,j,u}(X)=\sum_{4\mid n,\ n>0}
                    H_{\lambda,n} C_{j,n} u^n\mathfrak l(X)^n,\quad 1 . \tag{1}
\]
There is one fixed choice of the scalar sequences. For each \(L\) one may choose \(0<|u|\ll L+1,\ u\in\mathbf Z[i]\), so that the matrix of \(X^s\) times the five columns through \(J\ll L+1\) has a genuine nonzero square minor with all \(D_0\) columns. The choice changes neither scalar sequence. For every large split prime the coefficients of (1) through \(J\) have a common \(p\)-valuation lower bound
\[
 -\frac{J}{(p-1)^2}-O(1+\log_p J),                              \tag{2}
\]
unconditionally for \(j=1\), and for \(j=2\) when \(D_\lambda=0\). One may use the sharper zero lower bound for \(J<p-1\). In particular the total ordinary denominator loss under the bad hypothesis for both rows is \(O(J)\) per column, with normalized number-field weights. There is no cyclotomic lcm over the eigenvalues \(b^n-1\). At every large inert \(p\) the cost of the Bernoulli multiplier above that of the original additive-coordinate series is \(O(1+\log_p J)\) for \(p\le J+1\), and zero at larger \(p\). At infinity for both \(j\),
\[
             \log^+ |C_{j,n}|\le(\tfrac12+o(1))n\log n .        \tag{3}
\]
Each row uses a single scalar kernel, even though the two powers \(j\) may use different bounded-measure corrections.

**1. The common global multipliers before the correction.** Let \(B_n\) be the Bernoulli numbers given by \(z/(e^z-1)\), unrelated to the Fourier coefficients of the native cusp form. First put \(b_{j,n}=(B_n/n)^j,\ n\ge1\) and \(b_{j,0}=0\). The coefficients in (1) with \(b_{j,n}\) already in place of \(C_{j,n}\) are rational over the original coefficient field. Only the proof of local integrality chooses a different generator \(b\) at different split \(p\). At a given \(p\), take a positive integer \(b>1\) generating \((\mathbf Z/p^2)^\times\). The single ordinary power series
\[
      M_b(T)=\frac1T-\frac b{(1+T)^b-1}
\]
is integral at \(p\): cancel the pole using \(((1+T)^b-1)/T\), with unit constant \(b\). Let \(M_b\) also denote its bounded measure on \(\mathbf Z_p\). By setting \(T=e^z-1\), the \((n-1)\)-st moment is \((1-b^n)B_n/n,\ n\ge1\). To restrict to \(p\mathbf Z_p\) average its transform at \(\zeta(1+T)-1,\ \zeta^p=1\). The two rational fractions give \(M_b((1+T)^p-1)\) by partial fractions, since the map \(\zeta\mapsto\zeta^b\) permutes the roots. Therefore the integral measure \(x^{-1} M_b|_{\mathbf Z_p^\times}\) has \(n\)-th moments
\[
            (1-p^{n-1})(1-b^n)B_n/n \quad (n\ge1).             \tag{4}
\]
No pole at index zero or one occurs in the actual output, whose first possible index is four.

In the coordinate \(\eta=\exp(\Omega_p^{-2}\mathfrak l)-1\) of R204, the \(p\)-adic scalar endomorphism for \(x\in\mathbf Z_p\) is \([x]\eta=(1+\eta)^x-1\). If a series \(F\) has a bounded common coefficient denominator up to degree \(J\), so does \(F([x]\eta)\), uniformly in \(x\in\mathbf Z_p\); each coefficient is continuous in \(x\). Integrating this operation against an integral measure costs no further denominator at that precision. Acting this way \(j\) times by (4) on \((-1)^jY_{\lambda,j,b,u}\) of R204 produces exactly the raw Bernoulli series with multiplier \(((1-p^{n-1})B_n/n)^j\). This argument requires no infinite unbounded product of distributions. First work at each finite truncation. For \(u=1\) the unit/nonunit splitting of R204 applies directly; integral \(u\in\mathbf Z[i]\subset\mathbf Z_p\) in either split completion is then inserted by the integral substitution \([u]\eta\), even when \(p\mid Nu\). The coefficient exponents of the two original measures have already absorbed \(\Omega_p^{2n}\) in this one and the same coordinate.

For completeness here is a bound at *every* \(J\) on the inverse \(\Delta_b^{-j}\) used in this step. It is enough to work with a centered measure. The part supported on units has an integral primitive of order \(j\) by R204's mass and first-log criteria: multiplication by \([b]-1\) in the multiplicative group algebra is a unit in all nontrivial tame branches and a unit times the weight variable in the trivial branch. Center its additive transform by subtracting the value at zero, which does not alter any positive moment. The remaining original input is a \(p\)-pushforward of an integral centered measure, since its support is \(p\mathbf Z_p\) and its mass is zero. Make the strict integral coordinate change linearizing the tame units as in R204, so that \(w([\epsilon]\eta)=\epsilon w(\eta)\) and \([p](w)=pw+O(w^p)\). In nonzero tame degree classes every diagonal denominator \(b^n-1\) is a unit. In the invariant class put \(m=\lfloor J/(p-1)\rfloor\) and \(W=w^{p-1}\). Through row \(k\le m\), a \(j\)-fold triangular inverse on integral input has pole bounded by
\[
 E_k=\sum_{i=1}^k (1+v_pi)+(j-1)(1+\lfloor\log_p k\rfloor).
\]
Indeed a strictly increasing index path visits each denominator at most once in one inverse; in a product of \(j\) such paths the joined sequence has at most \(j-1\) repeated endpoint visits, counted with the largest relevant valuation. This follows also by forward substitution, since the diagonal in row \(i\) has valuation \(1+v_pi\). Apply \([p]^*\) after division, which commutes with \(\Delta_b\). In substituting in \(W^k\) through \(J\), at most \(m-k\) factors can come from \(O(w^p)\). The resulting valuation gain is at least \(\max(0,pk-m)\). Now \(E_k\le pk/(p-1)+(j-1)(1+\log_p J)\); maximizing \(pk/(p-1)-\max(0,pk-m)\) gives at most \(m/(p-1)\). For \(m<p-1\) the exact calculation in R204 gives zero deficit. This proves the stated bound before restoring the Euler factor, without privileging a single nonunit shell.

Finally undo \((1-p^{n-1})^j\): apply the coefficientwise convergent operation
\[
  F\longmapsto\sum_{s\ge0}\binom{s+j-1}{j-1}p^{-s}F([p^s]\eta).
                                                                    \tag{5}
\]
Here \(F\) has a zero of additive order at least four by the support of \(H_{\lambda,n}\). On row \(n\ge4\) in the logarithm coordinate (5) is the geometric binomial identity; the native truncation uses the same unit-linear variables. Let \(d=\lfloor\log_p J\rfloor\) for \(J\ge1\). For \(1\le k\le J\), \(v_p\binom{p^s}{k}\ge s-d\) when \(s\ge d\), by \(\binom{p^s}{k}=p^s\binom{p^s-1}{k-1}/k\). For \(s\le d\) there is a loss of at most \(d\) from \(p^{-s}\); for \(s>d\) every contributing monomial has degree at least four, giving \(4(s-d)-s\ge-d\), tending to infinity with \(s\). Initial and final integral coordinate changes preserve (2). At \(J<p-1\) there is no invariant-class division at all and \(d=0\). Summing (2) only for \(p\le J+1\) costs \(O(J)\), since \(\sum_p\log p/(p-1)^2<\infty\), \(\sum_{p\le J+1}\log p\ll J\) and \(\pi(J)\log J\ll J\).

**2. One integral-measure correction common to the two old characters.** For the moment ignore the tame fourfold support, and construct scalar sequences on all \(n\ge0\). Write \(s(n,k)\) for signed Stirling numbers of the first kind, so that \(\prod_{i=0}^{n-1}(X-i)=\sum s(n,k)X^k\). For all \(n\) put
\[
 M_n=\prod_{p\equiv1\bmod4}p^{v_p(n!)}.
\]
Fix any finite \(D\), to be chosen in the rank argument below. For \(j=1,2\) set \(A_{j,k}=0\) through \(D\). Thereafter prescribe
\[
 A_{j,n}\equiv-\sum_{k<n}s(n,k)A_{j,k}\pmod{M_n},
 \qquad |b_{j,n}-A_{j,n}|\ \text{minimal in this integer residue class}.
\]
Break an exact tie by the smaller integer. All sequences, and \(C_{j,n}=b_{j,n}-A_{j,n}\), are fixed rational numbers. At each split \(p\) the quantities \(n!^{-1}\sum_{k\le n}s(n,k)A_{j,k}\) are integral. Mahler's basis \(\binom{x}{n}\) of continuous functions on \(\mathbf Z_p\) therefore defines a bounded integral functional with the specified values on this basis; by triangular inversion its monomial moments are exactly \(A_{j,n}\). No support on units is required. Subtract the integral operation from the raw series: take its \(p\)-adic scalar-endomorphism action on the original two-slot measure \(H_\lambda(u\mathfrak l(X))\). This preserves (2) on the same actual output. The two separate corrections cost at most \(M_n/2\) in absolute value at every real or complex embedding outside the fixed initial range. The prime number theorem in the progression \(1\bmod4\) gives
\(\log M_n=(\tfrac12+o(1))n\log n\) by Legendre's formula and partial summation. One can instead retain the exact \(\log M_n\) bound at every finite index. This proves (3). Requiring \(C_{2,n}=C_{1,n}^2\) is unnecessary, since the two primitives are tested by their own order of divisibility of the same source.

At an odd good inert \(p\) with \(p\le J+1\), von Staudt--Clausen bounds the denominator of \(B_n/n\) at \(p\) by \(1+\log_p J\); at larger \(p\) there is none. Subtracting the ordinary integer \(A_{j,n}\) preserves this bound multiplied by \(j\). The native \(\mathfrak l\) is integral at all these inert places, so the coefficient bound on \(H_{\lambda,n}\) in R206, multiplied by precisely this scalar debt, suffices. At a fixed bad place simply use the integral divided-power jets of \(\mathfrak l\), the \(C_0^{O(J)}\) denominators of \(h_{\lambda,n}\), and \(J!\) as in R204. The extra Bernoulli scalar for all primes together is cleared on rows \(\le J\) by a number of logarithm \(O(J)\), for instance by the \(j\)-th power of \(\operatorname{lcm}(1,\ldots,J)\prod_{p\le J+1}p\). The corrections \(A_{j,n}\) are rational integers. No prime dividing one of the former auxiliary numbers \(b^n-1\) with \(p>J+1\) now contributes.

**3. Keeping a true nonzero minor after the arithmetic correction.** We need only constant linear independence of the four raw series as formal series in \(z\). The two \(H_\lambda\) at the distinguished complex place have their actual distinct natural-boundary radii and are nonzero by R204. If a linear relation between the four raw series existed, divide its \(n\)-th coefficient by \(((n-1)!)^{j_*}\) for every positive \(n\), with \(j_*\) the largest power with a nonzero coefficient in the proposed relation. Terms with \(j<j_*\) become entire. For \(4\mid n,\ n>0\), the exact Bernoulli formula is
\[
              B_n/n=-2(n-1)!\,\zeta(n)/(2\pi)^n.
\]
Consequently a surviving term of highest power \(j_*\) after Borel division differs from \((-2)^{j_*} H_\lambda(z/(2\pi)^{j_*})\) by a series of radius at least \(2(2\pi)^{j_*}R_\lambda\), since \(\zeta(n)^{j_*}-1=O(2^{-n})\). If both highest-series coefficients were nonzero, the smaller radius cannot cancel; if only the larger were present it cannot be entire. This contradiction proves the requisite constant rank. This argument divides the coefficients of a constant linear relation; it does not commute Borel division through a polynomial in \(X\).

Choose a nonzero four-row minor of these four formal series and fix \(D\) as the largest of its row indices. The initial range in §2 leaves exactly these entries unchanged. A fixed triangular constant change of basis now gives corrected formal series with distinct leading powers \(n_1,\ldots,n_4,\ 0<n_i\le D\). In the homogeneous evaluation \(z=u\mathfrak l(X)\), divide each such column by \(u^{n_i}\) and set \(u=0\). The resulting columns are nonzero constants times \(\mathfrak l^{n_i}\), with the first block equal to 1. For polynomials \(P(X,Y)\) of \(Y\)-degree \(\le D\), R204 proves \(\operatorname{ord}_X P(X,\mathfrak l(X))\ll_D(\deg_XP+1)\) for \(P\ne0\), using the actual weight-three CM form \(X\mathfrak l'(X)\) and the full-level multiplicity estimate. Thus these specialized \(5(L+1)\) shifted columns have full rank by \(J\ll_D L+1\). On the resulting rows the minor before specialization is a nonzero polynomial in \(u\) of degree at most \(5(L+1)J\); use the old unnormalized columns after choosing the rows. A square grid in \(\mathbf Z[i]\) with more points than this degree and one extra point yields \(0<|u|\ll_D L+1\) avoiding its zeros. The actual minor in (1) is then nonzero. This uses no fixed or moving primitive-root conjecture, and no selection of the prime after choosing the nonzero determinant. The all-place assertions apply to exactly these columns, including the case of a Gaussian prime divisor of the chosen \(u\).

**4. The same-minor account.** Write \(I=\{r_i\}\subset[0,J]\) for its actual rows, \(s_c\) for its shifts (each \(0,\ldots,L\) occurs five times) and \(N=5(L+1)\). Put
\[
       S_I=\sum_i r_i-\sum_c s_c,\qquad
       F_I=\prod_i r_i!/\prod_c s_c!.
\]
In every nonzero permutation term the sum of the coefficient indices \(r_i-s_{c(i)}\) is exactly \(S_I\). The factorial normalizer is a positive integer since the sorted nonzero columns match indices with \(r_i\ge s_{c(i)}\). For the first \(N\) consecutive rows \(S_I=10(L+1)^2\); actual row selection gives \(S_I\ge10(L+1)^2\), \(J=O(L+1)\). We give the full leading-scale bounds in terms of the actual \(S_I\).

Fix one small complex circle on which the native \(\mathfrak l\) converges at all embeddings. The coefficient bound on the original \(H_\lambda\), Cauchy's inequality on this fixed circle for \(\mathfrak l^n\), (3), and \(n\le r_i-s_c\) show that the logarithm of the Archimedean bound for the ordinary-coefficient minor is at most
\[
    (\tfrac12+o(1))S_I\log J+S_I\log^+|u|
                            +O(NJ+N\log(2N)).                    \tag{6}
\]
The two \(K\)-embeddings of Gaussian \(u\) have the same absolute value. This Archimedean estimate includes the native shifts; no power saving has been assigned by pretending that \(X^s=\mathfrak l(X)^s\). In the consecutive-row benchmark the first term in (6) is \((5+o(1))L^2\log L\). The bounded-measure correction replaced the *two* raw Bernoulli factorial powers before taking this Archimedean bound. The uncorrected formal series generally have different factorial orders.

Now suppose both original usual primary groups are infinite at every sufficiently large split prime to which the ordinary bridge applies. In particular both \(D_\lambda\)'s vanish at those primes. The normalized number-field contribution to the logarithm of a denominator of the ordinary-coefficient minor from split primes altogether is \(O(NJ)\) by (2); the finitely many exceptions have cost \(O(NJ)\) also by divided powers. At an inert good \(p\le J+1\), each entry of index \(n=r_i-s_c\ge0\) has pole at most
\[
        n/(p+1)+O(1+\log_p J)
\]
using (3) of R206, the integrality of the strict native logarithm there and the Bernoulli scalar bound in §2. The loss disappears for \(p>J+1\). Match rows in each nonzero determinant term before summing over \(p\). Since \(\sum_{p\le J+1,\;p\equiv3(4)}\log p/(p+1)=(\tfrac12+o(1))\log J\), the resulting unnormalized-minor denominator contribution is at most \((\tfrac12+o(1))S_I\log J+O(NJ)\). These sums count each rational prime with total weight one; they do not count the two ordinary Gaussian places twice.

For the equivalent divided-power comparison, \(\log F_I=S_I\log J+O(NJ)\) by Stirling, uniformly for these indices. Its share at the ordinary split primes is \((\tfrac12+o(1))S_I\log J+O(NJ)\), by the same factorial and prime estimates, or by \(\log M_n\) in §2. Multiplying the raw minor by \(F_I\) adds the *whole* \(\log F_I\) at infinity; the split cofinite-failure divisibilities give only this split share minus \(O(NJ)\). The inert factorial share cancels the leading inert denominator estimate above at the precision of these global estimates. The bounds obtained, even before charging the possible \(|u|\asymp L+1\), have positive net upper allowance of order \(S_I\log J\) in the product formula. They establish removal of the moving cyclotomic denominator and the true half-factorial scalar correction on a nonzero common minor. They do not contradict simultaneous failure on a cofinite set of primes, bound a signed first moment away from zero, or prove infinitude of primes with either usual primary group finite.

## Root verification

The root read the complete immutable draft d8ce245174eb64bcf3d706872c45a1b055f8e2ef (17,291 UTF-8 bytes), checked the actual Mazur transform, its p-pushforward and the repeated triangular inverse, and verified that the two independent integer corrections preserve the same original measure and all four fixed pivots. The specialization in u is taken only after constant triangular column operations; the shifts remain X-powers. For the selected minor, the common degree is S_I, with minimum 10(L+1)^2. The split factorial share is counted once, and the inert and Archimedean half-factorial costs remain. The result removes the old cyclotomic lcm but proves neither required infinitude. No new finite numerical experiment is used as evidence for that missing assertion.
