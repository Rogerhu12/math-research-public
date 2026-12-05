# R1. A preselected terminal native minor has a large denominator in the long window

**Proved intermediate result, not a Sha finiteness theorem.** Unlike the common-denominator statements of 9336b16f R1 and e643a9b1 R1, the result below concerns a single explicitly selected consecutive-row minor, chosen before the prime dilation is known. Its number of columns may grow logarithmically. It does not concern an arbitrary Padé pivot minor or the simultaneous image of several dilations.

## 1. Original objects and assertion

Use the actual signed Robert derivative \(f_d\), \(d=137,219\), on \(E:y^2=x^3-x\) of 93e06dda R33, with the original old marking multiple \(N\), over its fixed number field \(K\). Put \(t=-x/y,\ u=t^2,\ \xi=z^2\), with \(dz=dx/(2y)\), \(z(O)=0\). Use the actual coefficients and divided functions
\[
 f_d(z)=\sum_{k\ge1}a_k z^{2k},\qquad
 Y_{r,b}(z)=\sum_{k\ge1}\frac{a_k z^{2k}}{(b^{2k}-1)^r},\qquad
 T_{i,a}=[u^i]\bigl(u^aY_{r,b}(z(t))\bigr)
\]
for fixed \(r\ge1\), \(0\le i\le J,\ 0\le a<m\). The notation \(a_k\) depends on \(d\). Write \(m=L+1\) in the notation of the preceding denominator results.

Fix \(a_0>0\), \(0<\eta\le1\) and \(C>6+6\eta\). Set \(J=\lfloor X^{a_0}\rfloor\), \(y=(\log X)^C\), and take the actual ray
\[
 \mathcal B_X=\{b\text{ prime}:y/2\le b\le y,\ b\equiv1\bmod N\}.
\]
For each \(d\), let
\[
 \mathcal K=\{J/2<k\le3J/4:a_k\ne0\}.
\]
For **every** \(1\le m\le\lfloor(\log J)^\eta\rfloor\), choose the row set \(I_m\) as follows:
* If \(m\) is even, take \(I_m=\{J-m+1,\ldots,J\}\) and \(\mathcal K_m=\mathcal K\).
* If \(m\) is odd, choose the parity \(e\) for which the sum of \(\varphi(k)\) over \(k\in\mathcal K,\ k\equiv e\bmod2\) is largest (either in a tie). Let \(\mathcal K_m\) be this parity subset. Choose whichever of the two consecutive terminal intervals of length \(m\) ending at \(J,J-1\) starts with parity \(e\).

In particular \(I_m\) is independent of \(b\) and of its primitive divisors. Let \(D_m^{\rm term}(b)\) be the least positive rational integer such that
\[
 D_m^{\rm term}(b)\det(T_{i,a})_{i\in I_m,\,0\le a<m}\in\mathcal O_K.
\]
For all but \(o(|\mathcal B_X|)\) bases, simultaneously for both original rows and every \(m\) in the indicated range,
\[
 \boxed{\quad
 \log D_m^{\rm term}(b)\ \ge\
 mr\left(2\log b\sum_{k\in\mathcal K_m}\varphi(k)-o(J^2)\right)
 \gg_{d,r}mJ^2\log b .
 \quad}                                                    \tag{1}
\]
The little-oh is uniform in \(m,b\) outside this exceptional set. A fixed finite set of \(r\)'s is allowed by taking a union of exceptional sets. In the actual \(C>18\) window one may in particular take \(\eta=1\). For even \(m\) the row interval is literally the same for both curves.

We use 9336b16f R1 §§1–2 (commit f8a03658153d2cc067252d18a953045d9fb8937f) for the genuine polar-set consequence \(\sum_{\mathcal K}\varphi(k)\gg_d J^2\) and for an integer \(A_J\) with
\[
 \log A_J=O_d(J\log J),\quad A_Ja_k\in\mathcal O_K,\quad
 \log |N_{K/\mathbb Q}(A_Ja_k)|=O_d(J\log J)\quad(k\in\mathcal K).
\]
The same \(A_J\) clears the rational coefficients of every integer power of \(h_0(u)=\xi/u\) through degree \(J\). We will not assume that its selected *nontriangular* blocks have unit determinant.

## 2. The actual coordinate transition and nonzero terminal blocks

The invariant differential in the algebraic parameter is
\[
 dz=(1+4t^4)^{-1/2}dt,\qquad
 h_0(u)=G(-u^2)^2,\qquad
 G(v)=\sum_{n\ge0}\frac{\binom{2n}{n}}{4n+1}v^n
     =\int_0^1(1-4v x^4)^{-1/2}dx.
\]
This is an exact identity of the original native coordinate, not a replacement coordinate.

We first prove a uniform auxiliary analytic estimate for this particular \(G\). For positive integers \(s,n\) with \(n/s\) in any fixed compact subinterval of \((0,\infty)\), put \(c_j=[v^j]G(v)^s\). For \(1\le h\le\log s+O(1)\), the consecutive Toeplitz determinant is strictly positive for all sufficiently large \(s\):
\[
 \det(c_{n+i-j})_{0\le i,j<h}>0.                            \tag{2}
\]
Here the sufficiently large bound is uniform in \(n,h\) on the stated ranges.

For the proof, \(G\) has positive coefficients and radius \(1/4\). For \(0<\rho<1/4\), the probability weights
\[
 P_j=\frac{[v^j]G(v)\rho^j}{G(\rho)}
\]
have mean \(\mu=\rho G'(\rho)/G(\rho)\) and positive variance \(\sigma^2=\rho\mu'(\rho)\). The mean increases continuously from zero to infinity: \(G(1/4)\) is finite by its displayed integral, whereas \(G'(\rho)\to\infty\) by monotone convergence of the differentiated integral. Thus the solution of \(\mu=n/s\) stays in a compact subinterval of \((0,1/4)\). Both variance bounds, all derivatives needed below, and positive lower bounds for \(P_0,P_1\) are uniform on that interval.

Set \(\phi(\theta)=G(\rho e^{i\theta})/G(\rho)\), \(B=G(\rho)^s\rho^{-n}>0\). Cauchy's formula and expansion of the two Vandermonde determinants give
\[
 \frac{\det(c_{n+i-j})}{B^h}
 =\frac{1}{h!(2\pi)^h}
   \int_{[-\pi,\pi]^h}\prod_{\nu=1}^h
       \left(\phi(\theta_\nu)^s e^{-in\theta_\nu}\right)
       \prod_{\nu<\kappa}|e^{i\theta_\nu}-e^{i\theta_\kappa}|^2\,d\theta.
                                                               \tag{3}
\]
Indeed the factors \(\rho^{j-i}\) cancel in the determinant; expanding both Vandermondes and using Fubini gives \(h!\) equal determinant sums. No positivity assumption on the complex weight in (3) is used.

Uniformly on this interval of \(\rho\), the two positive weights \(P_0,P_1\) imply \(|\phi(\theta)|\le\exp(-c\theta^2)\) for \(|\theta|\le\pi\), with \(c>0\). The analytic logarithm near zero satisfies
\[
 \log\phi(\theta)-i\mu\theta=-\tfrac12\sigma^2\theta^2+O(|\theta|^3)
\]
uniformly. Put \(x_\nu=\sqrt{s}\,\theta_\nu\). After multiplication of the integral in (3) by \(s^{h^2/2}\), its integrand on \(\max|x_\nu|\le s^{1/12}\) is
\[
 \exp(-\sigma^2\sum x_\nu^2/2)\prod_{\nu<\kappa}(x_\nu-x_\kappa)^2
 \left(1+O\left(hs^{-1/4}+h^2s^{-5/6}\right)\right).
\]
This relative complex error is uniform (with the ratio continuously interpreted at collisions): the first error is the sum of the cubic logarithm errors, the second comes from \(\sin(v/2)/(v/2)=1+O(v^2)\) in every Vandermonde factor. The Gaussian integral
\[
 \mathcal J_h(\sigma)=\int_{\mathbb R^h}
    e^{-\sigma^2\sum x_\nu^2/2}\prod_{\nu<\kappa}(x_\nu-x_\kappa)^2\,dx
\]
is positive and bounded below by \(\exp(-O(h^3))\), by restricting each \(x_i\) to \([3i,3i+1]\), \(1\le i\le h\). For the complement of the central region use
\(|e^{i\theta}-e^{i\theta'}|\le|\theta-\theta'|\) and the global characteristic-function bound. Its scaled absolute integral is at most
\[
 e^{-c' s^{1/6}}
 \left(\int_{\mathbb R} e^{-c'x^2}(1+|x|)^{2(h-1)}dx\right)^h
 \le \exp(-c's^{1/6}+O(h^2\log(h+2))).
\]
The same bound (with adjusted constants) controls the Gaussian tail. These bounds follow by splitting the Gaussian exponent in half, using \(|x_i-x_j|\le(1+|x_i|)(1+|x_j|)\), and the elementary Gaussian moment integral (or the maximum of a power times a Gaussian). They are \(o(\mathcal J_h)\) for \(h\le\log s+O(1)\). Hence (3) equals
\[
 \frac{s^{-h^2/2}}{h!(2\pi)^h}\mathcal J_h(\sigma)(1+o(1))
\]
uniformly. The determinant is real, so it is strictly positive. This proves (2), also for \(h\) growing at the indicated rate.

Now fix \(m,k\) with \(k\in\mathcal K_m\) and consider the singular-block matrix
\[
 U_{k,m}=\bigl([u^{i-a-k}]h_0(u)^k\bigr)_{i\in I_m,\,0\le a<m}.
                                                               \tag{4}
\]
Coefficients of negative powers are defined as zero. Because \(h_0(u)^k=G(-u^2)^{2k}\), reordering rows by parity of \(i-k\) and columns by parity of \(a\) splits (4) into two square blocks. The parity choices in §1 are exactly what makes both blocks square, even for odd \(m\). In each block with first row \(i_0\) and first column \(a_0'\in\{0,1\}\), the entries, after row and column sign changes, are
\[
 [v^{n+j-l}]G(v)^{2k},\quad n=(i_0-a_0'-k)/2,\quad 0\le j,l<h.
\]
The ratio \(n/(2k)\) lies in a fixed compact subinterval of \((0,\infty)\), since \(J/2<k\le3J/4\) and \(m=O(\log J)\). Also \(h\le m\le\log J=\log(2k)+O(1)\). By (2) each nonempty block is nonsingular. The empty block contributes determinant one. Thus
\[
                 \det U_{k,m}\ne0                         \tag{5}
\]
for every such \(k,m\) once \(J\) is large. This is a uniform statement about the *selected* native block, not merely the full column rank of the rectangular matrix.

## 3. Actual poles and the arithmetic specialization

For the indeterminate \(B_0=b^2\), at a primitive \(k\)-th root of unity only the \(k\)-th coefficient of the full selected matrix has a pole: \(2k>J\). Thus the actual selected matrix is
\[
 T_{I_m}(B_0)=\frac{a_k}{(B_0^k-1)^r}U_{k,m}+R_{k,m}(B_0).
\]
All other terms are regular at that root. By (5) the pole order of the selected determinant is exactly \(rm\). We next pay the arithmetic loss from its leading coefficient, rather than assuming that polynomial coprimality survives specialization.

Fix a primitive odd rational prime \(\ell\) with \(\operatorname{ord}_{\ell}(b^2)=k\), and write \(v=v_{\mathfrak l}\) for a valuation over \(\ell\) normalized by \(v(\ell)=1\), \(w=v_\ell(b^{2k}-1)\). Set \(V_{k,m}=A_J U_{k,m}\), an integral rational matrix. Put \(e=v(A_J)\), \(a=v(A_J a_k)\ge0\), and \(D=v_\ell(\det V_{k,m})\ge0\). All entries of \(R_{k,m}(b^2)\) have valuation at least \(-2e\) by the fixed coordinate and coefficient bounds; none of its other dilation denominators is divisible by \(\ell\). Since \(U_{k,m}^{-1}=A_J V_{k,m}^{-1}\), its entries have valuation at least \(e-D\). Therefore after factoring \(a_k/(b^{2k}-1)^r\) and \(U_{k,m}\), the correction to the identity has entrywise valuation at least
\[
                       rw-a-D.
\]
If this is positive, its determinant is a unit and the exact valuation of the original minor is \(m(a-rw)+D-2me\). If it is nonpositive we use only the trivial nonnegative denominator bound. In either case
\[
 v_\ell(D_m^{\rm term}(b))\ge m\max(0,rw-a-D).               \tag{6}
\]
The positive case also proves nonvanishing of that particular specialized determinant.

To pay these losses simultaneously for every \(m\), define the nonzero integer
\[
 B_k^*=
 |N_{K/\mathbb Q}(A_J a_k)|
 \prod_{\substack{1\le m\le\lfloor(\log J)^\eta\rfloor\\ k\in\mathcal K_m}}
       |\det V_{k,m}|
 \quad(k\in\mathcal K).
\]
These integers are independent of \(b\). On a fixed circle about zero of radius less than \(1/2\) in the \(u\) plane, Cauchy's estimate for \(h_0^k\) bounds all entries of (4) by \(\exp(O(J))\). The integral determinant bound via expansion in permutations then gives \(\log|\det V_{k,m}|=O(mJ\log J+m\log(m+1))\). Consequently
\[
                  \log B_k^*=O_d(J(\log J)^{1+2\eta}).       \tag{7}
\]
The integer norm bounds \(a\) from above by its rational \(\ell\)-valuation. Thus \(a+D\le v_\ell(B_k^*)\) in (6). Using \(\max(0,rw-v)\ge r(w-\min(w,v))\) for \(r\ge1\), we can use the same capped loss for every \(m\).

## 4. Simultaneous long-window arithmetic estimate

For clarity the application of the previous averaging argument is stated explicitly. Define
\[
 G_k^*(b)=\sum_{\operatorname{ord}_{\ell}(b^2)=k}
       \min(v_\ell(B_k^*),v_\ell(b^{2k}-1))\log\ell .
\]
For \(\ell^j\le J^{3/2}\), the possible primitive primes are \(1\bmod k\), so the contribution of these layers is \(O(J^{1/2}\log J)\) for every \(b\). For a given \(\ell^j>J^{3/2}\), the fraction of bases in the ray that are primitive at \(k\) and satisfy \(b^{2k}=1\bmod\ell^j\) is at most \((\log J)^{1-C/3+o(1)}\), uniformly. This is e643a9b1 R1 §2 (commit 3c759b5d83410e43b471c139bfd02cf84df60385): distinct products of \(\lfloor\log(J^{3/2})/\log y\rfloor\) such prime bases inject into the at most \(2k\) roots of unity modulo the odd prime power. No PNT at that varying prime power is required. The sum of potential layer weights in \(B_k^*\) is its logarithm. With (7) the mean loss is at most
\[
 O(J^{1/2}\log J)+O_d\left(J(\log J)^{2+2\eta-C/3+o(1)}\right)=o(J).
\]
The last step is precisely the strict hypothesis \(C>6+6\eta\). Summing over \(k\in\mathcal K\) and applying Markov shows that \(\sum_{k\in\mathcal K}G_k^*(b)=o(J^2)\) outside \(o(|\mathcal B_X|)\) bases. This event is independent of \(m\), including the choice of parity. Union over the two original rows or finitely many \(r\)'s is harmless.

Primitive prime sets for distinct \(k\)'s are disjoint. The nonprimitive part of \(\log|\Phi_k(b^2)|\) is at most \(\log k\), including the prime 2, and its full size is \(2\varphi(k)\log b+O(1)\), as proved in 9336b16f R1 §4. Sum (6) over \(k\in\mathcal K_m\) and its primitive primes:
\[
 \log D_m^{\rm term}(b)\ge mr\left(
      2\log b\sum_{k\in\mathcal K_m}\varphi(k)
       -O(J\log J)-\sum_{k\in\mathcal K}G_k^*(b)\right).
\]
The selected parity always retains at least half the original totient weight. This proves (1) and in particular ensures the actual chosen determinant is nonzero on this good-base set.

## 5. Exact scope

The preceding common-denominator obstruction did not control any one selected minor. Here, all columns are actual \(u^aY_{r,b}(z(t))\) and the consecutive row interval is selected before choosing \(b\). The fixed analytic input is the invariant differential of the very same curve; the leading nontriangular determinant is paid in the specialized integer loss rather than silently treated as a unit. The new assertion even allows a logarithmically growing number of columns, simultaneously. This excludes replacing the denominator of these *particular terminal minors* by the small scalar common-dilation gcd from R37. It does not control a different minor selected by a zero estimate or a joint multi-dilation lattice. It is not an arithmetic nonvanishing theorem for the original Mellin digit, and neither of the two usual-Sha targets is proved.

Sources (all registered public results): 93e06dda R32 46fab499cfa58a69cb87482e519ea0d18d93b64f, R33 bc8bc9360d568cf3723bc2744c6190ab383694a4, R36 fb8753834dea0a2cf705d7aaa39d8deee791d431; 9336b16f R1 f8a03658153d2cc067252d18a953045d9fb8937f; e643a9b1 R1 3c759b5d83410e43b471c139bfd02cf84df60385. The analytic determinant proof above is self-contained. No unproved external conjecture or assumption of finiteness of Sha is used.
